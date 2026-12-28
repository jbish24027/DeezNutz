from __future__ import annotations

import shutil
from pathlib import Path

import cv2
import numpy as np

from ..errors import fail
from ..authored import copy_authored_maps_if_present
from ..height import normalize_height_source
from ..jobs import SourceTextureCompilerJob
from ..map_packing import pack_source_rmaos, apply_metalness_intensity, luminance_bgr
from ..scanner import scan_texture_sets
from ..naming import diffuse_output_name
from ..texture_io import (
    SUPPORTED_TEXTURE_EXTS,
    image_to_png,
    png_to_dds,
    write_png,
    convert_pbr_normal_image,
    convert_complex_normal,
    convert_complex_diffuse_image,
    strip_alpha_if_flat_white,
    convert_rmaos,
    read_image,
)
from ..diffuse_ops import multiply_ao_onto_diffuse
from ..master_config import source_height_defaults, get_float
from .common import tmp_dir


def _resize_gray(img, size, interpolation=cv2.INTER_LINEAR):
    h, w = size
    if img is None:
        return None
    if img.ndim == 3:
        img = cv2.cvtColor(img[:, :, :3], cv2.COLOR_BGR2GRAY)
    if img.shape[:2] != (h, w):
        img = cv2.resize(img, (w, h), interpolation=interpolation)
    return img


def _shift_average_preserve_black(img, target):
    arr = img.astype(np.float32)
    active = arr > 0
    if not np.any(active):
        return np.zeros_like(img, dtype=np.uint8)
    arr[active] += float(target) - float(arr[active].mean())
    arr[~active] = 0
    return np.clip(arr, 0, 255).astype(np.uint8)


def _shift_average(img, target):
    arr = img.astype(np.float32)
    arr += float(target) - float(arr.mean())
    return np.clip(arr, 0, 255).astype(np.uint8)


def _source_height_alpha(height, size):
    h, w = size
    if height is None:
        return np.full((h, w), 127, dtype=np.uint8)
    height = _resize_gray(height, size)
    target = get_float("COMPLEX_M", "HeightTargetAverage", 127.0)
    contrast = get_float("COMPLEX_M", "HeightContrast", 0.20)
    arr = height.astype(np.float32)
    mean = float(arr.mean())
    arr = (arr - mean) * max(0.0, contrast) + target
    return np.clip(arr, 0, 255).astype(np.uint8)


def _source_normal_alpha(roughness, size):
    h, w = size
    target = get_float("COMPLEX_NORMAL_ALPHA", "SourceRoughnessTargetAverage", 30.0)
    if roughness is None:
        return np.full((h, w), int(np.clip(target, 0, 255)), dtype=np.uint8)
    rough = _resize_gray(roughness, size)
    inverted = (255 - rough).astype(np.float32)
    current = float(inverted.mean())
    if current <= 1e-6:
        return np.zeros((h, w), dtype=np.uint8)
    inverted *= float(target) / current
    return np.clip(inverted, 0, 255).astype(np.uint8)


def _build_source_complex_m(diffuse, metalness, height):
    h, w = diffuse.shape[:2]
    gray = luminance_bgr(diffuse).astype(np.uint8)
    green_target = get_float("COMPLEX_M", "GlossTargetBrightness", 75.0)
    green = _shift_average(gray, green_target)

    if metalness is None:
        metal = np.zeros((h, w), dtype=np.uint8)
    else:
        metal = _resize_gray(metalness, (h, w), interpolation=cv2.INTER_NEAREST)
        metal = apply_metalness_intensity(metal, output_profile="complex")

    alpha = _source_height_alpha(height, (h, w))
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[:, :, 0] = metal   # physical B
    out[:, :, 1] = green   # physical G
    out[:, :, 2] = metal   # physical R
    out[:, :, 3] = alpha
    return out


def _load_optional(path, tmp, flags=cv2.IMREAD_UNCHANGED):
    if not path:
        return None
    img, _ = read_image(path, tmp, flags)
    return img


def _write_pbr_set(name, diffuse_name, maps, out, tmp, job):
    albedo_img = _load_optional(maps.get("albedo"), tmp)
    normal_img = _load_optional(maps.get("normal"), tmp)
    if albedo_img is None or normal_img is None:
        return False

    albedo_img = strip_alpha_if_flat_white(albedo_img)
    a_png = tmp / f"{name}_albedo.png"
    write_png(a_png, albedo_img)
    png_to_dds(a_png, out / f"{diffuse_name}.dds", "BC7_UNORM", srgb=True)

    if job.flip_normal_green and normal_img.ndim == 3 and normal_img.shape[2] >= 2:
        normal_img[:, :, 1] = 255 - normal_img[:, :, 1]
    npath = tmp / f"{name}_n_pbr.png"
    convert_pbr_normal_image(normal_img, npath, out / f"{name}_n.dds")

    height_img = _load_optional(maps.get("height"), tmp)
    if height_img is not None and job.create_parallax_height:
        cfg = source_height_defaults()
        height_img = normalize_height_source(height_img, contrast_factor=cfg["contrast_factor"], clamp_low=cfg["clamp_low"], clamp_high=cfg["clamp_high"])
        if height_img is not None:
            hpath = tmp / f"{name}_p.png"
            write_png(hpath, height_img)
            png_to_dds(hpath, out / f"{name}_p.dds", "BC4_UNORM", srgb=False)

    rough = _load_optional(maps.get("roughness"), tmp, cv2.IMREAD_GRAYSCALE)
    if rough is not None:
        metal = _load_optional(maps.get("metalness"), tmp, cv2.IMREAD_GRAYSCALE)
        ao = _load_optional(maps.get("ao"), tmp, cv2.IMREAD_GRAYSCALE)
        spec = _load_optional(maps.get("specular"), tmp, cv2.IMREAD_GRAYSCALE)
        rma = pack_source_rmaos(rough, metal, ao, spec)
        if rma is not None:
            rpath = tmp / f"{name}_rmaos.png"
            write_png(rpath, rma)
            convert_rmaos(rpath, out / f"{name}_rmaos.dds")

    copy_authored_maps_if_present(maps, out, tmp, base_name=name, profile="source_export")
    return True


def _write_complex_set(name, diffuse_name, maps, out, tmp, job):
    albedo = _load_optional(maps.get("albedo"), tmp)
    normal = _load_optional(maps.get("normal"), tmp)
    if albedo is None or normal is None:
        return False

    ao = _load_optional(maps.get("ao"), tmp, cv2.IMREAD_GRAYSCALE)
    rough = _load_optional(maps.get("roughness"), tmp, cv2.IMREAD_GRAYSCALE)
    metal = _load_optional(maps.get("metalness"), tmp, cv2.IMREAD_GRAYSCALE)
    height = _load_optional(maps.get("height"), tmp, cv2.IMREAD_GRAYSCALE)

    complex_diffuse = multiply_ao_onto_diffuse(albedo, ao=ao)
    d_png = tmp / f"{name}_complex_diffuse.png"
    convert_complex_diffuse_image(complex_diffuse, d_png, out / f"{diffuse_name}.dds")

    if job.flip_normal_green and normal.ndim == 3 and normal.shape[2] >= 2:
        normal[:, :, 1] = 255 - normal[:, :, 1]
    normal_alpha = _source_normal_alpha(rough, normal.shape[:2])
    n_input = tmp / f"{name}_source_normal.png"
    write_png(n_input, normal)
    convert_complex_normal(n_input, out / f"{name}_n.dds", tmp, alpha=normal_alpha)

    if height is not None and job.create_parallax_height:
        cfg = source_height_defaults()
        p = normalize_height_source(height, contrast_factor=cfg["contrast_factor"], clamp_low=cfg["clamp_low"], clamp_high=cfg["clamp_high"])
        if p is not None:
            ppath = tmp / f"{name}_p_complex.png"
            write_png(ppath, p)
            png_to_dds(ppath, out / f"{name}_p.dds", "BC4_UNORM", srgb=False)

    m_map = _build_source_complex_m(complex_diffuse, metal, height if job.create_parallax_height else None)
    mpath = tmp / f"{name}_m.png"
    write_png(mpath, m_map)
    png_to_dds(mpath, out / f"{name}_m.dds", "BC7_UNORM", srgb=False)
    return True


def run_source_texture_compiler(job: SourceTextureCompilerJob) -> int:
    src = Path(job.source_root).resolve()
    out = Path(job.output_root).resolve()
    if not src.exists():
        fail(f"Source folder does not exist: {src}")

    mode = (job.mode or "pbr").lower()
    if mode not in {"pbr", "complex", "both"}:
        fail(f"Unsupported source compiler mode: {mode}")

    out.mkdir(parents=True, exist_ok=True)
    tmp = tmp_dir(out)
    files = [f for f in src.rglob("*") if f.is_file() and f.suffix.lower() in SUPPORTED_TEXTURE_EXTS]
    if not files:
        shutil.rmtree(tmp, ignore_errors=True)
        fail(f"No supported texture files found in: {src}")

    grouped = scan_texture_sets(src, SUPPORTED_TEXTURE_EXTS, profile="source_export")
    print(f"Texture files found: {len(files)}", flush=True)
    print(f"Texture sets found: {len(grouped)}", flush=True)
    print(f"Direct output mode: {mode}", flush=True)
    print(f"__SKYKING_TOTAL__={len(grouped)}", flush=True)
    print()

    count = 0
    failed = 0
    try:
        for done, (set_key, maps) in enumerate(grouped.items(), start=1):
            try:
                name = Path(set_key).name
                if not maps.get("albedo") or not maps.get("normal"):
                    print(f"skip {name} - missing albedo or normal", flush=True)
                    continue
                diffuse_name = diffuse_output_name(maps["albedo"])
                print(f"Processing {name}", flush=True)

                if mode == "both":
                    pbr_out = out / "textures" / "PBR"
                    cp_out = out / "textures"
                    pbr_out.mkdir(parents=True, exist_ok=True)
                    cp_out.mkdir(parents=True, exist_ok=True)
                    ok_pbr = _write_pbr_set(name, diffuse_name, maps, pbr_out, tmp, job)
                    ok_cp = _write_complex_set(name, diffuse_name, maps, cp_out, tmp, job)
                    ok = ok_pbr and ok_cp
                elif mode == "complex":
                    ok = _write_complex_set(name, diffuse_name, maps, out, tmp, job)
                else:
                    ok = _write_pbr_set(name, diffuse_name, maps, out, tmp, job)

                if ok:
                    count += 1
                    print(f"done {name}", flush=True)
            except Exception as exc:
                failed += 1
                print(f"ERROR processing texture set {set_key}: {type(exc).__name__}: {exc}", flush=True)
                print("  skipped - continuing with remaining texture sets", flush=True)
            finally:
                print(f"__SKYKING_PROGRESS__={done}/{len(grouped)}", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if failed:
        print(f"Completed with {failed} failed texture set(s).", flush=True)
    return count

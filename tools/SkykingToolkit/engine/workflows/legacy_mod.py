from __future__ import annotations

import shutil
from pathlib import Path

import cv2
import numpy as np

from ..errors import fail
from ..authored import copy_authored_maps_if_present
from ..height import apply_height_settings, normal_to_height
from ..diffuse_ops import strip_baked_ao_from_diffuse
from ..jobs import LegacyModJob
from ..nif_paths import process_nif_paths
from ..legacy_settings import settings_for_texture, should_exclude, texture_identity
from ..map_packing import build_complex_m_from_legacy, build_rmaos_from_legacy
from ..naming import diffuse_output_name, output_name, scan_texture_sets
from ..paths import complex_relative_dir, ensure_dir, pbr_relative_dir
from ..texture_io import (
    SUPPORTED_TEXTURE_EXTS,
    convert_complex_diffuse,
    convert_complex_normal,
    convert_pbr_diffuse,
    convert_pbr_albedo_image,
    convert_pbr_normal,
    convert_rmaos,
    copy_or_convert_to_dds,
    png_to_dds,
    read_image,
    strip_alpha_if_flat_white,
    write_png,
)
from .common import tmp_dir



def normalize_legacy_mode(value: str) -> str:
    """Normalize GUI/CLI labels to the two supported legacy output modes.

    Legacy conversion intentionally supports one output profile per run because
    PBR and Complex Parallax require different processing and configuration.
    The former ``both`` mode is rejected rather than silently running two paths.
    """
    raw = str(value or "").strip().lower()
    compact = "".join(ch for ch in raw if ch.isalnum())

    aliases = {
        "complex": "complex",
        "complexparallax": "complex",
        "cp": "complex",
        "pbr": "pbr",
        "physicallybasedrendering": "pbr",
    }
    mode = aliases.get(compact)
    if mode is None:
        fail(f"Unsupported Legacy Mod Converter output mode: {value!r}. Choose Complex Parallax or PBR.")
    return mode






def _inherit_parent_authored_maps(raw_sets: dict[str, dict[str, Path]], src_root: Path) -> dict[str, dict[str, Path]]:
    """Fill variant sets from the nearest parent folder's authored support maps.

    Many legacy mods store color-variant diffuse maps in subfolders while the
    shared normal, height, or metalness map remains in the parent folder. The
    universal scanner is recursive, but a set without its own normal was
    previously skipped. This resolver keeps each variant's diffuse/output path
    and borrows only missing support maps from the nearest ancestor.

    A parent map is eligible ONLY when its texture-set basename matches the
    diffuse basename exactly. A lone map of the same kind in an ancestor is
    never evidence of ownership. Verified mesh/database relationships require
    an explicit mapping; they must not be inferred from directory proximity.

    Diffuse/albedo is never inherited.
    """
    inheritable = ("normal", "height", "complex_m", "metalness", "emissive",
                   "specular", "backlight", "detail", "noise", "environment",
                   "opacity")

    # Index sets by normalized relative directory and base name.
    indexed: dict[tuple[str, str], dict[str, Path]] = {}

    for key, parts in raw_sets.items():
        albedo = parts.get("albedo")
        if albedo is not None:
            rel_dir = albedo.parent.relative_to(src_root)
            base = output_name(albedo).lower()
        else:
            key_path = Path(key)
            rel_dir = key_path.parent
            base = key_path.name.lower()

        dir_key = str(rel_dir).replace("\\", "/").lower()
        indexed[(dir_key, base)] = parts


    resolved: dict[str, dict[str, Path]] = {}

    for key, original_parts in raw_sets.items():
        parts = dict(original_parts)
        albedo = parts.get("albedo")

        if albedo is None:
            resolved[key] = parts
            continue

        rel_dir = albedo.parent.relative_to(src_root)
        base = output_name(albedo).lower()
        current = rel_dir.parent

        while str(current) not in ("", "."):
            dir_key = str(current).replace("\\", "/").lower()
            same_base = indexed.get((dir_key, base), {})

            for kind in inheritable:
                if parts.get(kind) is not None:
                    continue

                inherited = same_base.get(kind)
                if inherited is not None:
                    parts[kind] = inherited
                    print(
                        f"  inherited parent {kind}: "
                        f"{inherited.relative_to(src_root)} -> "
                        f"{albedo.relative_to(src_root)}",
                        flush=True,
                    )

            current = current.parent

        resolved[key] = parts

    return resolved


def _port_unwritten_legacy_diffuses(sets, src_root: Path, out_root: Path, tmp: Path, mode: str) -> list[str]:
    """Carry diffuse files that were not part of a complete legacy texture set.

    Exact source stems are preserved. Only the diffuse/albedo is written; no
    companion normal/material maps are invented for shared-normal variants.
    """
    written = 0
    carried_paths = []
    seen = set()
    for parts in sets.values():
        diffuse_path = parts.get("albedo")
        if not diffuse_path:
            continue
        source_key = str(Path(diffuse_path).resolve()).lower()
        if source_key in seen:
            continue
        seen.add(source_key)

        rel_dir = diffuse_path.parent.relative_to(src_root)
        if mode == "pbr":
            out_dir = ensure_dir(out_root / pbr_relative_dir(rel_dir))
        else:
            out_dir = ensure_dir(out_root / complex_relative_dir(rel_dir))
        out_path = out_dir / f"{diffuse_path.stem}.dds"
        if out_path.exists():
            continue

        if mode == "complex":
            if convert_complex_diffuse(diffuse_path, out_path, tmp):
                print(f"  carried standalone diffuse: {diffuse_path.relative_to(src_root)}", flush=True)
                written += 1
                carried_paths.append(str(diffuse_path.relative_to(src_root)).replace("/", "\\"))
            continue

        diffuse, _ = read_image(diffuse_path, tmp, cv2.IMREAD_UNCHANGED)
        if diffuse is None:
            print(f"  standalone diffuse skipped - could not read {diffuse_path.relative_to(src_root)}", flush=True)
            continue
        normal = None
        normal_path = parts.get("normal")
        if normal_path:
            normal, _ = read_image(normal_path, tmp, cv2.IMREAD_UNCHANGED)
        pbr_albedo = strip_baked_ao_from_diffuse(diffuse, normal=normal)
        temp_png = tmp / f"standalone_legacy_{written}_{diffuse_path.stem}.png"
        if convert_pbr_albedo_image(pbr_albedo, temp_png, out_path):
            print(f"  carried standalone diffuse: {diffuse_path.relative_to(src_root)}", flush=True)
            written += 1
            carried_paths.append(str(diffuse_path.relative_to(src_root)).replace("/", "\\"))
    return carried_paths

def process_legacy_texture_set(parts, src_root: Path, out_root: Path, tmp: Path, mode: str, config: dict, create_pbr_p: bool, use_rmaos_alpha: bool, use_metalness_map: bool) -> bool:
    diffuse_path = parts.get("albedo")
    normal_path = parts.get("normal")
    if not diffuse_path or not normal_path:
        return False

    rel_dir = diffuse_path.parent.relative_to(src_root)

    complex_out_dir = None
    pbr_out_dir = None

    if mode == "complex":
        complex_out_dir = ensure_dir(out_root / complex_relative_dir(rel_dir))

    if mode == "pbr":
        pbr_out_dir = ensure_dir(out_root / pbr_relative_dir(rel_dir))

    name = output_name(diffuse_path)
    diffuse_name = diffuse_output_name(diffuse_path)
    name_key, rel_key = texture_identity(parts, src_root)
    settings = settings_for_texture(name_key, rel_key, config)

    print(f"Processing {rel_dir / name}", flush=True)

    diffuse, _ = read_image(diffuse_path, tmp, cv2.IMREAD_UNCHANGED)
    normal, _ = read_image(normal_path, tmp, cv2.IMREAD_UNCHANGED)

    metalness = None
    # Legacy inputs may provide metalness as a traditional Skyrim-style _m map
    # or as an alternate authored metalness suffix such as _em/_metalness.
    # The GUI "Insert Metalness Map" option is the master toggle: when it is
    # unchecked, every output metalness channel stays black, including
    # Complex _m R/B and PBR RMAOS G.
    complex_m_path = parts.get("complex_m")
    authored_metalness_path = parts.get("metalness")
    if use_metalness_map and complex_m_path:
        # Legacy Complex Parallax _m layout stores metalness in the physical
        # BLUE channel. OpenCV reads BGR(A), so array channel 0 is the correct
        # metalness selector/source. Reading the complete _m as grayscale would
        # mix gloss/environment/height data into the mask and falsely classify
        # non-metal pixels as metal.
        legacy_m, _ = read_image(complex_m_path, tmp, cv2.IMREAD_UNCHANGED)
        if legacy_m is not None:
            if getattr(legacy_m, "ndim", 0) == 3:
                metalness = legacy_m[:, :, 0]
            else:
                metalness = legacy_m
    elif use_metalness_map and authored_metalness_path:
        # Dedicated _em/_metalness-style maps are ordinary single-channel masks.
        metalness, _ = read_image(authored_metalness_path, tmp, cv2.IMREAD_GRAYSCALE)

    if diffuse is None or normal is None:
        print("  skipped - could not read diffuse or normal", flush=True)
        return False

    if mode == "complex":
        convert_complex_diffuse(diffuse_path, complex_out_dir / f"{diffuse_name}.dds", tmp)
        convert_complex_normal(normal_path, complex_out_dir / f"{name}_n.dds", tmp, diffuse=diffuse)

    if mode == "pbr":
        # Legacy diffuse contains baked AO; create a cleaner PBR albedo by
        # conservatively stripping broad AO using the normal map as the guide.
        pbr_albedo = strip_baked_ao_from_diffuse(diffuse, normal=normal)
        d_png = tmp / f"{name}_pbr_albedo.png"
        convert_pbr_albedo_image(pbr_albedo, d_png, pbr_out_dir / f"{diffuse_name}.dds")
        convert_pbr_normal(normal_path, pbr_out_dir / f"{name}_n.dds", tmp)

    height = None
    if create_pbr_p:
        height_path = parts.get("height")
        if height_path:
            # Authored legacy _p/_parallax is the height source, but still goes
            # through the legacy height settings because these settings are
            # specifically legacy height/parallax tuning controls.
            height, _ = read_image(height_path, tmp, cv2.IMREAD_GRAYSCALE)
            height = apply_height_settings(height, settings)
        else:
            height = normal_to_height(normal, settings)

        if height is None:
            print("  skipped generated maps - could not create/read height", flush=True)
            return False

        p_png = tmp / f"{name}_p.png"
        write_png(p_png, height)

        if mode == "complex":
            png_to_dds(p_png, complex_out_dir / f"{name}_p.dds", "BC4_UNORM", srgb=False)

        if mode == "pbr":
            png_to_dds(p_png, pbr_out_dir / f"{name}_p.dds", "BC4_UNORM", srgb=False)
    else:
        # User disabled parallax height output.  Do not write _p, and use a
        # neutral mid-gray value in Complex _m alpha so armor/weapons retain
        # Complex material channels without extreme parallax distortion.
        height = np.full(diffuse.shape[:2], 127, dtype=np.uint8)

    if mode == "complex":
        copy_authored_maps_if_present(parts, complex_out_dir, tmp, base_name=name, profile="legacy_mod")

        m_map = build_complex_m_from_legacy(diffuse, height, settings, metalness, use_metalness_map=use_metalness_map)
        m_png = tmp / f"{name}_m.png"
        write_png(m_png, m_map)
        png_to_dds(m_png, complex_out_dir / f"{name}_m.dds", "BC7_UNORM", srgb=False)

    if mode == "pbr":
        copy_authored_maps_if_present(parts, pbr_out_dir, tmp, base_name=name, profile="legacy_mod")

        rmaos = build_rmaos_from_legacy(diffuse, normal, use_rmaos_alpha, metalness, use_metalness_map=use_metalness_map, roughness_source=pbr_albedo)
        r_png = tmp / f"{name}_rmaos.png"
        write_png(r_png, rmaos)

        convert_rmaos(r_png, pbr_out_dir / f"{name}_rmaos.dds", use_rmaos_alpha)

    return True


def run_legacy_mod_converter(job: LegacyModJob) -> int:
    src = Path(job.source_root).resolve()
    out = Path(job.output_root).resolve()
    mode = normalize_legacy_mode(job.mode)
    if not src.exists():
        fail(f"Source folder does not exist: {src}")

    config = None

    out.mkdir(parents=True, exist_ok=True)
    tmp = tmp_dir(out)

    raw_sets = scan_texture_sets(src, SUPPORTED_TEXTURE_EXTS, profile="legacy_mod")
    raw_sets = _inherit_parent_authored_maps(raw_sets, src)
    sets = {}
    for key, parts in raw_sets.items():
        name_key, rel_key = texture_identity(parts, src)
        if should_exclude(name_key, rel_key, config):
            print(f"Excluded {rel_key}", flush=True)
            continue
        sets[key] = parts

    total = len(sets)
    print(f"__SKYKING_TOTAL__={total}", flush=True)

    count = 0
    failed = 0
    done = 0
    try:
        for set_key, parts in sets.items():
            done += 1
            try:
                if process_legacy_texture_set(parts, src, out, tmp, mode, config, job.create_pbr_p, job.use_rmaos_alpha, job.use_metalness_map):
                    count += 1
            except Exception as exc:
                failed += 1
                print(f"ERROR processing texture set {set_key}: {type(exc).__name__}: {exc}", flush=True)
                print("  skipped - continuing with remaining texture sets", flush=True)
            finally:
                print(f"__SKYKING_PROGRESS__={done}/{total}", flush=True)

        standalone_diffuses = _port_unwritten_legacy_diffuses(sets, src, out, tmp, mode)
        if standalone_diffuses:
            print(f"Carried {len(standalone_diffuses)} additional standalone diffuse texture(s).", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if job.update_nif_paths:
        if mode == "pbr":
            process_nif_paths(src, out, "add_pbr")
        else:
            process_nif_paths(src, out, "copy_only")

    if failed:
        print(f"Completed with {failed} failed texture set(s).", flush=True)

    if standalone_diffuses:
        print("", flush=True)
        print("--------------------------------------------------", flush=True)
        print("Standalone diffuse textures requiring manual JSON entry", flush=True)
        print("--------------------------------------------------", flush=True)
        print("", flush=True)
        for texture_path in standalone_diffuses:
            print(texture_path, flush=True)
        print("", flush=True)
        print(f"{len(standalone_diffuses)} texture(s) require manual JSON slot assignment.", flush=True)

    return count

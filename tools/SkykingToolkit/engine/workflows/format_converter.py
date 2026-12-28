from __future__ import annotations

import shutil
import hashlib
from pathlib import Path

import cv2
import numpy as np

from ..errors import fail
from ..conversion_planner import build_complex_to_pbr_plan, print_plan
from ..authored import copy_authored_maps_if_present
from ..height import extract_height_from_complex_m
from ..jobs import ComplexToPbrJob, PbrToComplexJob
from ..nif_paths import process_nif_paths
from ..nif_material_resolution import resolve_complex_materials
from ..material_manifest import save as save_manifest, deduplicate, validate, relative
from ..diffuse_ops import (
    generate_complex_normal_alpha_from_diffuse,
    multiply_ao_onto_diffuse,
    remove_alpha,
    strip_baked_ao_from_diffuse,
)
from ..map_packing import build_complex_m_from_pbr, build_rmaos_from_complex
from ..naming import diffuse_output_name, output_name, scan_texture_sets
from ..paths import complex_relative_dir, ensure_dir, pbr_relative_dir
from ..texture_io import (
    SUPPORTED_TEXTURE_EXTS,
    convert_complex_diffuse_image,
    convert_complex_normal,
    convert_dds_direct,
    convert_pbr_diffuse,
    convert_pbr_albedo_image,
    convert_pbr_normal_image,
    convert_rmaos,
    copy_or_convert_to_dds,
    png_to_dds,
    read_image,
    strip_alpha_if_flat_white,
    write_png,
)
from .common import tmp_dir



def _read_optional_image(path, tmp: Path, flags):
    if not path:
        return None
    img, _ = read_image(path, tmp, flags)
    return img


def _port_unwritten_diffuses_to_pbr(sets, src_root: Path, out_root: Path, tmp: Path) -> list[str]:
    """Second pass: carry every diffuse/albedo into PBR output.

    The normal/material-set pass remains authoritative. This pass only writes an
    albedo when that exact source diffuse filename was not already produced.
    It never creates normals, RMAOS, height, or other companion maps.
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
        out_dir = ensure_dir(out_root / pbr_relative_dir(rel_dir))
        out_path = out_dir / f"{diffuse_path.stem}.dds"
        if out_path.exists():
            continue

        diffuse, _ = read_image(diffuse_path, tmp, cv2.IMREAD_UNCHANGED)
        if diffuse is None:
            print(f"  standalone diffuse skipped - could not read {diffuse_path.relative_to(src_root)}", flush=True)
            continue

        normal = _read_optional_image(parts.get("normal"), tmp, cv2.IMREAD_UNCHANGED)
        pbr_albedo = strip_baked_ao_from_diffuse(diffuse, normal=normal)
        temp_png = tmp / f"standalone_pbr_{written}_{diffuse_path.stem}.png"
        if convert_pbr_albedo_image(pbr_albedo, temp_png, out_path):
            print(f"  carried standalone diffuse: {diffuse_path.relative_to(src_root)}", flush=True)
            written += 1
            carried_paths.append(str(diffuse_path.relative_to(src_root)).replace("/", "\\"))
    return carried_paths


def _port_unwritten_diffuses_to_complex(sets, src_root: Path, out_root: Path, tmp: Path) -> list[str]:
    """Second pass: carry every PBR albedo/diffuse into Complex output.

    If that diffuse's own texture set has RMAOS, its AO is multiplied onto RGB.
    Otherwise the albedo is preserved as-is. Source alpha is preserved.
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
        out_dir = ensure_dir(out_root / complex_relative_dir(rel_dir))
        out_path = out_dir / f"{diffuse_path.stem}.dds"
        if out_path.exists():
            continue

        diffuse, _ = read_image(diffuse_path, tmp, cv2.IMREAD_UNCHANGED)
        if diffuse is None:
            print(f"  standalone diffuse skipped - could not read {diffuse_path.relative_to(src_root)}", flush=True)
            continue
        rmaos = _read_optional_image(parts.get("rmaos"), tmp, cv2.IMREAD_UNCHANGED)
        complex_diffuse = multiply_ao_onto_diffuse(diffuse, rmaos=rmaos)
        complex_diffuse = strip_alpha_if_flat_white(complex_diffuse)
        temp_png = tmp / f"standalone_complex_{written}_{diffuse_path.stem}.png"
        if convert_complex_diffuse_image(complex_diffuse, temp_png, out_path):
            print(f"  carried standalone diffuse: {diffuse_path.relative_to(src_root)}", flush=True)
            written += 1
            carried_paths.append(str(diffuse_path.relative_to(src_root)).replace("/", "\\"))
    return carried_paths

def process_complex_to_pbr_set(parts, src_root: Path, out_root: Path, tmp: Path, create_pbr_p: bool, use_rmaos_alpha: bool) -> bool:
    diffuse_path = parts.get("albedo")
    normal_path = parts.get("normal")
    m_path = parts.get("complex_m")
    if not diffuse_path or not normal_path or not m_path:
        return False

    rel_dir = diffuse_path.parent.relative_to(src_root)
    out_dir = ensure_dir(out_root / pbr_relative_dir(rel_dir))
    name = output_name(diffuse_path)
    diffuse_name = diffuse_output_name(diffuse_path)

    print(f"Processing {pbr_relative_dir(rel_dir) / name}")

    diffuse, _ = read_image(diffuse_path, tmp, cv2.IMREAD_UNCHANGED)
    normal, _ = read_image(normal_path, tmp, cv2.IMREAD_UNCHANGED)
    complex_m, _ = read_image(m_path, tmp, cv2.IMREAD_UNCHANGED)
    if diffuse is None or normal is None or complex_m is None:
        print("  skipped - could not read one or more source textures")
        return False

    # Complex diffuse contains baked AO; create a cleaner PBR albedo by
    # conservatively stripping broad AO using the normal map as the guide.
    pbr_albedo = strip_baked_ao_from_diffuse(diffuse, normal=normal)
    d_png = tmp / f"{name}_pbr_albedo.png"
    convert_pbr_albedo_image(pbr_albedo, d_png, out_dir / f"{diffuse_name}.dds")

    # Complex normals can carry alpha for specular/roughness. PBR normals must not.
    pbr_normal = remove_alpha(normal)
    n_png = tmp / f"{name}_n_noalpha.png"
    convert_pbr_normal_image(pbr_normal, n_png, out_dir / f"{name}_n.dds")

    height = extract_height_from_complex_m(complex_m)
    p_png = tmp / f"{name}_p.png"
    write_png(p_png, height)
    if create_pbr_p:
        png_to_dds(p_png, out_dir / f"{name}_p.dds", "BC4_UNORM", srgb=False)

    rmaos = build_rmaos_from_complex(diffuse, normal, complex_m, False, roughness_source=pbr_albedo)
    r_png = tmp / f"{name}_rmaos.png"
    write_png(r_png, rmaos)

    if not convert_rmaos(r_png, out_dir / f"{name}_rmaos.dds"):
        return False

    copy_authored_maps_if_present(parts, out_dir, tmp, base_name=name, profile="existing_mod")

    return True


def _resume_complex_pbr(parts, src_root, out_root, tmp, create_height):
    """Reuse completed DDS outputs; return (ready, paths, action).

    Existing files are checked for nonzero size. This is a fast resume check,
    not a byte-level validation of previously generated DDS content.
    """
    d = parts["albedo"]
    n = parts["normal"]
    directory = out_root / pbr_relative_dir(d.parent.relative_to(src_root))
    stem = output_name(d)
    normal_dir = out_root / pbr_relative_dir(n.parent.relative_to(src_root))
    normal_stem = n.stem
    for suffix in ("_normal", "_norm", "_nrm", "_n"):
        if normal_stem.lower().endswith(suffix):
            normal_stem = normal_stem[:-len(suffix)]
            break

    diffuse = directory / (diffuse_output_name(d) + ".dds")
    rmaos = directory / (stem + "_rmaos.dds")
    local_normal = directory / (stem + "_n.dds")
    canonical_normal = normal_dir / (n.stem + ".dds")
    local_height = directory / (stem + "_p.dds")
    canonical_height = normal_dir / (normal_stem + "_p.dds")

    def good(path):
        return path.is_file() and path.stat().st_size > 0

    normal = local_normal if good(local_normal) else canonical_normal
    height = local_height if good(local_height) else canonical_height
    base_ready = good(diffuse) and good(rmaos) and (not create_height or good(height))
    if base_ready and good(normal):
        return True, {"diffuse": diffuse, "slot2": normal,
                      "slot4": height if create_height else None, "slot6": rmaos}, "SKIP"

    # Only the normal is absent. Regenerate it without repeating the expensive
    # albedo, height, and RMAOS work. Never synthesize an absent SOURCE normal.
    if base_ready and not good(normal):
        image, _ = read_image(n, tmp, cv2.IMREAD_UNCHANGED)
        if image is None:
            raise RuntimeError(f"Could not read source normal: {n}")
        directory.mkdir(parents=True, exist_ok=True)
        png = tmp / (stem + "_resume_normal.png")
        convert_pbr_normal_image(remove_alpha(image), png, local_normal)
        if not good(local_normal):
            raise RuntimeError(f"Normal output was not written: {local_normal}")
        return True, {"diffuse": diffuse, "slot2": local_normal,
                      "slot4": height if create_height else None, "slot6": rmaos}, "NORMAL ONLY"

    return False, None, "FULL"


def _resolve_conversion_texture_root(selected: Path) -> Path:
    """Locate a single installable texture tree without mixing mod options.

    The original conversion may have selected 01MainFile/textures directly,
    while later runs select the package folder. Both must produce identical
    texture-relative output paths. Separate optional installer trees must not
    silently overwrite the main installation.
    """
    if selected.name.lower() == "textures":
        return selected
    direct = selected / "textures"
    if direct.is_dir():
        print(f"SOURCE ROOT: using texture directory {direct}", flush=True)
        return direct
    children = sorted((p for p in selected.iterdir() if p.is_dir()), key=lambda p: p.name.lower())
    trees = [(p, p / "textures") for p in children if (p / "textures").is_dir()]
    if not trees:
        return selected
    main = [(p, t) for p, t in trees if p.name.lower().startswith(("01mainfile", "00mainfile", "mainfile"))]
    if len(trees) == 1 or len(main) == 1:
        chosen = (main or trees)[0][1]
        print(f"SOURCE ROOT: normalized package selection to {chosen}", flush=True)
        skipped = [str(p) for p, t in trees if t != chosen]
        if skipped:
            print("SOURCE ROOT NOTICE: optional installer folders were NOT merged: " + ", ".join(skipped), flush=True)
        return chosen
    raise RuntimeError("Multiple installer texture folders found; select the intended textures folder "
                       "(or use a package with a clearly named 01MainFile folder). "
                       "No conversion outputs were modified.")


def run_complex_to_pbr_converter(job: ComplexToPbrJob) -> int:
    selected_src = Path(job.source_root).resolve()
    out = Path(job.output_root).resolve()
    if not selected_src.exists():
        fail(f"Source folder does not exist: {selected_src}")
    src = _resolve_conversion_texture_root(selected_src)

    # Read-only preflight: build and print every operation before any output.
    sets = scan_texture_sets(src, SUPPORTED_TEXTURE_EXTS, profile="existing_mod")
    plan = build_complex_to_pbr_plan(src, sets, create_height=job.create_pbr_p)
    print_plan(plan)
    if plan.blocked:
        fail("Complex -> PBR preflight blocked; no texture outputs written")
    sets = plan.sets
    out.mkdir(parents=True, exist_ok=True)
    tmp = tmp_dir(out)
    print("========== BEGIN CONVERSION ==========", flush=True)
    count = 0
    resumed = 0
    normal_repaired = 0
    failed = 0
    converted_materials = {}
    try:
        for op in plan.operations:
            set_key = op["source"]
            parts = op["parts"]
            if op["action"] != "CONVERT":
                continue
            try:
                ready, paths, action = _resume_complex_pbr(parts, src, out, tmp, job.create_pbr_p)
                if ready:
                    if action == "SKIP":
                        resumed += 1
                        print(f"RESUME: already present: {set_key}", flush=True)
                    else:
                        normal_repaired += 1
                        print(f"RESUME: restored missing normal: {set_key}", flush=True)
                else:
                    if not process_complex_to_pbr_set(parts, src, out, tmp, job.create_pbr_p, job.use_rmaos_alpha):
                        failed += 1
                        print(f"ERROR: could not convert {set_key}; continuing", flush=True)
                        continue
                    count += 1
                    d = parts["albedo"]
                    directory = out / pbr_relative_dir(d.parent.relative_to(src))
                    stem = output_name(d)
                    paths = {"diffuse": directory / (diffuse_output_name(d) + ".dds"),
                             "slot2": directory / (stem + "_n.dds"),
                             "slot4": directory / (stem + "_p.dds") if job.create_pbr_p else None,
                             "slot6": directory / (stem + "_rmaos.dds")}
                converted_materials[str(parts["albedo"].relative_to(src)).replace("/", "\\").lower()] = {
                    "diffuse": relative(out, paths["diffuse"]),
                    "slot2": relative(out, paths["slot2"]),
                    "slot4": relative(out, paths["slot4"]) if paths["slot4"] else None,
                    "slot6": relative(out, paths["slot6"]),
                    "source_normal": str(parts["normal"].relative_to(src)).replace("/", "\\"),
                    "source_material": str(parts["complex_m"].relative_to(src)).replace("/", "\\"),
                }
            except Exception as exc:
                failed += 1
                print(f"ERROR processing texture set {set_key}: {type(exc).__name__}: {exc}", flush=True)
                print("  skipped - continuing with remaining texture sets", flush=True)

        standalone_diffuses = _port_unwritten_diffuses_to_pbr(sets, src, out, tmp)
        if standalone_diffuses:
            print(f"Carried {len(standalone_diffuses)} additional standalone diffuse/albedo texture(s).", flush=True)
        # Preserve all companion maps of non-converted texture sets. A glow
        # map or ordinary normal must not disappear simply because its diffuse
        # isn't a Complex Parallax material. Preserve original DDS bytes.
        preserved_companions = 0
        for op in plan.operations:
            if op["action"] != "PRESERVE":
                continue
            for kind, source_file in op["parts"].items():
                if kind == "albedo":
                    continue
                target_dir = out / pbr_relative_dir(source_file.parent.relative_to(src))
                target = target_dir / source_file.name
                if target.exists():
                    if hashlib.sha256(target.read_bytes()).digest() != hashlib.sha256(source_file.read_bytes()).digest():
                        failed += 1
                        print(f"ERROR companion output collision: {target}", flush=True)
                    continue
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_file, target)
                preserved_companions += 1
        print(f"Preserved {preserved_companions} standalone companion map(s).", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if job.update_nif_paths:
        process_nif_paths(src, out, "add_pbr")

    # NIF-authored normal and _m paths determine canonical shared map locations.
    # Do not infer their location from the diffuse filename. For a map generated
    # from diffuse-dependent inputs, retain its own path unless byte-identical.
    for record in converted_materials.values():
        source_normal = src / Path(record["source_normal"].replace("\\", "/"))
        source_material = src / Path(record["source_material"].replace("\\", "/"))
        normal_dir = out / pbr_relative_dir(source_normal.parent.relative_to(src))
        normal_target = normal_dir / (source_normal.stem + ".dds")
        normal_stem = source_normal.stem
        for suffix in ("_normal", "_norm", "_nrm", "_n"):
            if normal_stem.lower().endswith(suffix):
                normal_stem = normal_stem[:-len(suffix)]
                break
        height_target = normal_dir / (normal_stem + "_p.dds")
        for slot, target in (("slot2", normal_target), ("slot4", height_target)):
            if not record.get(slot):
                continue
            current = out / Path(record[slot].replace("\\", "/"))
            if not current.is_file():
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            if current != target:
                if target.exists():
                    if hashlib.sha256(current.read_bytes()).digest() != hashlib.sha256(target.read_bytes()).digest():
                        failed += 1
                        print(f"ERROR shared map collision with different bytes: {target}", flush=True)
                        continue
                else:
                    shutil.copy2(current, target)
                # Keep the generated path: another material may still reference it.
                # Only the manifest deduplicator may remove unreferenced files.
            record[slot] = relative(out, target)

    # Validate before deduplication, then deduplicate byte-identical outputs.
    # A shared normal does not imply a shared RMAOS: AO/roughness can depend on
    # the diffuse, so only byte-identical generated maps may share references.
    manifest_errors = validate(out, converted_materials)
    if not manifest_errors:
        try:
            deduplicate(out, converted_materials)
        except Exception as exc:
            manifest_errors.append(f"deduplication failed: {type(exc).__name__}: {exc}")
        manifest_errors.extend(validate(out, converted_materials))
    # Every planned conversion must appear in the manifest; preserved sets
    # are intentional, not failed material conversions.
    missing = [op["source"] for op in plan.operations
               if op["action"] == "CONVERT" and
               op["source"].replace("/", "\\").lower() not in converted_materials]
    missing_preserved = []
    for op in plan.operations:
        if op["action"] != "PRESERVE":
            continue
        for kind, source_file in op["parts"].items():
            target = out / pbr_relative_dir(source_file.parent.relative_to(src)) / source_file.name
            if kind == "albedo":
                target = out / pbr_relative_dir(source_file.parent.relative_to(src)) / (source_file.stem + ".dds")
            if not target.is_file():
                missing_preserved.append(str(source_file.relative_to(src)))
    missing.extend(missing_preserved)
    # Save a verified manifest for every successfully converted material, even
    # when other materials failed. The JSON stage must not fall back to
    # filename guessing simply because one unrelated material failed.
    if not manifest_errors:
        save_manifest(out, converted_materials, complete=not (missing or failed))
    print(f"CONVERSION AUDIT: {len(converted_materials)} converted materials; "
          f"{len(missing)} missing material conversions; "
          f"{len(manifest_errors)} invalid output paths; "
          f"{len([i for i in plan.issues if i[0] == 'ERROR'])} unresolved preflight issues; "
          f"{failed} processing exceptions", flush=True)
    for message in manifest_errors:
        print("ERROR " + message, flush=True)
    for message in missing:
        print("ERROR unconverted source material: " + message, flush=True)
    if manifest_errors or missing or failed:
        fail("Complex -> PBR conversion incomplete; inspect audit errors above")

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

    print(f"CONVERSION SUMMARY: planned={plan.statistics['convert']} newly_converted={count} "
          f"resumed={resumed} normals_restored={normal_repaired} "
          f"preserved={plan.statistics['preserve']} errors={failed + len(missing) + len(manifest_errors)}", flush=True)
    return count


def process_pbr_to_complex_set(parts, src_root: Path, out_root: Path, tmp: Path, create_parallax_height: bool = True) -> bool:
    diffuse_path = parts.get("albedo")
    normal_path = parts.get("normal")
    height_path = parts.get("height")
    rmaos_path = parts.get("rmaos")
    if not diffuse_path or not normal_path:
        return False
    if create_parallax_height and not height_path:
        return False

    rel_dir = diffuse_path.parent.relative_to(src_root)
    out_dir = ensure_dir(out_root / complex_relative_dir(rel_dir))
    name = output_name(diffuse_path)
    diffuse_name = diffuse_output_name(diffuse_path)

    print(f"Processing {complex_relative_dir(rel_dir) / name}")

    diffuse, _ = read_image(diffuse_path, tmp, cv2.IMREAD_UNCHANGED)
    if create_parallax_height:
        height, _ = read_image(height_path, tmp, cv2.IMREAD_GRAYSCALE)
    else:
        height = np.full(diffuse.shape[:2], 127, dtype=np.uint8) if diffuse is not None else None
    rmaos, _ = read_image(rmaos_path, tmp, cv2.IMREAD_UNCHANGED) if rmaos_path else (None, None)
    if diffuse is None or height is None:
        print("  skipped - could not read diffuse or height")
        return False

    # PBR albedo becomes Complex diffuse by multiplying AO onto RGB.
    # Preserve diffuse alpha if present.
    complex_diffuse = multiply_ao_onto_diffuse(diffuse, rmaos=rmaos)
    complex_diffuse = strip_alpha_if_flat_white(complex_diffuse)
    d_png = tmp / f"{name}_complex_diffuse.png"
    convert_complex_diffuse_image(complex_diffuse, d_png, out_dir / f"{diffuse_name}.dds")

    # PBR -> Complex only: use authored roughness from RMAOS Red channel.
    # Convert roughness to Complex specular:
    #   roughness -> invert -> adjust average brightness to 35.
    # Legacy -> Complex keeps its existing diffuse/generated-alpha behavior.
    normal_alpha = None
    if rmaos is not None and getattr(rmaos, "ndim", 0) == 3 and rmaos.shape[2] >= 3:
        roughness = rmaos[:, :, 0].astype(np.float32)
        normal_alpha = 255.0 - roughness

        current_average = float(np.mean(normal_alpha))
        if current_average > 0:
            normal_alpha *= 35.0 / current_average

        normal_alpha = np.clip(normal_alpha, 0, 255).astype(np.uint8)
    convert_complex_normal(
        normal_path,
        out_dir / f"{name}_n.dds",
        tmp,
        diffuse=complex_diffuse,
        alpha=normal_alpha,
    )
    if create_parallax_height:
        copy_or_convert_to_dds(height_path, out_dir / f"{name}_p.dds", "BC4_UNORM", False, tmp)

    copy_authored_maps_if_present(parts, out_dir, tmp, base_name=name, profile="existing_mod")

    m_map = build_complex_m_from_pbr(diffuse, height, rmaos)
    m_png = tmp / f"{name}_m.png"
    write_png(m_png, m_map)
    png_to_dds(m_png, out_dir / f"{name}_m.dds", "BC7_UNORM", srgb=False)
    return True


def run_pbr_to_complex_converter(job: PbrToComplexJob) -> int:
    src = Path(job.source_root).resolve()
    out = Path(job.output_root).resolve()
    if not src.exists():
        fail(f"Source folder does not exist: {src}")

    out.mkdir(parents=True, exist_ok=True)
    tmp = tmp_dir(out)
    sets = scan_texture_sets(src, SUPPORTED_TEXTURE_EXTS, profile="existing_mod")
    # Mandatory preflight: read ALL included NIFs before processing ANY set.
    sets, unresolved_nifs, nif_stats, associated = resolve_complex_materials(src, sets)
    print(f"NIF preflight: {nif_stats['nifs']} NIFs, {nif_stats['pairs']} relationships, "
          f"{associated} complete cross-checked source sets, "
          f"{nif_stats['conflicts']} conflicting diffuse relationships, "
          f"{nif_stats['errors']} unreadable NIFs", flush=True)
    for diffuse, reason in unresolved_nifs:
        print(f"UNRESOLVED NIF MATERIAL: {diffuse}: {reason}", flush=True)
    # A diffuse with an unresolved NIF reference must not quietly use an
    # unrelated normal guessed by basename.
    unresolved_keys = {name for name, _ in unresolved_nifs}
    for parts in sets.values():
        diffuse = parts.get('albedo')
        if diffuse and str(diffuse.relative_to(src)).replace('/', '\\').lower() in unresolved_keys:
            parts.pop('normal', None)
            parts.pop('complex_m', None)
    count = 0
    failed = 0
    try:
        for set_key, parts in sets.items():
            try:
                if process_pbr_to_complex_set(parts, src, out, tmp, job.create_parallax_height):
                    count += 1
            except Exception as exc:
                failed += 1
                print(f"ERROR processing texture set {set_key}: {type(exc).__name__}: {exc}", flush=True)
                print("  skipped - continuing with remaining texture sets", flush=True)

        standalone_diffuses = _port_unwritten_diffuses_to_complex(sets, src, out, tmp)
        if standalone_diffuses:
            print(f"Carried {len(standalone_diffuses)} additional standalone diffuse/albedo texture(s).", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if job.update_nif_paths:
        process_nif_paths(src, out, "remove_pbr")

    # Source-to-output audit: every source diffuse is accounted for. No
    # successful completion claim when a material's maps are absent.
    missing_outputs = []
    incomplete = []
    for parts in sets.values():
        d = parts.get('albedo')
        if not d:
            continue
        out_dir = out / pbr_relative_dir(d.parent.relative_to(src))
        stem = output_name(d)
        diffuse_output = out_dir / (diffuse_output_name(d) + '.dds')
        if not diffuse_output.is_file():
            missing_outputs.append(str(d.relative_to(src)))
        elif not all((out_dir / (stem + suffix)).is_file() for suffix in ('_n.dds', '_rmaos.dds') + (('_p.dds',) if job.create_pbr_p else ())):
            incomplete.append(str(d.relative_to(src)))
    print(f"CONVERSION AUDIT: {count} complete sets; "
          f"{len(missing_outputs)} missing diffuse outputs; "
          f"{len(incomplete)} incomplete PBR sets; "
          f"{len(unresolved_nifs)} unresolved NIF associations; "
          f"{failed} processing exceptions", flush=True)
    for name in missing_outputs:
        print(f"ERROR missing diffuse output: {name}", flush=True)
    for name in incomplete:
        print(f"ERROR incomplete PBR output: {name}", flush=True)
    if failed:
        print(f"Completed with {failed} failed texture set(s).", flush=True)
    if missing_outputs or incomplete or unresolved_nifs or failed:
        fail('Complex -> PBR conversion incomplete; inspect audit errors above')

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

from __future__ import annotations

import json
from pathlib import Path

from ..errors import fail
from ..material_manifest import load as load_manifest, validate as validate_manifest
from ..jobs import PbrJsonJob
from ..material_json import (
    build_entry,
    output_path_for,
    scan_pbr_texture_sets,
    load_material_config,
    load_existing_entries,
    merge_preserving_existing,
    existing_json_is_wrapped,
    resolve_mapped_standalone_diffuses,
    resolve_mesh_standalone_diffuses,
    mesh_exact_diffuse_targets_for_complete_sets,
    mesh_slot_overrides_for_complete_sets,
)


def run_pbr_json_generator(job: PbrJsonJob) -> tuple[Path, int, dict[str, list[str]]]:
    mod_root = Path(job.mod_root).resolve()
    if not mod_root.exists():
        fail(f"Mod folder does not exist: {mod_root}")

    config = load_material_config(None)
    out_path = output_path_for(mod_root, job.json_name)

    manifest = load_manifest(mod_root)
    # An incomplete conversion must not be presented as a successful JSON batch.
    manifest_file = mod_root / 'skyking_material_manifest.json'
    if manifest_file.is_file():
        metadata = json.loads(manifest_file.read_text(encoding='utf-8'))
        if metadata.get('complete') is False:
            fail('JSON generation stopped: source conversion was incomplete; fix the conversion errors first')
    if manifest is not None:
        errors = validate_manifest(mod_root, manifest)
        if errors:
            for error in errors:
                print("ERROR material manifest: " + error, flush=True)
            fail("JSON generation stopped: missing manifest texture outputs")
        existing = load_existing_entries(out_path)
        wrapped = existing_json_is_wrapped(out_path)
        entries = []
        for diffuse, record in sorted(manifest.items()):
            texture_name = diffuse.replace("/", "\\")
            if texture_name.lower().startswith("textures\\"):
                texture_name = texture_name[9:]
            if texture_name.lower().endswith(".dds"):
                texture_name = texture_name[:-4]
            generated = build_entry(texture_name, config, {"height": record["slot4"]} if record.get("slot4") else {})
            generated.update({slot: record[slot] for slot in ("slot2", "slot4", "slot6") if record.get(slot)})
            merged, _ = merge_preserving_existing(generated, existing.get(texture_name.lower()))
            # Never permit old hand-tuned JSON to override verified texture paths.
            for slot in ("slot2", "slot4", "slot6"):
                if record.get(slot):
                    merged[slot] = record[slot]
                else:
                    merged.pop(slot, None)
            entries.append(merged)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps({"entries": entries} if wrapped else entries, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Verified material manifest: {len(entries)} entries, all slot paths exist", flush=True)
        return out_path, len(entries), {}
    texture_sets, skipped = scan_pbr_texture_sets(mod_root)
    mesh_exact_targets, _ = mesh_exact_diffuse_targets_for_complete_sets(mod_root, texture_sets)
    mesh_slot_overrides, _ = mesh_slot_overrides_for_complete_sets(mod_root, texture_sets)

    # Additive custom-mod pass: when the mod ships meshes, trust the actual
    # BSShaderTextureSet diffuse -> normal relationships before falling back to
    # the bundled vanilla/TXST lookup tables.
    resolved_meshes, skipped, mesh_stats = resolve_mesh_standalone_diffuses(
        mod_root, skipped
    )
    resolved_alternates, skipped, lookup_stats = resolve_mapped_standalone_diffuses(
        mod_root, skipped
    )
    # Only accept mapped alternates when all three referenced PBR files exist.
    # NIFs and lookup tables establish source relationships, not proof of output.
    # Index actual paths once: Windows/Skyrim texture lookup is case-insensitive,
    # and emitted slots must use the real filename spelling on disk.
    disk_paths = {}
    for file in mod_root.rglob("*"):
        if file.is_file():
            relative = file.relative_to(mod_root).as_posix().casefold()
            disk_paths.setdefault(relative, file)

    def verified(items, origin):
        valid = {}
        for key, item in items.items():
            name, channels, slots = item
            corrected_slots = dict(slots)
            missing = []
            for slot in ("slot2", "slot4", "slot6"):
                requested = slots[slot].replace("\\", "/").lstrip("/")
                actual = disk_paths.get(requested.casefold())
                if actual is None:
                    missing.append(slot)
                else:
                    corrected_slots[slot] = str(actual.relative_to(mod_root)).replace("/", "\\")
            if missing:
                print(f"ERROR: {origin} {name}: missing converted PBR files "
                      f"for {', '.join(missing)}; no fabricated JSON entry", flush=True)
                skipped[key] = missing
            else:
                valid[key] = (name, channels, corrected_slots)
        return valid

    resolved_meshes = verified(resolved_meshes, "NIF mapping")
    resolved_alternates = verified(resolved_alternates, "lookup mapping")
    total = len(texture_sets) + len(resolved_meshes) + len(resolved_alternates)

    if mesh_stats["nifs"]:
        print(
            "Included mesh scan: "
            f"{mesh_stats['nifs']} NIF(s), "
            f"{mesh_stats['pairs']} diffuse->normal pair(s), "
            f"{mesh_stats['mappings']} safe mapping(s), "
            f"{mesh_stats['conflicts']} ambiguous, "
            f"{mesh_stats['errors']} error(s)",
            flush=True,
        )
    if lookup_stats["files"]:
        print(
            f"Texture lookup tables: {lookup_stats['files']} file(s), "
            f"{lookup_stats['mappings']} mapping(s)",
            flush=True,
        )
    print(f"__SKYKING_TOTAL__={total}", flush=True)

    existing = load_existing_entries(out_path)
    wrapped = existing_json_is_wrapped(out_path)
    entries = []
    preserved_count = 0
    feature_counts = {"emissive": 0, "parallax": 0, "subsurface": 0, "fuzz": 0, "coat": 0}
    for done, texture_name in enumerate(sorted(texture_sets.keys()), start=1):
        exact_targets = mesh_exact_targets.get(texture_name, [])
        json_texture_name = exact_targets[0] if len(exact_targets) == 1 else texture_name
        if json_texture_name != texture_name:
            print(f"Adding {texture_name} as exact NIF diffuse target {json_texture_name}", flush=True)
        else:
            print(f"Adding {texture_name}", flush=True)
        generated = build_entry(json_texture_name, config, texture_sets[texture_name])
        generated.update(mesh_slot_overrides.get(texture_name, {}))
        merged, preserved = merge_preserving_existing(
            generated, existing.get(json_texture_name.lower())
        )
        if texture_name in mesh_slot_overrides:
            merged.update(mesh_slot_overrides[texture_name])
            print(f"  NIF relationship: explicit converted PBR slots for {texture_name}", flush=True)
        if preserved:
            preserved_count += 1
        for feature in ("emissive", "parallax", "subsurface"):
            if merged.get(feature):
                feature_counts[feature] += 1
        if "fuzz" in merged:
            feature_counts["fuzz"] += 1
        if merged.get("coat_normal"):
            feature_counts["coat"] += 1
        entries.append(merged)
        print(f"__SKYKING_PROGRESS__={done}/{total}", flush=True)

    done = len(texture_sets)
    for key_lower in sorted(resolved_meshes):
        texture_name, channels, slots = resolved_meshes[key_lower]
        done += 1
        print(f"Adding mesh-resolved alternate {texture_name} -> {slots['slot2']}", flush=True)
        generated = build_entry(texture_name, config, channels)
        generated.update(slots)
        merged, preserved = merge_preserving_existing(
            generated, existing.get(texture_name.lower())
        )
        # An included mesh is authoritative for this mod's texture relationship.
        merged.update(slots)
        if preserved:
            preserved_count += 1
        for feature in ("emissive", "parallax", "subsurface"):
            if merged.get(feature):
                feature_counts[feature] += 1
        if "fuzz" in merged:
            feature_counts["fuzz"] += 1
        if merged.get("coat_normal"):
            feature_counts["coat"] += 1
        entries.append(merged)
        print(f"__SKYKING_PROGRESS__={done}/{total}", flush=True)

    if resolved_meshes:
        print(
            f"Auto-resolved {len(resolved_meshes)} standalone diffuse texture(s) from included meshes.",
            flush=True,
        )

    done = len(texture_sets) + len(resolved_meshes)
    for key_lower in sorted(resolved_alternates):
        texture_name, channels, slots = resolved_alternates[key_lower]
        done += 1
        print(f"Adding mapped alternate {texture_name} -> {slots['slot2']}", flush=True)
        generated = build_entry(texture_name, config, channels)
        generated.update(slots)
        merged, preserved = merge_preserving_existing(
            generated, existing.get(texture_name.lower())
        )
        # Explicit slot commands are authoritative for a resolved shared set.
        merged.update(slots)
        if preserved:
            preserved_count += 1
        for feature in ("emissive", "parallax", "subsurface"):
            if merged.get(feature):
                feature_counts[feature] += 1
        if "fuzz" in merged:
            feature_counts["fuzz"] += 1
        if merged.get("coat_normal"):
            feature_counts["coat"] += 1
        entries.append(merged)
        print(f"__SKYKING_PROGRESS__={done}/{total}", flush=True)

    if resolved_alternates:
        print(
            f"Auto-resolved {len(resolved_alternates)} standalone diffuse texture(s) from texture lookup tables.",
            flush=True,
        )

    print(
        "JSON features: "
        f"parallax={feature_counts['parallax']}, "
        f"emissive={feature_counts['emissive']}, "
        f"subsurface={feature_counts['subsurface']}, "
        f"fuzz={feature_counts['fuzz']}, "
        f"coat={feature_counts['coat']}",
        flush=True,
    )
    if preserved_count:
        print(f"Preserved hand-tuned fields in {preserved_count} existing entr{'y' if preserved_count == 1 else 'ies'}.", flush=True)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump({"entries": entries} if wrapped else entries, f, indent=4)
        f.write("\n")

    return out_path, len(entries), skipped

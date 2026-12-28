"""Resolve cross-directory material companions from included NIF texture slots."""
from pathlib import Path
from .nif_paths import scan_mod_nif_texture_relationships
from .scanner import strip_known_suffix, classify_texture


def _relative_texture_path(root, path):
    rel = path.relative_to(root).as_posix().casefold()
    idx = rel.find("textures/")
    if idx >= 0:
        rel = rel[idx + len("textures/"):]
    if rel.startswith("pbr/"):
        rel = rel[4:]
    return rel


def resolve_cross_directory_sets(root: Path, sets: dict, *, profile="existing_mod") -> dict:
    """Augment grouped sets using unambiguous slot0->slot1 NIF mappings.

    Explicit same-directory companions remain valid. Conflicting NIF mappings
    are not guessed. Additional _m/_rmaos/_p companions follow resolved normal.
    """
    relationships, stats = scan_mod_nif_texture_relationships(root)
    if not relationships:
        return sets
    files = {}
    for parts in sets.values():
        for path in parts.values():
            files[_relative_texture_path(root, path)] = path
    resolved = 0
    for parts in sets.values():
        diffuse = parts.get("albedo")
        if not diffuse:
            continue
        key = _relative_texture_path(root, diffuse).replace("/", "\\")
        normal_ref = relationships.get(key)
        if not normal_ref:
            continue
        normal = files.get(normal_ref.replace("\\", "/").casefold())
        if normal is None:
            continue
        if parts.get("normal") != normal:
            parts["normal"] = normal
            resolved += 1
        base = strip_known_suffix(normal.stem, profile).casefold()
        for kind in ("complex_m", "rmaos", "height"):
            if kind in parts:
                continue
            for candidate in normal.parent.iterdir():
                if not candidate.is_file() or candidate.suffix.lower() not in (".dds", ".png", ".tga", ".tif", ".tiff"):
                    continue
                if strip_known_suffix(candidate.stem, profile).casefold() == base and classify_texture(candidate, profile) == kind:
                    parts[kind] = candidate
                    break
    print(f"Included NIF relationships: {stats['nifs']} NIF(s), {resolved} cross-directory normal association(s), {stats['conflicts']} conflict(s), {stats['errors']} read error(s).", flush=True)
    return sets

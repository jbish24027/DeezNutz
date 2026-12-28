from pathlib import Path

from .scanner import (
    MAP_SUFFIXES,
    ALL_KNOWN_SUFFIXES as DATA_SUFFIXES,
    classify_texture,
    scan_texture_sets,
    strip_known_suffix,
)

NORMAL_SUFFIXES = MAP_SUFFIXES["normal"]
PARALLAX_SUFFIXES = MAP_SUFFIXES["height"]
COMPLEX_M_SUFFIXES = MAP_SUFFIXES["complex_m"]
RMAOS_SUFFIXES = MAP_SUFFIXES["rmaos"]


def output_name(diffuse_path: Path) -> str:
    """Return the shared texture-set base used by _n, _m, _p and RMAOS."""
    name = Path(diffuse_path).stem
    if name.lower().endswith("_d"):
        name = name[:-2]
    return name


def diffuse_output_name(diffuse_path: Path) -> str:
    """Preserve an authored _d suffix on diffuse/albedo output filenames."""
    stem = Path(diffuse_path).stem
    if stem.lower().endswith("_d"):
        return stem
    return output_name(diffuse_path)


def texture_identity(parts: dict[str, Path], src_root: Path) -> tuple[str, str]:
    diffuse_path = parts.get("albedo")
    if not diffuse_path:
        return "", ""
    name = output_name(diffuse_path)
    try:
        rel_dir = diffuse_path.parent.relative_to(src_root)
        rel_key = str(rel_dir / name).replace("/", "\\").lower()
    except ValueError:
        rel_key = name.lower()
    return name.lower(), rel_key

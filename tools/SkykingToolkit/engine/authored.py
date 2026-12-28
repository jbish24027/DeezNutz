from __future__ import annotations

from pathlib import Path

from .naming import output_name, strip_known_suffix
from .texture_io import copy_or_convert_to_dds

# Authored maps are artist-created data. The engine should not generate them,
# but if they are present in an input set, conversion workflows should carry
# them forward to the corresponding output folder.
AUTHORED_MAP_KINDS = (
    "emissive",
    "specular",
    "detail",
    "noise",
    "environment",
    "backlight",
    "opacity",
)

# Keep these as high-quality general-purpose DDS files. These maps are passed
# through, not interpreted, so avoid sRGB conversion unless a future engine rule
# explicitly requires it for a specific authored map type.
AUTHORED_FORMAT = "BC7_UNORM"


def authored_suffix(path: Path, profile: str = "existing_mod") -> str:
    """Return the original authored-map suffix so output naming is preserved."""
    stem = Path(path).stem
    base = strip_known_suffix(stem, profile)
    suffix = stem[len(base):]
    return suffix


def copy_authored_map_if_present(
    parts: dict,
    kind: str,
    out_dir: Path,
    tmp_dir: Path,
    *,
    base_name: str | None = None,
    profile: str = "existing_mod",
) -> bool:
    src = parts.get(kind)
    if not src:
        return False

    src = Path(src)
    name = base_name or output_name(parts.get("albedo", src))
    suffix = authored_suffix(src, profile=profile)
    if not suffix:
        # Defensive fallback; scanner-matched authored maps should normally have
        # a suffix, but avoid overwriting the base diffuse if one is missing.
        suffix = f"_{kind}"
    out = Path(out_dir) / f"{name}{suffix}.dds"
    return copy_or_convert_to_dds(src, out, AUTHORED_FORMAT, False, tmp_dir)


def copy_authored_maps_if_present(
    parts: dict,
    out_dir: Path,
    tmp_dir: Path,
    *,
    base_name: str | None = None,
    profile: str = "existing_mod",
) -> list[str]:
    copied: list[str] = []
    for kind in AUTHORED_MAP_KINDS:
        if copy_authored_map_if_present(parts, kind, out_dir, tmp_dir, base_name=base_name, profile=profile):
            copied.append(kind)
    return copied

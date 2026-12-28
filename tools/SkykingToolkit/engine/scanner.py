from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Mapping

from .texture_io import SUPPORTED_TEXTURE_EXTS
from .master_config import scanner_suffixes, scanner_extension_priority, source_metalness_suffixes


# Canonical map names used by the engine.  Individual tools should not need to
# care whether the user supplied stone_d.dds, stone_diffuse.png, or stone_albedo.tga.
MAP_SUFFIXES: dict[str, tuple[str, ...]] = {
    "albedo": (
        "_d",
        "_diffuse",
        "_albedo",
        "_basecolor",
        "_base_color",
        "_color",
        "_col",
    ),
    "normal": (
        "_n",
        "_normal",
        "_norm",
        "_nrm",
        "_normalgl",
        "_normaldx",
    ),
    "height": (
        "_h",
        "_height",
        "_disp",
        "_displacement",
        "_p",
        "_parallax",
    ),
    # Existing Skyrim complex parallax maps use _m.  Source exports may use
    # metalness/metallic names; both are detected and normalized here.
    "complex_m": (
        "_m",
        "_complex",
    ),
    "metalness": (
        "_em",
        "_metalness",
        "_metallic",
        "_metal",
    ),
    "roughness": (
        "_r",
        "_roughness",
        "_rough",
    ),
    "ao": (
        "_ao",
        "_occlusion",
        "_ambientocclusion",
        "_ambient_occlusion",
    ),
    "opacity": (
        "_opacity",
        "_alpha",
        "_mask",
    ),
    "emissive": (
        "_g",
        "_e",
        "_emissive",
        "_emission",
        "_emit",
        "_glow",
    ),
    "rmaos": (
        "_rmaos",
        "_orm",
    ),
    "specular": (
        "_s",
        "_spec",
        "_specular",
    ),
    "backlight": (
        "_b",
        "_backlight",
    ),
    "detail": (
        "_detail",
        "_dtl",
    ),
    "noise": (
        "_noise",
    ),
    "environment": (
        "_env",
        "_envmask",
        "_environment",
        "_cubemap",
        "_cube",
    ),
}

# In legacy/existing-mod inputs, _m usually means Skyrim complex/parallax _m and
# should be exposed as complex_m. In source-export inputs, a bare _m commonly
# means metalness, so the compiler profile treats it as metalness.
SOURCE_EXPORT_MAP_SUFFIXES: dict[str, tuple[str, ...]] = {
    **MAP_SUFFIXES,
    "complex_m": ("_complex",),
    "metalness": ("_m", "_em", "_metalness", "_metallic", "_metal"),
}

ALL_KNOWN_SUFFIXES = tuple(
    sorted({suffix for vals in MAP_SUFFIXES.values() for suffix in vals} | {"_em", "_metalness", "_metallic", "_metal"}, key=len, reverse=True)
)

DDS_FIRST_EXTS = (".dds", ".png", ".tga", ".tif", ".tiff", ".exr", ".jpg", ".jpeg")
SOURCE_FIRST_EXTS = (".png", ".tga", ".tif", ".tiff", ".exr", ".jpg", ".jpeg", ".dds")
DEFAULT_EXTS = tuple(sorted(SUPPORTED_TEXTURE_EXTS))


@dataclass(slots=True)
class ScanProfile:
    """Controls how the engine prefers files when several candidates match."""

    name: str = "default"
    suffixes: Mapping[str, tuple[str, ...]] = field(default_factory=lambda: MAP_SUFFIXES)
    extension_priority: tuple[str, ...] = DEFAULT_EXTS


SCAN_PROFILES: dict[str, ScanProfile] = {
    "default": ScanProfile("default", MAP_SUFFIXES, DEFAULT_EXTS),
    "legacy_mod": ScanProfile("legacy_mod", MAP_SUFFIXES, DDS_FIRST_EXTS),
    "existing_mod": ScanProfile("existing_mod", MAP_SUFFIXES, DDS_FIRST_EXTS),
    "pbr": ScanProfile("pbr", MAP_SUFFIXES, DDS_FIRST_EXTS),
    "complex": ScanProfile("complex", MAP_SUFFIXES, DDS_FIRST_EXTS),
    "source_export": ScanProfile("source_export", SOURCE_EXPORT_MAP_SUFFIXES, SOURCE_FIRST_EXTS),
}


def _configured_suffixes(profile_name: str) -> Mapping[str, tuple[str, ...]]:
    suffixes = scanner_suffixes()
    if profile_name == "source_export":
        suffixes = dict(suffixes)
        # In source exports, bare _m means metalness. In existing Skyrim mods,
        # bare _m means the packed Complex Parallax material map.
        suffixes["complex_m"] = tuple(s for s in suffixes.get("complex_m", ()) if s != "_m")
        suffixes["metalness"] = source_metalness_suffixes()
    return suffixes


def get_scan_profile(profile: str | ScanProfile | None) -> ScanProfile:
    if isinstance(profile, ScanProfile):
        return profile
    name = str(profile).lower() if profile else "default"
    if name not in SCAN_PROFILES:
        name = "default"
    if name == "source_export":
        return ScanProfile(name, _configured_suffixes(name), scanner_extension_priority("source_export"))
    if name in ("legacy_mod", "existing_mod", "pbr", "complex"):
        return ScanProfile(name, _configured_suffixes(name), scanner_extension_priority("existing_mod"))
    return ScanProfile(name, _configured_suffixes(name), DEFAULT_EXTS)


def _norm_ext(ext: str) -> str:
    ext = ext.lower()
    return ext if ext.startswith(".") else f".{ext}"


def _extension_rank(path: Path, profile: ScanProfile) -> int:
    ext = path.suffix.lower()
    try:
        return profile.extension_priority.index(ext)
    except ValueError:
        return len(profile.extension_priority) + 100


def _suffix_rank(stem: str, kind: str, profile: ScanProfile) -> int:
    low = stem.lower()
    suffixes = profile.suffixes.get(kind, ())
    for idx, suffix in enumerate(suffixes):
        if low.endswith(suffix):
            return idx
    return len(suffixes) + 100


def strip_known_suffix(stem: str, profile: str | ScanProfile | None = None) -> str:
    """Remove a known texture suffix from a filename stem."""
    prof = get_scan_profile(profile)
    suffixes = tuple(sorted({s for vals in prof.suffixes.values() for s in vals}, key=len, reverse=True)) or ALL_KNOWN_SUFFIXES
    low = stem.lower()
    for suffix in suffixes:
        if low.endswith(suffix):
            return stem[: -len(suffix)]
    return stem


def classify_texture(path: Path, profile: str | ScanProfile | None = None) -> str:
    """Classify a texture into an engine canonical map name.

    Classification is suffix-only. Words appearing inside a legitimate texture
    basename (for example ``mrkmetalcagea01.dds``) must never cause that file
    to be mistaken for a metalness, normal, height, or other companion map.
    Files with no recognized map suffix are the base diffuse/albedo.
    """
    prof = get_scan_profile(profile)
    stem = Path(path).stem.lower()

    # A map type is identified only by an explicitly configured filename suffix.
    # Long/specific aliases are already supplied by Config.txt through the scan
    # profile, so fuzzy substring guessing is neither necessary nor safe.
    for kind, suffixes in prof.suffixes.items():
        if any(stem.endswith(suffix) for suffix in suffixes):
            return kind

    # No recognized data-map suffix means this is the material's base texture.
    # This guarantees arbitrary Skyrim names such as metalcage.dds, normalrock.dds,
    # or heightstone.dds remain diffuse/albedo textures.
    return "albedo"


def _candidate_score(path: Path, kind: str, profile: ScanProfile) -> tuple[int, int, int, str]:
    return (
        _extension_rank(path, profile),
        _suffix_rank(path.stem, kind, profile),
        len(path.name),
        path.name.lower(),
    )


def scan_texture_sets(
    root: Path,
    supported_exts: Iterable[str] | None = None,
    *,
    profile: str | ScanProfile | None = None,
) -> dict[str, dict[str, Path]]:
    """Scan a folder tree and return grouped texture sets.

    Return shape is intentionally compatible with the original engine/naming.py
    scanner: {set_key: {canonical_map_name: Path}}.

    Profiles make candidate selection tool-aware:
    - legacy_mod / existing_mod / pbr / complex: DDS wins when duplicates exist.
    - source_export: PNG/TGA/TIFF/EXR style source formats win before DDS.
    """
    root = Path(root)
    prof = get_scan_profile(profile)
    exts = {_norm_ext(e) for e in (supported_exts or SUPPORTED_TEXTURE_EXTS)}

    sets: dict[str, dict[str, Path]] = {}
    scores: dict[tuple[str, str], tuple[int, int, int, str]] = {}

    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue

        kind = classify_texture(p, prof)
        if kind == "unknown":
            continue

        base = strip_known_suffix(p.stem, prof)
        rel_dir = p.parent.relative_to(root)
        key = str(rel_dir / base).replace("\\", "/").lower()
        score = _candidate_score(p, kind, prof)
        score_key = (key, kind)

        if score_key not in scores or score < scores[score_key]:
            sets.setdefault(key, {})[kind] = p
            scores[score_key] = score

    return sets


def scan_source_texture_sets(root: Path, supported_exts: Iterable[str] | None = None) -> dict[str, dict[str, Path]]:
    return scan_texture_sets(root, supported_exts, profile="source_export")


def scan_existing_texture_sets(root: Path, supported_exts: Iterable[str] | None = None) -> dict[str, dict[str, Path]]:
    return scan_texture_sets(root, supported_exts, profile="existing_mod")

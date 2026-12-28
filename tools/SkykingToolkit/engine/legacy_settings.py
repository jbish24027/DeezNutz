from __future__ import annotations

from pathlib import Path

from .master_config import height_defaults, get_float, load_master_config
from .naming import output_name


def _height_override_from_value(value: str) -> dict:
    """Parse ContrastFactor,ClampLow,ClampHigh,BlurRadius override strings."""
    parts = [p.strip() for p in str(value).split(",") if p.strip()]
    keys = ("contrast_factor", "clamp_low", "clamp_high", "blur_radius")
    settings = {}
    for key, raw in zip(keys, parts):
        try:
            if key in ("clamp_low", "clamp_high"):
                settings[key] = int(float(raw))
            else:
                settings[key] = float(raw)
        except ValueError:
            continue
    return settings


def _section_items(section: str):
    cfg = load_master_config()
    if not cfg.has_section(section):
        return []
    return list(cfg.items(section))


def settings_for_texture(name: str, rel_key: str, config: dict | None = None) -> dict:
    """Return height/material tuning for a texture.

    Config.txt is now the authority for generated/tuned values. Legacy JSON
    files are no longer required; the config argument is accepted only for old
    call compatibility.
    """
    settings = height_defaults()
    lower_name = name.lower()
    lower_rel = rel_key.lower()

    for keyword, value in _section_items("LEGACY_CATEGORY_HEIGHT"):
        needle = str(keyword).lower()
        if needle and (needle in lower_name or needle in lower_rel):
            settings.update(_height_override_from_value(value))

    for override_name, value in _section_items("LEGACY_FILE_HEIGHT"):
        needle = str(override_name).lower().replace("/", "\\")
        if needle and (needle == lower_name or needle == lower_rel):
            settings.update(_height_override_from_value(value))

    # Gloss remains generated/tunable. Authored metalness is preserved exactly
    # where present, and black where absent.
    settings["green_value"] = get_float("COMPLEX_M", "GlossTargetBrightness", 65)
    return settings


def should_exclude(name: str, rel_key: str, config: dict | None = None) -> bool:
    cfg = load_master_config()
    names = cfg.get("LEGACY_EXCLUDE", "Names", fallback="")
    for item in names.split(","):
        needle = item.strip().lower()
        if needle and (needle in name or needle in rel_key):
            return True
    return False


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

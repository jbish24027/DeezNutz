from __future__ import annotations

import copy
import csv
import json
from pathlib import Path
from typing import Any

from .config import deep_update, normalize_slashes
from .master_config import get_bool, get_float, load_master_config
from .nif_paths import scan_mod_nif_texture_relationships

SUPPORTED_EXTS = {".dds", ".png", ".tga", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}
# PGPatcher's normal generated-material path needs a real PBR set. Alternate/shared
# diffuse handling is intentionally NOT inferred here; that is a separate problem.
REQUIRED_CHANNELS = {"diffuse", "normal", "rmaos"}
TEXTURE_LOOKUP_DIR = Path(__file__).resolve().parent / "data"


def _normalize_lookup_texture(value: str) -> str:
    """Normalize a texture path for case-insensitive lookup-table matching."""
    text = normalize_slashes(str(value)).strip().lower()
    while text.startswith(".\\"):
        text = text[2:]
    if text.startswith("textures\\pbr\\"):
        text = text[len("textures\\pbr\\"):]
    elif text.startswith("textures\\"):
        text = text[len("textures\\"):]
    return text


def load_texture_lookup_tables(data_dir: Path | None = None) -> tuple[dict[str, str], dict[str, int]]:
    """Load every TSV mapping table in engine/data.

    Any TSV containing ``Diffuse`` and ``Normal`` columns is accepted. Files are
    loaded alphabetically; later files override earlier mappings for the same
    diffuse, which lets users ship targeted override tables without code changes.
    """
    folder = Path(data_dir) if data_dir is not None else TEXTURE_LOOKUP_DIR
    mapping: dict[str, str] = {}
    stats = {"files": 0, "rows": 0, "overrides": 0, "mappings": 0}
    if not folder.exists():
        return mapping, stats

    for source in sorted(folder.glob("*.tsv"), key=lambda p: p.name.lower()):
        try:
            with source.open("r", encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f, delimiter="\t")
                if not reader.fieldnames or "Diffuse" not in reader.fieldnames or "Normal" not in reader.fieldnames:
                    continue
                stats["files"] += 1
                for row in reader:
                    diffuse = _normalize_lookup_texture(row.get("Diffuse", ""))
                    normal = _normalize_lookup_texture(row.get("Normal", ""))
                    if not diffuse or not normal:
                        continue
                    if diffuse in mapping and mapping[diffuse] != normal:
                        stats["overrides"] += 1
                    mapping[diffuse] = normal
                    stats["rows"] += 1
        except (OSError, csv.Error):
            continue
    stats["mappings"] = len(mapping)
    return mapping, stats


def _relative_pbr_texture(path: Path, mod_root: Path) -> str:
    rel = path.relative_to(mod_root)
    parts = list(rel.parts)
    if parts and parts[0].lower() == "textures":
        parts = parts[1:]
    if parts and parts[0].lower() == "pbr":
        parts = parts[1:]
    return str(Path(*parts)).replace("/", "\\")


def _slot_texture_path(path: Path, mod_root: Path) -> str:
    return "textures\\pbr\\" + _relative_pbr_texture(path, mod_root)


def _all_pbr_texture_sets(mod_root: Path) -> dict[str, dict[str, Path]]:
    sets: dict[str, dict[str, Path]] = {}
    for path in Path(mod_root).rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTS:
            continue
        key, channel = texture_key(path, mod_root)
        # Skyrim/Windows paths are case-insensitive. Keep the real Path for
        # output, but group channels by a canonical, case-folded identity.
        sets.setdefault(key.casefold(), {})[channel] = path
    return sets


def standalone_diffuse_files(mod_root: Path, skipped: dict[str, list[str]]) -> dict[str, Path]:
    """Return skipped-set diffuse files keyed by normalized set key."""
    skipped_keys = {normalize_slashes(key).lower() for key in skipped}
    result: dict[str, Path] = {}
    for path in Path(mod_root).rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTS:
            continue
        key, channel = texture_key(path, mod_root)
        norm_key = normalize_slashes(key).lower()
        if channel == "diffuse" and norm_key in skipped_keys:
            result[norm_key] = path
    return result



def resolve_mesh_standalone_diffuses(
    mod_root: Path,
    skipped: dict[str, list[str]],
) -> tuple[dict[str, tuple[str, dict[str, Path], dict[str, str]]], dict[str, list[str]], dict[str, int]]:
    """Resolve standalone diffuses from texture relationships in included NIFs.

    This is an additive pass for custom mesh/armor/weapon/replacer mods. The
    NIF-authored diffuse -> normal relationship is treated as authoritative for
    that mod. Shared normal and height paths follow the NIF normal; slot6 uses
    the diffuse-specific RMAOS when present, otherwise the shared RMAOS.
    """
    mapping, stats = scan_mod_nif_texture_relationships(mod_root)
    if not mapping or not skipped:
        return {}, dict(skipped), stats

    diffuse_files = standalone_diffuse_files(mod_root, skipped)
    resolved: dict[str, tuple[str, dict[str, Path], dict[str, str]]] = {}
    unresolved = dict(skipped)

    for key_lower, diffuse_path in diffuse_files.items():
        diffuse_rel = _relative_pbr_texture(diffuse_path, mod_root)
        shared_normal = mapping.get(_normalize_lookup_texture(diffuse_rel))
        if not shared_normal:
            continue

        normal_rel = Path(shared_normal.replace("\\", "/"))
        base_stem, channel = strip_pbr_suffix(normal_rel.stem)
        if channel != "normal" or not base_stem:
            continue

        parent = normal_rel.parent
        normal_name = normal_rel.name
        height_name = f"{base_stem}_p.dds"
        rmaos_name = f"{base_stem}_rmaos.dds"
        diffuse_rmaos = diffuse_path.with_name(strip_pbr_suffix(diffuse_path.stem)[0] + "_rmaos.dds")
        shared_rmaos = mod_root / "textures" / "pbr" / parent / rmaos_name
        # A shared NIF normal does not imply a shared RMAOS. Most converted
        # sign materials have a diffuse-specific RMAOS beside their diffuse.
        if diffuse_rmaos.is_file():
            rmaos_rel = Path(_relative_pbr_texture(diffuse_rmaos, mod_root).replace("\\", "/"))
        elif shared_rmaos.is_file():
            rmaos_rel = parent / rmaos_name
        else:
            # Preserve the existing missing-file diagnostic, not a fake entry.
            rmaos_rel = parent / rmaos_name

        def pbr_slot(rel: Path) -> str:
            return "textures\\pbr\\" + str(rel).replace("/", "\\")

        slots = {
            "slot2": pbr_slot(parent / normal_name),
            "slot4": pbr_slot(parent / height_name),
            "slot6": pbr_slot(rmaos_rel),
        }
        channels = {
            "diffuse": diffuse_path,
            "normal": parent / normal_name,
            "height": parent / height_name,
            "rmaos": rmaos_rel,
        }

        texture_name, _ = texture_key(diffuse_path, mod_root)
        resolved[key_lower] = (texture_name, channels, slots)
        for original_key in list(unresolved):
            if normalize_slashes(original_key).lower() == key_lower:
                unresolved.pop(original_key, None)

    return resolved, unresolved, stats


def mesh_slot_overrides_for_complete_sets(
    mod_root: Path,
    texture_sets: dict[str, dict[str, Path]],
) -> tuple[dict[str, dict[str, str]], dict[str, int]]:
    """Build exact PBR slot overrides from included mesh material associations.

    The converter writes a complete PBR set next to each diffuse, even when
    the source mesh originally referenced a shared normal in another folder.
    Emit explicit slots to the *existing converted files*, not the old normal
    location. Do not guess when a diffuse has conflicting NIF associations.
    """
    mapping, stats = scan_mod_nif_texture_relationships(mod_root)
    by_key = {normalize_slashes(k).casefold(): k for k in texture_sets}
    overrides: dict[str, dict[str, str]] = {}
    for diffuse_ref, normal_ref in mapping.items():
        diffuse_rel = Path(_normalize_lookup_texture(diffuse_ref).replace("\\", "/"))
        base, kind = strip_pbr_suffix(diffuse_rel.stem)
        if kind != "diffuse":
            continue
        canonical = normalize_slashes(str(diffuse_rel.with_name(base).with_suffix(""))).casefold()
        key = by_key.get(canonical)
        if key is None:
            continue
        channels = texture_sets[key]
        normal = channels.get("normal")
        height = channels.get("height")
        rmaos = channels.get("rmaos")
        if not (normal and height and rmaos):
            continue
        # The mesh relationship must differ from the generated normal's path
        # to require an override. Otherwise default PBR resolution is correct.
        if _normalize_lookup_texture(normal_ref) == _normalize_lookup_texture(_relative_pbr_texture(normal, mod_root)):
            continue
        overrides[key] = {
            "slot2": _slot_texture_path(normal, mod_root),
            "slot4": _slot_texture_path(height, mod_root),
            "slot6": _slot_texture_path(rmaos, mod_root),
        }
    return overrides, stats


def mesh_exact_diffuse_targets_for_complete_sets(
    mod_root: Path,
    texture_sets: dict[str, dict[str, Path]],
) -> tuple[dict[str, list[str]], dict[str, int]]:
    """Return exact NIF-authored diffuse targets for already-complete PBR sets.

    Texture suffix stripping remains the internal grouping mechanism, but when an
    included NIF proves that a complete set is actually addressed by a suffixed
    diffuse such as ``Cuirass_D.dds``, the exact mesh-authored stem is returned
    for the JSON ``texture`` field.  A target is accepted only when the NIF's
    diffuse groups to the same canonical set AND its normal path matches the
    complete set's actual normal file.
    """
    mapping, stats = scan_mod_nif_texture_relationships(mod_root)
    targets: dict[str, list[str]] = {}
    if not mapping or not texture_sets:
        return targets, stats

    by_key = {normalize_slashes(k).lower(): (k, v) for k, v in texture_sets.items()}
    for diffuse_lookup, normal_lookup in mapping.items():
        diffuse_rel = Path(_normalize_lookup_texture(diffuse_lookup).replace("\\", "/"))
        # Recreate the canonical key exactly as texture_key() would, without
        # requiring the NIF-referenced diffuse to exist as a separate file path.
        stem, channel = strip_pbr_suffix(diffuse_rel.stem)
        if channel != "diffuse":
            continue
        canonical_rel = diffuse_rel.with_name(stem)
        canonical_key = normalize_slashes(str(canonical_rel)).lower()
        match = by_key.get(canonical_key)
        if not match:
            continue
        original_key, channels = match
        actual_normal = channels.get("normal")
        if actual_normal is None:
            continue
        actual_normal_rel = _normalize_lookup_texture(_relative_pbr_texture(actual_normal, mod_root))
        if actual_normal_rel != _normalize_lookup_texture(normal_lookup):
            continue

        # JSON texture targets omit extension and leading textures\pbr, but
        # preserve the exact diffuse stem authored in the NIF (including _D).
        exact_target = normalize_slashes(str(diffuse_rel.with_suffix("")))
        bucket = targets.setdefault(original_key, [])
        if exact_target.lower() not in {x.lower() for x in bucket}:
            bucket.append(exact_target)

    return targets, stats

def resolve_mapped_standalone_diffuses(
    mod_root: Path,
    skipped: dict[str, list[str]],
) -> tuple[dict[str, tuple[str, dict[str, Path], dict[str, str]]], dict[str, list[str]], dict[str, int]]:
    """Resolve standalone diffuses through generic engine/data TSV mappings.

    A valid database mapping is authoritative even when the shared PBR material
    files are supplied by another installed mod rather than the current mod.
    The mapped normal path is used to derive explicit PGPatcher slot2/4/6 paths.
    Only completely unmapped/invalid relationships remain in the manual list.
    """
    mapping, stats = load_texture_lookup_tables()
    if not mapping or not skipped:
        return {}, dict(skipped), stats

    diffuse_files = standalone_diffuse_files(mod_root, skipped)
    resolved: dict[str, tuple[str, dict[str, Path], dict[str, str]]] = {}
    unresolved = dict(skipped)

    for key_lower, diffuse_path in diffuse_files.items():
        diffuse_rel = _relative_pbr_texture(diffuse_path, mod_root)
        shared_normal = mapping.get(_normalize_lookup_texture(diffuse_rel))
        if not shared_normal:
            continue

        normal_rel = Path(shared_normal.replace("\\", "/"))
        base_stem, channel = strip_pbr_suffix(normal_rel.stem)
        if channel != "normal" or not base_stem:
            continue

        parent = normal_rel.parent
        normal_name = normal_rel.name
        height_name = f"{base_stem}_p.dds"
        rmaos_name = f"{base_stem}_rmaos.dds"
        diffuse_rmaos = diffuse_path.with_name(strip_pbr_suffix(diffuse_path.stem)[0] + "_rmaos.dds")
        shared_rmaos = mod_root / "textures" / "pbr" / parent / rmaos_name
        # A shared NIF normal does not imply a shared RMAOS. Most converted
        # sign materials have a diffuse-specific RMAOS beside their diffuse.
        if diffuse_rmaos.is_file():
            rmaos_rel = Path(_relative_pbr_texture(diffuse_rmaos, mod_root).replace("\\", "/"))
        elif shared_rmaos.is_file():
            rmaos_rel = parent / rmaos_name
        else:
            # Preserve the existing missing-file diagnostic, not a fake entry.
            rmaos_rel = parent / rmaos_name

        def pbr_slot(rel: Path) -> str:
            text = str(rel).replace("/", "\\")
            return "textures\\pbr\\" + text

        slots = {
            "slot2": pbr_slot(parent / normal_name),
            "slot4": pbr_slot(parent / height_name),
            "slot6": pbr_slot(rmaos_rel),
        }

        # build_entry() only uses channel presence for feature detection. These
        # placeholder paths deliberately describe the mapped shared material
        # even if another mod supplies the actual files at runtime.
        channels = {
            "diffuse": diffuse_path,
            "normal": parent / normal_name,
            "height": parent / height_name,
            "rmaos": rmaos_rel,
        }

        texture_name, _ = texture_key(diffuse_path, mod_root)
        resolved[key_lower] = (texture_name, channels, slots)
        for original_key in list(unresolved):
            if normalize_slashes(original_key).lower() == key_lower:
                unresolved.pop(original_key, None)

    return resolved, unresolved, stats


def _csv_floats(value: str, fallback: list[float]) -> list[float]:
    try:
        parts = [float(p.strip()) for p in str(value).split(",") if p.strip()]
    except ValueError:
        return fallback
    return parts if parts else fallback


def _optional_bool(cfg, section: str, name: str, default: bool) -> tuple[bool, bool]:
    include = get_bool(section, f"Include{name}", False)
    value = get_bool(section, name, default)
    return include, value


def _optional_float(section: str, name: str, default: float) -> tuple[bool, float]:
    include = get_bool(section, f"Include{name}", False)
    value = get_float(section, name, default)
    return include, value


def load_material_config(config_path: Path | None = None) -> dict[str, Any]:
    """Load PBR JSON generation settings from master Config.txt.

    The config_path argument is retained for compatibility with older calls but
    is ignored. Config.txt is the single user-facing configuration file.
    """
    cfg = load_master_config()
    defaults = {
        "emissive": get_bool("PBR_JSON_DEFAULTS", "Emissive", False),
        "parallax": get_bool("PBR_JSON_DEFAULTS", "Parallax", True),
        "subsurface": get_bool("PBR_JSON_DEFAULTS", "Subsurface", False),
        "smooth_angle": get_bool("PBR_JSON_DEFAULTS", "SmoothAngle", False),
        "specular_level": get_float("PBR_JSON_DEFAULTS", "SpecularLevel", 0.04),
        "subsurface_color": _csv_floats(cfg.get("PBR_JSON_DEFAULTS", "SubsurfaceColor", fallback="1,1,1"), [1, 1, 1]),
        "roughness_scale": get_float("PBR_JSON_DEFAULTS", "RoughnessScale", 1.0),
        "subsurface_opacity": get_float("PBR_JSON_DEFAULTS", "SubsurfaceOpacity", 1.0),
        "displacement_scale": get_float("PBR_JSON_DEFAULTS", "DisplacementScale", 0.9),
    }

    # Advanced PGPatcher fields are intentionally opt-in. This makes the JSON
    # generator more capable without changing existing material behavior after
    # an upgrade.
    advanced: dict[str, Any] = {}
    for json_key, config_name, default in (
        ("vertex_colors", "VertexColors", True),
        ("subsurface_foliage", "SubsurfaceFoliage", False),
        ("zbuffer_write", "ZBufferWrite", True),
        ("auto_uv", "AutoUV", False),
        ("hair", "Hair", False),
    ):
        include, value = _optional_bool(cfg, "PBR_JSON_ADVANCED", config_name, default)
        if include:
            advanced[json_key] = value

    for json_key, config_name, default in (
        ("vertex_color_lum_mult", "VertexColorLumMult", 1.0),
        ("vertex_color_sat_mult", "VertexColorSatMult", 1.0),
        ("uv_scale", "UVScale", 1.0),
        ("emissive_scale", "EmissiveScale", 1.0),
        ("fuzz_weight", "FuzzWeight", 1.0),
        ("coat_strength", "CoatStrength", 1.0),
        ("coat_roughness", "CoatRoughness", 1.0),
        ("coat_specular_level", "CoatSpecularLevel", 0.018),
    ):
        include, value = _optional_float("PBR_JSON_ADVANCED", config_name, default)
        if include:
            advanced[json_key] = value

    for json_key, config_name, default in (
        ("coat_diffuse", "CoatDiffuse", True),
        ("coat_parallax", "CoatParallax", True),
    ):
        include, value = _optional_bool(cfg, "PBR_JSON_ADVANCED", config_name, default)
        if include:
            advanced[json_key] = value

    if get_bool("PBR_JSON_ADVANCED", "IncludeFuzzColor", False):
        advanced["fuzz_color"] = _csv_floats(
            cfg.get("PBR_JSON_ADVANCED", "FuzzColor", fallback="1,1,1"),
            [1, 1, 1],
        )

    if get_bool("PBR_JSON_ADVANCED", "IncludeGlint", False):
        advanced["glint"] = {
            "screen_space_scale": get_float("PBR_JSON_ADVANCED", "GlintScreenSpaceScale", 1.0),
            "log_microfacet_density": get_float("PBR_JSON_ADVANCED", "GlintLogMicrofacetDensity", 1.0),
            "microfacet_roughness": get_float("PBR_JSON_ADVANCED", "GlintMicrofacetRoughness", 1.0),
            "density_randomization": get_float("PBR_JSON_ADVANCED", "GlintDensityRandomization", 1.0),
        }

    keywords: dict[str, Any] = {}
    if cfg.has_section("PBR_JSON_KEYWORDS"):
        for key, value in cfg.items("PBR_JSON_KEYWORDS"):
            try:
                keywords[key] = float(value)
            except ValueError:
                keywords[key] = value

    file_overrides: dict[str, Any] = {}
    if cfg.has_section("PBR_JSON_FILE_OVERRIDES"):
        for key, value in cfg.items("PBR_JSON_FILE_OVERRIDES"):
            try:
                file_overrides[key] = float(value)
            except ValueError:
                file_overrides[key] = value

    return {
        "defaults": defaults,
        "advanced": advanced,
        "keywords": keywords,
        "file_overrides": file_overrides,
    }


def strip_pbr_suffix(stem: str) -> tuple[str, str]:
    lower = stem.lower()
    # Longest/specialized suffixes first so e.g. _cnr is not mistaken for a
    # generic normal-like name. _s follows the PGPatcher convention used by the
    # reference generator: subsurface texture.
    suffixes = [
        ("_rmaos", "rmaos"),
        ("_normal", "normal"),
        ("_n", "normal"),
        ("_parallax", "height"),
        ("_height", "height"),
        ("_p", "height"),
        ("_diffuse", "diffuse"),
        ("_albedo", "diffuse"),
        ("_basecolor", "diffuse"),
        ("_base_color", "diffuse"),
        ("_d", "diffuse"),
        ("_emissive", "emissive"),
        ("_emission", "emissive"),
        ("_glow", "emissive"),
        ("_emit", "emissive"),
        ("_e", "emissive"),
        ("_g", "emissive"),
        ("_cnr", "coat_normal"),
        ("_f", "fuzz"),
        ("_specular", "specular"),
        ("_spec", "specular"),
        ("_s", "subsurface"),
        ("_detail", "detail"),
        ("_dtl", "detail"),
        ("_noise", "noise"),
        ("_envmask", "environment"),
        ("_environment", "environment"),
        ("_cubemap", "environment"),
        ("_env", "environment"),
        ("_backlight", "backlight"),
        ("_b", "backlight"),
        ("_transparency", "opacity"),
        ("_opacity", "opacity"),
        ("_alpha", "opacity"),
        ("_mask", "opacity"),
    ]
    for suffix, channel in suffixes:
        if lower.endswith(suffix):
            return stem[: -len(suffix)], channel
    return stem, "diffuse"


def texture_key(path: Path, mod_root: Path) -> tuple[str, str]:
    rel = path.relative_to(mod_root)
    parts = list(rel.parts)

    if parts and parts[0].lower() == "textures":
        parts = parts[1:]
    if parts and parts[0].lower() == "pbr":
        parts = parts[1:]

    stem, channel = strip_pbr_suffix(Path(parts[-1]).stem)
    parts[-1] = stem
    key = normalize_slashes(Path(*parts))
    return key, channel


def scan_pbr_texture_sets(mod_root: Path) -> tuple[dict[str, dict[str, Path]], dict[str, list[str]]]:
    sets = _all_pbr_texture_sets(mod_root)

    complete = {}
    skipped = {}
    for key, channels in sets.items():
        missing = sorted(REQUIRED_CHANNELS - set(channels))
        if not missing:
            complete[key] = channels
        elif "diffuse" in channels or "normal" in channels or "rmaos" in channels:
            skipped[key] = missing
    return complete, skipped


def standalone_diffuses_requiring_manual_json(
    mod_root: Path,
    skipped: dict[str, list[str]],
) -> list[str]:
    """Return actual diffuse paths for skipped PBR sets needing manual JSON.

    This is reporting-only. It deliberately does not alter JSON generation or
    attempt to infer shared normal/RMAOS relationships. Paths are returned in
    Skyrim form (``textures\\pbr\\...``) with the original filename preserved.
    """
    skipped_keys = {normalize_slashes(key).lower() for key in skipped}
    found: dict[str, str] = {}

    for path in Path(mod_root).rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTS:
            continue

        key, channel = texture_key(path, mod_root)
        if channel != "diffuse" or normalize_slashes(key).lower() not in skipped_keys:
            continue

        rel = path.relative_to(mod_root)
        parts = list(rel.parts)
        # Output mods normally store PBR textures under textures\pbr. Preserve
        # that path when present; otherwise make the log path unambiguous.
        if parts and parts[0].lower() == "textures":
            display = Path(*parts)
        else:
            display = Path("textures") / "pbr" / rel

        display_str = str(display).replace("/", "\\")
        found[display_str.lower()] = display_str

    return [found[k] for k in sorted(found)]


def setting_from_value(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return copy.deepcopy(value)
    return {"displacement_scale": value}


def settings_for_texture(texture_key_value: str, config: dict[str, Any]) -> dict[str, Any]:
    settings = copy.deepcopy(config.get("defaults", {}))
    deep_update(settings, config.get("advanced", {}))
    lower_texture = texture_key_value.lower()
    file_name = lower_texture.split("\\")[-1]

    for keyword, value in config.get("keywords", {}).items():
        if str(keyword).lower() in lower_texture:
            deep_update(settings, setting_from_value(value))

    for override_key, value in config.get("file_overrides", {}).items():
        normalized = normalize_slashes(str(override_key)).lower()
        if normalized == lower_texture or normalized == file_name:
            deep_update(settings, setting_from_value(value))
    return settings


def build_entry(texture_key_value: str, config: dict[str, Any], channels: dict[str, Path] | None = None) -> dict[str, Any]:
    entry = {"texture": texture_key_value}
    settings = settings_for_texture(texture_key_value, config)
    deep_update(entry, settings)

    channels = channels or {}

    # Auto-detected core material features. These intentionally override the
    # defaults because an actual companion texture is stronger evidence than a
    # blanket default setting.
    entry["emissive"] = "emissive" in channels
    entry["parallax"] = "height" in channels
    entry["subsurface"] = "subsurface" in channels

    # Fuzz and coat are mutually exclusive in the reference generator; fuzz
    # wins when both are technically present.
    if "fuzz" in channels:
        fuzz_obj: dict[str, Any] = {"texture": True}
        if "fuzz_color" in settings:
            fuzz_obj["color"] = settings["fuzz_color"]
        if "fuzz_weight" in settings:
            fuzz_obj["weight"] = settings["fuzz_weight"]
        entry["fuzz"] = fuzz_obj
    elif "subsurface" in channels and "coat_normal" in channels:
        entry["coat_normal"] = True

    # Feature-specific advanced values are only meaningful when that feature is
    # actually present. Remove them otherwise rather than emitting dead knobs.
    if not entry["emissive"]:
        entry.pop("emissive_scale", None)
    if "fuzz" not in entry:
        entry.pop("fuzz_color", None)
        entry.pop("fuzz_weight", None)
    if not entry.get("coat_normal"):
        for key in ("coat_diffuse", "coat_parallax", "coat_strength", "coat_roughness", "coat_specular_level"):
            entry.pop(key, None)

    return entry


def _entry_key(entry: Any) -> str | None:
    if not isinstance(entry, dict):
        return None
    texture = entry.get("texture")
    if not isinstance(texture, str) or not texture.strip():
        return None
    return normalize_slashes(texture).lower()


def load_existing_entries(path: Path) -> dict[str, dict[str, Any]]:
    """Return existing JSON entries indexed by normalized texture path.

    Supports both the normal plain-list format and {"entries": [...]} wrappers.
    Invalid/unrecognized files are ignored so generation remains recoverable.
    """
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}

    if isinstance(data, dict):
        data = data.get("entries", [])
    if not isinstance(data, list):
        return {}

    result: dict[str, dict[str, Any]] = {}
    for item in data:
        key = _entry_key(item)
        if key is not None:
            result[key] = copy.deepcopy(item)
    return result


def existing_json_is_wrapped(path: Path) -> bool:
    if not path.exists():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return isinstance(data, dict) and isinstance(data.get("entries"), list)


def merge_preserving_existing(generated: dict[str, Any], existing: dict[str, Any] | None) -> tuple[dict[str, Any], bool]:
    """Merge a freshly generated entry with an existing hand-tuned entry.

    Existing values win for user-tunable fields. Auto-detected feature state is
    refreshed from current files so stale parallax/emissive/subsurface/fuzz/coat
    flags do not survive after companion maps are added or removed.
    """
    if not existing:
        return generated, False

    merged = copy.deepcopy(generated)
    auto_keys = {"texture", "emissive", "parallax", "subsurface", "fuzz", "coat_normal"}
    for key, value in existing.items():
        if key not in auto_keys:
            merged[key] = copy.deepcopy(value)
    # Preserve explicit rename because it is user-authored path behavior, not a
    # material feature inferred from companion textures.
    if "rename" in existing:
        merged["rename"] = copy.deepcopy(existing["rename"])
    return merged, True


def output_path_for(mod_root: Path, json_name: str) -> Path:
    name = json_name.strip() or Path(mod_root).name
    if not name.lower().endswith(".json"):
        name += ".json"
    output_folder = Path(mod_root) / "PBRNIFPatcher"
    output_folder.mkdir(parents=True, exist_ok=True)
    return output_folder / name


def generate_pbr_json(mod_root: Path, json_name: str, config_path: Path | None = None) -> tuple[Path, int, dict[str, list[str]]]:
    config = load_material_config(config_path)
    texture_sets, skipped = scan_pbr_texture_sets(mod_root)
    out_path = output_path_for(mod_root, json_name)
    existing = load_existing_entries(out_path)
    wrapped = existing_json_is_wrapped(out_path)
    entries = []
    for texture_name in sorted(texture_sets.keys()):
        generated = build_entry(texture_name, config, texture_sets[texture_name])
        merged, _ = merge_preserving_existing(generated, existing.get(texture_name.lower()))
        entries.append(merged)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump({"entries": entries} if wrapped else entries, f, indent=4)
        f.write("\n")
    return out_path, len(entries), skipped

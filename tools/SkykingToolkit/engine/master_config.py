from __future__ import annotations

from configparser import ConfigParser
from functools import lru_cache
from pathlib import Path
from typing import Any


DEFAULT_MASTER_CONFIG: dict[str, dict[str, str]] = {
    "GENERAL": {
        "VerboseLogging": "False",
    },
    "HEIGHT": {
        "ContrastFactor": "0.5",
        "ClampLow": "60",
        "ClampHigh": "200",
        "BlurRadius": "4",
        "SourceContrastFactor": "0.4",
        "SourceClampLow": "60",
        "SourceClampHigh": "200",
    },
    "AO_GENERATOR": {
        "DiffuseMultiplier": "3.3",
    },
    "AO_STRIPPING": {
        "Enabled": "True",
        "Strength": "0.65",
        "BlurRadius": "11",
        "MinAO": "0.45",
        "MaxBoost": "1.55",
        "DiffusePercentileLow": "5",
        "DiffusePercentileHigh": "95",
        "DiffuseMinEstimate": "0.55",
        "DiffuseMaxEstimate": "1.0",
    },
    "AO_APPLY": {
        "Strength": "1.0",
    },
    "ROUGHNESS": {
        "Base": "0.70",
        "UseMetalnessForBase": "True",
        "MetalBase": "0.20",
        "NonMetalBase": "0.70",
        "BlurRadius": "1",
        "Contrast": "0.10",
    },
    "METALNESS": {
        "PBRTargetBrightness": "127",
        "MidPoint": "127",
        "Contrast": "1.0",
        "ComplexTargetBrightness": "65",
        "Threshold": "8",
        "Strength": "1.0",
    },
    "COMPLEX_M": {
        "GlossTargetBrightness": "75",
        "HeightTargetAverage": "127",
        "HeightContrast": "0.20",
    },
    "COMPLEX_NORMAL_ALPHA": {
        "LevelsBlack": "100",
        "LevelsWhite": "200",
        "TargetAverage": "30",
        "SourceRoughnessTargetAverage": "30",
    },
    "PBR_JSON_DEFAULTS": {
        "Emissive": "False",
        "Parallax": "True",
        "Subsurface": "False",
        "SmoothAngle": "False",
        "SpecularLevel": "0.04",
        "SubsurfaceColor": "1,1,1",
        "RoughnessScale": "1",
        "SubsurfaceOpacity": "1",
        "DisplacementScale": "0.9",
    },
    "PBR_JSON_ADVANCED": {
        "IncludeVertexColors": "False",
        "VertexColors": "True",
        "IncludeSubsurfaceFoliage": "False",
        "SubsurfaceFoliage": "False",
        "IncludeZBufferWrite": "False",
        "ZBufferWrite": "True",
        "IncludeAutoUV": "False",
        "AutoUV": "False",
        "IncludeUVScale": "False",
        "UVScale": "1.0",
        "IncludeVertexColorLumMult": "False",
        "VertexColorLumMult": "1.0",
        "IncludeVertexColorSatMult": "False",
        "VertexColorSatMult": "1.0",
        "IncludeHair": "False",
        "Hair": "False",
        "IncludeEmissiveScale": "False",
        "EmissiveScale": "1.0",
        "IncludeFuzzColor": "False",
        "FuzzColor": "1,1,1",
        "IncludeFuzzWeight": "False",
        "FuzzWeight": "1.0",
        "IncludeCoatDiffuse": "False",
        "CoatDiffuse": "True",
        "IncludeCoatParallax": "False",
        "CoatParallax": "True",
        "IncludeCoatStrength": "False",
        "CoatStrength": "1.0",
        "IncludeCoatRoughness": "False",
        "CoatRoughness": "1.0",
        "IncludeCoatSpecularLevel": "False",
        "CoatSpecularLevel": "0.018",
        "IncludeGlint": "False",
        "GlintScreenSpaceScale": "1.0",
        "GlintLogMicrofacetDensity": "1.0",
        "GlintMicrofacetRoughness": "1.0",
        "GlintDensityRandomization": "1.0",
    },
    "SCANNER_SUFFIXES": {
        "Albedo": "_d,_diffuse,_albedo,_basecolor,_base_color,_color,_col",
        "Normal": "_n,_normal,_norm,_nrm,_normalgl,_normaldx",
        "Height": "_p,_parallax,_h,_height,_disp,_displacement,_bump",
        "ComplexM": "_m,_complex",
        "Metalness": "_em,_metalness,_metallic,_metal",
        "SourceMetalness": "_m,_em,_metalness,_metallic,_metal",
        "Roughness": "_r,_roughness,_rough",
        "AO": "_ao,_occlusion,_ambientocclusion,_ambient_occlusion",
        "Opacity": "_opacity,_alpha,_mask,_transparency",
        "Emissive": "_g,_e,_emissive,_emission,_emit,_glow",
        "RMAOS": "_rmaos,_orm",
        "Specular": "_s,_spec,_specular",
        "Backlight": "_b,_backlight",
        "Detail": "_detail,_dtl",
        "Noise": "_noise",
        "Environment": "_env,_envmask,_environment,_cubemap,_cube",
    },
    "SCANNER_PRIORITY": {
        "ExistingModExtensions": ".dds,.png,.tga,.tif,.tiff,.exr,.jpg,.jpeg",
        "SourceExportExtensions": ".png,.tga,.tif,.tiff,.exr,.jpg,.jpeg,.dds",
    },
}


def toolkit_root() -> Path:
    # engine/master_config.py -> Engine/ -> toolkit root
    return Path(__file__).resolve().parents[1]


def default_config_path() -> Path:
    return toolkit_root() / "Config.txt"


def _parser_with_defaults() -> ConfigParser:
    parser = ConfigParser()
    parser.optionxform = str
    parser.read_dict(DEFAULT_MASTER_CONFIG)
    return parser


@lru_cache(maxsize=1)
def load_master_config(path: str | Path | None = None) -> ConfigParser:
    parser = _parser_with_defaults()
    cfg_path = Path(path) if path else default_config_path()
    if cfg_path.exists():
        parser.read(cfg_path, encoding="utf-8")
    return parser


def reload_master_config(path: str | Path | None = None) -> ConfigParser:
    load_master_config.cache_clear()
    return load_master_config(path)


def get_float(section: str, option: str, fallback: float) -> float:
    cfg = load_master_config()
    try:
        return cfg.getfloat(section, option, fallback=fallback)
    except ValueError:
        return fallback


def get_int(section: str, option: str, fallback: int) -> int:
    cfg = load_master_config()
    try:
        return cfg.getint(section, option, fallback=fallback)
    except ValueError:
        return fallback


def get_bool(section: str, option: str, fallback: bool) -> bool:
    cfg = load_master_config()
    try:
        return cfg.getboolean(section, option, fallback=fallback)
    except ValueError:
        return fallback


def get_csv(section: str, option: str, fallback: tuple[str, ...]) -> tuple[str, ...]:
    cfg = load_master_config()
    value = cfg.get(section, option, fallback=",".join(fallback))
    items = []
    for item in value.split(","):
        item = item.strip().lower()
        if not item:
            continue
        if not item.startswith("_") and not item.startswith("."):
            item = f"_{item}"
        items.append(item)
    return tuple(dict.fromkeys(items)) or fallback


def scanner_suffixes() -> dict[str, tuple[str, ...]]:
    return {
        "albedo": get_csv("SCANNER_SUFFIXES", "Albedo", ("_d", "_diffuse", "_albedo", "_basecolor", "_base_color", "_color", "_col")),
        "normal": get_csv("SCANNER_SUFFIXES", "Normal", ("_n", "_normal", "_norm", "_nrm", "_normalgl", "_normaldx")),
        "height": get_csv("SCANNER_SUFFIXES", "Height", ("_p", "_parallax", "_h", "_height", "_disp", "_displacement", "_bump")),
        "complex_m": get_csv("SCANNER_SUFFIXES", "ComplexM", ("_m", "_complex")),
        "metalness": get_csv("SCANNER_SUFFIXES", "Metalness", ("_em", "_metalness", "_metallic", "_metal")),
        "roughness": get_csv("SCANNER_SUFFIXES", "Roughness", ("_r", "_roughness", "_rough")),
        "ao": get_csv("SCANNER_SUFFIXES", "AO", ("_ao", "_occlusion", "_ambientocclusion", "_ambient_occlusion")),
        "opacity": get_csv("SCANNER_SUFFIXES", "Opacity", ("_opacity", "_alpha", "_mask", "_transparency")),
        "emissive": get_csv("SCANNER_SUFFIXES", "Emissive", ("_g", "_e", "_emissive", "_emission", "_emit", "_glow")),
        "rmaos": get_csv("SCANNER_SUFFIXES", "RMAOS", ("_rmaos", "_orm")),
        "specular": get_csv("SCANNER_SUFFIXES", "Specular", ("_s", "_spec", "_specular")),
        "backlight": get_csv("SCANNER_SUFFIXES", "Backlight", ("_b", "_backlight")),
        "detail": get_csv("SCANNER_SUFFIXES", "Detail", ("_detail", "_dtl")),
        "noise": get_csv("SCANNER_SUFFIXES", "Noise", ("_noise",)),
        "environment": get_csv("SCANNER_SUFFIXES", "Environment", ("_env", "_envmask", "_environment", "_cubemap", "_cube")),
    }


def source_metalness_suffixes() -> tuple[str, ...]:
    return get_csv("SCANNER_SUFFIXES", "SourceMetalness", ("_m", "_em", "_metalness", "_metallic", "_metal"))


def scanner_extension_priority(profile: str) -> tuple[str, ...]:
    if profile == "source_export":
        return get_csv("SCANNER_PRIORITY", "SourceExportExtensions", (".png", ".tga", ".tif", ".tiff", ".exr", ".jpg", ".jpeg", ".dds"))
    return get_csv("SCANNER_PRIORITY", "ExistingModExtensions", (".dds", ".png", ".tga", ".tif", ".tiff", ".exr", ".jpg", ".jpeg"))


def height_defaults() -> dict[str, Any]:
    return {
        "contrast_factor": get_float("HEIGHT", "ContrastFactor", 0.5),
        "clamp_low": get_int("HEIGHT", "ClampLow", 60),
        "clamp_high": get_int("HEIGHT", "ClampHigh", 200),
        "blur_radius": get_float("HEIGHT", "BlurRadius", 4),
    }


def source_height_defaults() -> dict[str, Any]:
    return {
        "contrast_factor": get_float("HEIGHT", "SourceContrastFactor", 0.4),
        "clamp_low": get_int("HEIGHT", "SourceClampLow", 60),
        "clamp_high": get_int("HEIGHT", "SourceClampHigh", 200),
    }

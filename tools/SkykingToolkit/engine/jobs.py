from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LegacyModJob:
    source_root: Path
    output_root: Path
    mode: str = "complex"
    config_path: Path | None = None
    create_pbr_p: bool = True
    use_rmaos_alpha: bool = True
    use_metalness_map: bool = False
    update_nif_paths: bool = False


@dataclass(frozen=True)
class ComplexToPbrJob:
    source_root: Path
    output_root: Path
    create_pbr_p: bool = True
    use_rmaos_alpha: bool = True
    update_nif_paths: bool = False


@dataclass(frozen=True)
class PbrToComplexJob:
    source_root: Path
    output_root: Path
    create_parallax_height: bool = True
    update_nif_paths: bool = False


@dataclass(frozen=True)
class SourceTextureCompilerJob:
    source_root: Path
    output_root: Path
    config_path: Path | None = None
    flip_normal_green: bool = False
    create_parallax_height: bool = True
    mode: str = "pbr"


@dataclass(frozen=True)
class PbrJsonJob:
    mod_root: Path
    json_name: str
    config_path: Path | None = None

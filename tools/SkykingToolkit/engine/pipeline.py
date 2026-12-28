from __future__ import annotations

"""Public Skyking engine pipeline API.

The GUI and tool entry points should continue importing from this module.
Actual workflow implementations live in engine.workflows.* so each independent
Skyking tool has a clear backend module while preserving one stable public API.
"""

from .workflows.legacy_mod import process_legacy_texture_set, run_legacy_mod_converter
from .workflows.format_converter import (
    process_complex_to_pbr_set,
    process_pbr_to_complex_set,
    run_complex_to_pbr_converter,
    run_pbr_to_complex_converter,
)
from .workflows.source_texture import run_source_texture_compiler
from .workflows.pbr_json import run_pbr_json_generator

__all__ = [
    "process_legacy_texture_set",
    "run_legacy_mod_converter",
    "process_complex_to_pbr_set",
    "process_pbr_to_complex_set",
    "run_complex_to_pbr_converter",
    "run_pbr_to_complex_converter",
    "run_source_texture_compiler",
    "run_pbr_json_generator",
]

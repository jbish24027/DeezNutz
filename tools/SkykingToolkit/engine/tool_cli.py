from __future__ import annotations

"""Command-line entry points for Skyking Toolkit tools.

The GUI still launches the same tool scripts, but those scripts should stay
thin.  Argument parsing, runtime checks, job creation, and user-facing console
messages live here so the tools/ package remains a lightweight front end over
the shared engine workflows.
"""

import sys
from pathlib import Path

from .errors import fail
from .jobs import (
    ComplexToPbrJob,
    LegacyModJob,
    PbrJsonJob,
    PbrToComplexJob,
    SourceTextureCompilerJob,
)
from .material_json import output_path_for, standalone_diffuses_requiring_manual_json
from .pipeline import (
    run_complex_to_pbr_converter,
    run_legacy_mod_converter,
    run_pbr_json_generator,
    run_pbr_to_complex_converter,
    run_source_texture_compiler,
)
from .runtime import check_runtime
from .workflows.legacy_mod import normalize_legacy_mode


def _bool_arg(index: int, default: bool) -> bool:
    return sys.argv[index] == "1" if len(sys.argv) > index else default


def _resolved_arg(index: int) -> Path:
    return Path(sys.argv[index]).resolve()


def _normalize_config_path(config_path: Path | str | None, default_config_path: Path | None) -> Path | None:
    return Path(config_path) if config_path is not None else default_config_path


def _print_legacy_usage() -> None:
    print()
    print("Skyking Legacy Mod Converter")
    print("Usage:")
    print("  python generate_parallax.py <source_folder> <output_folder> <complex|pbr> <create_parallax_height 0|1> <use_rmaos_alpha 0|1> <use_metalness_map 0|1> <update_nif_paths 0|1>")
    print()


def legacy_mod_converter_main(default_config_path: Path | None, config_path: Path | str | None = None) -> None:
    config_path = _normalize_config_path(config_path, default_config_path)

    if len(sys.argv) < 7:
        _print_legacy_usage()
        fail("Missing required arguments, including the Insert Metalness Map setting.")

    check_runtime(needs_magick=True, needs_texconv=True)

    src = _resolved_arg(1)
    out = _resolved_arg(2)
    mode = normalize_legacy_mode(sys.argv[3])

    create_pbr_p = _bool_arg(4, True)
    use_rmaos_alpha = _bool_arg(5, True)
    use_metalness_map = _bool_arg(6, False)
    update_nif_paths = _bool_arg(7, False)


    print()
    print("=== Skyking Legacy Mod Converter ===", flush=True)
    print(f"Source: {src}", flush=True)
    print(f"Output: {out}", flush=True)
    print(f"Mode: {mode}", flush=True)
    print(f"Create Parallax Height Map: {create_pbr_p}", flush=True)
    print(f"Use RMAOS Alpha: {use_rmaos_alpha}", flush=True)
    print(f"Use Metalness Map: {use_metalness_map}", flush=True)
    print(f"Update NIF Texture Paths: {update_nif_paths}", flush=True)
    print("Config: Config.txt", flush=True)
    print()

    count = run_legacy_mod_converter(LegacyModJob(
        source_root=src,
        output_root=out,
        mode=mode,
        config_path=config_path,
        create_pbr_p=create_pbr_p,
        use_rmaos_alpha=use_rmaos_alpha,
        use_metalness_map=use_metalness_map,
        update_nif_paths=update_nif_paths,
    ))

    print()
    print(f"done - processed {count} texture sets", flush=True)


def _print_source_compiler_usage() -> None:
    print()
    print("Skyking Source Texture Compiler")
    print("Usage:")
    print("  python build_pbr.py <source_folder> <output_folder> <flip_green_y/n> [pbr|complex|both] [create_height 0|1]")
    print()


def source_texture_compiler_main(default_config_path: Path | None, config_path: Path | str | None = None) -> None:
    config_path = _normalize_config_path(config_path, default_config_path)

    if len(sys.argv) < 4:
        _print_source_compiler_usage()
        fail("Missing arguments.")

    check_runtime(needs_magick=True, needs_texconv=True)

    src = _resolved_arg(1)
    out = _resolved_arg(2)
    flip = sys.argv[3].lower().strip() == "y"
    mode = sys.argv[4].lower().strip() if len(sys.argv) > 4 else "pbr"
    if mode not in {"pbr", "complex", "both"}:
        fail(f"Unknown source compiler mode: {mode}")

    print()
    print("=== Skyking Source Texture Compiler ===")
    print(f"Source: {src}")
    print(f"Output: {out}")
    print(f"Flip normal green channel: {'Yes' if flip else 'No'}")
    print(f"Mode: {mode}")

    count = run_source_texture_compiler(SourceTextureCompilerJob(
        source_root=src,
        output_root=out,
        config_path=config_path,
        flip_normal_green=flip,
        create_parallax_height=_bool_arg(5, True),
        mode=mode,
    ))

    print()
    print(f"done - processed {count} texture sets", flush=True)


def _print_complex_to_pbr_usage() -> None:
    print("Skyking Complex Parallax to PBR")
    print("Usage:")
    print("  python convert.py <source_folder> <output_folder>")


def complex_to_pbr_main(config_path: Path | str | None = None) -> None:
    if len(sys.argv) < 3:
        _print_complex_to_pbr_usage()
        fail("Missing arguments.")

    check_runtime(needs_magick=True, needs_texconv=True)

    src = _resolved_arg(1)
    out = _resolved_arg(2)
    create_pbr_p = _bool_arg(3, True)
    use_rmaos_alpha = _bool_arg(4, True)
    update_nif_paths = _bool_arg(5, False)

    print()
    print("=== Skyking Complex Parallax to PBR ===")
    print(f"Source: {src}")
    print(f"Output: {out}")
    print()

    count = run_complex_to_pbr_converter(ComplexToPbrJob(
        source_root=src,
        output_root=out,
        create_pbr_p=create_pbr_p,
        use_rmaos_alpha=use_rmaos_alpha,
        update_nif_paths=update_nif_paths,
    ))

    print()
    print(f"done - processed {count} texture sets")


def pbr_to_complex_main(config_path: Path | str | None = None) -> None:
    if len(sys.argv) < 3:
        print("Skyking PBR to Complex Parallax")
        print("Usage: python convert_pbr_to_complex.py <source_folder> <output_folder>")
        fail("Missing arguments.")

    check_runtime(needs_magick=True, needs_texconv=True)
    src = _resolved_arg(1)
    out = _resolved_arg(2)

    print()
    print("=== Skyking PBR to Complex Parallax ===")
    print(f"Source: {src}")
    print(f"Output: {out}")
    print()

    create_parallax_height = _bool_arg(3, True)
    update_nif_paths = _bool_arg(5, False)

    count = run_pbr_to_complex_converter(PbrToComplexJob(
        source_root=src,
        output_root=out,
        create_parallax_height=create_parallax_height,
        update_nif_paths=update_nif_paths,
    ))

    print()
    print(f"done - processed {count} texture sets")


def _print_pbr_json_usage() -> None:
    print()
    print("Skyking PBR JSON Generator")
    print("Usage:")
    print("  python generate.py <mod_folder> <json_name>")
    print()


def pbr_json_generator_main(default_config_path: Path | None, config_path: Path | str | None = None) -> None:
    config_path = _normalize_config_path(config_path, default_config_path)

    if len(sys.argv) < 3:
        _print_pbr_json_usage()
        fail("Missing arguments.")

    mod_root = _resolved_arg(1)
    json_name = sys.argv[2].strip()
    if not mod_root.exists():
        fail(f"Mod folder does not exist: {mod_root}")

    out_path = output_path_for(mod_root, json_name)

    print()
    print("=== Skyking PBR JSON Generator ===")
    print(f"Mod folder: {mod_root}")
    print(f"Output JSON: {out_path}")
    print("Config: Config.txt")
    print()

    _, count, skipped = run_pbr_json_generator(PbrJsonJob(
        mod_root=mod_root,
        json_name=json_name,
        config_path=config_path,
    ))

    if skipped:
        print()
        print(f"Skipped {len(skipped)} incomplete texture sets.", flush=True)
        for key, missing in sorted(skipped.items()):
            print(f"  skipped {key} - missing: {', '.join(missing)}", flush=True)

        manual_diffuses = standalone_diffuses_requiring_manual_json(mod_root, skipped)
        if manual_diffuses:
            print()
            print("--------------------------------------------------", flush=True)
            print("Standalone diffuse textures requiring manual JSON entry", flush=True)
            print("--------------------------------------------------", flush=True)
            print()
            for texture_path in manual_diffuses:
                print(texture_path, flush=True)
            print()
            print(
                f"{len(manual_diffuses)} texture(s) require manual JSON slot assignment.",
                flush=True,
            )

    print()
    print(f"done - wrote {count} texture sets", flush=True)

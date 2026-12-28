import os
from pathlib import Path


def find_toolkit_root(start_file: str | Path) -> Path:
    """Find the Skyking Toolkit root from any engine/tool file."""
    p = Path(start_file).resolve()
    for parent in [p.parent, *p.parents]:
        if (parent / "engine").exists() and ((parent / "tools").exists() or (parent / "apps").exists()):
            return parent
    return p.parents[1]


def find_runtime_dir(toolkit_root: Path) -> Path:
    """Resolve the runtime extracted by the GUI, with legacy-folder fallback."""
    override = os.environ.get("SKYKING_RUNTIME_DIR", "").strip()
    if override:
        return Path(override).expanduser().resolve()

    return toolkit_root / "runtime"


TOOLKIT_ROOT = find_toolkit_root(__file__)
RUNTIME_DIR = find_runtime_dir(TOOLKIT_ROOT)
TOOLS_DIR = TOOLKIT_ROOT / "tools"
APPS_DIR = TOOLKIT_ROOT / "apps"
ENGINE_DIR = TOOLKIT_ROOT / "engine"
PYTHON_EXE = RUNTIME_DIR / "python-embed" / "python.exe"
TEXCONV_EXE = RUNTIME_DIR / "texconv.exe"
MAGICK_EXE = RUNTIME_DIR / "magick.exe"


def require_file(path: Path, label: str) -> None:
    if not Path(path).exists():
        raise FileNotFoundError(f"Missing {label}: {path}")


def check_runtime(needs_magick: bool = False, needs_texconv: bool = True) -> None:
    if needs_texconv:
        require_file(TEXCONV_EXE, "texconv.exe")
    if needs_magick:
        require_file(MAGICK_EXE, "magick.exe")

from __future__ import annotations

from pathlib import Path


def tmp_dir(output_root: Path) -> Path:
    tmp = Path(output_root) / "_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    return tmp

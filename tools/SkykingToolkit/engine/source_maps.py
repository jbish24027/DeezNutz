from __future__ import annotations

import json
from pathlib import Path


def norm(value: str) -> str:
    return value.lower().replace("_", "").replace("-", "").replace(" ", "")


def load_aliases(config_path: Path) -> dict:
    with Path(config_path).open("r", encoding="utf-8") as f:
        return json.load(f)["aliases"]


def group_source_files(files: list[Path]) -> dict[str, list[Path]]:
    grouped: dict[str, list[Path]] = {}
    for f in files:
        base_name = f.stem.split("_")[0]
        grouped.setdefault(base_name, []).append(f)
    return grouped


def match_source_maps(files: list[Path], aliases: dict) -> dict[str, Path]:
    result: dict[str, Path] = {}
    for f in files:
        n = norm(f.stem)
        for key, vals in aliases.items():
            if key in result:
                continue
            if any(norm(v) in n for v in vals):
                result[key] = f
    return result

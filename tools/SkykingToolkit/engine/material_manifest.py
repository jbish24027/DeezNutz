"""Verified material outputs shared by converter and JSON writer."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from .material_graph import norm
from .paths import pbr_relative_dir

MANIFEST = "skyking_material_manifest.json"


def relative(root, path):
    return str(path.relative_to(root)).replace("/", "\\")


def save(root, materials, *, complete=True):
    target = Path(root) / MANIFEST
    target.write_text(json.dumps({"version": 1, "complete": complete, "materials": materials}, indent=2, ensure_ascii=False), encoding="utf-8")
    return target


def load(root):
    path = Path(root) / MANIFEST
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or not isinstance(data.get("materials"), dict):
        raise ValueError("Unsupported material manifest")
    return data["materials"]


def deduplicate(root, materials):
    """Deduplicate byte-identical maps without deleting still-referenced paths.

    Resolve all records first, then remove only paths no record references.
    """
    root = Path(root)
    seen = {}
    original_paths = set()
    for diffuse, record in sorted(materials.items()):
        for slot in ("slot2", "slot4", "slot6"):
            name = record.get(slot)
            if not name:
                continue
            path = root / Path(name.replace("\\", "/"))
            if not path.is_file():
                raise FileNotFoundError(f"{diffuse}: {slot}: {name}")
            original_paths.add(path)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            key = (slot, digest)
            if key in seen:
                record[slot] = seen[key]
            else:
                seen[key] = name

    referenced_paths = {
        root / Path(name.replace("\\", "/"))
        for record in materials.values()
        for name in record.values()
        if isinstance(name, str) and name and name.startswith("textures\\")
    }
    for path in original_paths - referenced_paths:
        path.unlink()
    return materials


def validate(root, materials):
    root = Path(root)
    errors = []
    for diffuse, record in materials.items():
        for slot in ("diffuse", "slot2", "slot4", "slot6"):
            name = record.get(slot)
            if name and not (root / Path(name.replace("\\", "/"))).is_file():
                errors.append(f"{diffuse}: missing {slot}: {name}")
    return errors

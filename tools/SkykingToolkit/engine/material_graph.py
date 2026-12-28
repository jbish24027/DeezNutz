"""Shared, lossless NIF material inventory. No filename-based relationship guesses."""
from __future__ import annotations
import unicodedata
from collections import defaultdict
from pathlib import Path
from .nif_paths import nif_diffuse_normal_pairs


def norm(value):
    s = unicodedata.normalize("NFC", str(value)).replace("/", "\\").casefold().lstrip("\\")
    if s.startswith("textures\\pbr\\"):
        s = s[13:]
    elif s.startswith("textures\\"):
        s = s[9:]
    return s


def scan_material_graph(root):
    root = Path(root)
    groups = defaultdict(lambda: defaultdict(list))
    errors = []
    nifs = 0
    for nif in sorted(root.rglob("*")):
        if not nif.is_file() or nif.suffix.lower() != ".nif":
            continue
        nifs += 1
        try:
            for d, n in set((norm(d), norm(n)) for d, n in nif_diffuse_normal_pairs(nif)):
                groups[d][n].append(str(nif.relative_to(root)))
        except Exception as exc:
            errors.append((str(nif.relative_to(root)), str(exc)))
    return {d: dict(normals) for d, normals in groups.items()}, {"nifs": nifs, "pairs": sum(len(v) for v in groups.values()), "errors": errors}


def texture_inventory(root):
    root = Path(root)
    return {norm(p.relative_to(root)): p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in (".dds", ".png", ".tga", ".tif", ".tiff", ".bmp")}


def normal_companion(normal, inventory, root):
    name = normal.stem
    for suffix in ("_normal", "_norm", "_nrm", "_n"):
        if name.lower().endswith(suffix):
            base = name[:-len(suffix)]
            for extension in (normal.suffix, ".dds", ".png", ".tga"):
                candidate = normal.parent / (base + "_m" + extension)
                found = inventory.get(norm(candidate.relative_to(root)))
                if found is not None:
                    return found
            return None
    return None

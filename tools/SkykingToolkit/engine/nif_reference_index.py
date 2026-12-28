"""Read-only vanilla NIF -> texture reverse lookup. Never drives conversion decisions."""
import csv
from collections import defaultdict
from pathlib import Path

_DATA = Path(__file__).resolve().parent / 'reference_data' / 'Skyking_NIF_Texture_Relationships_RAW.tsv'
_CACHE = None

def _normalize(path):
    path = str(path).strip().replace('/', '\\').casefold().lstrip('\\')
    if path.startswith('textures\\'):
        path = path[len('textures\\'):]
    return path

def mesh_references(texture_path):
    """Return sorted unique mesh paths referencing a texture, for inspection only."""
    global _CACHE
    if _CACHE is None:
        index = defaultdict(set)
        if _DATA.is_file():
            with _DATA.open('r', encoding='utf-8-sig', errors='replace', newline='') as f:
                for row in csv.DictReader(f, delimiter='\t'):
                    mesh = (row.get('Mesh') or '').strip().replace('/', '\\')
                    archive = (row.get('Archive') or '').strip().replace('/', '\\')
                    if not mesh.lower().endswith('.nif'):
                        continue
                    full_mesh = mesh if mesh.lower().startswith('meshes\\') else (archive.rstrip('\\') + '\\' + mesh if archive else mesh)
                    for col in ('Diffuse', 'Normal'):
                        texture = _normalize(row.get(col) or '')
                        if texture.lower().endswith('.dds'):
                            index[texture].add(full_mesh)
        _CACHE = {key: tuple(sorted(values, key=str.casefold)) for key, values in index.items()}
    return _CACHE.get(_normalize(texture_path), ())

import unicodedata
"""Resolve source material paths from NIF references and available source assets.

Missing references are reported separately from conflicts among usable assets.
No mod-specific names or directory exceptions.
"""
from pathlib import Path
from .material_graph import scan_material_graph, texture_inventory, normal_companion


def _key(value):
    s = unicodedata.normalize('NFC', str(value)).replace('/', chr(92)).casefold().lstrip(chr(92))
    prefix = 'textures' + chr(92)
    if s.startswith(prefix + 'pbr' + chr(92)):
        return s[len(prefix + 'pbr' + chr(92)):]
    if s.startswith(prefix):
        return s[len(prefix):]
    return s


def resolve_complex_materials(root: Path, sets: dict):
    root = Path(root).resolve()
    graph, graph_stats = scan_material_graph(root)
    inventory = texture_inventory(root)
    stats = {'nifs': graph_stats['nifs'], 'pairs': graph_stats['pairs'],
             'conflicts': 0, 'errors': len(graph_stats['errors']), 'missing_references': 0}
    by_diffuse = {}
    for parts in sets.values():
        d = parts.get('albedo')
        if d:
            by_diffuse[_key(d.relative_to(root))] = parts
    unresolved = [(path, 'NIF read failed: ' + err) for path, err in graph_stats['errors']]
    assigned = 0
    for diffuse_key, references in graph.items():
        parts = by_diffuse.get(diffuse_key)
        if parts is None:
            continue
        valid = {}
        missing = []
        for normal_key in references:
            normal = inventory.get(normal_key)
            if normal is None:
                missing.append(normal_key)
                continue
            material = normal_companion(normal, inventory, root)
            if material is None:
                missing.append(normal_key + ' (_m unavailable)')
                continue
            valid[normal_key] = (normal, material)
        stats['missing_references'] += len(missing)
        for item in missing:
            print(f'WARNING NIF source reference unavailable: {diffuse_key} -> {item}', flush=True)
        if len(valid) == 1:
            parts['normal'], parts['complex_m'] = next(iter(valid.values()))
            assigned += 1
        elif len(valid) > 1:
            stats['conflicts'] += 1
            unresolved.append((diffuse_key, 'Multiple available source normals for distinct NIF bindings: ' + ', '.join(sorted(valid))))
            parts.pop('normal', None)
            parts.pop('complex_m', None)
        else:
            unresolved.append((diffuse_key, 'No available source normal + material pair from NIF references'))
            parts.pop('normal', None)
            parts.pop('complex_m', None)
    return sets, unresolved, stats, assigned

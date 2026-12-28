"""Evidence-based preflight for existing-mod Complex Parallax -> PBR.

Gather *all* NIF and TSV diffuse/normal relationships before selecting a
material. A shared normal's corresponding _m is a valid CP material input.
No texture output is written here.
"""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from .material_graph import norm, scan_material_graph
from .material_json import TEXTURE_LOOKUP_DIR
from .naming import output_name
from .paths import pbr_relative_dir

EXTS = {'.dds', '.png', '.tga', '.tif', '.tiff', '.bmp'}


@dataclass
class ConversionPlan:
    sets: dict
    operations: list
    issues: list
    statistics: dict
    blocked: bool


def _asset_key(path: Path, root: Path) -> str:
    rel = path.relative_to(root)
    bits = [x.casefold() for x in rel.parts]
    if 'textures' in bits:
        return norm(Path(*rel.parts[bits.index('textures') + 1:]))
    return norm(rel)


def _inventory_by_game_path(root: Path):
    matches = defaultdict(list)
    for p in sorted(root.rglob('*')):
        if p.is_file() and p.suffix.casefold() in EXTS:
            matches[_asset_key(p, root)].append(p)
    return dict(matches)


def _component(path: Path, root: Path):
    parts = [x.casefold() for x in path.relative_to(root).parts]
    return tuple(parts[:parts.index('textures')]) if 'textures' in parts else ()


def _lookup_available(key: str, diffuse: Path, root: Path, assets: dict):
    options = assets.get(norm(key), [])
    if not options:
        return None, None
    same = [p for p in options if _component(p, root) == _component(diffuse, root)]
    if len(same) == 1:
        return same[0], None
    if len(same) > 1:
        return None, f'ambiguous same-component assets: {len(same)}'
    if len(options) == 1:
        return options[0], None
    return None, f'ambiguous cross-component assets: {len(options)}'


def _read_evidence(folder: Path):
    """Retain all records, including disagreement, rather than last-row-wins."""
    relationships = defaultdict(list)
    stats = {'files': 0, 'rows': 0, 'mappings': 0}
    for source in sorted(folder.glob('*.tsv'), key=lambda p: p.name.casefold()):
        try:
            with source.open('r', encoding='utf-8-sig', newline='') as stream:
                reader = csv.DictReader(stream, delimiter='\t')
                if not reader.fieldnames or not {'Diffuse', 'Normal'}.issubset(reader.fieldnames):
                    continue
                stats['files'] += 1
                for row in reader:
                    d, n = norm(row.get('Diffuse', '').strip()), norm(row.get('Normal', '').strip())
                    if not d or not n or not d.endswith(tuple(EXTS)) or not n.endswith(tuple(EXTS)):
                        continue
                    try:
                        weight = max(1, int(row.get('NIFReferences', 1) or 1))
                    except ValueError:
                        weight = 1
                    relationships[d].append((n, source.name, weight))
                    stats['rows'] += 1
        except (OSError, csv.Error):
            continue
    stats['mappings'] = len(relationships)
    return relationships, stats


def _material_for_normal(normal: Path, root: Path, diffuse: Path, assets: dict):
    stem = normal.stem
    for suffix in ('_normal', '_norm', '_nrm', '_n'):
        if stem.casefold().endswith(suffix):
            stem = stem[:-len(suffix)]
            break
    else:
        return None, None
    for ext in (normal.suffix, '.dds', '.png', '.tga'):
        key = _asset_key(normal.with_name(stem + '_m' + ext), root)
        found, problem = _lookup_available(key, diffuse, root, assets)
        if found or problem:
            return found, problem
    return None, None


def build_complex_to_pbr_plan(root: Path, sets: dict, *, create_height: bool = True) -> ConversionPlan:
    root = Path(root).resolve()
    graph, graph_stats = scan_material_graph(root)
    evidence, db_stats = _read_evidence(TEXTURE_LOOKUP_DIR)
    assets = _inventory_by_game_path(root)
    issues, operations, sources = [], [], Counter()

    for _, parts in sorted(sets.items()):
        diffuse = parts.get('albedo')
        if not diffuse:
            continue
        dkey = _asset_key(diffuse, root)
        # Gather all available evidence, including records with missing files.
        candidates = defaultdict(lambda: {'nif': 0, 'nif_map': 0, 'txst': 0, 'alternate': 0, 'files': None, 'material': None, 'problems': []})
        for nkey, nif_paths in graph.get(dkey, {}).items():
            candidates[nkey]['nif'] += len(nif_paths)
        for nkey, source, weight in evidence.get(dkey, []):
            category = ('nif_map' if 'NIF_Texture_Map' in source else
                        'txst' if 'TextureSet_Master' in source else 'alternate')
            candidates[nkey][category] += weight
        for nkey, item in candidates.items():
            npath, problem = _lookup_available(nkey, diffuse, root, assets)
            item['files'] = npath
            if problem:
                item['problems'].append(problem)
            if npath:
                item['material'], mproblem = _material_for_normal(npath, root, diffuse, assets)
                if mproblem:
                    item['problems'].append(mproblem)

        # Source NIFs are most authoritative; NIF-derived TSV then TXST then
        # alternate records. Within a tier, a clear reference majority wins.
        # Ties with distinct viable CP material sets are genuine conflicts.
        ranked = []
        for nkey, item in candidates.items():
            tier = next((i for i, label in enumerate(('nif', 'nif_map', 'txst', 'alternate'))
                         if item[label]), 4)
            score = item[('nif', 'nif_map', 'txst', 'alternate')[tier]] if tier < 4 else 0
            ranked.append((tier, -score, nkey, item))
        ranked.sort()
        viable = [entry for entry in ranked if entry[3]['files'] is not None and entry[3]['material'] is not None]
        selected = viable[0] if viable else None
        conflict = bool(selected and len(viable) > 1 and viable[1][:2] == selected[:2]
                        and viable[1][2] != selected[2])
        origin = 'filename'
        if selected and not conflict:
            _, _, nkey, item = selected
            parts['normal'] = item['files']
            parts['complex_m'] = item['material']
            origin = ('mod NIF' if item['nif'] else 'TSV database')
            if len(viable) > 1:
                other = ', '.join(entry[2] for entry in viable[1:])
                issues.append(('WARNING', str(diffuse.relative_to(root)),
                               f'Additional viable normal references: {other}; selected {nkey} by source priority/reference count'))
        elif conflict:
            parts.pop('normal', None)
            parts.pop('complex_m', None)
            origin = 'conflicting relationships'
            issues.append(('ERROR', str(diffuse.relative_to(root)),
                           'Equally ranked, incompatible CP relationships: ' + ', '.join(e[2] for e in viable if e[:2] == selected[:2])))
        elif ranked:
            # Never replace a locally complete filename set with an unusable
            # database record. Report missing DB assets, but retain fallback.
            origin = 'filename'
            for _, _, nkey, item in ranked:
                if item['problems']:
                    issues.append(('WARNING', str(diffuse.relative_to(root)),
                                   f'Database/NIF normal {nkey}: {"; ".join(item["problems"])}'))

        has_n = bool(parts.get('normal'))
        has_m = bool(parts.get('complex_m'))
        if conflict:
            action = 'BLOCKED'
        elif has_n and has_m:
            action = 'CONVERT'
        elif has_m:
            action = 'BLOCKED'
            issues.append(('ERROR', str(diffuse.relative_to(root)), 'CP material present but no resolvable normal'))
        else:
            # A _p alone is not proof of Complex Parallax. The texture may
            # intentionally be legacy (e.g. mine ore) or unreferenced.
            action = 'PRESERVE'
        sources[origin] += 1
        operations.append({'action': action, 'source': str(diffuse.relative_to(root)), 'parts': parts,
                           'resolution': origin,
                           'normal': str(parts['normal'].relative_to(root)) if has_n else None,
                           'material': str(parts['complex_m'].relative_to(root)) if has_m else None,
                           'output': str(pbr_relative_dir(diffuse.parent.relative_to(root)) / output_name(diffuse))})

    for path, err in graph_stats['errors']:
        issues.append(('ERROR', path, 'NIF read failed: ' + err))
    stats = {'nifs': graph_stats['nifs'], 'nif_pairs': graph_stats['pairs'], 'nif_errors': len(graph_stats['errors']),
             'db_files': db_stats['files'], 'db_rows': db_stats['rows'], 'db_mappings': db_stats['mappings'],
             'textures': sum(map(len, assets.values())), 'sets': len(operations),
             'convert': sum(o['action'] == 'CONVERT' for o in operations),
             'preserve': sum(o['action'] == 'PRESERVE' for o in operations),
             'blocked': sum(o['action'] == 'BLOCKED' for o in operations), 'sources': dict(sources)}
    return ConversionPlan(sets, operations, issues, stats, any(level == 'ERROR' for level, _, _ in issues))


def print_plan(plan: ConversionPlan):
    s = plan.statistics
    print('\n========== SKYKING PREFLIGHT / CONVERSION PLAN ==========', flush=True)
    print(f"NIFs: {s['nifs']} | relationships: {s['nif_pairs']} | read errors: {s['nif_errors']}", flush=True)
    print(f"TSV tables: {s['db_files']} | rows: {s['db_rows']} | mappings: {s['db_mappings']}", flush=True)
    print(f"Source textures: {s['textures']} | diffuse sets: {s['sets']}", flush=True)
    print(f"Convert: {s['convert']} | preserve: {s['preserve']} | blocked: {s['blocked']}", flush=True)
    print('Resolution sources: ' + ', '.join(f'{k}={v}' for k, v in sorted(s['sources'].items())), flush=True)
    print('--- PLANNED OPERATIONS ---', flush=True)
    for idx, op in enumerate(plan.operations, 1):
        print(f"[{idx:04}/{s['sets']:04}] {op['action']} {op['source']} | via {op['resolution']}"
              + (f" | normal={op['normal']}" if op['normal'] else '')
              + (f" | material={op['material']}" if op['material'] else '')
              + f" | output={op['output']}", flush=True)
    # Informational only: vanilla mesh references do not affect material selection.
    from .nif_reference_index import mesh_references
    for op in plan.operations:
        if op['action'] == 'PRESERVE':
            refs = mesh_references(op['source'])
            if refs:
                print(f"REFERENCE ONLY: {op['source']} appears in {len(refs)} vanilla mesh(es); not used for conversion or JSON selection", flush=True)
    print('--- PREFLIGHT DIAGNOSTICS ---', flush=True)
    for level, path, reason in plan.issues:
        print(f'{level} {path}: {reason}', flush=True)
    print('PREFLIGHT STATUS: ' + ('BLOCKED' if plan.blocked else 'READY'), flush=True)
    print('========================================================\n', flush=True)

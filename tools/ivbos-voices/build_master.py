"""Master table of every IVBOS narrator book: topic prefix, xwm path, source plugin + FormID, text, active or not.
Usage: python -I build_master.py <tool dir> <plugins.txt>
Writes master.tsv (one row per book) to the tool dir."""
import os, re, sys, csv

d, plugins_txt = sys.argv[1], sys.argv[2]
active = set()
for l in open(plugins_txt, encoding='utf-8', errors='replace'):
    l = l.strip()
    if l.startswith('*'):
        active.add(l[1:].lower())
active |= {'skyrim.esm', 'update.esm', 'dawnguard.esm', 'hearthfires.esm', 'dragonborn.esm'}

ini = {}  # xwm stem -> list of (plugin, formid, ini file)
for f in os.listdir(os.path.join(d, 'ini')):
    for l in open(os.path.join(d, 'ini', f), encoding='utf-8-sig', errors='replace'):
        m = re.match(r'\s*(0x[0-9A-Fa-f]+)~([^|]+)\|(.+?)\s*$', l)
        if m:
            stem = os.path.splitext(os.path.basename(m.group(3).replace('\\', '/')))[0].lower()
            ini.setdefault(stem, []).append((m.group(2).strip(), m.group(1), f))

ALIAS = {'LangleysJournalvV2PART2': 'LangleysJournalVol2PART2', 'fragmentonArteum': 'fragmentonartaeum'}  # topic typos vs ini
rows = []
for f in sorted(os.listdir(os.path.join(d, 'topic-files'))):
    if 'Beyond Reach' in f:
        continue
    books = {}
    for l in open(os.path.join(d, 'topic-files', f), encoding='utf-8-sig', errors='replace'):
        if '|' not in l:
            continue
        p, t = l.rstrip('\n').split('|', 1)
        p = ALIAS.get(p, p)
        # PARTn is a 10k-character generation split to merge, unless the ini voices each part as its own book
        base = p if p.lower() in ini else re.sub(r'(?i)part\d+$', '', p)
        books.setdefault(base, []).append((p, t))
    for base, parts in books.items():
        parts.sort()
        text = ' ---- '.join(t for _, t in parts)
        hits = ini.get(base.lower(), [])
        plugs = sorted({h[0] for h in hits})
        act = any(p.lower() in active for p in plugs)
        segs = [s.strip() for s in re.split(r'\s*-{3,}\s*', text) if s.strip()]
        rows.append(dict(book=base, topic=f.replace('IVBOS Topic File ', '').replace('.txt', ''),
                         xwm='sound\\fx\\voicedbooksofskyrim\\%s.xwm' % base.lower(),
                         plugins=';'.join(plugs), formids=';'.join(sorted({h[1] for h in hits})),
                         active='yes' if act else ('no-ini' if not hits else 'no'),
                         chars=len(text), first=segs[0][:120] if segs else '', last=segs[-1][-120:] if segs else ''))
with open(os.path.join(d, 'master.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter='\t')
    w.writeheader()
    w.writerows(rows)
from collections import Counter
print('books', len(rows), 'chars', sum(r['chars'] for r in rows))
print(Counter(r['active'] for r in rows))
print('inactive plugins:', Counter(r['plugins'] for r in rows if r['active'] != 'yes').most_common(30))

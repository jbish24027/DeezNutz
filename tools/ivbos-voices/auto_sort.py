"""First-pass sort of master.tsv: who should voice each active book.
Writes sort.tsv (book, rule, writer guess) and review.tsv (books that need a human/AI read).
Usage: python -I auto_sort.py <tool dir>"""
import os, re, sys, csv
from collections import Counter

d = sys.argv[1]
rows = [r for r in csv.DictReader(open(os.path.join(d, 'master.tsv'), encoding='utf-8'), delimiter='\t') if r['active'] == 'yes']
KAI_PLUGS = {'kaidan - immersive features.esp', '0kaidan.esp', 'bwb - kaidan 2 extra dialogue.esp', 'kaidan pre thalmor.esp'}
KAI_NOT = {'kai_ghoststories1', 'kai_ghoststories3', 'kaibsgfragmentsrecipe', 'kai_poealone', 'kai_kagoutimatinghabits',
           'kai_byron01', 'kai_byron02', 'kai_byron03', 'kai_byron04', 'kai_lustyv3', 'kaicompnote', 'kaicompjournal',
           'kaidancompanionsdrawing'}
out, review = [], []
for r in rows:
    b, plugs, first, last = r['book'], r['plugins'].lower().split(';'), r['first'], r['last']
    key = b.lower()
    if 'spelltome' in key or re.match(r'(?i)spell tome', first):
        out.append((b, 'spelltome', 'Eleonora'))
    elif set(plugs) & KAI_PLUGS and key.startswith(('kai', 'kpt_')):
        out.append((b, 'kaidan-own' if key not in KAI_NOT else 'kaidan-carried', 'Kaidan' if key not in KAI_NOT else 'Eleonora'))
    elif r['topic'] == 'Skyrim DLCs' and re.search(r'(?i)(^|----\s*)(by|written by|compiled by|translated by)\s', first + ' ---- ' + r['first'][:0]) is None \
            and int(r['chars']) > 6000:
        out.append((b, 'long-book', 'Eleonora'))
    else:
        review.append(r)
        out.append((b, 'review', ''))
with open(os.path.join(d, 'sort.tsv'), 'w', encoding='utf-8') as fh:
    for o in out:
        fh.write('\t'.join(o) + '\n')
with open(os.path.join(d, 'review.tsv'), 'w', encoding='utf-8') as fh:
    for r in review:
        fh.write('%s\t%s\t%s\t%s | %s\n' % (r['book'], r['plugins'], r['chars'], r['first'][:90], r['last'][-70:]))
print(Counter(o[1] for o in out))
print('review by topic:', Counter(r['topic'] for r in review))

"""Join reference clips with their INFO text; print one line per clip for review and write refs_text.tsv.
Usage: python -I join_refs.py <tool dir>"""
import os, sys, json
d = sys.argv[1]
tx = {}
for i, l in enumerate(open(os.path.join(d, 'ref_texts.jsonl'), encoding='utf-8')):
    if i == 0:
        continue
    r = json.loads(l)
    fid, plug = r['formid'].split(':', 1)
    if 'fields' not in r:
        continue
    nums = [e.get('value') for e in r['fields'] if e['path'].endswith('ResponseNumber')]
    texts = [e.get('value') for e in r['fields'] if e['path'].endswith('Text')]
    for n, t in zip(nums, texts):
        tx[(fid.upper(), plug.lower(), str(n))] = t
out = open(os.path.join(d, 'refs_text.tsv'), 'w', encoding='utf-8')
for l in open(os.path.join(d, 'ref_candidates.tsv'), encoding='utf-8'):
    vt, rank, wav, src, plug, fid, resp, dur, rng, swing = l.rstrip('\n').split('\t')
    t = tx.get((fid.upper(), plug.lower(), resp))
    out.write('\t'.join([vt, rank, wav, plug, dur, rng, swing, t or '']) + '\n')
    print('%-20s %s %-18s %4s %-5s| %s' % (vt[:20], rank, plug[:18], dur, rng, (t or '??')[:110].encode('ascii', 'replace').decode()))

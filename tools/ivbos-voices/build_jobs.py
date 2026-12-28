r"""Build the full generation job list.
Usage: python -I build_jobs.py <tool dir>
Writes texts\<book>.txt (merged book text), voice_map.tsv (writer -> ref), and jobs_full.tsv
(prefix '@', text file, ref wav, ref text, out name) ordered Kaidan, other writers, Eleonora."""
import os, re, sys, csv
from collections import Counter, defaultdict

d = sys.argv[1]
ELEONORA = (r'C:\1. AUTHORIA\_staging\omnivoice-test-20261017\reference\eleonora-ref1 - And, it sounds to me like you need a.wav',
            "And, it sounds to me like you need a friend. You said you're an outcast, so it seems like a new face is the best thing for you.")

# writer -> voice type (from the NPC records; 3DNPCVoice is shared by many speakers so those writers stay Eleonora)
WRITER_VT = {
    'Aeri': 'femalenord', 'Delphine': 'femaleuniquedelphine', 'Calixto Corrium': 'maleoldkindly', 'Inigo': 'inigofollowervoice',
    'Lucien': 'jrlucienvoice', 'Astrid': 'femaleuniqueastrid', 'Xelzaz': 'bpufxelzazvoice', 'Grandma Elin': 'ax_elinvoice',
    'Aela': 'femalecommander', 'Godrod the Hammer': 'godrodvoice', 'Yngvar': 'malebrute', 'Aldi': 'aldivoice', 'Mugnor': 'mugnorvoice',
    'Bodan': 'bodanvoice', 'Viranya': 'viranyavoice', 'Lorne': 'lornevoice', 'Baroness Grenier': 'nobleparty2voice',
    'Roggstad': 'nobleparty1voice', 'Bettany': 'nobleparty3voice', 'Gorr': 'gorrvoice', 'Thrice-Bitten': 'thricebittenvoice',
    'Lajjan': 'lajjanvoice', 'Lilian': 'uniquelilian', 'Taranis': 'maleelfhaughty', 'Aredhel': 'maleelfhaughty',
    'Altano': 'maleeventonedaccented', 'Rahel': 'femaleeventoned', 'Sir Gregory': 'maleeventoned', 'Maram': 'malesoldier',
    'Yelem': 'maleoldkindly', 'Romion': 'maleeventonedaccented', 'Lalanoah': 'femaleyoungeager', "Ja'zel": 'malekhajiit',
}

# best clean reference per voice type (highest expressiveness rank with a readable transcript)
best = {}
for l in open(os.path.join(d, 'refs_text.tsv'), encoding='utf-8'):
    vt, rank, wav, plug, dur, rng, swing, text = l.rstrip('\n').split('\t')
    if not text or re.search(r'[()\[\]<>*]', text) or text.strip().startswith('...'):
        continue
    if vt not in best or int(rank) < int(best[vt][2]):
        best[vt] = (wav, text.strip(), rank)

# Kaidan per-note moods (take 2 refs), assigned from the note's own words
moods = {}
for l in open(os.path.join(d, 'kai_mood_refs', 'MOODS.tsv'), encoding='utf-8'):
    m, wav, text, src = l.rstrip('\n').split('\t')
    moods[m] = (wav, text)


def kai_mood(t):
    s = t.lower()
    if re.search(r'\bulfric\b|bastard|wanker|jealous|son of a bitch|i hate', s):
        return 'angry'
    if re.search(r'fuck|shit|idiot|burn this|pull it together|damn it|bloody hell|arse of me', s):
        return 'flustered'
    if re.search(r'daedra|prince|careful|worry|worried|danger|nightmare|afraid|scared', s):
        return 'worried'
    if re.search(r'marry|love you|my heart|kiss|my little dragon|beautiful', s):
        return 'tender'
    if re.search(r'thank|grateful|proud|glad|sorry about the loss', s):
        return 'grateful'
    if re.search(r'thane|seriously\?|honestly', s):
        return 'frustrated'
    return 'grateful'


master = {r['book']: r for r in csv.DictReader(open(os.path.join(d, 'master.tsv'), encoding='utf-8'), delimiter='\t')}
sort = {}
for l in open(os.path.join(d, 'sort.tsv'), encoding='utf-8'):
    b, rule, who = l.rstrip('\n').split('\t')
    sort[b] = (rule, who)
writers = {}
for l in open(os.path.join(d, 'writers.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    k, w = l.rstrip('\n').split('\t')
    writers[k] = w


def writer_of(book):
    for k, w in writers.items():
        if (k.endswith('*') and book.startswith(k[:-1])) or k == book:
            return w
    return None


# merged texts, same rules as build_master.py
ALIAS = {'LangleysJournalvV2PART2': 'LangleysJournalVol2PART2', 'fragmentonArteum': 'fragmentonartaeum'}
inis = set()
for f in os.listdir(os.path.join(d, 'ini')):
    for l in open(os.path.join(d, 'ini', f), encoding='utf-8-sig', errors='replace'):
        m = re.match(r'\s*0x[0-9A-Fa-f]+~[^|]+\|(.+?)\s*$', l)
        if m:
            inis.add(os.path.splitext(os.path.basename(m.group(1).replace('\\', '/')))[0].lower())
texts = defaultdict(list)
for f in sorted(os.listdir(os.path.join(d, 'topic-files'))):
    for l in open(os.path.join(d, 'topic-files', f), encoding='utf-8-sig', errors='replace'):
        if '|' not in l:
            continue
        p, t = l.rstrip('\n').split('|', 1)
        p = ALIAS.get(p, p)
        base = p if p.lower() in inis else re.sub(r'(?i)part\d+$', '', p)
        texts[base].append((p, t))
os.makedirs(os.path.join(d, 'texts'), exist_ok=True)

jobs, stats, vmap = [], Counter(), {}
for book, r in master.items():
    if r['active'] != 'yes':
        continue
    parts = sorted(texts[book])
    text = ' ---- '.join(t for _, t in parts)
    tf = os.path.join(d, 'texts', book.lower() + '.txt')
    open(tf, 'w', encoding='utf-8').write(text)
    rule, who = sort.get(book, ('review', ''))
    if rule == 'kaidan-own':
        mood = kai_mood(text)
        ref, rtext = moods[mood]
        voice, order = 'Kaidan (%s)' % mood, 0
    else:
        w = writer_of(book) if rule == 'review' else None
        vt = WRITER_VT.get(w)
        if vt and vt in best:
            ref, rtext = best[vt][0], best[vt][1]
            voice, order = w, 1
            vmap[w] = (vt, ref, rtext)
        else:
            ref, rtext = ELEONORA
            voice, order = 'Eleonora', 2
    stats[voice.split(' (')[0]] += int(r['chars'])
    jobs.append((order, book.lower(), '@', tf, ref, rtext, 'out/' + book.lower(), voice))
jobs.sort()
with open(os.path.join(d, 'jobs_full.tsv'), 'w', encoding='utf-8') as fh:
    for j in jobs:
        fh.write('\t'.join(j[2:7]) + '\n')
with open(os.path.join(d, 'jobs_full_voices.tsv'), 'w', encoding='utf-8') as fh:
    for j in jobs:
        fh.write('%s\t%s\n' % (j[1], j[7]))
with open(os.path.join(d, 'voice_map.tsv'), 'w', encoding='utf-8') as fh:
    for w, (vt, ref, rt) in sorted(vmap.items()):
        fh.write('\t'.join([w, vt, ref, rt]) + '\n')
print('jobs', len(jobs))
print('Kaidan moods:', Counter(j[7] for j in jobs if j[7].startswith('Kaidan')))
tot = sum(stats.values())
print('chars total %d; Kaidan %d; other writers %d; Eleonora %d' % (tot, stats['Kaidan'], tot - stats['Kaidan'] - stats['Eleonora'], stats['Eleonora']))
print('writers used:', len(vmap), sorted(vmap))
print('writers with no usable voice (-> Eleonora):', sorted(set(writers.values()) - set(vmap)))

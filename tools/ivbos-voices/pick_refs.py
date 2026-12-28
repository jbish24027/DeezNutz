"""Pick reference clips for each writer voice type. CPU only, low priority.
Usage: python pick_refs.py <tool dir> <ffmpeg>
Reads voice_assets.jsonl (houseCARL asset_status export), writes ref_candidates.tsv:
voicetype, rank, wav path, source fuz, plugin folder, INFO formid, response number, dur, pitch range, loudness swing."""
import os, sys, json, random, struct, subprocess, ctypes, re
import numpy as np, librosa
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
d, ffmpeg = sys.argv[1:3]
MODS = r'C:\1. AUTHORIA\mods'
out_dir = os.path.join(d, 'writer_refs'); os.makedirs(out_dir, exist_ok=True)
tmp = os.path.join(out_dir, '_tmp'); os.makedirs(tmp, exist_ok=True)

by_vt = {}
for i, l in enumerate(open(os.path.join(d, 'voice_assets.jsonl'), encoding='utf-8')):
    if i == 0:
        continue
    r = json.loads(l)
    if r.get('winner_kind') != 'loose' or not r.get('winner_mod'):
        continue
    parts = r['path'].replace('\\', '/').split('/')
    if len(parts) != 5:
        continue
    vt = parts[3].lower()
    by_vt.setdefault(vt, []).append((parts[2], parts[4], os.path.join(MODS, r['winner_mod'], *parts)))


# clips pulled out of BSAs into bsa_x (same sound/voice/<plugin>/<type>/ layout)
for root, _, fs in os.walk(os.path.join(d, 'bsa_x')):
    for f in fs:
        if f.lower().endswith('.fuz'):
            parts = os.path.relpath(os.path.join(root, f), os.path.join(d, 'bsa_x')).replace('\\', '/').split('/')
            if len(parts) == 5:
                by_vt.setdefault(parts[3].lower(), []).append((parts[2], parts[4], os.path.join(root, f)))
# never clone from AI-made lines (my OmniVoice banter, the OmniVoice town cries)
AI_PLUGINS = {'authoria - follower banter.esp', 'towncriers.esp'}
by_vt = {k: [f for f in v if f[0].lower() not in AI_PLUGINS] for k, v in by_vt.items()}
ONLY = set(a.lower() for a in sys.argv[3:])
if ONLY:
    by_vt = {k: v for k, v in by_vt.items() if k in ONLY}


def to_wav(fuz, wav, sr):
    b = open(fuz, 'rb').read()
    if b[:4] != b'FUZE':
        return False
    x = os.path.join(tmp, 'c.xwm')
    open(x, 'wb').write(b[12 + struct.unpack_from('<I', b, 8)[0]:])
    return subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', x, '-ac', '1', '-ar', str(sr), '-sample_fmt', 's16', wav]).returncode == 0


rows = []
for vt, files in sorted(by_vt.items()):
    # generic vanilla voice types: prefer the game's own recordings (Skyrim.esm / DLC folders)
    vanilla = [f for f in files if f[0].lower() in ('skyrim.esm', 'dawnguard.esm', 'dragonborn.esm')]
    pool = vanilla if len(vanilla) >= 30 else files
    random.seed(vt)
    random.shuffle(pool)
    good = []
    for plug, name, full in pool[:120]:
        w = os.path.join(tmp, 'm.wav')
        if not os.path.exists(full) or not to_wav(full, w, 16000):
            continue
        y, sr = librosa.load(w, sr=16000)
        dur = len(y) / sr
        if not 5.0 <= dur <= 11.0 or np.max(np.abs(y)) > 0.99:
            continue
        rms = librosa.feature.rms(y=y)[0]
        if np.mean(rms < 0.005) > 0.35:  # too much silence
            continue
        f0 = librosa.yin(y, fmin=60, fmax=400, sr=sr)
        v = f0[(f0 > 65) & (f0 < 390)]
        if len(v) < 20:
            continue
        st = 12 * np.log2(v / np.median(v))
        good.append((float(np.percentile(st, 90) - np.percentile(st, 10)),
                     float(np.std(20 * np.log10(rms[rms > 1e-4] + 1e-9))), dur, plug, name, full))
        if len(good) >= 12:
            break
    good.sort(key=lambda g: -(g[0] + 0.5 * g[1]))
    for rank, (rng, swing, dur, plug, name, full) in enumerate(good[:4]):
        m = re.search(r'_([0-9a-fA-F]{8})_(\d+)\.fuz$', name)
        if not m:
            continue
        wav = os.path.join(out_dir, '%s_%d.wav' % (vt, rank))
        to_wav(full, wav, 24000)
        rows.append([vt, str(rank), wav, full, plug, m.group(1)[2:].upper(), m.group(2), '%.1f' % dur, '%.1f' % rng, '%.1f' % swing])
    print(vt, 'files', len(files), 'kept', min(4, len(good)), flush=True)
with open(os.path.join(d, 'ref_candidates.tsv'), 'a' if ONLY else 'w', encoding='utf-8') as fh:
    for r in rows:
        fh.write('\t'.join(r) + '\n')

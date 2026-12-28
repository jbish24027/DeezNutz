"""Rank Kaidan clips by expressiveness (pitch range + loudness swing). CPU only, low priority.
Usage: python kai_expressive.py <voice dir> <out csv> <ffmpeg>"""
import os, sys, struct, subprocess, ctypes, csv
import numpy as np, librosa
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
src, outcsv, ffmpeg = sys.argv[1:4]
tmp = os.path.join(os.path.dirname(outcsv), '_tmp'); os.makedirs(tmp, exist_ok=True)
rows = []
for f in sorted(os.listdir(src)):
    if not f.lower().endswith('.fuz'): continue
    b = open(os.path.join(src, f), 'rb').read()
    if b[:4] != b'FUZE': continue
    x = os.path.join(tmp, 'c.xwm'); w = os.path.join(tmp, 'c.wav')
    open(x, 'wb').write(b[12 + struct.unpack_from('<I', b, 8)[0]:])
    if subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', x, '-ac', '1', '-ar', '16000', w]).returncode: continue
    y, sr = librosa.load(w, sr=16000)
    dur = len(y) / sr
    if not 4.0 <= dur <= 12.0 or np.max(np.abs(y)) > 0.99: continue
    f0 = librosa.yin(y, fmin=60, fmax=400, sr=sr)
    rms = librosa.feature.rms(y=y)[0]
    voiced = f0[(f0 > 65) & (f0 < 390)]
    if len(voiced) < 20: continue
    st = 12 * np.log2(voiced / np.median(voiced))
    rng = float(np.percentile(st, 95) - np.percentile(st, 5))
    swing = float(np.std(20 * np.log10(rms[rms > 1e-4] + 1e-9)))
    rows.append((f, round(dur, 1), round(rng, 1), round(swing, 1), round(float(np.median(voiced)), 0)))
rows.sort(key=lambda r: -(r[2] + r[3] * 0.5))
with open(outcsv, 'w', newline='') as fh:
    csv.writer(fh).writerows([('file', 'dur', 'pitch_range_st', 'loud_swing_db', 'median_hz')] + rows)
print(len(rows), 'clips ranked')

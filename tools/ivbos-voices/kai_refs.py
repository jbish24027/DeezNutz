"""Measure Kaidan voice clips (fuz) and keep the cleanest 6-10 s ones as wavs.
Usage: python -I kai_refs.py <voice dir> <out dir> <ffmpeg>"""
import os, sys, struct, subprocess, wave, array, random
src, out, ffmpeg = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
tmp = os.path.join(out, '_tmp'); os.makedirs(tmp, exist_ok=True)
def to_wav(p, w):
    b = open(p, 'rb').read()
    if p.lower().endswith('.fuz'):
        if b[:4] != b'FUZE': return None
        b = b[12 + struct.unpack_from('<I', b, 8)[0]:]
    x = os.path.join(tmp, 'c.xwm'); open(x, 'wb').write(b)
    r = subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', x, '-ac', '1', '-ar', '24000', '-sample_fmt', 's16', w], capture_output=True)
    if r.returncode: return None
    with wave.open(w) as f:
        rate, n = f.getframerate(), f.getnframes(); d = array.array('h', f.readframes(n))
    if not d: return None
    peak = max(abs(v) for v in d); fr = rate // 50; thr = max(150, peak * .03)
    loud = [max(abs(v) for v in d[i:i+fr]) > thr for i in range(0, len(d), fr)]
    gap = run = 0
    for v in loud:
        run = 0 if v else run + 1; gap = max(gap, run)
    return dict(dur=n / rate, peak=peak, gap=gap * .02)
files = [os.path.join(src, f) for f in os.listdir(src) if f.lower().endswith(('.fuz', '.xwm'))]
random.seed(7); random.shuffle(files)
good = []
for p in files[:400]:
    st = to_wav(p, os.path.join(tmp, 'm.wav'))
    if st and 6 <= st['dur'] <= 11 and st['peak'] < 32000 and st['gap'] < .6:
        good.append((p, st))
    if len(good) >= 8: break
for i, (p, st) in enumerate(good):
    to_wav(p, os.path.join(out, 'kai-ref%d.wav' % (i + 1)))
    print('kai-ref%d' % (i + 1), os.path.basename(p), '%.1fs' % st['dur'])

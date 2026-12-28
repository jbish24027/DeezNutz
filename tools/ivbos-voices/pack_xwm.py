r"""Convert finished book wavs to xwm at the IVBOS paths. CPU only, low priority, skips books already converted.
Usage: python -I pack_xwm.py <wav dir> <staging mod dir> <ffmpeg> <xWMAEncode>
Output: <staging mod dir>\sound\fx\voicedbooksofskyrim\<book>.xwm (44.1 kHz mono, as the IVBOS tutorial specifies)."""
import os, sys, subprocess, ctypes
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
wavs, mod, ffmpeg, xwma = sys.argv[1:5]
dst = os.path.join(mod, 'sound', 'fx', 'voicedbooksofskyrim')
os.makedirs(dst, exist_ok=True)
tmp = os.path.join(mod, '_tmp.wav')
done = fail = 0
for f in sorted(os.listdir(wavs)):
    if not f.endswith('.wav'):
        continue
    out = os.path.join(dst, f[:-4].lower() + '.xwm')
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(os.path.join(wavs, f)):
        continue
    r1 = subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-i', os.path.join(wavs, f), '-ac', '1', '-ar', '44100', '-sample_fmt', 's16', tmp])
    r2 = subprocess.run([xwma, tmp, out + '.part'], capture_output=True) if r1.returncode == 0 else None
    if r2 is None or r2.returncode or not os.path.exists(out + '.part'):
        fail += 1
        print('FAILED', f, flush=True)
        continue
    os.replace(out + '.part', out)
    done += 1
if os.path.exists(tmp):
    os.remove(tmp)
print('converted', done, 'failed', fail)

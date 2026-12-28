"""Voice whole IVBOS books/notes with OmniVoice, chunk by chunk, Whisper-checking each chunk.
Usage: python book_gen.py <jobs.tsv> <out dir> [max books]
jobs.tsv: prefix (or @ = topic column is a plain text file) \t topic file \t ref wav \t ref transcript \t out name

GENTLE MODE (always on, user rule 2026-10-25 after a crash): low process priority, few CPU threads,
a short rest after every chunk, a long rest after every BATCH books, each wav fsync'd and renamed into
place, and books whose wav already exists are skipped so a crash or stop only loses the current book."""
import os, re, sys, time, ctypes
import numpy as np, torch, soundfile as sf, librosa
from difflib import SequenceMatcher
from omnivoice import OmniVoice
from transformers import pipeline

jobs_file, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
SR = 24000
SEEDS = [11, 23, 37, 51]
MAX_WER = 0.12
BATCH = 10           # books per batch
REST_EVERY_AUDIO = 900  # ...or this many seconds of finished audio, whichever comes first
REST_CHUNK = 0.2     # seconds after every chunk
REST_BATCH = 45     # seconds after every batch
MAX_BOOKS = int(sys.argv[3]) if len(sys.argv) > 3 else 0  # optional cap per run (0 = no cap); a STOP file in <out dir> also stops it

ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)  # BELOW_NORMAL
torch.set_num_threads(4)


def load_text(topic, prefix):
    parts = []
    for line in open(topic, encoding='utf-8-sig', errors='replace'):
        if '|' not in line:
            continue
        p, t = line.rstrip('\n').split('|', 1)
        base = re.sub(r'(?i)part\d+$', '', p)
        if p == prefix or base == prefix:
            parts.append((p, t))
    parts.sort(key=lambda x: x[0])
    return ' ---- '.join(t for _, t in parts)


def clean(t):
    t = re.sub(r"Ka\S?'d[n]|Kaid'n", 'Kaidan', t)
    # a written outburst ("FUCK...", "SHIT...") gets an audible sigh before it and a firm "!" after
    t = re.sub(r"\b(FUCK|SHIT|DAMN IT|GODS)(\.\.\.|\.)", r"[sigh] \1!", t)
    t = re.sub(r"\b([A-Z]{2,}[A-Z']*)\b", lambda m: m.group(1).capitalize() if m.group(1) not in ('I',) else m.group(1), t)
    t = t.replace('&', 'and')
    return t


def chunks(text):
    """Return list of (chunk text, pause after in seconds)."""
    res = []
    for block in re.split(r'\s*-{3,}\s*', text):
        block = block.strip()
        if not block:
            continue
        if not re.search(r'[.!?…"]$', block):
            block += '.'
        sents = re.findall(r'.+?(?:\.\.\.|[.!?])["\']?(?=\s|$)|.+$', block)
        cur = ''
        for s in sents:
            s = s.strip()
            if cur and len(cur) + len(s) > 220:
                res.append([cur, 0.35])
                cur = s
            else:
                cur = (cur + ' ' + s).strip()
        if cur:
            res.append([cur, 0.35])
        res[-1][1] = 0.8
    return res


def norm(s):
    s = re.sub(r'\[[a-z-]+\]', ' ', s.lower()).replace('’', "'")
    return re.sub(r"[^a-z0-9' ]+", ' ', s).split()


def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            same = r[i - 1] == h[j - 1] or (len(r[i - 1]) > 4 and SequenceMatcher(None, r[i - 1], h[j - 1]).ratio() >= 0.6)
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (not same))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))


model = OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cuda:0', dtype=torch.float16)
asr = pipeline('automatic-speech-recognition', model='openai/whisper-large-v3-turbo', torch_dtype=torch.float16, device='cuda:0')
log = open(os.path.join(out, 'QA-LOG.txt'), 'a', encoding='utf-8')

made = since_rest_books = 0
since_rest_audio = 0.0
for row in open(jobs_file, encoding='utf-8'):
    row = row.rstrip('\n')
    if not row:
        continue
    prefix, topic, ref, ref_text, name = row.split('\t')
    final = os.path.join(out, name + '.wav')
    if os.path.exists(final) and os.path.getsize(final) > 1000:
        print('skip (exists)', name, flush=True)
        continue
    if os.path.exists(os.path.join(out, 'STOP')):
        print('STOP file found - stopping cleanly', flush=True)
        break
    if MAX_BOOKS and made >= MAX_BOOKS:
        print('book limit for this run reached', flush=True)
        break
    if made and (since_rest_books >= BATCH or since_rest_audio >= REST_EVERY_AUDIO):
        print('resting %d s' % REST_BATCH, flush=True)
        torch.cuda.empty_cache()
        time.sleep(REST_BATCH)
        since_rest_books = since_rest_audio = 0
    raw = open(topic, encoding='utf-8').read() if prefix == '@' else load_text(topic, prefix)
    text = clean(raw)
    pieces = []
    worst = 0.0
    for ci, (c, pause) in enumerate(chunks(text)):
        best = None
        for seed in SEEDS:
            torch.manual_seed(seed)
            a = model.generate(text=c, language='English', ref_audio=ref, ref_text=ref_text)[0]
            a = np.asarray(a, dtype=np.float32).reshape(-1)
            # one very long sentence can pass 30 s; Whisper then needs timestamp (long-form) mode
            hyp = asr({'raw': librosa.resample(a, orig_sr=SR, target_sr=16000), 'sampling_rate': 16000},
                      generate_kwargs={'language': 'english'}, return_timestamps=len(a) > 29 * SR)['text']
            w = wer(c, hyp)
            if best is None or w < best[0]:
                best = (w, a, seed)
            if w <= MAX_WER:
                break
        worst = max(worst, best[0])
        if best[0] > MAX_WER:
            log.write('%s chunk %d WER %.2f (best of %d seeds): %s\n' % (name, ci, best[0], len(SEEDS), c))
        pieces += [best[1], np.zeros(int(SR * pause), dtype=np.float32)]
        time.sleep(REST_CHUNK)
    audio = np.concatenate(pieces)
    peak = float(np.max(np.abs(audio))) or 1.0
    audio = audio * (0.89 / peak)
    os.makedirs(os.path.dirname(final), exist_ok=True)
    tmp = final + '.part'
    with open(tmp, 'wb') as fh:
        sf.write(fh, audio, SR, subtype='PCM_16', format='WAV')
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, final)
    made += 1
    since_rest_books += 1
    since_rest_audio += len(audio) / SR
    log.write('%s done: %.0f s, worst chunk WER %.2f\n' % (name, len(audio) / SR, worst))
    log.flush()
    print('done', name, '%.0fs' % (len(audio) / SR), 'worst WER %.2f' % worst, flush=True)
print('ALL DONE')

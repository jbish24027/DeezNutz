"""Speed test 23 Oct: same lines and settings as the full run, at 32 (default) / 16 / 10 diffusion steps.
Writes Notes and Files\BANTER VOICE TESTS\SPEED TEST\<Speaker>\ and times each step count."""
import os, sys, json, time
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
import torch, soundfile as sf
from voiceqa import VoiceQA
from omnivoice import OmniVoice
import re
from run_full import spoken, plain


def fname(t):
    return re.sub(r'[\\/:*?"<>|]', "", t).strip(". ")[:60].rstrip(" ,.")

OUT = r"C:\1. AUTHORIA\Notes and Files\BANTER VOICE TESTS\SPEED TEST"
LINES = json.load(open(os.path.join(S, "test_lines.json"), encoding="utf-8"))
REFS = json.load(open(os.path.join(S, "chosen_refs.json"), encoding="utf-8"))
SET = REFS["_settings"]
STEPS = [32, 16, 10]
SPK = sys.argv[1:] or ["Inigo", "Xelzaz", "Serana", "Ashe"]

model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()
times = {n: 0.0 for n in STEPS}
res = []
for sp in SPK:
    st = SET[sp]
    ref = REFS[sp][st["prefer_refs"][0] - 1]
    od = os.path.join(OUT, sp); os.makedirs(od, exist_ok=True)
    for i, (mood, text) in enumerate(LINES[sp], 1):
        say = spoken(text)
        for n in STEPS:
            torch.manual_seed(st["seed"])
            kw = {"speed": st["speed"]} if st["speed"] != 1.0 else {}
            torch.cuda.synchronize(); t = time.time()
            audio = model.generate(text=say, language="English", ref_audio=ref["wav"], ref_text=ref["text"], num_step=n, **kw)
            torch.cuda.synchronize(); times[n] += time.time() - t
            p = os.path.join(od, "%02d - %s - %d steps.wav" % (i, fname(text), n))
            sf.write(p, audio[0], 24000)
            q = qa.check(p, plain(say)); q.update(speaker=sp, line=i, steps=n); q.pop("wav", None)
            res.append(q)
            print(sp, i, n, q["flags"] or "ok", flush=True)
summary = {"seconds_generating": {str(k): round(v, 1) for k, v in times.items()},
           "qa_flags": {str(n): sum(1 for r in res if r["steps"] == n and r["flags"]) for n in STEPS}, "takes": res}
json.dump(summary, open(os.path.join(OUT, "results.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("TIMES", summary["seconds_generating"], "FLAGS", summary["qa_flags"])

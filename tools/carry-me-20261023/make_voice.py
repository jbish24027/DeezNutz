"""OmniVoice the Carry Me lines with the banter run's chosen voices + auto-QA (up to 4 tries, like run_full.py).
Out: Notes and Files\\CARRY ME VOICES\\<Speaker>\\<id>.wav + manifest.json. Resumable."""
import os, sys, json
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
S = r"C:\1. AUTHORIA\_tools\follower-banter\voice-refs\scripts"
sys.path.insert(0, S)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import torch, soundfile as sf
from run_full import spoken, plain
from voiceqa import VoiceQA
from omnivoice import OmniVoice
from lines import L

OUT = r"C:\1. AUTHORIA\Notes and Files\CARRY ME VOICES"
REFS = json.load(open(os.path.join(S, "chosen_refs.json"), encoding="utf-8"))
SET = REFS["_settings"]
manp = os.path.join(OUT, "manifest.json")
os.makedirs(OUT, exist_ok=True)
man = json.load(open(manp, encoding="utf-8")) if os.path.exists(manp) else {}
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()
for lid, sp, slot, tag, extra, text in L:
    if lid in man:
        continue
    od = os.path.join(OUT, sp)
    os.makedirs(od, exist_ok=True)
    st = SET[sp]
    prefs = st["prefer_refs"]
    say = spoken(text)
    dst = os.path.join(od, lid + ".wav")
    best = None
    for k in range(4):
        ri = prefs[k % len(prefs)]
        seed = st["seed"] + k * 100
        ref = REFS[sp][ri - 1]
        torch.manual_seed(seed)
        kw = {"speed": st["speed"]} if st["speed"] != 1.0 else {}
        kw["num_step"] = 32
        audio = model.generate(text=say, language="English", ref_audio=ref["wav"], ref_text=ref["text"], **kw)
        tmp = dst[:-4] + ".try%d.wav" % k
        sf.write(tmp, audio[0], 24000)
        q = qa.check(tmp, plain(say))
        q.update(ref=ri, seed=seed, tmp=tmp)
        if best is None or (len(q["flags"]), q["wer"]) < (len(best["flags"]), best["wer"]):
            if best:
                os.remove(best["tmp"])
            best = q
        else:
            os.remove(tmp)
        if q["ok"]:
            break
    os.replace(best["tmp"], dst)
    man[lid] = {"speaker": sp, "text": text, "spoken": say, "wav": dst, "flags": best["flags"], "wer": best["wer"],
                "ref": best["ref"], "seed": best["seed"]}
    json.dump(man, open(manp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(lid, best["flags"], say, flush=True)
print("ALL DONE", len(man))

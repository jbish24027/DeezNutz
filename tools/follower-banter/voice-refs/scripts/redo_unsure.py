"""Redo the lines on the listen list (same rule as final_check.py) with up to 8 fresh tries at 32 steps.
A new take replaces the old wav only when it scores better. Usage: redo_unsure.py Speaker [Speaker ...]"""
import os, sys, json
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
os.environ["FOR_DISABLE_CONSOLE_CTRL_HANDLER"] = "1"
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
import torch, soundfile as sf
from voiceqa import VoiceQA
from omnivoice import OmniVoice
from run_full import OUT, plain

REFS = json.load(open(os.path.join(S, "chosen_refs.json"), encoding="utf-8"))
SET = REFS["_settings"]
TRIES = 8


def unsure(sp, r):
    f = r.get("flags") or []
    if not f or "skipped" in r:
        return False
    if sp == "Redcap" and f == ["words"]:
        return False
    return "rises" in f or r.get("wer", 0) >= 0.5


def score(q):   # lower is better: clean < words only < rises
    f = q.get("flags") or []
    return (2 if "rises" in f else 1 if f else 0, q.get("wer", 1), max(0, q.get("end_rise_st", 0)))


model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()
for sp in sys.argv[1:]:
    st = SET[sp]
    prefs = st["prefer_refs"]
    logp = os.path.join(OUT, sp, "done.jsonl")
    rows = [json.loads(l) for l in open(logp, encoding="utf-8")]
    todo = [i for i, r in enumerate(rows) if unsure(sp, r)]
    print("==", sp, len(todo), "to redo", flush=True)
    fixed = better = 0
    for n, i in enumerate(todo, 1):
        r = rows[i]
        dst = os.path.join(OUT, sp, r["id"] + ".wav")
        best = None
        for k in range(TRIES):
            ri = prefs[(k + 1) % len(prefs)]
            seed = st["seed"] + 1000 + k * 37
            torch.manual_seed(seed)
            kw = {"speed": st["speed"]} if st["speed"] != 1.0 else {}
            try:
                audio = model.generate(text=r["spoken"], language="English", ref_audio=REFS[sp][ri - 1]["wav"],
                                       ref_text=REFS[sp][ri - 1]["text"], num_step=32, **kw)
            except Exception as e:
                print("generate error", r["id"], e, flush=True); continue
            tmp = dst[:-4] + ".redo%d.wav" % k
            sf.write(tmp, audio[0], 24000)
            q = qa.check(tmp, plain(r["spoken"])); q.update(ref=ri, seed=seed, speed=st["speed"], steps=32, tmp=tmp)
            if best is None or score(q) < score(best):
                if best:
                    os.remove(best["tmp"])
                best = q
            else:
                os.remove(tmp)
            if q["ok"]:
                break
        if best and score(best) < score(r):
            os.replace(best["tmp"], dst)
            for x in ("tmp", "wav"):
                best.pop(x, None)
            keep = {k2: r[k2] for k2 in ("id", "speaker", "text", "file", "spoken")}
            keep.update(best); keep["redo"] = "23 Oct unsure-list redo"
            rows[i] = keep
            better += 1
            fixed += not best["flags"]
        elif best:
            os.remove(best["tmp"])
        if n % 50 == 0:
            print(sp, n, "done,", better, "improved,", fixed, "now clean", flush=True)
            open(logp, "w", encoding="utf-8").write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows))
    open(logp, "w", encoding="utf-8").write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows))
    print("==", sp, "finished:", better, "improved,", fixed, "now clean, of", len(todo), flush=True)
print("REDO DONE", flush=True)

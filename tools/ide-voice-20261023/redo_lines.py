"""Redo given line numbers with more seeds until Whisper hears every word and the end is flat. Usage: redo_lines.py <folder> <n> [<n>...]"""
import json, os, re, sys
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
import torch, soundfile as sf
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\eleonora-dbvo"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voiceqa import VoiceQA
from omnivoice import OmniVoice
from make_voice import REF
OUT = os.path.join(r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES", sys.argv[1]); man_p = os.path.join(OUT, "manifest.json")
man = json.load(open(man_p, encoding="utf-8"))
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16); qa = VoiceQA()
for n in map(int, sys.argv[2:]):
    m = next(x for x in man if x["number"] == n); spoken = m["spoken"]
    short = re.sub(r'[\/:*?"<>|]', "", spoken)[:45].strip().rstrip("."); best = None
    for i, (ref, seed) in enumerate([("clip1", 5), ("clip3", 42), ("clip1", 77), ("clip3", 123), ("clip1", 200), ("clip3", 314)]):
        torch.manual_seed(seed); wav, rtext = REF[ref]
        audio = model.generate(text=spoken, language="English", ref_audio=wav, ref_text=rtext)
        p = os.path.join(OUT, "other takes", "%03d %s - redo %d.wav" % (n, short, i)); sf.write(p, audio[0], 24000)
        q = qa.check(p, spoken); q.update(take="R%d" % i, ref=ref, seed=seed); m["qa"].append(q)
        print(n, q["take"], q["flags"], q["heard"], flush=True)
        if "words" not in q["flags"] and "rises" not in q["flags"]: best = q; break
        if best is None or (("words" not in q["flags"]) and ("words" in best["flags"])): best = q
    final = m["best_file"]; os.replace(best["wav"], final); m["best_take"] = best["take"]
    json.dump(man, open(man_p, "w", encoding="utf-8"), indent=1, ensure_ascii=False); print(n, "->", best["take"], best["flags"], flush=True)

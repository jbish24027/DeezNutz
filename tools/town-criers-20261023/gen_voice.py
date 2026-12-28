"""Town crier lines via OmniVoice, cloning each crier's own ElevenLabs voice from the mod's clips.
Usage: gen_voice.py <scratch> ; 2 takes per line (ref clip 1 / ref clip 2), auto-QA picks the best."""
import json, os, re, sys
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
import torch, soundfile as sf
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\eleonora-dbvo")
from voiceqa import VoiceQA
from omnivoice import OmniVoice
S = sys.argv[1]
VOICE = {"WR": "FemaleDarkElf", "Sol": "MaleEvenToned", "Wh": "MaleBrute", "Rif": "FemaleYoungEager"}
refs = json.load(open(os.path.join(S, "criers", "refs.json"), encoding="utf-8"))
man = json.load(open(os.path.join(S, "criers", "manifest.json"), encoding="utf-8"))
OUT = os.path.join(S, "criers", "wav"); os.makedirs(os.path.join(OUT, "takes"), exist_ok=True)
res_p = os.path.join(S, "criers", "voice_results.json")
results = json.load(open(res_p, encoding="utf-8")) if os.path.exists(res_p) else {}
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()
def spoken_of(s):
    s = s.strip().replace("...", "…").replace("–", "-")
    return s
for m in man:
    v = VOICE[m["city"]]
    for i, text in enumerate(m["lines"], 1):
        key = "%s_%d" % (m["info_editorid"], i)
        if key in results: continue
        spoken = spoken_of(text); takes = []
        for ti, (ref, seed) in enumerate([(refs[v][0], 23), (refs[v][1], 11), (refs[v][0], 7)]):
            torch.manual_seed(seed)
            audio = model.generate(text=spoken, language="English", ref_audio=ref["wav"], ref_text=ref["text"])
            p = os.path.join(OUT, "takes", "%s_take%d.wav" % (key, ti))
            sf.write(p, audio[0], 24000)
            q = qa.check(p, spoken); q.update(take=ti, seed=seed, ref=ref["src"]); takes.append(q)
        good = [r for r in takes if "words" not in r["flags"]] or takes
        best = sorted(good, key=lambda r: ("rises" in r["flags"], r["end_rise_st"] + r["end_level_st"]))[0]
        final = os.path.join(OUT, key + ".wav")
        if os.path.exists(final): os.remove(final)
        os.replace(best["wav"], final)
        results[key] = {"info_editorid": m["info_editorid"], "n": i, "city": m["city"], "voice": v, "text": text, "spoken": spoken, "best": best["take"], "flags": best["flags"], "wav": final, "qa": takes}
        json.dump(results, open(res_p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(key, "best", best["take"], best["flags"], flush=True)
print("ALL DONE", len(results))

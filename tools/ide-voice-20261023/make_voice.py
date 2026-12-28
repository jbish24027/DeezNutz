"""Eleonora (Luna) lines for an IDE plugin's player dialogue, 2026-10-23.
Usage: make_voice.py <lines.json> <out folder name under ELEONORA LINES>
3 OmniVoice takes per line (language English), Whisper/pitch auto-QA picks the best."""
import json, os, re, sys
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
import torch, soundfile as sf
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\eleonora-dbvo")
from voiceqa import VoiceQA
from omnivoice import OmniVoice
T = "C:/1. AUTHORIA/_staging/omnivoice-test-20261017/reference"
REF = {"clip1": (T + "/eleonora-ref1 - And, it sounds to me like you need a.wav",
                 "And, it sounds to me like you need a friend. You said you're an outcast, so it seems like a new face is the best thing for you."),
       "clip3": (T + "/eleonora-ref3 - I've seen firsthand how much death a.wav",
                 "I've seen firsthand how much death and destruction vampires can cause. I joined the Dawnguard to stop them.")}
TAKES = [("A", "clip1", 23), ("B", "clip3", 11), ("C", "clip1", 11)]
def spoken_of(shown):
    s = shown.strip()
    s = re.sub(r"\s+\([^()]*\)\s*$", "", s)          # trailing game tag "(Persuade)", "(500 gold)"
    s = s.replace("<Alias=Player>", "Luna")
    if re.search(r"<[^>]+>", s): return None          # other tokens cannot be voiced
    s = s.replace("...", "…").replace("–", "-")
    if s and s[-1] not in ".!?…\"'": s += "."
    return s
lines = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = os.path.join(r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES", sys.argv[2])
os.makedirs(os.path.join(OUT, "other takes"), exist_ok=True)
man_p = os.path.join(OUT, "manifest.json")
manifest = json.load(open(man_p, encoding="utf-8")) if os.path.exists(man_p) else []
done = {(m["plugin"], m["formid"]) for m in manifest}
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()
for n, (kind, formid, shown) in enumerate(lines, 1):
    fid, plugin = formid.split(":", 1); fid8 = "00" + fid.upper()
    if (plugin, fid8) in done: continue
    spoken = spoken_of(shown)
    if spoken is None:
        manifest.append({"number": n, "plugin": plugin, "formid": fid8, "shown_text": shown, "spoken": None, "skipped": "token"}); continue
    short = re.sub(r'[\/:*?"<>|]', "", spoken)[:45].strip().rstrip(".")
    results = []
    for take, ref, seed in TAKES:
        torch.manual_seed(seed)
        wav, rtext = REF[ref]
        audio = model.generate(text=spoken, language="English", ref_audio=wav, ref_text=rtext)
        p = os.path.join(OUT, "other takes", "%03d %s - take %s.wav" % (n, short, take))
        sf.write(p, audio[0], 24000)
        q = qa.check(p, spoken); q.update(take=take, ref=ref, seed=seed); results.append(q)
    good = [r for r in results if "words" not in r["flags"]] or results
    best = sorted(good, key=lambda r: ("rises" in r["flags"], r["end_rise_st"] + r["end_level_st"]))[0]
    final = os.path.join(OUT, "%03d - %s.wav" % (n, short))
    if os.path.exists(final): os.remove(final)
    os.replace(best["wav"], final)
    manifest.append({"number": n, "plugin": plugin, "formid": fid8, "kind": kind, "shown_text": shown, "spoken": spoken,
                     "best_take": best["take"], "best_file": final, "qa": results})
    json.dump(manifest, open(man_p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("%03d best %s %s | %s" % (n, best["take"], best["flags"], spoken), flush=True)
print("ALL DONE", len(manifest))

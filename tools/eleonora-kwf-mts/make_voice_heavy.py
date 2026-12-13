"""Eleonora (Luna) lines for Khajiit Will Follow + More to Say, 2026-11-24 (heavy mode, user OK 11-24).
Reads plan.json (prep_lines.py). Per line: 2 OmniVoice takes (language English, clip1 seed 23, clip3 seed 11),
Whisper/pitch auto-QA picks the best; a 3rd take (clip1 seed 11) only when both are flagged.
Writes wavs + manifest.json to Notes and Files\\ELEONORA LINES\\12 - KINGGATH BARDS COLLEGE + SIGIL (nothing goes into mods).

GENTLE MODE (user rule 2026-10-25): below-normal priority, 4 CPU threads, short rest after every line,
45 s rest every 25 lines, each wav fsync'd then renamed into place, finished lines are skipped on a rerun,
a STOP file in the output folder stops it cleanly. Optional arg: max lines this run."""
import ctypes, json, os, re, sys, time
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
import torch, soundfile as sf
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\follower-banter\voice-refs\scripts")
from voiceqa import VoiceQA
from omnivoice import OmniVoice

torch.set_num_threads(6)   # HEAVY MODE (user asked 2026-11-11): normal priority, no rests, 3 parallel shards

HERE = os.path.dirname(os.path.abspath(__file__))
T = "D:/1. MOD STUFF/authoria-repo/tools/eleonora-voice-refs"
OUT = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\15 - KHAJIIT WILL FOLLOW + MORE TO SAY"
REF = {
    "clip1": (T + "/eleonora-ref1 - And, it sounds to me like you need a.wav",
              "And, it sounds to me like you need a friend. You said you're an outcast, so it seems like a new face is the best thing for you."),
    "clip3": (T + "/eleonora-ref3 - I've seen firsthand how much death a.wav",
              "I've seen firsthand how much death and destruction vampires can cause. I joined the Dawnguard to stop them."),
}
TAKES = [("A", "clip1", 23), ("B", "clip3", 11)]
EXTRA = ("C", "clip1", 11)
BATCH, REST_LINE, REST_BATCH = 10**9, 0, 0
MAX = 0; SH, NSH = int(sys.argv[1]), int(sys.argv[2])

lines = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))["lines"]
os.makedirs(os.path.join(OUT, "other takes"), exist_ok=True)
done_main = {int(k) for k in json.load(open(os.path.join(HERE, "reuse.json"), encoding="utf-8"))}   # already recorded in the pack
lines = [e for e in lines if e["number"] % NSH == SH and e["number"] not in done_main]
man_path = os.path.join(OUT, "manifest.part%d.json" % SH)
manifest = {m["number"]: m for m in json.load(open(man_path, encoding="utf-8"))} if os.path.exists(man_path) else {}


def save_manifest():
    tmp = man_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump([manifest[k] for k in sorted(manifest)], f, indent=1, ensure_ascii=False); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, man_path)


def gen(take, ref, seed, spoken, stem):
    torch.manual_seed(seed)
    wav, rtext = REF[ref]
    audio = model.generate(text=spoken, language="English", ref_audio=wav, ref_text=rtext)
    p = os.path.join(OUT, "other takes", "%s - take %s.wav" % (stem, take))
    tmp = p[:-4] + ".part.wav"
    sf.write(tmp, audio[0], 24000)
    with open(tmp, "rb+") as f: os.fsync(f.fileno())
    os.replace(tmp, p)
    q = qa.check(p, spoken); q.update(take=take, ref=ref, seed=seed)
    return q


model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()
made = 0
for e in lines:
    n, spoken = e["number"], e["spoken"]
    if n in manifest and os.path.exists(manifest[n]["best_file"]):
        continue
    if os.path.exists(os.path.join(OUT, "STOP")) or (MAX and made >= MAX):
        print("stopping", flush=True); break
    stem = "%04d %s" % (n, re.sub(r'[\\/:*?"<>|]', "", spoken)[:45].strip().rstrip("."))
    results = [gen(t, r, s, spoken, stem) for t, r, s in TAKES]
    if all(r["flags"] for r in results):
        results.append(gen(*EXTRA, spoken, stem))
    good = [r for r in results if "words" not in r["flags"]] or results
    best = sorted(good, key=lambda r: ("rises" in r["flags"], r["end_rise_st"] + r["end_level_st"]))[0]
    final = os.path.join(OUT, stem + ".wav")
    os.replace(best["wav"], final)
    manifest[n] = {"number": n, "spoken": spoken, "records": e["records"], "best_take": best["take"],
                   "best_flags": best["flags"], "best_file": final, "qa": results}
    save_manifest()
    made += 1
    print("%04d best %s %s | %s" % (n, best["take"], best["flags"], spoken), flush=True)
    time.sleep(REST_LINE)
    if made % BATCH == 0:
        print("resting %d s" % REST_BATCH, flush=True); time.sleep(REST_BATCH)
print("DONE this run", made, "| total", len(manifest), "of", len(lines))

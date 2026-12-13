"""DDF partner-name clips + gapped name lines for Eleonora, 2026-11-04.
1. One clip per distinct spoken name (names_keep.json), 2 takes, flattest ending wins (name words are not
   Whisper-checked: fantasy names are misheard). Silence trimmed.
2. The 7 {partnerName} lines rebuilt as: [before] + GAP + [after], GAP = longest name + 0.15 s, so the name
   clip DDF splices in at partnerNameVoiceAt lands in silence.
Output: Notes and Files\\ELEONORA LINES\\11 - DDF NAMES (names\\, lines\\, names.json, lines.json).
Gentle mode as make_voice.py (below-normal priority, 4 threads, rests, finished files skipped)."""
import ctypes, json, os, re, sys, time
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
import numpy as np, torch, soundfile as sf
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\follower-banter\voice-refs\scripts")
from voiceqa import VoiceQA
from omnivoice import OmniVoice

ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
torch.set_num_threads(4)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\11 - DDF NAMES"
LINES_WAV = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\10 - DDF"
T = "C:/1. AUTHORIA/_staging/omnivoice-test-20261017/reference"
REF = {"clip1": (T + "/eleonora-ref1 - And, it sounds to me like you need a.wav",
                 "And, it sounds to me like you need a friend. You said you're an outcast, so it seems like a new face is the best thing for you."),
       "clip3": (T + "/eleonora-ref3 - I've seen firsthand how much death a.wav",
                 "I've seen firsthand how much death and destruction vampires can cause. I joined the Dawnguard to stop them.")}
SR = 24000
TITLES = ("Hand ", "Queen ", "Watchman ", "Vigilant ", "Jarl ")
for d in ("names", "lines", "takes"): os.makedirs(os.path.join(OUT, d), exist_ok=True)


def spoken_name(n):
    if n.get("short"): return n["short"]
    s = n["name"]
    for t in TITLES:
        if s.startswith(t): s = s[len(t):]
    return s.split(" ")[0]


def trim(a, thr=0.012, pad=0.03):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a
    lo, hi = max(0, idx[0] - int(pad * SR)), min(len(a), idx[-1] + int(pad * SR))
    return a[lo:hi]


def gen(text, ref, seed):
    torch.manual_seed(seed)
    w, t = REF[ref]
    return model.generate(text=text, language="English", ref_audio=w, ref_text=t)[0]


def save(p, a):
    tmp = p[:-4] + ".part.wav"; sf.write(tmp, a, SR)
    with open(tmp, "rb+") as f: os.fsync(f.fileno())
    os.replace(tmp, p)


model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
qa = VoiceQA()

# 1. names
npcs = json.load(open(os.path.join(HERE, "names_keep.json"), encoding="utf-8"))
by = {}
for n in npcs:
    by.setdefault(spoken_name(n), []).append(n)
names_out, made = [], 0
for name, who in sorted(by.items()):
    safe = re.sub(r"[^A-Za-z0-9'-]", "_", name)
    final = os.path.join(OUT, "names", safe + ".wav")
    if not os.path.exists(final):
        best = None
        for take, ref, seed in (("A", "clip1", 23), ("B", "clip3", 11)):
            p = os.path.join(OUT, "takes", "%s - %s.wav" % (safe, take))
            save(p, trim(gen(name + ".", ref, seed)))
            q = qa.check(p, name)
            score = (q["end_rise_st"] + q["end_level_st"], sf.info(p).duration)
            if best is None or score < best[0]: best = (score, p)
        os.replace(best[1], final)
        made += 1; time.sleep(0.1)
        if made % 50 == 0: time.sleep(15)
    names_out.append({"spoken": name, "wav": final, "duration": sf.info(final).duration,
                      "npcs": [{"formid": n["formid"], "runtime": n["runtime"], "editorid": n["editorid"], "name": n["name"]} for n in who]})
    print("name", name, round(names_out[-1]["duration"], 2), flush=True)
json.dump(names_out, open(os.path.join(OUT, "names.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
longest = max(n["duration"] for n in names_out)
GAP = longest + 0.15
print("names", len(names_out), "longest %.2f s -> gap %.2f s" % (longest, GAP), flush=True)

# 2. gapped lines (before / after = what she says around the name)
SPLIT = {"ddf.name.generic.player.674900": ("", "Stay close to me."),
         "ddf.name.generic.player.297837": ("Look at me,", ""),
         "ddf.name.generic.player.882459": ("Do not pull away,", ""),
         "ddf.name.spouse.player.353553": ("", "My love... stay close."),
         "ddf.name.spouse.player.746910": ("I chose you,", "Do not let go."),
         "ddf.name.follower.player.382433": ("", "You have followed me this far. Stay close."),
         "ddf.name.follower.player.716706": ("I trust you,", "")}
lines_out = []
for lid, (before, after) in SPLIT.items():
    parts, insert_at = [], 0.0
    if before:
        b = trim(gen(before, "clip3", 11)); parts.append(b); insert_at = len(b) / SR + 0.05
    parts.append(np.zeros(int(GAP * SR), dtype=np.float32))
    if after:
        parts.append(trim(gen(after, "clip3", 11)))
    a = np.concatenate([np.asarray(x, dtype=np.float32) for x in parts])
    p = os.path.join(OUT, "lines", lid + ".wav"); save(p, a)
    lines_out.append({"id": lid, "before": before, "after": after, "wav": p, "partnerNameVoiceAt": round(insert_at, 3),
                      "spoken_for_lips": (before + " " + after).strip()})
    print("line", lid, "insertAt", round(insert_at, 3), flush=True)
json.dump({"gap": GAP, "lines": lines_out}, open(os.path.join(OUT, "lines.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("ALL DONE")

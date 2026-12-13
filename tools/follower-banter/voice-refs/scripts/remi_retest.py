"""Remi retest 13 Nov 2026 (user: Remi sounds a bit flat, lines go fast / need pauses).
GENTLE MODE: below-normal priority, a rest after every clip and a longer rest after every line.
Writes C:\\1. AUTHORIA\\Notes and Files\\BANTER VOICE TESTS\\REMI RETEST\\.

Versions per line:
  A  as it is now (copy of the shipped clip: speed 1.0, 10 steps, "..." spoken as a comma, long silences trimmed)
  B  slower 0.90, full quality (32 steps), same text handling      -> speed alone
  C  slower 0.90, full quality, REAL PAUSES                         -> each part spoken separately, joined with silence
  D  slower 0.85, full quality, real pauses
  E  slower 0.90, full quality, real pauses, livelier (guidance 3.0 instead of 2.0)
"""
import os, sys, re, json, time, shutil, ctypes
os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
os.environ["FOR_DISABLE_CONSOLE_CTRL_HANDLER"] = "1"
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
import numpy as np
import torch, soundfile as sf
from voiceqa import VoiceQA
from omnivoice import OmniVoice
from run_full import spoken, plain

OUT = r"C:\1. AUTHORIA\Notes and Files\BANTER VOICE TESTS\REMI RETEST"
SHIPPED = r"D:\BANTER VOICE\Remiel"
STOP = os.path.join(OUT, "STOP")
SR = 24000
LINES = ["MG11_02", "PL304_07", "PY388_02", "LT23_03", "PY404_09"]
REST_CLIP, REST_LINE = 4, 30
REFS = json.load(open(os.path.join(S, "chosen_refs.json"), encoding="utf-8"))
SET = REFS["_settings"]["Remiel"]
# (folder letter, label, speed, pauses, guidance)
JOBS = [("B", "slower 0.90", 0.90, False, 2.0),
        ("C", "slower 0.90 + real pauses", 0.90, True, 2.0),
        ("D", "slower 0.85 + real pauses", 0.85, True, 2.0),
        ("E", "slower 0.90 + real pauses + livelier", 0.90, True, 3.0)]
GAP_DOTS, GAP_SENT = 0.45, 0.22   # seconds of silence at "..." and between sentences


def parts(text):
    """Split at '...' (long gap) and sentence ends (short gap). Returns [(text, gap_after)]."""
    t = text.replace('"', "").strip()
    t = re.sub(r"^\.\.\.\s*", "", t)          # a leading "..." is a beat before speaking: handled as lead-in silence
    out = []
    for i, chunk in enumerate(re.split(r"\.\.\.", t)):
        chunk = chunk.strip()
        if not chunk:
            continue
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", chunk) if s.strip()]
        for j, s in enumerate(sents):
            out.append([s, GAP_SENT])
        out[-1][1] = GAP_DOTS
        if not re.search(r"[.!?,]$", out[-1][0]):
            out[-1][0] += ","                  # trailing off: no full stop, so the voice does not "finish" the thought
    if out:
        out[-1][1] = 0.0
    return out, text.strip().startswith("...")


def fname(t):
    return re.sub(r'[\\/:*?"<>|]', "", t).strip(". ")[:50].rstrip(" ,.")


def gen(model, text, ref, seed, speed, guidance):
    torch.manual_seed(seed)
    a = model.generate(text=spoken(text), language="English", ref_audio=ref["wav"], ref_text=ref["text"],
                       speed=speed, num_step=32, guidance_scale=guidance)
    time.sleep(REST_CLIP)
    return np.asarray(a[0], dtype=np.float32)


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = {}
    for ln in open(os.path.join(SHIPPED, "done.jsonl"), encoding="utf-8"):
        r = json.loads(ln)
        rows[r["id"]] = r
    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
    qa = VoiceQA()
    man = []
    for n, lid in enumerate(LINES, 1):
        if os.path.exists(STOP):
            print("STOP file found", flush=True); break
        r = rows[lid]
        text = r["text"]
        base = "%02d - %s" % (n, fname(text))
        shutil.copyfile(os.path.join(SHIPPED, lid + ".wav"), os.path.join(OUT, base + " - A as it is now.wav"))
        ref = REFS["Remiel"][r.get("ref", SET["prefer_refs"][0]) - 1]   # same reference clip the shipped take used
        for letter, label, speed, pauses, guid in JOBS:
            dst = os.path.join(OUT, "%s - %s %s.wav" % (base, letter, label))
            best = None
            for s in (SET["seed"], SET["seed"] + 100, SET["seed"] + 200):
                if pauses:
                    ps, lead = parts(text)
                    bits = [np.zeros(int(0.35 * SR), np.float32)] if lead else []
                    for t, gap in ps:
                        bits.append(gen(model, t, ref, s, speed, guid))
                        if gap:
                            bits.append(np.zeros(int(gap * SR), np.float32))
                    audio = np.concatenate(bits)
                else:
                    audio = gen(model, text, ref, s, speed, guid)
                tmp = dst[:-4] + ".try.wav"
                sf.write(tmp, audio, SR)
                q = qa.check(tmp, plain(spoken(text)))
                q.update(line=lid, version=letter, label=label, seed=s, speed=speed, pauses=pauses, guidance=guid)
                q.pop("wav", None)
                if best is None or (len(q["flags"]), q["wer"]) < (len(best[0]["flags"]), best[0]["wer"]):
                    if best:
                        os.remove(best[1])
                    best = (q, tmp + ".keep")
                    os.replace(tmp, best[1])
                else:
                    os.remove(tmp)
                if q["ok"]:
                    break
            os.replace(best[1], dst)
            man.append(best[0])
            print(lid, letter, "seed", best[0]["seed"], best[0]["flags"] or "ok", "wer", best[0]["wer"], flush=True)
        json.dump(man, open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        time.sleep(REST_LINE)
    print("DONE", time.strftime("%H:%M"), flush=True)


if __name__ == "__main__":
    main()

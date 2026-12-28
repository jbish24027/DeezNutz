"""Eleonora (Luna) voice for every Carry Me / Piggyback Ride player prompt (24 Oct - these were missed on 23 Oct).
Step 1 (default): OmniVoice the 6 prompt texts -> Notes and Files\\CARRY ME VOICES\\Luna\\P1-P6.wav (+ QA reroll).
Step 2 (--install): copy one .fuz per INFO into the Eleonora DBReV pack, keyed by the INFO's own plugin + FormID.
Refuses to install while MO2 or the game runs."""
import os, sys, json, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = r"C:\1. AUTHORIA\Notes and Files\CARRY ME VOICES\Luna"
PACK = r"C:\1. AUTHORIA\mods\Eleonora DBReV\Sound\DBReV\eleonora"
P = {"P1": "You look pretty strong...", "P2": "Can you carry me on your back?", "P3": "Can you carry me in your arms?",
     "P4": "Can you carry me against your chest?", "P5": "Can you carry me on your shoulders?", "P6": "Can you put me down?"}
SPOKEN = {"P1": "You look pretty strong."}   # trailing "..." makes the voice trail off oddly
STYLE = {"back": "P2", "arms": "P3", "chest": "P4", "shoulders": "P5"}
PBR = "PiggyBackRide.esp"
PBR_INFO = {"00001A": "P1", "000014": "P6", "00001D": "P2", "00001B": "P3", "00001C": "P4", "00001E": "P5"}

if "--install" not in sys.argv:
    os.environ.setdefault("HF_HOME", r"D:\OmniVoice\.hf")
    S = r"C:\1. AUTHORIA\_tools\follower-banter\voice-refs\scripts"
    sys.path.insert(0, S)
    import torch, soundfile as sf
    from voiceqa import VoiceQA
    from omnivoice import OmniVoice
    REFS = json.load(open(os.path.join(S, "chosen_refs.json"), encoding="utf-8"))
    st = REFS["_settings"]["Luna"]
    os.makedirs(OUT, exist_ok=True)
    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
    qa = VoiceQA()
    man = {}
    for pid, text in P.items():
        say = SPOKEN.get(pid, text)
        dst = os.path.join(OUT, pid + ".wav")
        best = None
        for k in range(4):
            ri = st["prefer_refs"][k % len(st["prefer_refs"])]
            ref = REFS["Luna"][ri - 1]
            torch.manual_seed(st["seed"] + k * 100)
            audio = model.generate(text=say, language="English", ref_audio=ref["wav"], ref_text=ref["text"], num_step=32)
            tmp = dst[:-4] + ".try%d.wav" % k
            sf.write(tmp, audio[0], 24000)
            q = qa.check(tmp, say)
            q["tmp"] = tmp
            if best is None or (len(q["flags"]), q["wer"]) < (len(best["flags"]), best["wer"]):
                if best: os.remove(best["tmp"])
                best = q
            else:
                os.remove(tmp)
            if q["ok"]: break
        os.replace(best["tmp"], dst)
        man[pid] = {"text": text, "spoken": say, "wav": dst, "flags": best["flags"]}
        print(pid, best["flags"], say, flush=True)
    json.dump(man, open(os.path.join(OUT, "prompts.json"), "w", encoding="utf-8"), indent=1)
    sys.exit(0)

out = subprocess.run(["tasklist"], stdout=subprocess.PIPE).stdout.decode("utf-8", "replace").lower()
if any(x in out for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe")):
    sys.exit("MO2 or the game is running - stopped")
from install_voice import encode
man = json.load(open(os.path.join(OUT, "prompts.json"), encoding="utf-8"))
fuz = {pid: encode(m["wav"], m["spoken"])[0] for pid, m in man.items()}
jobs = [(PBR, "00" + fid, pid) for fid, pid in PBR_INFO.items()]
for ln in open(os.path.join(HERE, "created_esl.jsonl"), encoding="utf-8"):
    r = json.loads(ln)
    e = r.get("editorid") or ""
    if not r.get("formid", "").endswith("Authoria - Carry Me.esp"):
        continue
    pid = "P1" if e.startswith("AuthCarry_Ask_") else "P6" if e.startswith("AuthCarry_Down_") else \
        STYLE.get(e.split("_")[2]) if e.startswith("AuthCarry_Style_") else None
    if pid:
        jobs.append(("Authoria - Carry Me.esp", "00" + r["formid"].split(":")[0].upper(), pid))
refs = []
for plug, fid, pid in jobs:
    d = os.path.join(PACK, plug)
    os.makedirs(d, exist_ok=True)
    shutil.copy2(fuz[pid], os.path.join(d, "dbrev_line_%s.fuz" % fid))
    refs.append("%s | %s | %s" % (plug, fid, P[pid]))
ref = os.path.join(PACK, "dialogue_ref.txt")
raw = open(ref, "rb").read()
nl = "\r\n" if b"\r\n" in raw else "\n"
with open(ref, "ab") as f:
    if raw and not raw.endswith(nl.encode()): f.write(nl.encode())
    f.write((nl.join(refs) + nl).encode("utf-8"))
print("installed", len(jobs), "prompt lines")

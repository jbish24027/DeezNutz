import json, os, struct, subprocess, sys, glob
S = sys.argv[1]
VOICE = r"C:\1. AUTHORIA\mods\Skyrim Town Criers\Sound\Voice\towncriers.esp"
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
XWMA = os.path.join(BIN, "xWMAEncode.exe")
texts = {}
for line in open(os.path.join(S, "criers", "all_infos.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    if "formid" not in r or r.get("type") != "DialogResponses": continue
    fid = r["formid"].split(":")[0]
    nums, txts = {}, {}
    for f in r["fields"]:
        p = f["path"]
        if p.startswith("Responses[") and "value" in f:
            i = int(p[p.index("[")+1:p.index("]")])
            if p.endswith("ResponseNumber"): nums[i] = int(f["value"])
            if p.endswith("Text"): txts[i] = f["value"]
    for i in txts: texts[(fid.upper(), nums.get(i, i+1))] = txts[i]
print("texts", len(texts))
picks = {}
for v in ["FemaleDarkElf","MaleEvenToned","MaleBrute","FemaleYoungEager"]:
    files = sorted(glob.glob(os.path.join(VOICE, v, "*.fuz")), key=os.path.getsize)
    mids = [f for f in files if 42000 <= os.path.getsize(f) <= 60000]
    chosen = []
    for f in mids:
        base = os.path.basename(f)[:-4]; fid = base.split("__")[1].split("_")[0][2:]; n = int(base.rsplit("_",1)[1])
        t = texts.get((fid.upper(), n))
        if not t or len(t) < 60 or len(t) > 160 or ":" in t: continue
        d = open(f,"rb").read()
        if d[:4] != b"FUZE": continue
        lipsz = struct.unpack_from("<I", d, 8)[0]; xwm = d[12+lipsz:]
        out = os.path.join(S, "criers", "ref", "%s_%s_%d" % (v, fid, n))
        open(out+".xwm","wb").write(xwm)
        p = subprocess.run([XWMA, out+".xwm", out+".wav"], capture_output=True)
        if p.returncode or not os.path.exists(out+".wav"): print("decode fail", f, p.stdout[-200:]); continue
        import wave
        with wave.open(out+".wav") as w: dur = w.getnframes()/w.getframerate()
        chosen.append({"voice": v, "wav": out+".wav", "text": t, "dur": round(dur,1), "src": os.path.basename(f)})
        if len(chosen) >= 3: break
    picks[v] = chosen
    for c in chosen: print(v, c["dur"], "s |", c["text"])
json.dump(picks, open(os.path.join(S, "criers", "refs.json"), "w", encoding="utf-8"), indent=1)

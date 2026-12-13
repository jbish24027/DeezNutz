r"""Plan the banter plugin: every record, its FormID and EditorID, every voice file name. (25 Oct: quest EDID is NOT truncated in voice file names - vanilla uses the full quest EDID, e.g. dialoguegenericcommanded__0006d93a_1.fuz; only the topic part is capped at 15.) Writes nothing into mods\.
Output: build\plan\plan.json (records), build\plan\voice_jobs.jsonl (wav -> fuz/xwm destination), build\plan\counts.txt.
IDs are deterministic: same inputs -> same FormIDs, so voice files made now stay valid for the real build."""
import json, os, re, glob, collections

H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, "plan")
PLUGIN = "Authoria - Follower Banter.esp"
MASTERS = ["Skyrim.esm"]
OWN = len(MASTERS) << 24            # new records: own index = number of masters
VOICE = r"D:\BANTER VOICE"
SPK_DIR = {"Kaidan": "Kaidan", "Gore": "Gore", "Val": "Val Serano", "Remi": "Remiel", "Xelzaz": "Xelzaz",
           "Inigo": "Inigo", "Lucien": "Lucien", "Redcap": "Redcap", "Serana": "Serana", "Ashe": "Ashe", "Luna": "Luna"}
SNAME = {"KAIDAN": "Kaidan", "LUNA": "Luna", "GORE": "Gore", "VAL": "Val", "LUCIEN": "Lucien", "REMI": "Remi",
         "INIGO": "Inigo", "XELZAZ": "Xelzaz", "REDCAP": "Redcap", "SERANA": "Serana", "ASHE": "Ashe"}
SCR = r"C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS"


def subtitle(t):
    t = re.sub(r"\*[^*]+\*|\([^)]*\)", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def script_lines():
    hdr = re.compile(r"^([A-Z]{1,4}\d{1,4}[a-z]?)\.\s+(.+)$")
    spk = re.compile(r"^([A-Z][A-Z ]{1,12}):\s+(.+)$")
    out = collections.OrderedDict()
    files = glob.glob(os.path.join(SCR, "*.txt")) + glob.glob(r"C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER - SCRIPT*.txt")
    for f in sorted(files):
        cur, n = None, 0
        for ln in open(f, encoding="utf-8", errors="replace"):
            ln = ln.rstrip()
            m = hdr.match(ln)
            if m:
                cur, n = m.group(1), 0
                out[cur] = []
                continue
            m = spk.match(ln)
            if m and cur:
                n += 1
                out[cur].append({"nn": n, "speaker": SNAME[m.group(1).strip()], "text": m.group(2).strip()})
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    table = json.load(open(os.path.join(H, "talk_table.json"), encoding="utf-8"))
    talks = [t for t in table["talks"] if t["status"] != "ungateable"]
    lines = script_lines()
    nxt = [0x800]

    def fid():
        v = OWN | nxt[0]; nxt[0] += 1
        return v
    rec = collections.defaultdict(list)
    quests = {}
    ctrl = {"sig": "QUST", "fid": fid(), "edid": "FB_Controller"}
    rec["QUST"].append(ctrl)
    ask = {"sig": "QUST", "fid": fid(), "edid": "FB_AskParty"}
    rec["QUST"].append(ask)
    jobs, missing = [], []
    for t in talks:
        key = re.match(r"(\d+[a-z]?|TRIGGERS)", os.path.basename(t["file"])).group(1)
        if key not in quests:
            q = {"sig": "QUST", "fid": fid(), "edid": "FBQ_" + key, "talks": 0}
            quests[key] = q; rec["QUST"].append(q)
        q = quests[key]; q["talks"] += 1
        scen = {"sig": "SCEN", "fid": fid(), "edid": "FBS_" + t["id"], "quest": q["fid"], "talk": t["id"], "phases": []}
        rec["SCEN"].append(scen)
        for ln in lines.get(t["id"], []):
            wav = os.path.join(VOICE, SPK_DIR[ln["speaker"]], "%s_%02d.wav" % (t["id"], ln["nn"]))
            if not os.path.exists(wav):
                missing.append(wav); continue          # stage-direction-only line: no audio, no record
            sub = subtitle(ln["text"])
            if ln["speaker"] == "Luna":
                s = {"sig": "SNDR", "fid": fid(), "edid": "FBL_%s_%02d" % (t["id"], ln["nn"])}
                rel = "sound\\fx\\FollowerBanter\\Luna\\%s_%02d.xwm" % (t["id"], ln["nn"])
                s["file"] = rel; rec["SNDR"].append(s)
                scen["phases"].append({"kind": "luna", "sndr": s["fid"], "text": sub})
                jobs.append({"wav": wav, "text": sub, "dest": rel, "kind": "xwm"})
            else:
                topic = "FBT_%s_%02d" % (t["id"], ln["nn"])
                d = {"sig": "DIAL", "fid": fid(), "edid": topic, "quest": q["fid"]}
                i = {"sig": "INFO", "fid": fid(), "topic": d["fid"], "text": sub, "speaker": ln["speaker"]}
                rec["DIAL"].append(d); rec["INFO"].append(i)
                scen["phases"].append({"kind": "npc", "speaker": ln["speaker"], "topic": d["fid"], "text": sub})
                vt = table["followers"].get(ln["speaker"], {}).get("voice_edid")
                rel = "sound\\voice\\%s\\%s\\%s_%s_%08X_1.fuz" % (PLUGIN, vt or "?" + ln["speaker"], q["edid"], topic[:15], i["fid"] & 0xFFFFFF)
                jobs.append({"wav": wav, "text": sub, "dest": rel, "kind": "fuz", "voicetype": vt})
    for snd in list(rec["SNDR"]):                 # sound markers last, so no earlier FormID moves
        rec["SOUN"].append({"sig": "SOUN", "fid": fid(), "edid": "FBM_" + snd["edid"][4:], "sndr": snd["fid"]})
    # "What does everyone think?" (TRIGGERS.md section 7) - appended last, so earlier FormIDs never move
    ask_lines = []
    names = {"KAIDAN": "Kaidan", "GORE": "Gore", "VAL": "Val", "REMI": "Remi", "XELZAZ": "Xelzaz", "INIGO": "Inigo",
             "LUCIEN": "Lucien", "REDCAP": "Redcap", "SERANA": "Serana", "ASHE": "Ashe", "LUNA": "Luna"}
    tagrx = r"\s*\((together|after her secret)\)\s*$"
    for ln in open(os.path.join(SCR, "52 ASK THE PARTY LINES.txt"), encoding="utf-8"):
        m = re.match(r"^(EV-([A-Z]+)-([A-Z]+)-(\d+)):\s+(.+)$", ln.strip())
        if m and m.group(2) in names:
            tag = re.search(tagrx, m.group(5))
            ask_lines.append({"id": m.group(1), "speaker": names[m.group(2)], "slot": m.group(3),
                              "text": re.sub(tagrx, "", m.group(5)).strip(), "tag": tag.group(1) if tag else ""})
    br = {"sig": "DLBR", "fid": fid(), "edid": "FB_AskBranch", "quest": ask["fid"]}
    top = {"sig": "DIAL", "fid": fid(), "edid": "FB_AskTopic", "quest": ask["fid"], "branch": br["fid"]}
    br["topic"] = top["fid"]
    rec["DLBR"].append(br)
    rec["GLOB"] += [{"sig": "GLOB", "fid": fid(), "edid": e} for e in ("FB_AskState", "FB_AskKTog", "FB_AskAsheSecret")]
    luna = [a for a in ask_lines if a["speaker"] == "Luna"]
    infos = []
    for k, a in enumerate(a for a in ask_lines if a["speaker"] != "Luna"):
        i = {"sig": "INFO", "fid": fid(), "topic": top["fid"], "text": a["text"], "speaker": a["speaker"], "ask": a,
             "prompt": luna[k % len(luna)]["text"], "prompt_id": luna[k % len(luna)]["id"]}
        infos.append(i)
        vt = table["followers"][a["speaker"]]["voice_edid"]
        rel = "sound\\voice\\%s\\%s\\%s_%s_%08X_1.fuz" % (PLUGIN, vt, ask["edid"], top["edid"][:15], i["fid"] & 0xFFFFFF)
        jobs.append({"wav": os.path.join(VOICE, "_ASK", SPK_DIR[a["speaker"]], a["id"] + ".wav"), "text": a["text"],
                     "dest": rel, "kind": "fuz", "voicetype": vt, "ask": True})
    rec["ASKDIAL"].append(top)
    rec["ASKINFO"] += infos
    rec["ASKLUNA"] += luna
    json.dump({k: v for k, v in rec.items()}, open(os.path.join(OUT, "plan.json"), "w", encoding="utf-8"))
    with open(os.path.join(OUT, "voice_jobs.jsonl"), "w", encoding="utf-8") as f:
        for j in jobs:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    n = {k: len(v) for k, v in rec.items()}
    rep = ["plugin %s, masters %s, next free id %06X" % (PLUGIN, MASTERS, nxt[0])] + \
          ["%s %d" % kv for kv in sorted(n.items())] + ["TOTAL records %d" % sum(n.values()),
          "content quests %d (one per trigger file)" % len(quests), "voice jobs %d, lines without audio %d" % (len(jobs), len(missing)),
          "unknown voicetype jobs %d" % sum(1 for j in jobs if j["kind"] == "fuz" and not j["voicetype"])]
    open(os.path.join(OUT, "counts.txt"), "w").write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()

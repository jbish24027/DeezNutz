r"""Append Auri to the existing record plan (2026-12-20). Every old record keeps its FormID: ..\build\plan\plan.json is
copied as is and new records start at its next free id. Lines without a wav yet still get their records (silent build:
Fuz Ro D'oh times them); same texts -> same FormIDs, so voice files can be added later without moving anything.
Output: plan\plan.json, plan\voice_jobs.jsonl (new jobs carry "auri": true), plan\counts_auri.txt."""
import json, os, re, glob
import gen_plan as gp
H = gp.H; OLD = os.path.join(os.path.dirname(H), "build", "plan")
gp.SNAME["AURI"] = "Auri"; gp.SPK_DIR["Auri"] = "Auri"


def main():
    plan = json.load(open(os.path.join(OLD, "plan.json"), encoding="utf-8"))
    jobs = open(os.path.join(OLD, "voice_jobs.jsonl"), encoding="utf-8").read()
    table = json.load(open(os.path.join(H, "talk_table.json"), encoding="utf-8"))
    have = {s["talk"] for s in plan["SCEN"]}
    nxt = [(max(r["fid"] for k, v in plan.items() if k != "ASKLUNA" for r in v) & 0xFFFFFF) + 1]
    start = nxt[0]

    def fid():
        v = gp.OWN | nxt[0]; nxt[0] += 1
        return v
    lines = gp.script_lines()
    vt = table["followers"]
    ask = [q for q in plan["QUST"] if q["edid"] == "FB_AskParty"][0]
    quests, new, skipped, sounds = {}, [], [], []
    for t in table["talks"]:
        if t["status"] == "ungateable" or t["id"] in have:
            continue
        assert t["id"].startswith("AU"), t["id"]
        key = re.match(r"(\d+[a-z]?)", os.path.basename(t["file"])).group(1)
        if key not in quests:
            quests[key] = {"sig": "QUST", "fid": fid(), "edid": "FBQ_" + key, "talks": 0, "auri": True}
            plan["QUST"].append(quests[key])
        q = quests[key]; q["talks"] += 1
        sc = {"sig": "SCEN", "fid": fid(), "edid": "FBS_" + t["id"], "quest": q["fid"], "talk": t["id"], "phases": []}
        plan["SCEN"].append(sc)
        for ln in lines[t["id"]]:
            sub = gp.subtitle(ln["text"]).replace("\u2014", "-").replace("\u2026", "...")     # plain characters only: the game font shows a box otherwise
            if not sub:
                skipped.append("%s_%02d" % (t["id"], ln["nn"])); continue
            wav = os.path.join(gp.VOICE, gp.SPK_DIR[ln["speaker"]], "%s_%02d.wav" % (t["id"], ln["nn"]))
            if ln["speaker"] == "Luna":
                rel = "sound\\fx\\FollowerBanter\\Luna\\%s_%02d.xwm" % (t["id"], ln["nn"])
                s = {"sig": "SNDR", "fid": fid(), "edid": "FBL_%s_%02d" % (t["id"], ln["nn"]), "file": rel}
                plan["SNDR"].append(s); sounds.append(s)
                sc["phases"].append({"kind": "luna", "sndr": s["fid"], "text": sub})
                new.append({"wav": wav, "text": sub, "dest": rel, "kind": "xwm", "auri": True})
            else:
                top = "FBT_%s_%02d" % (t["id"], ln["nn"])
                d = {"sig": "DIAL", "fid": fid(), "edid": top, "quest": q["fid"]}
                i = {"sig": "INFO", "fid": fid(), "topic": d["fid"], "text": sub, "speaker": ln["speaker"]}
                plan["DIAL"].append(d); plan["INFO"].append(i)
                sc["phases"].append({"kind": "npc", "speaker": ln["speaker"], "topic": d["fid"], "text": sub})
                v = vt[ln["speaker"]]["voice_edid"]
                new.append({"wav": wav, "text": sub, "kind": "fuz", "voicetype": v, "auri": True,
                            "dest": "sound\\voice\\%s\\%s\\%s_%s_%08X_1.fuz" % (gp.PLUGIN, v, q["edid"], top[:15], i["fid"] & 0xFFFFFF)})
    for s in sounds:
        plan["SOUN"].append({"sig": "SOUN", "fid": fid(), "edid": "FBM_" + s["edid"][4:], "sndr": s["fid"]})
    # her answers to "What does everyone think?" and the "About my faith..." option
    g = {}
    for ln in open(glob.glob(os.path.join(gp.SCR, "64g*.txt"))[0], encoding="utf-8"):
        m = re.match(r"^EV-AURI-([A-Z-]+?)-(\d+):\s+(.+)$", ln.strip())
        if m:
            g.setdefault(m.group(1), []).append((m.group(0).split(":")[0], m.group(3).strip()))
    assert {k: len(v) for k, v in g.items()} == {"START": 4, "NOTHING": 8, "NOTNOW": 4, "FAITH-NOTNOW": 2}, g
    v = vt["Auri"]["voice_edid"]; topic = plan["ASKDIAL"][0]; luna = plan["ASKLUNA"]; k = len(plan["ASKINFO"])

    def job(i, edid, text, wavid):
        new.append({"wav": os.path.join(gp.VOICE, "_ASK", "Auri", wavid + ".wav"), "text": text, "kind": "fuz", "voicetype": v, "ask": True, "auri": True,
                    "dest": "sound\\voice\\%s\\%s\\%s_%s_%08X_1.fuz" % (gp.PLUGIN, v, ask["edid"], edid[:15], i["fid"] & 0xFFFFFF)})
    for slot in ("START", "NOTHING", "NOTNOW"):
        for wid, text in g[slot]:
            l = luna[k % len(luna)]; k += 1
            i = {"sig": "INFO", "fid": fid(), "topic": topic["fid"], "text": text, "speaker": "Auri", "prompt": l["text"], "prompt_id": l["id"],
                 "ask": {"id": wid, "speaker": "Auri", "slot": slot, "text": text, "tag": ""}}
            plan["ASKINFO"].append(i); job(i, topic["edid"], text, wid)
    plan["GLOB"].append({"sig": "GLOB", "fid": fid(), "edid": "FB_AskFaith"})
    br = {"sig": "DLBR", "fid": fid(), "edid": "FB_FaithBranch", "quest": ask["fid"]}
    ft = {"sig": "DIAL", "fid": fid(), "edid": "FB_FaithTopic", "quest": ask["fid"], "branch": br["fid"], "full": "About my faith..."}
    br["topic"] = ft["fid"]; plan["DLBR"].append(br); plan["FAITHDIAL"] = [ft]
    plan["FAITHINFO"] = [{"sig": "INFO", "fid": fid(), "topic": ft["fid"], "text": " ", "speaker": "Auri", "state": 1}]
    for wid, text in g["FAITH-NOTNOW"]:
        i = {"sig": "INFO", "fid": fid(), "topic": ft["fid"], "text": text, "speaker": "Auri", "state": 2}
        plan["FAITHINFO"].append(i); job(i, ft["edid"], text, wid)
    json.dump(plan, open(os.path.join(H, "plan", "plan.json"), "w", encoding="utf-8"))
    with open(os.path.join(H, "plan", "voice_jobs.jsonl"), "w", encoding="utf-8") as f:
        f.write(jobs if jobs.endswith("\n") else jobs + "\n")
        for j in new:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    rep = ["new ids %06X-%06X" % (start, nxt[0] - 1), "talks per quest " + str({q["edid"]: q["talks"] for q in quests.values()}),
           "new voice lines %d (Auri %d, Luna %d, others %d)" % (len(new), sum("\\Auri\\" in j["wav"] for j in new), sum(j["kind"] == "xwm" for j in new),
                                                               sum(j["kind"] == "fuz" and "\\Auri\\" not in j["wav"] for j in new)),
           "stage-direction-only lines skipped: %s" % skipped]
    open(os.path.join(H, "plan", "counts_auri.txt"), "w").write("\n".join(rep) + "\n"); print("\n".join(rep))


if __name__ == "__main__":
    main()

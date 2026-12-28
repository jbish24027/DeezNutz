r"""Write Authoria - Follower Banter.esp from build\plan\plan.json (FormIDs fixed by gen_plan.py).
Record layouts copied from real records: scenes/timer actions/phase fragments (Skyrim.esm MQGreybeardCallScene,
MQ302CouncilSceneRewardS), scene topics + INFO (HLIORemi.esp), quest aliases + VMAD (Authoria - Carry Me.esp),
SNDR (PC Head Tracking). Output goes to the staging folder D:\BANTER BUILD\, never into mods\."""
import json, os, re, struct, wave, sys

H = os.path.dirname(os.path.abspath(__file__))
OUT = r"C:\1. AUTHORIA\_tools\follower-banter\stage-20261220-auri\Authoria - Follower Banter.esp"
PLUGIN = "Authoria - Follower Banter.esp"
MASTERS = ["Skyrim.esm"]
FOLLOWERS = ["Kaidan", "Gore", "Val", "Remi", "Xelzaz", "Inigo", "Lucien", "Redcap", "Serana", "Ashe"]
FIDX = {n: i for i, n in enumerate(FOLLOWERS)}; FIDX["Auri"] = AURI = 12   # alias 12 exists only in FB_AskParty and the FBQ_64* quests
PLAYER_ALIAS = 10                       # content quests: aliases 0-9 followers, 10 player
PLAYERREF = 0x000014
VOICE_CAT = 0x0003F3E5                  # placeholder, replaced below from the EDID index (AudioCategoryVOCGeneral)
SOM = 0x000FE240                        # output model used by PC Head Tracking's SNDRs (Skyrim.esm)
SCENE_SCRIPT = "FB_SceneFrag"
TAIL = struct.pack("<HHHH", 0, 0, 44, 0)


def z(s):
    return s.encode("cp1252", "replace") + b"\x00"


def w(s):
    b = s.encode("cp1252", "replace")
    return struct.pack("<H", len(b)) + b


def sub(sig, data):
    if len(data) > 0xFFFF:
        return b"XXXX" + struct.pack("<HI", 4, len(data)) + sig + struct.pack("<H", 0) + data
    return sig + struct.pack("<H", len(data)) + data


def u32(v): return struct.pack("<I", v & 0xFFFFFFFF)
def i32(v): return struct.pack("<i", v)
def f32(v): return struct.pack("<f", v)


def record(sig, fid, body, flags=0):
    return sig + struct.pack("<III", len(body), flags, fid) + TAIL + body


def grup(label, gtype, content):
    return b"GRUP" + struct.pack("<I", 24 + len(content)) + label + struct.pack("<iHHI", gtype, 0, 0, 0) + content


def edid_index(name, typ):
    import glob
    for p in glob.glob(os.path.join(H, "edid_*.jsonl")):
        with open(p, encoding="utf-8") as f:
            next(f)
            for l in f:
                if ('"%s"' % name) in l:
                    r = json.loads(l)
                    if r.get("editorid") == name and r["type"] == typ:
                        return int(r["formid"].split(":")[0], 16)
    raise SystemExit("not in index: " + name)


def alias_block(aid, name, forced=None):
    flags = 0x2 | 0x8 | 0x80 | 0x200 | (0x800 if forced is None else 0)
    b = sub(b"ALST", u32(aid)) + sub(b"ALID", z(name)) + sub(b"FNAM", u32(flags))
    if forced is not None:
        b += sub(b"ALFR", u32(forced))
    return b + sub(b"VTCK", u32(0)) + sub(b"ALED", b"")


def quest(fid, edid, flags, aliases, vmad=None, priority=50, nxt=None):
    b = sub(b"EDID", z(edid))
    if vmad:
        b += sub(b"VMAD", vmad)
    b += sub(b"DNAM", struct.pack("<HBBII", flags, priority, 0xFF, 0, 0)) + sub(b"NEXT", b"")
    b += sub(b"ANAM", u32(nxt or len(aliases)))
    for a in aliases:
        b += a
    return record(b"QUST", fid, b)


def script_entry(name):
    return w(name) + b"\x00" + struct.pack("<H", 0)          # status 0, no properties


def controller_vmad(qfid):
    v = struct.pack("<hhH", 5, 2, 1) + script_entry("FB_Controller")
    v += b"\x02" + struct.pack("<H", 0) + w("")              # no quest fragments
    v += struct.pack("<H", 1)                                  # one alias with a script
    v += struct.pack("<Hh", 0, 0) + u32(qfid)                  # object: alias 0 of this quest
    v += struct.pack("<hhH", 5, 2, 1) + script_entry("FB_PlayerAlias")
    return v


def scene(s, talk_event, dur):
    phases = s["phases"]
    actors = sorted({FIDX[p["speaker"]] for p in phases if p["kind"] == "npc"})
    has_luna = any(p["kind"] == "luna" for p in phases)
    if has_luna:
        actors.append(PLAYER_ALIAS)
    bark = "on(COMBAT" in (talk_event or "")
    b = sub(b"EDID", z(s["edid"]))
    if has_luna:
        frs = [i for i, p in enumerate(phases) if p["kind"] == "luna"]
        v = struct.pack("<hhH", 5, 2, 1) + script_entry(SCENE_SCRIPT)
        v += b"\x02" + b"\x00" + w(SCENE_SCRIPT) + struct.pack("<H", len(frs))
        for i in frs:
            v += b"\x01" + bytes([i]) + b"\x00\x00\x00" + b"\x01" + w(SCENE_SCRIPT) + w("Fragment_%d" % i)
        b += sub(b"VMAD", v)
    b += sub(b"FNAM", u32(0x4))
    for _ in phases:
        b += sub(b"HNAM", b"") + sub(b"NAM0", b"\x00") + sub(b"NEXT", b"") + sub(b"NEXT", b"") + sub(b"WNAM", u32(200)) + sub(b"HNAM", b"")
    beh = 0x22 if bark else 0x2A                               # DeathEnd | DialogueEnd (| CombatEnd)
    for a in actors:
        b += sub(b"ALID", u32(a)) + sub(b"LNAM", u32(0)) + sub(b"DNAM", u32(beh))
    prev = None
    for i, p in enumerate(phases):
        me = PLAYER_ALIAS if p["kind"] == "luna" else FIDX[p["speaker"]]
        others = [a for a in actors if a != me]
        look = prev if prev is not None and prev != me else (others[0] if others else -1)
        if p["kind"] == "luna":
            b += sub(b"ANAM", struct.pack("<H", 2)) + sub(b"NAM0", b"\x00") + sub(b"ALID", u32(me)) + sub(b"INAM", u32(i + 1)) \
                + sub(b"SNAM", u32(i)) + sub(b"ENAM", u32(i)) + sub(b"SNAM", f32(dur(p) + 0.35)) + sub(b"ANAM", b"")
        else:
            b += sub(b"ANAM", struct.pack("<H", 0)) + sub(b"NAM0", b"\x00") + sub(b"ALID", u32(me)) + sub(b"INAM", u32(i + 1)) \
                + sub(b"SNAM", u32(i)) + sub(b"ENAM", u32(i)) + sub(b"DATA", u32(p["topic"])) + sub(b"HTID", i32(look)) \
                + sub(b"DMAX", f32(10.0)) + sub(b"DMIN", f32(1.0)) + sub(b"DEMO", u32(0)) + sub(b"DEVA", u32(0)) + sub(b"ANAM", b"")
        prev = me
    b += sub(b"PNAM", u32(s["quest"])) + sub(b"INAM", u32(len(phases))) + sub(b"VNAM", u32(3) * 4)
    return record(b"SCEN", s["fid"], b)


def topic(d, n_info=1):
    b = sub(b"EDID", z(d["edid"])) + sub(b"PNAM", f32(50.0)) + sub(b"QNAM", u32(d["quest"])) \
        + sub(b"DATA", bytes([0, 2]) + struct.pack("<H", 14)) + sub(b"SNAM", b"SCEN") + sub(b"TIFC", u32(n_info))
    return record(b"DIAL", d["fid"], b)


def info(i):
    b = sub(b"ENAM", u32(0)) + sub(b"PNAM", u32(0)) + sub(b"CNAM", b"\x00") \
        + sub(b"TRDT", struct.pack("<IIIB3sIB3s", 0, 50, 0, 1, b"\0\0\0", 0, 1, b"\0\0\0")) \
        + sub(b"NAM1", z(i["text"])) + sub(b"NAM2", b"\x00") + sub(b"NAM3", b"\x00")
    return record(b"INFO", i["fid"], b)


def sndr(s, cat):
    b = sub(b"EDID", z(s["edid"])) + sub(b"CNAM", u32(0x1EEF540A)) + sub(b"GNAM", u32(cat)) \
        + sub(b"ANAM", z("data\\" + s["file"])) + sub(b"ONAM", u32(SOM)) + sub(b"LNAM", u32(0)) \
        + sub(b"BNAM", struct.pack("<bbBbH", 0, 0, 0x80, 0, 0))
    return record(b"SNDR", s["fid"], b)


def soun(m):
    b = sub(b"EDID", z(m["edid"])) + sub(b"OBND", bytes(12)) + sub(b"SDSC", u32(m["sndr"]))
    return record(b"SOUN", m["fid"], b)


# ---------------- "What does everyone think?" ----------------
F_GETGLOBALVALUE, F_GETISALIASREF = 74, 566
SLOT_STATE = {"NOTNOW": 0, "NOTHING": 1, "START": 2}


def ctda(func, p1, value, op=0):
    """32-byte condition: op<<5 flags, float compare value, function, param1, param2, run-on subject, ref, param3."""
    return sub(b"CTDA", struct.pack("<B3sfHHIIIIi", op << 5, b"\0\0\0", float(value), func, 0, p1, 0, 0, 0, -1))


def glob_rec(g):
    b = sub(b"EDID", z(g["edid"])) + sub(b"FNAM", b"s") + sub(b"FLTV", f32(0.0))
    return record(b"GLOB", g["fid"], b)


def branch(br):
    b = sub(b"EDID", z(br["edid"])) + sub(b"QNAM", u32(br["quest"])) + sub(b"TNAM", u32(0)) \
        + sub(b"DNAM", u32(1)) + sub(b"SNAM", u32(br["topic"]))
    return record(b"DLBR", br["fid"], b)


def ask_topic(d, n):
    b = sub(b"EDID", z(d["edid"])) + sub(b"FULL", z(d.get("full", "What does everyone think?"))) + sub(b"PNAM", f32(50.0)) \
        + sub(b"BNAM", u32(d["branch"])) + sub(b"QNAM", u32(d["quest"])) + sub(b"DATA", bytes([0, 0]) + struct.pack("<H", 0)) \
        + sub(b"SNAM", b"CUST") + sub(b"TIFC", u32(n))
    return record(b"DIAL", d["fid"], b)


def ask_info(i, last_in_group, globs):
    a = i["ask"]
    v = struct.pack("<hhH", 5, 2, 1) + script_entry("FB_AskFrag") + b"\x02" + b"\x02" + w("FB_AskFrag") \
        + b"\x01" + w("FB_AskFrag") + w("Fragment_0")
    flags = 0x2 | (0x20 if last_in_group else 0) | (0x1 if a["slot"] == "START" else 0)   # Random, Random End, Goodbye
    b = sub(b"VMAD", v) + sub(b"ENAM", struct.pack("<HH", flags, 0)) + sub(b"PNAM", u32(0)) + sub(b"CNAM", b"\x00") \
        + sub(b"TRDT", struct.pack("<IIIB3sIB3s", 0, 50, 0, 1, b"\0\0\0", 0, 1, b"\0\0\0")) \
        + sub(b"NAM1", z(a["text"])) + sub(b"NAM2", b"\x00") + sub(b"NAM3", b"\x00")
    b += ctda(F_GETISALIASREF, FIDX[a["speaker"]], 1.0)
    b += ctda(F_GETGLOBALVALUE, globs["FB_AskState"], SLOT_STATE[a["slot"]])
    if a["tag"] == "together":
        b += ctda(F_GETGLOBALVALUE, globs["FB_AskKTog"], 1.0)
    elif a["tag"] == "after her secret":
        b += ctda(F_GETGLOBALVALUE, globs["FB_AskAsheSecret"], 1.0)
    b += sub(b"RNAM", z(i["prompt"]))
    return record(b"INFO", i["fid"], b)


def faith_info(i, n, globs):
    """"About my faith...": state 1 = she listens (blank line, then the telling talk starts), 2 = not now."""
    flags = 0x1 if i["state"] == 1 else 0x2 | (0x20 if n else 0)
    b = b""
    if i["state"] == 1:
        b = sub(b"VMAD", struct.pack("<hhH", 5, 2, 1) + script_entry("FB_FaithFrag") + b"\x02" + b"\x02" + w("FB_FaithFrag")
                + b"\x01" + w("FB_FaithFrag") + w("Fragment_0"))
    b += sub(b"ENAM", struct.pack("<HH", flags, 0)) + sub(b"PNAM", u32(0)) + sub(b"CNAM", b"\x00") \
        + sub(b"TRDT", struct.pack("<IIIB3sIB3s", 0, 50, 0, 1, b"\0\0\0", 0, 1, b"\0\0\0")) \
        + sub(b"NAM1", z(i["text"])) + sub(b"NAM2", b"\x00") + sub(b"NAM3", b"\x00")
    b += ctda(F_GETISALIASREF, AURI, 1.0) + ctda(F_GETGLOBALVALUE, globs["FB_AskFaith"], i["state"])
    return record(b"INFO", i["fid"], b)


def main():
    plan = json.load(open(os.path.join(H, "plan", "plan.json"), encoding="utf-8"))
    table = {t["id"]: t for t in json.load(open(os.path.join(H, "talk_table.json"), encoding="utf-8"))["talks"]}
    jobs = {}
    for l in open(os.path.join(H, "plan", "voice_jobs.jsonl"), encoding="utf-8"):
        j = json.loads(l)
        if j["kind"] == "xwm":
            jobs[j["dest"]] = j["wav"]

    def dur_of(sndr_fid):
        s = sfile[sndr_fid]
        if not os.path.exists(jobs[s]):                       # not voiced yet: time the line from its words
            return max(1.5, len(stext[sndr_fid].split()) / 2.6 + 0.6)
        with wave.open(jobs[s]) as x:
            return x.getnframes() / float(x.getframerate())
    sfile = {s["fid"]: s["file"] for s in plan.get("SNDR", [])}
    stext = {p["sndr"]: p["text"] for s in plan["SCEN"] for p in s["phases"] if p["kind"] == "luna"}
    cat = int(sys.argv[1], 16) if len(sys.argv) > 1 else None
    if cat is None:
        raise SystemExit("pass the voice SoundCategory FormID (hex, Skyrim.esm) as argument")
    qs, ctrl_fid = [], None
    for q in plan["QUST"]:
        if q["edid"] == "FB_Controller":
            ctrl_fid = q["fid"]
            qs.append(quest(q["fid"], q["edid"], 0x0001, [alias_block(0, "Player", PLAYERREF)], controller_vmad(q["fid"])))
        elif q["edid"] == "FB_AskParty":
            qs.append(quest(q["fid"], q["edid"], 0, [alias_block(k, n) for n, k in FIDX.items()], priority=60, nxt=AURI + 1))
        else:
            al = [alias_block(k, n) for k, n in enumerate(FOLLOWERS)] + [alias_block(PLAYER_ALIAS, "Player", PLAYERREF)]
            if q.get("auri"):
                al.append(alias_block(AURI, "Auri"))
            qs.append(quest(q["fid"], q["edid"], 0, al, nxt=AURI + 1 if q.get("auri") else None))
    infos = {i["topic"]: i for i in plan["INFO"]}
    globs = {g["edid"]: g["fid"] for g in plan["GLOB"]}
    ai = plan["ASKINFO"]
    ask = b"".join(ask_info(i, k + 1 == len(ai) or (ai[k + 1]["speaker"], ai[k + 1]["ask"]["slot"]) != (i["speaker"], i["ask"]["slot"]), globs)
                   for k, i in enumerate(ai))
    dial = b"".join(ask_topic(d, len(ai)) + grup(u32(d["fid"]), 7, ask) for d in plan["ASKDIAL"])
    fi = plan["FAITHINFO"]
    dial += b"".join(ask_topic(d, len(fi)) + grup(u32(d["fid"]), 7, b"".join(faith_info(i, k + 1 == len(fi), globs) for k, i in enumerate(fi))) for d in plan["FAITHDIAL"])
    dial += b"".join(topic(d) + grup(u32(d["fid"]), 7, info(infos[d["fid"]])) for d in plan["DIAL"])
    scen = b"".join(scene(s, table[s["talk"]]["event"], lambda p: dur_of(p["sndr"])) for s in plan["SCEN"])
    snd = b"".join(sndr(s, cat) for s in plan["SNDR"])
    sou = b"".join(soun(m) for m in plan.get("SOUN", []))
    gl = b"".join(glob_rec(g) for g in plan["GLOB"])
    groups = grup(b"GLOB", 0, gl) + grup(b"SOUN", 0, sou) + grup(b"DIAL", 0, dial) + grup(b"QUST", 0, b"".join(qs)) \
        + grup(b"DLBR", 0, b"".join(branch(b) for b in plan["DLBR"])) + grup(b"SCEN", 0, scen) + grup(b"SNDR", 0, snd)
    recs = [r for k, v in plan.items() if k != "ASKLUNA" for r in v]
    nrec = len(recs) + len(plan["DIAL"]) + len(plan["ASKDIAL"]) + len(plan["FAITHDIAL"]) + 7      # records + topic-children groups + top groups
    hdr = sub(b"HEDR", struct.pack("<fII", 1.7, nrec, (max(r["fid"] for r in recs) + 1) & 0xFFFFFF)) \
        + sub(b"CNAM", z("Authoria")) + sub(b"SNAM", z("Follower banter: %s party talks." % format(len(plan["SCEN"]), ",")))
    for m in MASTERS:
        hdr += sub(b"MAST", z(m)) + sub(b"DATA", struct.pack("<Q", 0))
    tes4 = b"TES4" + struct.pack("<III", len(hdr), 0, 0) + TAIL + hdr
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(tes4 + groups)
    print("wrote", OUT, os.path.getsize(OUT), "bytes,", nrec, "records+groups")


if __name__ == "__main__":
    main()

r"""Step 1 of the banter build: parse every trigger row into one machine-readable talk table.
Inputs : triggers\*.md + TRIGGERS.md section 5 tables, the scripts (who actually speaks), EDID dumps from houseCARL.
Outputs: build\talks.jsonl (one talk per line), build\codes.json (gate code -> definition + parsed refs),
         build\report.txt (coverage + what still needs a human/houseCARL look)."""
import re, glob, json, os, collections, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FB = os.path.dirname(HERE)
TRIG = os.path.join(FB, "triggers")
SCR = r"C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS"
EDID = sys.argv[1:] or glob.glob(os.path.join(HERE, "edid_*.jsonl"))

LETTER = {"K": "Kaidan", "G": "Gore", "V": "Val", "R": "Remi", "X": "Xelzaz", "I": "Inigo", "L": "Lucien",
          "C": "Redcap", "S": "Serana", "A": "Ashe", "SE": "Serana", "AS": "Ashe",
          "P": "Luna", "U": "Luna", "+Luna": "Luna", "+Lu": "Luna"}
SNAME = {"KAIDAN": "Kaidan", "LUNA": "Luna", "GORE": "Gore", "VAL": "Val", "LUCIEN": "Lucien", "REMI": "Remi",
         "INIGO": "Inigo", "XELZAZ": "Xelzaz", "REDCAP": "Redcap", "SERANA": "Serana", "ASHE": "Ashe"}
ROW = re.compile(r"^\|\s*([A-Z]{1,4}\d{1,4}[a-z]?)\s*\|([^|]*)\|([^|]*)\|(.*)\|\s*$")
DEF = re.compile(r"`([A-Z][A-Z0-9_+:]*[A-Z0-9_+])`(?:\s*\([^)]{0,40}\))?\s*=\s*")
TDEF = re.compile(r"^\|\s*`?([A-Z][A-Z0-9_]*[A-Z0-9])`?\s*\|\s*([^|]{8,})\|")
FID = re.compile(r"\b([0-9A-Fa-f]{6}):([\w .'&()-]+?\.(?:esm|esp|esl))", re.I)
AFTER = re.compile(r"after[: ]\s*((?:[A-Z]{1,4}\d{1,4}[a-z]?(?:\+\d+h)?(?:\s*(?:,|and|or|/)\s*)?)+)")
STAGE_PRIM = [
    (re.compile(r"\b([A-Za-z]\w{2,})\s+(?:stage\s+)?(\d+)\s+not done"), "notdone"),
    (re.compile(r"\b([A-Za-z]\w{2,})\s+(?:stage\s+)?(\d+)\s+done"), "done"),
    (re.compile(r"\b([A-Za-z]\w{2,})\s+(?:stage\s+)?(\d+)\s*\.\.\s*(\d+)"), "range"),
    (re.compile(r"\b([A-Za-z]\w{2,})\s+(?:stage\s+)?(>=|<=|==|!=|<|>)\s*(-?\d+(?:\.\d+)?)"), "cmp"),
    (re.compile(r"\b([A-Za-z]\w{2,})\s+(?:is\s+)?(not running|running|not completed|completed)"), "state"),
]


def load_edids():
    idx = collections.defaultdict(list)
    for p in EDID:
        with open(p, encoding="utf-8") as f:
            next(f)
            for ln in f:
                r = json.loads(ln)
                e = r.get("editorid")
                if e:
                    idx[e.lower()].append((r["formid"], r["type"], r.get("name", "")))
    return idx


def script_talks():
    talks = collections.OrderedDict()
    hdr = re.compile(r"^([A-Z]{1,4}\d{1,4}[a-z]?)\.\s+(.+)$")
    spk = re.compile(r"^([A-Z][A-Z ]{1,12}):\s+(.+)$")
    files = glob.glob(os.path.join(SCR, "*.txt")) + glob.glob(r"C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER - SCRIPT*.txt")
    for f in sorted(files):
        cur = None
        for ln in open(f, encoding="utf-8", errors="replace"):
            ln = ln.rstrip()
            m = hdr.match(ln)
            if m:
                cur = m.group(1)
                talks[cur] = {"file": os.path.basename(f), "title": m.group(2), "speakers": [], "lines": 0}
                continue
            m = spk.match(ln)
            if m and cur:
                s = SNAME.get(m.group(1).strip(), m.group(1).strip())
                t = talks[cur]
                t["lines"] += 1
                if s not in t["speakers"]:
                    t["speakers"].append(s)
    return talks


def parse_defs(text, fname, defs):
    for ln in text.splitlines():
        m = TDEF.match(ln)
        if m and not re.match(r"[A-Z]{1,4}\d", m.group(1)) and m.group(1) not in ("ID", "CODE"):
            defs[m.group(1)].append({"file": fname, "def": m.group(2).strip()})
        ms = list(DEF.finditer(ln))
        for i, m in enumerate(ms):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(ln)
            body = ln[m.end():end].strip().rstrip(";,. ")
            defs[m.group(1)].append({"file": fname, "def": body})


def prims(text, idx):
    """Pull machine-readable pieces out of free text. Returns (list of prims, residue text)."""
    out, res = [], text
    for m in FID.finditer(text):
        out.append({"k": "form", "fid": "%s:%s" % (m.group(1).upper(), m.group(2))})
    for rx, kind in STAGE_PRIM:
        for m in rx.finditer(text):
            name = m.group(1)
            hit = idx.get(name.lower())
            if not hit:
                continue
            p = {"k": kind, "edid": name, "fid": hit[0][0], "type": hit[0][1], "args": list(m.groups()[1:])}
            if len(hit) > 1:
                p["ambiguous"] = len(hit)
            out.append(p)
            res = res.replace(m.group(0), " ")
    for m in re.finditer(r"\b([A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)*[A-Za-z0-9])\b", res):
        w = m.group(1)
        if len(w) < 5 or not (re.search(r"\d|_|[a-z][A-Z]", w)):
            continue
        hit = idx.get(w.lower())
        if hit:
            out.append({"k": "ref", "edid": w, "fid": hit[0][0], "type": hit[0][1]})
    return out


def main():
    idx = load_edids()
    scripts = script_talks()
    defs = collections.defaultdict(list)
    rows = []
    srcs = sorted(glob.glob(os.path.join(TRIG, "*.md"))) + [os.path.join(FB, "TRIGGERS.md")]
    for p in srcs:
        fname = os.path.basename(p)
        text = open(p, encoding="utf-8").read()
        parse_defs(text, fname, defs)
        for ln in text.splitlines():
            m = ROW.match(ln)
            if m:
                rows.append((fname, [m.group(1)] + [c.strip() for c in m.groups()[1:]]))
    known = set(defs)
    codes = {}
    for c, ds in defs.items():
        codes[c] = {"defs": ds, "prims": prims(" ".join(d["def"] for d in ds), idx),
                    "unc": bool(re.search(r"\[(unc|unconfirmed|inferred)", " ".join(d["def"] for d in ds), re.I)),
                    "conflict": len({d["def"] for d in ds}) > 1}
    talks, seen = [], set()
    stats = collections.Counter()
    tokpat = re.compile(r"`?\b([A-Z][A-Z0-9_]*[A-Z0-9](?:[+:][A-Za-z0-9_]+)*\+?)`?")
    for fname, (tid, spk, typ, gates) in rows:
        if tid in seen:
            stats["dup_row"] += 1
            continue
        seen.add(tid)
        sc = scripts.get(tid)
        luna = bool(re.search(r"\bP\b|\bU\b|\+Lu", spk)) or (sc and "Luna" in sc["speakers"])
        tspk = [LETTER[t] for t in re.findall(r"\+Luna|\+Lu|\b[A-Z]{1,2}\b", spk) if t in LETTER]
        after = []
        for m in AFTER.finditer(gates):
            after += re.findall(r"[A-Z]{1,4}\d{1,4}[a-z]?(?:\+\d+h)?", m.group(1))
        meets = bool(re.search(r"after meets|first meeting", gates))
        g = AFTER.sub(" ", gates)
        used = [t for t in tokpat.findall(g) + tokpat.findall(typ) if t in known]
        unc = re.findall(r"\[(?:unc|unconfirmed|inferred)[^\]]*\]", gates + " " + typ, re.I)
        t = {"id": tid, "file": fname, "type": "T" if typ.startswith("T") else "E", "event": typ, "gates": gates,
             "codes": sorted(set(used)), "after": after, "meets": meets, "luna": bool(luna),
             "speakers": [s for s in (sc["speakers"] if sc else tspk) if s != "Luna"],
             "trigger_speakers": tspk, "lines": sc["lines"] if sc else 0, "in_script": bool(sc),
             "prims": prims(gates + " | " + typ, idx), "unc": unc}
        talks.append(t)
        stats["rows"] += 1
        stats["unc_rows"] += bool(unc)
        stats["no_script"] += not sc
    missing = [k for k in scripts if k not in seen]
    with open(os.path.join(HERE, "talks.jsonl"), "w", encoding="utf-8") as f:
        for t in talks:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")
    json.dump(codes, open(os.path.join(HERE, "codes.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    used_codes = collections.Counter(c for t in talks for c in t["codes"])
    rep = ["rows %d, scripts %d, script talks with no trigger row %d, rows with no script %d" %
           (stats["rows"], len(scripts), len(missing), stats["no_script"]),
           "duplicate rows skipped %d; rows with [unc] marks %d" % (stats["dup_row"], stats["unc_rows"]),
           "codes defined %d, used %d, unc %d, conflicting defs %d" % (len(codes), len(used_codes),
           sum(codes[c]["unc"] for c in used_codes), sum(codes[c]["conflict"] for c in used_codes)),
           "missing trigger rows: " + " ".join(missing[:200])]
    open(os.path.join(HERE, "report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()

r"""Auto-draft each row's gate/event in the gate language (GATE-DSL.md). Rows whose text has anything the drafter
cannot map get a `residue` list; those rows need a human/agent pass. Writes build\drafts\<trigger file>.json."""
import json, re, os, collections

H = os.path.dirname(os.path.abspath(__file__))
codes = json.load(open(os.path.join(H, "codes.json"), encoding="utf-8"))
AFTER = re.compile(r"after[: ]\s*((?:[A-Z]{1,4}\d{1,4}[a-z]?(?:\+\d+h)?(?:\s*(?:,|and|/)\s*)?)+)")
STATE_WORDS = {"CAMP", "NIGHT", "INN", "MORNING", "SNOW", "RAIN", "HOUSE", "WILD", "WATER", "CITY", "CLEARNIGHT",
               "CRYPT", "DWEMER", "CAVE", "PREDAWN", "STORM", "FALMER", "GIANT", "AURORA", "RIVERWOOD", "HELGEN_LOC",
               "BARDS_COLLEGE", "TEMPLE_MARA_RIFTEN", "MARKET", "FOG", "SUNNY", "CLEARDAY", "SUNSET", "MIDNIGHT", "DUSK",
               "EVENING", "AFTERNOON", "COLD", "FREEZING", "HEAT", "WIND", "RIDING", "exterior", "interior"}
ENGINE = {"AFTERFIGHT": "AFTERFIGHT", "COMBAT": "COMBAT"}
os.makedirs(os.path.join(H, "drafts"), exist_ok=True)
out = collections.defaultdict(dict)
need = collections.Counter()
for ln in open(os.path.join(H, "talks.jsonl"), encoding="utf-8"):
    t = json.loads(ln)
    parts, residue = [], []
    for a in t["after"]:
        m = re.match(r"(\w+?)\+(\d+)h$", a)
        parts.append("played(%s) & hours_since(\"played:%s\") >= %s" % (m.group(1), m.group(1), m.group(2)) if m else "played(%s)" % a)
    g = AFTER.sub(" ", t["gates"])
    g = re.sub(r"after meets|first meeting|^\s*[—-]\s*$", " ", g)
    for c in sorted(t["codes"], key=len, reverse=True):
        if re.search(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % re.escape(c), g):
            parts.append("code(%s)" % c)
            g = re.sub(r"(?<![A-Za-z0-9_])`?%s`?(?![A-Za-z0-9_])" % re.escape(c), " ", g)
    for cl in re.split(r";", g):
        cl = re.sub(r"[\s`*]+", " ", cl).strip(" .,")
        if cl and not re.fullmatch(r"(and|or|,|\s)*", cl):
            residue.append(cl)
    ev = None
    if t["type"] == "E":
        e = t["event"][1:].strip()
        toks = re.findall(r"[A-Za-z_]+(?::[A-Za-z_]+)?", e)
        evp, eres = [], []
        for tok in re.split(r"\s*\+\s*|\s+", e):
            tok = tok.strip("`*")
            if not tok:
                continue
            head = tok.split(":")[0]
            if head in ENGINE:
                cls = tok.split(":", 1)[1] if ":" in tok else None
                evp.insert(0, 'on(%s%s)' % (ENGINE[head], ', "%s"' % cls if cls and cls != "any" else ""))
            elif tok in codes:
                evp.append("code(%s)" % tok)
            elif tok in STATE_WORDS:
                evp.append("code(%s)" % tok)
            else:
                eres.append(tok)
        if eres:
            residue.append("EVENT: " + e)
        if not any(p.startswith("on(") for p in evp):
            evp.insert(0, "on(STATE)")
        ev = " & ".join(evp)
    rec = {"gate": " & ".join(parts) or "true", "event": ev}
    if residue:
        rec["residue"] = residue
        need[t["file"]] += 1
    if t["unc"]:
        rec["unc"] = t["unc"]
    out[t["file"]][t["id"]] = rec
for f, rows in out.items():
    json.dump(rows, open(os.path.join(H, "drafts", f.replace(".md", ".json")), "w", encoding="utf-8"), indent=0, ensure_ascii=False)
print("rows needing a pass:", sum(need.values()), "of", sum(len(v) for v in out.values()))
for f, n in sorted(need.items(), key=lambda x: -x[1])[:80]:
    print(n, len(out[f]), f)

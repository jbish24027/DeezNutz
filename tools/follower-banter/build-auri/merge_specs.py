r"""Merge build\spec\*.json into one talk table and check it.
Checks: every talk has a row; every expression parses in the gate language; every FormID resolves (EDID index or
houseCARL-confirmed list); every code(X) is defined; every played(X) names a real talk.
Writes build\talk_table.json and build\merge_report.txt."""
import json, re, os, glob, collections

H = os.path.dirname(os.path.abspath(__file__))
FOLLOW = {"Kaidan", "Gore", "Val", "Remi", "Xelzaz", "Inigo", "Lucien", "Redcap", "Serana", "Ashe", "Auri", "player", "target"}
ATOMS = {"done", "stage", "running", "completed", "glob", "rank", "infac", "dead", "disabled", "inloc", "loctype", "ws",
         "cell", "near", "nearnpc", "nearkw", "follows", "item", "spell", "haskw", "race", "av", "avpct", "weather",
         "plugin", "flag", "count", "hours_since", "polls_since", "heard", "sint", "nearobj", "played", "code", "todo", "on",
         "scene", "pkg", "restrained", "lay", "teammate", "vmvar", "objd", "objc", "equipped", "name"}
BARE = {"interior", "exterior", "rain", "snow", "pleasant", "cloudy", "wind", "hour", "month", "day", "sneaking",
        "riding", "swimming", "sleeping", "vampire", "werewolf", "level", "true", "false", "weather", "moving", "boss"}
TOK = re.compile(r"""\s*(?:(?P<fid>[0-9A-Fa-f]{6}:[^,()&|!\[\]]+?\.(?:esm|esp|esl))
                    |(?P<str>"[^"]*"|'[^']*')|(?P<qid>[0-9A-Za-z_]+::[A-Za-z_][A-Za-z0-9_+:'-]*)|(?P<num>-?\d+(?:\.\d+)?)|(?P<op>\.\.|==|!=|>=|<=|[<>&|!(),\[\]+*-])
                    |(?P<id>[A-Za-z_][A-Za-z0-9_+:'-]*(?:::[A-Za-z0-9_+:'-]+)?))""", re.X)


class Bad(Exception):
    pass


def tokenize(s):
    pos, out = 0, []
    s = s.strip()
    while pos < len(s):
        m = TOK.match(s, pos)
        if not m or m.end() == pos:
            raise Bad("cannot read at: " + s[pos:pos + 30])
        k = m.lastgroup
        out.append(("id" if k == "qid" else k, m.group(k)))
        pos = m.end()
    return out


class P:
    """Recursive-descent check of: expr := or ; or := and ('|' and)* ; and := un ('&' un)* ;
    un := '!' un | cmp ; cmp := prim (relop prim | 'in' (range|set))? ; prim := atom | '(' expr ')' | num | str"""
    def __init__(self, toks, refs):
        self.t, self.i, self.refs = toks, 0, refs

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def eat(self, v=None):
        k, x = self.peek()
        if v is not None and x != v:
            raise Bad("expected %s got %s" % (v, x))
        self.i += 1
        return k, x

    def expr(self):
        self.andx()
        while self.peek()[1] == "|":
            self.eat(); self.andx()

    def andx(self):
        self.un()
        while self.peek()[1] == "&":
            self.eat(); self.un()

    def un(self):
        if self.peek()[1] == "!":
            self.eat(); self.un()
        else:
            self.cmp()

    def cmp(self):
        self.arith()
        k, x = self.peek()
        if x in ("==", "!=", ">=", "<=", "<", ">", "contains"):
            self.eat(); self.arith()
        elif x == "in":
            self.eat()
            if self.peek()[1] == "[":
                self.eat()
                while self.peek()[1] != "]":
                    self.prim()
                    if self.peek()[1] == ",":
                        self.eat()
                self.eat("]")
            else:
                self.prim(); self.eat(".."); self.prim()

    def arith(self):
        self.prim()
        while self.peek()[1] in ("+", "-", "*"):
            self.eat(); self.prim()

    def prim(self):
        k, x = self.eat()
        if x == "[":
            while self.peek()[1] != "]":
                if self.peek()[0] is None:
                    raise Bad("unclosed [")
                self.prim()
                if self.peek()[1] == ",":
                    self.eat()
            self.eat("]"); return
        if x == "(":
            self.expr(); self.eat(")"); return
        if k in ("num", "str"):
            return
        if k == "fid":
            self.refs["fid"].add(x.upper()[:7] + x[7:]); return
        if k == "id":
            if (x in BARE or x in FOLLOW) and not (x in ATOMS and self.peek()[1] == "("):
                return
            if x in ATOMS and self.peek()[1] == "(":
                self.eat("(")
                args = []
                while self.peek()[1] != ")":
                    if self.peek()[0] is None:
                        raise Bad("unclosed " + x)
                    if x in ("code", "played", "heard", "on") and self.peek()[0] == "id":
                        args.append(self.eat()[1])
                    else:
                        self.prim()
                    if self.peek()[1] == ",":
                        self.eat()
                self.eat(")")
                if x == "code" and args:
                    self.refs["code"].add(args[0])
                if x in ("played", "heard") and args:
                    self.refs["played"].add(args[0])
                if x == "on" and args:
                    self.refs["on"].add(args[0])
                return
            raise Bad("unknown word " + x)
        raise Bad("unexpected " + str(x))


def norm(expr):
    if not expr:
        return expr
    return re.sub(r"code\(([A-Za-z_:+]+?)\s*(>=|<=|==|>|<)\s*(\d+)\)", lambda m: 'count("%s") %s %s' % (m.group(1).lower(), m.group(2), m.group(3)), expr)


def check(expr, refs):
    if expr is None or expr == "":
        return None
    expr = norm(expr)
    toks = tokenize(expr)
    p = P(toks, refs)
    p.expr()
    if p.i != len(toks):
        raise Bad("left over: " + " ".join(t[1] for t in toks[p.i:p.i + 5]))
    return None


def main():
    talks = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(H, "talks.jsonl"), encoding="utf-8")}
    idx = set()
    for p in glob.glob(os.path.join(H, "edid_*.jsonl")):
        with open(p, encoding="utf-8") as f:
            next(f)
            for l in f:
                idx.add(json.loads(l)["formid"].upper())
    extra = os.path.join(H, "known_fids.txt")   # FormIDs confirmed via houseCARL that the index does not hold
    if os.path.exists(extra):
        idx |= {re.match(r"(.+?.(?:esm|esp|esl))", l).group(1).upper() for l in open(extra, encoding="utf-8") if l.strip()}
    codes, rules, rows, flags, events, resolved, errs = {}, [], {}, [], [], [], []
    code_owner = collections.defaultdict(list)
    glob_extra = {}
    specdefs = {}
    specs = sorted(glob.glob(os.path.join(H, "spec", "*.json")))
    fix = json.load(open(os.path.join(H, "spec", "zz_FIXUPS.json"), encoding="utf-8"))
    for p in specs:
        s = json.load(open(p, encoding="utf-8"))
        fn = os.path.basename(p)[:-5].split(" ")[0]
        specdefs[fn] = {c: (fix["codes"][c] if c in fix["codes"] else v) for c, v in s.get("codes", {}).items()}
        for c in s.get("codes", {}):
            code_owner[c].append(fn)
        for r in s.get("rules", []):
            rules.append(dict(r, file=fn))
        for rid, v in s.get("rows", {}).items():
            if rid in rows and not fn.startswith("zz_"):
                errs.append("row %s in two specs" % rid)
            rows[rid] = {"gate": v[0], "event": v[1], "status": v[2], "note": v[3] if len(v) > 3 else "", "spec": fn}
        flags += s.get("flags", []); events += s.get("new_events", []); resolved += s.get("resolved", [])
        for k in ("world_quiet", "free", "followers", "meets", "meets_own", "priority", "faith_ask"):
            if k in s:
                glob_extra[k] = s[k]
    ambiguous = set()

    def owner(c, fn):
        if c in specdefs.get(fn, {}):
            return fn
        num = re.match(r"(\d+)", fn)
        if num:
            for sib in sorted(specdefs):
                if sib != fn and re.fullmatch(num.group(1) + r"[a-z]?", sib) and c in specdefs[sib] and sib < fn:
                    return sib
        for g in ("zz_FIXUPS", "TRIGGERS"):
            if c in specdefs.get(g, {}):
                return g
        ds = [f for f in sorted(specdefs) if c in specdefs[f]]
        if not ds:
            return None
        if len({specdefs[f][c].get("expr") for f in ds}) > 1:
            ambiguous.add((c, fn, ds[0]))
        return ds[0]
    CODE_RX = re.compile(r"code\(\s*([^()]*?)\s*\)")

    def qual(expr, fn):
        if not expr:
            return expr
        def rep(m):
            c = m.group(1)
            if re.search(r"(>=|<=|==|>|<)", c):
                return m.group(0)
            o = owner(c, fn)
            return "code(%s::%s)" % (o, c) if o else "code(%s)" % c
        return CODE_RX.sub(rep, expr)
    for fn, ds in specdefs.items():
        for c, v in ds.items():
            codes["%s::%s" % (fn, c)] = dict(v, expr=qual(v.get("expr"), fn), file=fn)
    for rid, r in rows.items():
        r["gate"] = qual(r["gate"], r["spec"]); r["event"] = qual(r["event"], r["spec"])
    for r in rules:
        r["expr"] = qual(r.get("expr"), r["file"])
    for q in glob_extra.get("world_quiet", []):
        q["expr"] = qual(q.get("expr"), "TRIGGERS")
    for who, fr in (glob_extra.get("free") or {}).items():
        fr["following"] = qual(fr.get("following"), "TRIGGERS")
        fr["busy"] = [qual(b, "TRIGGERS") if isinstance(b, str) else dict(b, expr=qual(b.get("expr"), "TRIGGERS")) for b in fr.get("busy", [])]
    refs = {"fid": set(), "code": set(), "played": set(), "on": set()}
    bad = []

    def chk(where, e):
        try:
            check(e, refs)
        except Bad as x:
            bad.append("%s: %s  ::  %s" % (where, x, (e or "")[:160]))
    for rid, r in rows.items():
        chk(rid + " gate", r["gate"]); chk(rid + " event", r["event"])
    templates = [c for c in codes if re.search(r"<|\bn\b|nn|\.\.|>=n|/", c.split("::")[-1])]
    doc = [c for c, v in codes.items() if re.match(r"\s*see\b|follows\(X\)", v.get("expr") or "")]
    for c, v in codes.items():
        if c not in templates and c not in doc and "<" not in (v.get("expr") or ""):
            chk("code " + c, v.get("expr"))
    policies = collections.Counter()
    for r in rules:
        e = (r.get("expr") or "").strip()
        if r.get("kind") == "scene" or not re.search(r"[(&|]", e) or re.match(r"^!?[a-z_]+(\(.*\))?$", e) and e.split("(")[0].lstrip("!") not in ATOMS:
            policies[e.split("(")[0].lstrip("!")] += 1; r["policy"] = True
        else:
            n = len(bad); chk("rule " + r["file"], e)
            if len(bad) > n:
                bad.pop(); policies["prose:" + e[:60]] += 1; r["policy"] = True
    for q in glob_extra.get("world_quiet", []):
        chk("world_quiet", q.get("expr"))
    for who, fr in (glob_extra.get("free") or {}).items():
        chk("free %s following" % who, fr.get("following"))
        for b in fr.get("busy", []):
            chk("free %s busy" % who, b if isinstance(b, str) else b.get("expr"))
    missing_rows = sorted(set(talks) - set(rows))
    stray_rows = sorted(set(rows) - set(talks))
    undefined = sorted(refs["code"] - set(codes))
    bad_played = sorted(refs["played"] - set(talks))
    bad_fid = sorted(f for f in refs["fid"] if f.upper() not in idx)
    st = collections.Counter(r["status"] for r in rows.values())
    rep = ["specs: %d rows of %d talks; missing %d, stray %d" % (len(rows), len(talks), len(missing_rows), len(stray_rows)),
           "row status: " + ", ".join("%s %d" % kv for kv in st.most_common()),
           "codes %d (defined in >1 spec: %d, refs resolved to a non-local differing def: %d); undefined code refs %d" % (len(codes), sum(len(v) > 1 for v in code_owner.values()), len(ambiguous), len(undefined)),
           "parse errors %d; played() to unknown talk %d; FormIDs not found %d of %d" % (len(bad), len(bad_played), len(bad_fid), len(refs["fid"])),
           "events used: " + ", ".join(sorted(refs["on"])),
           "rule policies (generator must implement): " + ", ".join("%s %d" % kv for kv in policies.most_common()),
           "", "MISSING ROWS: " + " ".join(missing_rows[:300]), "STRAY: " + " ".join(stray_rows[:100]),
           "UNDEFINED CODES: " + " ".join(undefined), "BAD PLAYED: " + " ".join(bad_played),
           "BAD FIDS:"] + bad_fid + ["PARSE ERRORS:"] + bad + ["DUP CODES:"] + \
          ["%s used in %s -> took %s" % a for a in sorted(ambiguous)] + ["OTHER:"] + errs
    open(os.path.join(H, "merge_report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    table = []
    for rid, t in talks.items():
        r = rows.get(rid, {})
        table.append({"id": rid, "file": t["file"], "speakers": t["speakers"], "luna": t["luna"], "lines": t["lines"],
                      "type": t["type"], "gate": r.get("gate"), "event": r.get("event"), "status": r.get("status"),
                      "note": r.get("note", "")})
    json.dump({"talks": table, "codes": codes, "rules": rules, "flags": flags, "new_events": events,
               "resolved": resolved, **glob_extra}, open(os.path.join(H, "talk_table.json"), "w", encoding="utf-8"),
              indent=0, ensure_ascii=False)
    print("\n".join(rep[:5]))


if __name__ == "__main__":
    main()

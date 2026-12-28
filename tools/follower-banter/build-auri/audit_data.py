"""Read-only audit of data/talks.json against what FB_Controller.psc / FB_PlayerAlias.psc can actually do.
Writes data/audit_report.txt. Run: python audit_data.py [profile plugins.txt]"""
import json, os, re, sys, collections

H = os.path.dirname(os.path.abspath(__file__))
sys.argv, argv = [sys.argv[0]], sys.argv
import compile_gates as cg
OPS, EVENTS = cg.OPS, cg.EVENTS
NAME = {v: k for k, v in OPS.items()}
NAME[115] = 'JZ'; NAME[116] = 'JNZ'  # 12 Nov short-circuit jumps (opt_pass.py)
EVN = {v: k for k, v in EVENTS.items()}
d = json.load(open(os.path.join(H, "data", "talks.json"), encoding="utf-8"))
ctrl = open(os.path.join(H, "scripts", "FB_Controller.psc"), encoding="utf-8").read()
alias = open(os.path.join(H, "scripts", "FB_PlayerAlias.psc"), encoding="utf-8").read()
out = []
P = out.append

ARG1 = {1, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 20, 21, 22, 31, 43, 44, 45, 46, 47, 48, 65, 51, 53, 54, 55, 59, 63, 66, 67}
ARG2 = {2, 7, 8, 17, 18, 19, 23, 24, 25, 26, 57, 58, 52, 60, 68}
FORMARG = {2: [0], 3: [0], 4: [0], 5: [0], 6: [0], 7: [1], 8: [1], 10: [0], 11: [0], 12: [0], 13: [0], 14: [0], 17: [0],
           18: [0], 19: [0], 21: [0], 22: [0], 23: [1], 24: [1], 31: [0], 52: [1], 57: [0], 58: [0], 59: [0], 63: [0], 68: [0]}
nforms, ncodes = len(d["forms"]), len(d["codes"])
reads = collections.defaultdict(lambda: collections.Counter())   # (kind,name) -> where
errors = collections.Counter()
err_ex = {}
forms_used = collections.Counter()
on_kinds = collections.Counter()


def walk(prog, where, tid=None):
    """decode one program; returns (ok, set of form idx, list of (opname,arg))"""
    if not prog:
        return
    sp = 0; pc = 0; n = len(prog); mx = 0
    while pc < n:
        op = prog[pc]; pc += 1
        if not isinstance(op, int) or op not in NAME:
            errors["bad op"] += 1; err_ex.setdefault("bad op", (where, tid, op)); return
        if op >= 100:
            if op == 100:
                need, delta = 1, 0
            elif op == 112:
                need, delta = 3, -2
            elif op in (115, 116):
                pc += 1; need, delta = 1, 0
            elif op == 113:
                cnt = prog[pc]; pc += 1; need, delta = cnt + 1, -cnt
            else:
                need, delta = 2, -1
            if sp < need:
                errors["stack underflow"] += 1; err_ex.setdefault("stack underflow", (where, tid, prog)); return
            sp += delta
        else:
            if op == 50:
                kind, cnt = prog[pc], prog[pc + 1]
                on_kinds[kind] += 1
                for a in prog[pc + 2: pc + 2 + cnt]:
                    if isinstance(a, int):
                        forms_used[a] += 1
                na = 2 + cnt
            elif op in ARG1:
                na = 1
            elif op in ARG2:
                na = 2
            else:
                na = 0
            args = prog[pc: pc + na]
            if len(args) < na:
                errors["truncated"] += 1; err_ex.setdefault("truncated", (where, tid, prog)); return
            for ai in FORMARG.get(op, []):
                a = args[ai]
                if not isinstance(a, int) or a < 0 or a >= nforms:
                    errors["form index"] += 1; err_ex.setdefault("form index", (where, tid, prog))
                else:
                    forms_used[a] += 1
            if op in (7, 8, 9, 23, 24, 25, 26, 51, 52, 53, 54, 55, 60):
                a = args[0]
                if isinstance(a, int) and a >= 1000:
                    forms_used[a - 1000] += 1
            if op == 48 and not (0 <= args[0] < ncodes):
                errors["code index"] += 1
            if op in (47, 66) and not (0 <= args[0] < d["ntalks"]):
                errors["played index"] += 1; err_ex.setdefault("played index", (where, tid, prog))
            if op in (44, 45, 46, 65):
                reads[(NAME[op], args[0])][where] += 1
            pc += na; sp += 1
        mx = max(mx, sp)
    if sp != 1:
        errors["stack ends at %d" % sp] += 1; err_ex.setdefault("stack end", (where, tid, prog))
    if mx > 46:
        errors["stack too deep"] += 1


T = d["t"]
for i in range(d["ntalks"]):
    walk(T["gate"][i], "gate", d["tid"][i]); walk(T["ev"][i], "event", d["tid"][i])
for p in d["codes"]:
    walk(p, "code")
for p in d["quiet"]:
    walk(p, "quiet")
for who, fr in d["free"].items():
    walk(fr["following"], "following:" + who)
    for b in fr["busy"]:
        walk(b, "busy:" + who)
for f in d["flagdefs"]:
    walk(f["set"], "flagset"); walk(f["clear"], "flagclear")

P("PROGRAM STRUCTURE: %s" % (dict(errors) or "all programs decode cleanly"))
for k, v in err_ex.items():
    P("   e.g. %s: %s" % (k, str(v)[:300]))

# ---- flags: read vs set ----
set_names = {f["name"] for f in d["flagdefs"]}
set_names |= set(re.findall(r'SetFlag\("([a-z0-9_:]+)"', ctrl + alias, re.I))
cnt_names = set(re.findall(r'"fbc_([a-z0-9_]+)"', ctrl + alias))
for v in d["playflags"].values():
    for x in v:
        (cnt_names if x.startswith("#") else set_names).add(x.lstrip("#"))
time_names = set(re.findall(r'"fbt_([a-z0-9_]+)"', ctrl + alias))
# 17 Nov: names the scripts build at run time (string + variable), which the plain regexes above miss
_lnames = re.findall(r'Return "([a-z]+)"', ctrl.split("String Function LName")[1].split("EndFunction")[0])
_moments = set(re.findall(r'Moment\("([a-z0-9_]+)"\)', ctrl + alias))
for _m in re.findall(r'Moment\("([a-z0-9_]+_)" \+ LName', ctrl):
    _moments |= {_m + n for n in _lnames}
set_names |= {"moment:" + m for m in _moments} | {"mounted_" + n for n in _lnames}
_pre = {re.match(r"[^0-9]*", t).group(0).lower() for t in d["tid"]}
time_names |= {"last_" + x for x in _pre} | {"last_talk"}
cnt_names |= {x + "_talks_this_visit" for x in _pre}
set_names = {x.lower() for x in set_names}; time_names = {x.lower() for x in time_names}; cnt_names = {x.lower() for x in cnt_names}
never = []
for (kind, name), wh in reads.items():
    ok = False
    name = name.lower()
    if name.startswith("played:"):
        ok = True
    elif kind in ("FLAG", "POLLS_SINCE"):
        ok = name in set_names
    elif kind == "COUNT":
        ok = name in cnt_names or name in set_names or name.startswith("stat:")
    elif kind == "HOURS_SINCE":
        ok = name in set_names or name in time_names
    if not ok:
        never.append((sum(wh.values()), kind, name, dict(wh)))
never.sort(reverse=True)
P("")
P("STATES READ BUT NEVER SET: %d names" % len(never))
for n, kind, name, wh in never:
    P("%5d  %-12s %-34s %s" % (n, kind, name, wh))

# dead talks: gate depends on a never-set positive flag is hard to prove; report talks touching them
neverset = {(k, nm) for _, k, nm, _ in never}

# ---- event kinds ----
fired = set(int(x) for x in re.findall(r"Int Property K_[A-Z]+ = (\d+)", ctrl))
kdefs = dict(re.findall(r"Int Property (K_[A-Z]+) = (\d+)", ctrl))
used_k = set(re.findall(r"\b(K_[A-Z]+)\b", alias + ctrl.split("Event OnUpdate()")[1]))
P("")
P("TRIGGER KINDS (talk buckets) vs what the scripts fire:")
for k, lst in sorted(d["buckets"].items(), key=lambda x: -len(x[1])):
    kn = EVN.get(int(k), "TIMER" if k == "0" else "?")
    fires = any(int(v) == int(k) and nm in used_k for nm, v in kdefs.items())
    P("%5d talks  kind %2s %-11s %s" % (len(lst), k, kn, "ok" if fires else "NEVER FIRED BY ANY SCRIPT"))
P("on(...) kinds inside programs: %s" % {EVN.get(k, k): v for k, v in on_kinds.items()})

# ---- flagdefs evaluated in the wrong mode ----
bad = []
for f in d["flagdefs"]:
    p = f["set"]; kinds = set()
    for i, x in enumerate(p):
        if x == 50 and i + 1 < len(p) and isinstance(p[i + 1], int):
            kinds.add(p[i + 1])
    if f["ev"] == 0 and kinds - {1}:
        bad.append((f["name"], [EVN.get(k, k) for k in kinds]))
    if f["ev"] == 1 and kinds == {1}:
        pass
P("")
P("FLAG RULES: %d compiled; %d poll-mode rules that contain a non-STATE event (can never turn on): %s" % (len(d["flagdefs"]), len(bad), bad))

# ---- scenes / masks ----
noscene = [d["tid"][i] for i in range(d["ntalks"]) if T["scene"][i] is None or T["scene"][i] < 0]
nomask = [d["tid"][i] for i in range(d["ntalks"]) if not T["mask"][i]]
P("")
P("TALKS: %d; without a scene %d %s; with no speaker mask %d %s" % (d["ntalks"], len(noscene), noscene[:10], len(nomask), nomask[:10]))
falsegate = [d["tid"][i] for i in range(d["ntalks"]) if T["gate"][i] == [49] or (T["ev"][i] == [49])]
P("talks whose gate or event is the constant FALSE: %d %s" % (len(falsegate), falsegate[:15]))

# ---- plugins ----
plug = collections.Counter()
for idx, n in forms_used.items():
    s = d["forms"][idx]
    if isinstance(s, str) and s.startswith("__formData|"):
        plug[s.split("|")[1].lower()] += n
if len(argv) > 1 and os.path.exists(argv[1]):
    active = {l[1:].strip().lower() for l in open(argv[1], encoding="utf-8", errors="replace") if l.startswith("*")}
    active |= {"skyrim.esm", "update.esm", "dawnguard.esm", "hearthfires.esm", "dragonborn.esm"}
    miss = [(n, p) for p, n in plug.items() if p not in active]
    P("")
    P("PLUGINS referenced: %d; not active in %s: %d" % (len(plug), os.path.basename(os.path.dirname(argv[1])), len(miss)))
    for n, p in sorted(miss, reverse=True):
        P("%6d refs  %s" % (n, p))
    # talks that can never play because a speaker's plugin or the scene is missing is covered by the mask at runtime

open(os.path.join(H, "data", "audit_report.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[:140]))
print("... %d lines total -> data/audit_report.txt" % len(out))

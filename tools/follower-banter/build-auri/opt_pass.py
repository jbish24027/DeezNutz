"""12 Nov 2026 speed pass over the compiled data (called at the end of compile_gates.main, before the dump).

Why: the 12 Nov play log showed 23-74 s polls. Every pass re-ran 265 quiet rules and hundreds of talk conditions
through the Papyrus stack machine, with no short-circuit. This pass:
  1. rewrites every program so `A & B` / `A | B` stop early (ops 115 / 116) and the cheap part runs first;
  2. splits quiet rules into "live" rules and "story" rules (pure quest-state part + optional live rest), with a
     quest -> rules index, so the script can cache story verdicts and only re-check quests whose state moved;
  3. numbers identical event programs (t.evg / evp) so one condition shared by many talks is evaluated once;
  4. tags event flag rules with the event kinds they can react to (flagdefs[].k).
Nothing here changes what a rule means; only the order things are checked in."""
import json

A1 = (1, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 20, 21, 22, 31, 43, 44, 45, 46, 47, 48, 65, 51, 53, 54, 55, 59, 63, 66, 67)
A2 = (2, 7, 8, 17, 18, 19, 23, 24, 25, 26, 57, 58, 52, 60, 68)
AND, OR, NOT, BETWEEN, INSET, JZ, JNZ, ON, CODE, FALSE = 101, 102, 100, 112, 113, 115, 116, 50, 48, 49
QUEST_OPS = (2, 3, 4, 5, 57, 58)
PURE_LEAVES = QUEST_OPS + (1, 49, 64)
# rough price of one atom; only the order matters
COST = {1: 0, 49: 0, 64: 0, 50: 0, 44: 1, 45: 1, 46: 1, 65: 1, 20: 1, 62: 1, 11: 1, 13: 1, 14: 1, 15: 1, 16: 1, 33: 1,
        48: 2, 61: 2, 34: 2, 35: 2, 47: 3, 6: 3, 2: 4, 3: 4, 4: 4, 5: 4, 57: 4, 58: 4, 12: 8, 18: 40, 19: 40, 66: 2, 67: 2, 68: 30}


def tree(p):
    st, pc = [], 0
    while pc < len(p):
        op = p[pc]; pc += 1
        if op >= 100:
            if op == NOT:
                a = st.pop(); st.append((op, [a]))
            elif op == BETWEEN:
                c = st.pop(); b = st.pop(); a = st.pop(); st.append((op, [a, b, c]))
            elif op == INSET:
                n = p[pc]; pc += 1
                xs = [st.pop() for _ in range(n)][::-1]
                a = st.pop(); st.append((op, [a] + xs))
            elif op in (JZ, JNZ):
                raise ValueError("program is already optimised")
            else:
                b = st.pop(); a = st.pop(); st.append((op, [a, b]))
        else:
            n = 1 if op in A1 else 2 if op in A2 else (2 + int(p[pc + 1]) if op == ON else 0)
            st.append((op, list(p[pc:pc + n]))); pc += n
    if len(st) != 1:
        raise ValueError("bad program %r" % (p,))
    return st[0]


def flat(t, op):
    if t[0] == op:
        return flat(t[1][0], op) + flat(t[1][1], op)
    return [t]


def leaves(t):
    if t[0] < 100:
        return [t]
    return [x for c in t[1] for x in leaves(c)]


def cost(t):
    return sum(COST.get(x[0], 5) for x in leaves(t))


def emit(t):
    op, ch = t
    if op < 100:
        return [op] + list(ch)
    if op in (AND, OR):
        cs = sorted(flat(t, op), key=cost)  # stable: equal-cost parts keep the writer's order
        out = emit(cs[0])
        for c in cs[1:]:
            e = emit(c)
            out += [JZ if op == AND else JNZ, len(e) + 1] + e + [op]
        return out
    if op == INSET:
        out = []
        for c in ch:
            out += emit(c)
        return out + [INSET, len(ch) - 1]
    out = []
    for c in ch:
        out += emit(c)
    return out + [op]


def join(parts, op=AND):
    t = parts[0]
    for p in parts[1:]:
        t = (op, [t, p])
    return t


def sim(p, seed):
    """Reference run of a program (old or new form) with made-up atom values: proves the rewrite keeps the answer."""
    import zlib
    s, pc = [], 0
    while pc < len(p):
        op = p[pc]; pc += 1
        if op >= 100:
            if op == JZ:
                n = p[pc]; pc += 1
                if s[-1] == 0.0:
                    pc += n
            elif op == JNZ:
                n = p[pc]; pc += 1
                if s[-1] != 0.0:
                    s[-1] = 1.0; pc += n
            elif op == NOT:
                s[-1] = float(s[-1] == 0.0)
            elif op == BETWEEN:
                c = s.pop(); b = s.pop(); s[-1] = float(b <= s[-1] <= c)
            elif op == INSET:
                n = p[pc]; pc += 1
                xs = [s.pop() for _ in range(n)]
                s[-1] = float(s[-1] in xs)
            else:
                b = s.pop(); a = s[-1]
                s[-1] = {101: float(a != 0 and b != 0), 102: float(a != 0 or b != 0), 103: float(a == b), 104: float(a != b),
                         105: float(a >= b), 106: float(a <= b), 107: float(a > b), 108: float(a < b),
                         109: a + b, 110: a - b, 111: a * b}[op]
        else:
            n = 1 if op in A1 else 2 if op in A2 else (2 + int(p[pc + 1]) if op == ON else 0)
            if op == 1:
                v = float(p[pc])
            else:
                h = zlib.crc32(("%d|%r|%d" % (op, p[pc:pc + n], seed)).encode())
                v = float(h % 3) if op in (2, 4, 5, 44, 47, 48, 50, 11, 66) else float(h % 7) * 10.0
            s.append(v); pc += n
    return s[-1]


def opt(p):
    if not p:
        return p
    q = emit(tree(p))
    for seed in range(12):
        a, b = sim(p, seed), sim(q, seed)
        if (a != 0.0) != (b != 0.0) or (a != b and not (a != 0.0 and b == 1.0)):
            raise AssertionError("rewrite changed a program: %r -> %r (seed %d: %r vs %r)" % (p, q, seed, a, b))
    return q


def req_kinds(t):
    """Event kinds a program needs before it can be true; None = can be true under any kind."""
    op, ch = t
    if op == ON:
        return {int(ch[0])}
    if op == AND:
        a, b = req_kinds(ch[0]), req_kinds(ch[1])
        if a is None:
            return b
        if b is None:
            return a
        return a & b
    if op == OR:
        a, b = req_kinds(ch[0]), req_kinds(ch[1])
        if a is None or b is None:
            return None
        return a | b
    if op == FALSE:
        return set()
    return None


def run(data):
    rep = {}
    # 4. flag rules: which event kinds can move them (computed before the programs are rewritten)
    for f in data["flagdefs"]:
        f["k"] = None
        if f.get("ev") == 1:
            ks = req_kinds(tree(f["set"]))
            kc = req_kinds(tree(f["clear"])) if f.get("clear") else set()
            if ks is not None and kc is not None:
                f["k"] = sorted(ks | kc)
    rep["flag rules with a kind filter"] = sum(1 for f in data["flagdefs"] if f["k"] is not None)
    # 2. quiet rules
    qx = {"live": [], "rule": [], "pure": [], "rest": [], "quests": [], "qrules": [], "qdone": []}
    qpos = {}
    for i, p in enumerate(data["quiet"]):
        t = tree(p)
        if t[0] == FALSE:
            continue
        cs = flat(t, AND)
        pure = [c for c in cs if all(x[0] in PURE_LEAVES for x in leaves(c)) and any(x[0] in QUEST_OPS for x in leaves(c))]
        rest = [c for c in cs if c not in pure]
        if not pure:
            qx["live"].append(i)
            continue
        si = len(qx["rule"])
        qx["rule"].append(i)
        qx["pure"].append(emit(join(pure)))
        qx["rest"].append(emit(join(rest)) if rest else None)
        for x in leaves(join(pure)):
            if x[0] in QUEST_OPS:
                q = int(x[1][0])
                if q not in qpos:
                    qpos[q] = len(qx["quests"]); qx["quests"].append(q); qx["qrules"].append([]); qx["qdone"].append(0)
                k = qpos[q]
                if si not in qx["qrules"][k]:
                    qx["qrules"][k].append(si)
                if x[0] != 3 and x[0] != 4:
                    qx["qdone"][k] = 1  # done()/completed()/objective checks can move without the stage number moving
    data["qx"] = qx
    rep["quiet rules live / story / quests watched"] = (len(qx["live"]), len(qx["rule"]), len(qx["quests"]))
    # 3. event groups
    T = data["t"]
    gid, evp, evg = {}, [], []
    for e in T["ev"]:
        if not e:
            evg.append(-1); continue
        key = json.dumps(e)
        if key not in gid:
            gid[key] = len(evp); evp.append(opt(e))
        evg.append(gid[key])
    T["evg"] = evg
    data["evp"] = evp
    rep["event programs / distinct"] = (sum(1 for e in T["ev"] if e), len(evp))
    # 1. rewrite every program
    before = after = 0
    def o(p):
        nonlocal before, after
        if not p:
            return p
        q = opt(p)
        before += len(p); after += len(q)
        return q
    data["codes"] = [o(p) for p in data["codes"]]
    data["quiet"] = [o(p) for p in data["quiet"]]
    T["gate"] = [o(p) for p in T["gate"]]
    T["ev"] = [o(p) for p in T["ev"]]
    for fr in data["free"].values():
        fr["following"] = o(fr["following"])
        fr["busy"] = [o(p) for p in fr["busy"]]
    for f in data["flagdefs"]:
        f["set"] = o(f["set"]); f["clear"] = o(f["clear"])
    rep["program slots before / after"] = (before, after)
    return rep


def depth(p):
    """Deepest the value stack gets (the script's stack is 12 deep)."""
    sp = mx = pc = 0
    while pc < len(p):
        op = p[pc]; pc += 1
        if op >= 100:
            if op == BETWEEN:
                sp -= 2
            elif op == INSET:
                sp -= p[pc]; pc += 1
            elif op in (JZ, JNZ):
                pc += 1
            elif op != NOT:
                sp -= 1
        else:
            sp += 1
            pc += 1 if op in A1 else 2 if op in A2 else (2 + int(p[pc + 1]) if op == ON else 0)
        mx = max(mx, sp)
    return mx

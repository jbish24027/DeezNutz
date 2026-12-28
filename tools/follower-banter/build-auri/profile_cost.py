"""Read-only: static cost estimate of one poll / one ask, from data/talks.json.
Counts program slots (roughly = interpreter steps) per part, for a few party masks."""
import json, os, sys, collections
H = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(H, "data", "talks.json"), encoding="utf-8"))
print("keys:", {k: (len(v) if hasattr(v, "__len__") else v) for k, v in d.items()})


def plen(p):
    return len(p) if p else 0


def ophist(progs):
    c = collections.Counter()
    for p in progs:
        if not p:
            continue
        pc = 0
        while pc < len(p):
            op = p[pc]; pc += 1
            c[op] += 1
            if op >= 100:
                if op == 113:
                    pc += 1
                continue
            if op in (1, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 20, 21, 22, 31, 43, 44, 45, 46, 47, 48, 65, 51, 53, 54, 55, 59, 63):
                pc += 1
            elif op in (2, 7, 8, 17, 18, 19, 23, 24, 25, 26, 57, 58, 52, 60):
                pc += 2
            elif op == 50:
                pc += 2 + p[pc + 1]
    return c


q = d.get("quiet", [])
print("quiet rules:", len(q), "slots:", sum(plen(p) for p in q), "ops:", sum(ophist(q).values()))
print("  quiet op histogram:", ophist(q).most_common(25))
fd = d.get("flagdefs", [])
print("flagdefs:", len(fd), "event:", sum(1 for f in fd if f.get("ev") == 1))
for mode in (1, 0):
    ps = [f.get("set") for f in fd if (f.get("ev") == 1) == bool(mode)] + [f.get("clear") for f in fd if (f.get("ev") == 1) == bool(mode)]
    print("  ev=%d set+clear ops: %d" % (mode, sum(ophist(ps).values())), ophist(ps).most_common(12))
fr = d.get("free", {})
print("free ops:", {k: (sum(ophist([v["following"]]).values()), sum(ophist(v["busy"]).values())) for k, v in fr.items()})
T = d["t"]; mask, trig, ev, gate = T["mask"], T["trig"], T["ev"], T["gate"]
names = ["Kaidan", "Gore", "Val", "Remi", "Xelzaz", "Inigo", "Lucien", "Redcap", "Serana", "Ashe"]
kinds = collections.Counter(trig)
print("talks per trigger kind:", sorted(kinds.items()))
for label, bits in (("Remi", [3]), ("Remi+Lucien", [3, 6]), ("Kaidan+Remi+Lucien", [0, 3, 6]), ("Kaidan+Gore+Val+Remi+Lucien", [0, 1, 2, 3, 6]), ("all10", list(range(10)))):
    m = sum(1 << b for b in bits)
    per = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
    for t in range(len(mask)):
        if mask[t] and (mask[t] & m) == mask[t]:
            r = per[trig[t]]
            r[0] += 1
            if ev[t]:
                r[1] += 1; r[2] += sum(ophist([ev[t]]).values())
            else:
                r[4] += sum(ophist([gate[t]]).values())
            r[3] += sum(ophist([gate[t]]).values())
    print("party %s:" % label)
    for k in sorted(per):
        r = per[k]
        print("   kind %2d: talks %5d  with ev %5d  ev ops %6d  all-gate ops %6d  gate ops of no-ev talks %6d" % (k, *r))
alle = ophist([e for e in ev if e]); allg = ophist(gate)
print("ev op histogram:", alle.most_common(20))
print("gate op histogram:", allg.most_common(30))

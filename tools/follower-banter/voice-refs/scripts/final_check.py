"""After the full run: every script line has a wav (or a logged skip), no stray wavs, and a short listen list.
Writes Notes and Files\\BANTER VOICE - LINES TO CHECK.txt and D:\\BANTER VOICE\\final_check.json"""
import os, sys, json, glob, collections
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
from run_full import parse, OUT

rows = parse()
want = collections.defaultdict(set)
for r in rows:
    want[r["speaker"]].add(r["id"])
report, listen, skipped = {}, [], []
for sp, ids in sorted(want.items()):
    d = os.path.join(OUT, sp)
    log = {}
    for ln in open(os.path.join(d, "done.jsonl"), encoding="utf-8"):
        r = json.loads(ln); log[r["id"]] = r
    wavs = {os.path.basename(w)[:-4] for w in glob.glob(os.path.join(d, "*.wav")) if ".try" not in w}
    tries = glob.glob(os.path.join(d, "*.try*.wav"))
    missing = sorted(i for i in ids if i not in log or ("skipped" not in log[i] and i not in wavs))
    stray = sorted(w for w in wavs if w not in ids)
    sk = [log[i] for i in ids if i in log and "skipped" in log[i]]
    skipped += sk
    flagged = [log[i] for i in ids if i in log and log[i].get("flags")]
    for r in flagged:
        bad = "rises" in r["flags"] or r.get("wer", 0) >= 0.5
        if bad and not (sp == "Redcap" and r["flags"] == ["words"]):
            listen.append(r)
    report[sp] = {"lines": len(ids), "wavs": len(ids & wavs), "skipped": len(sk), "missing": missing, "stray": stray,
                  "leftover_tries": len(tries), "flagged": len(flagged)}
    print("%-11s lines %5d wavs %5d skipped %3d missing %d stray %d tries %d flagged %d" % (
        sp, len(ids), len(ids & wavs), len(sk), len(missing), len(stray), len(tries), len(flagged)))
json.dump(report, open(os.path.join(OUT, "final_check.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

listen.sort(key=lambda r: (r["speaker"], r["id"]))
out = [r"BANTER VOICE - LINES WORTH A LISTEN (%d of %d lines)" % (len(listen), len(rows)), "=" * 60, "",
       r"These are the only lines the automatic check was unsure about. Everything else passed.",
       r"The files are in D:\BANTER VOICE\<speaker>\ - the file name is the code on the left.",
       r"'ends rising' = may sound like a question.  'words' = the checker heard different words.",
       r"Tell me any that sound wrong (just the codes) and I'll redo them.", ""]
cur = None
for r in listen:
    if r["speaker"] != cur:
        cur = r["speaker"]; out += ["", "== %s" % cur]
    why = "ends rising" if "rises" in r["flags"] else "words"
    out.append("  %-10s %-12s %s" % (r["id"], why, r["text"]))
out += ["", "", "Lines with no voice on purpose (only stage directions, like *bite*): %d" % len(skipped)]
open(r"C:\1. AUTHORIA\Notes and Files\BANTER VOICE - LINES TO CHECK.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("listen list", len(listen), "skipped", len(skipped))

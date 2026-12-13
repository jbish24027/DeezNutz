r"""Look up records in the PICTA EditorID index (houseCARL dump of QUST GLOB LCTN RACE FACT WTHR KYWD FLST VTYP WRLD
SCEN REGN NPC_ CELL BOOK MGEF SPEL SHOU WOOP, winners, 23 Oct).
  python lookup.py WORD [WORD ...]      exact EditorID (case-insensitive) or FormID 'XXXXXX:Plugin.esp'
  python lookup.py -c TEXT [-t TYPE]    EditorID or name contains TEXT (max 40 hits), optional type filter (Quest, Npc...)
Other record types (ARMO, WEAP, MISC, REFR, ACHR...) are not in the index: use housecarl_records."""
import json, sys, os, glob

H = os.path.dirname(os.path.abspath(__file__))
rows = []
for p in glob.glob(os.path.join(H, "edid_*.jsonl")):
    with open(p, encoding="utf-8") as f:
        next(f)
        rows += [json.loads(l) for l in f]


def show(r):
    print("%s  %-12s %-40s %s" % (r["formid"], r["type"], r.get("editorid", ""), r.get("name", "")))


a = sys.argv[1:]
typ = None
if "-t" in a:
    i = a.index("-t"); typ = a[i + 1].lower(); del a[i:i + 2]
if a and a[0] == "-c":
    q = " ".join(a[1:]).lower(); n = 0
    for r in rows:
        if typ and r["type"].lower() != typ:
            continue
        if q in (r.get("editorid") or "").lower() or q in (r.get("name") or "").lower():
            show(r); n += 1
            if n >= 40:
                print("... more"); break
else:
    for w in a:
        wl = w.lower(); hit = False
        for r in rows:
            if (r.get("editorid") or "").lower() == wl or r["formid"].lower() == wl:
                show(r); hit = True
        if not hit:
            print("NOT FOUND", w)

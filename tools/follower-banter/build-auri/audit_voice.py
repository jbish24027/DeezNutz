"""Read-only: does every planned voice line have its audio file in the mod's BSAs (or loose)?
Run: python audit_voice.py "<mod folder>"   -> data/audit_voice.txt"""
import json, os, struct, sys, collections
H = os.path.dirname(os.path.abspath(__file__))
mod = sys.argv[1]


def bsa_names(path):
    out = []
    with open(path, "rb") as f:
        magic, ver, off, aflags, nfold, nfile, lfold, lfile, fflags = struct.unpack("<4s8I", f.read(36))
        assert magic == b"BSA\0", magic
        rec = 24 if ver == 105 else 16
        f.seek(36 + nfold * rec)
        folders = []
        for _ in range(nfold):
            n = f.read(1)[0]
            name = f.read(n)[:-1].decode("cp1252").lower()
            # count comes from the folder record; re-read it
            folders.append(name)
            pos = f.tell()
            folders[-1] = (name, pos)
            # skip file records: need count -> read from folder table
            f.seek(pos)
            # placeholder, fixed below
            break
        # proper pass
        f.seek(36)
        counts = []
        for _ in range(nfold):
            r = f.read(rec)
            counts.append(struct.unpack_from("<I", r, 8)[0])
        fnames = []
        for c in counts:
            n = f.read(1)[0]
            fnames.append(f.read(n)[:-1].decode("cp1252").lower())
            f.seek(c * 16, 1)
        blob = f.read(lfile).split(b"\0")
        i = 0
        for fo, c in zip(fnames, counts):
            for _ in range(c):
                out.append(fo + "\\" + blob[i].decode("cp1252").lower()); i += 1
    return out


names = []
for fn in os.listdir(mod):
    if fn.lower().endswith(".bsa"):
        n = bsa_names(os.path.join(mod, fn)); print(fn, len(n), "files"); names += n
for root, _, files in os.walk(mod):
    for fn in files:
        if fn.lower().endswith((".fuz", ".xwm", ".wav")):
            names.append(os.path.relpath(os.path.join(root, fn), mod).lower())
allset = set(names)
by_id = collections.defaultdict(list)
for n in names:
    if n.endswith(".fuz"):
        b = os.path.basename(n)[:-4]
        parts = b.rsplit("_", 2)
        if len(parts) == 3:
            by_id[parts[1]].append(n)
plan = json.load(open(os.path.join(H, "plan", "plan.json"), encoding="utf-8"))
rep = []
miss = [i for i in plan["INFO"] + plan["ASKINFO"] if ("%08x" % (i["fid"] & 0xFFFFFF)) not in by_id]
rep.append("voice lines planned: %d (+%d ask); .fuz in archives: %d; lines with NO audio: %d" % (
    len(plan["INFO"]), len(plan["ASKINFO"]), sum(len(v) for v in by_id.values()), len(miss)))
bysp = collections.Counter(m.get("speaker") for m in miss)
rep.append("missing by speaker: %s" % dict(bysp))
for m in miss[:40]:
    rep.append("   %06X %s: %s" % (m["fid"] & 0xFFFFFF, m.get("speaker"), m["text"][:90]))
smiss = [s for s in plan["SNDR"] if s["file"].lower() not in allset]
rep.append("Luna sound files planned: %d; missing: %d" % (len(plan["SNDR"]), len(smiss)))
for s in smiss[:20]:
    rep.append("   " + s["file"])
used = {("%08x" % (i["fid"] & 0xFFFFFF)) for i in plan["INFO"] + plan["ASKINFO"]}
rep.append("orphan .fuz ids (audio with no line): %d" % len(set(by_id) - used))
vt = collections.Counter(os.path.basename(os.path.dirname(n)) for v in by_id.values() for n in v)
rep.append("voice folders: %s" % dict(vt))
open(os.path.join(H, "data", "audit_voice.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
print("\n".join(rep[:70]))

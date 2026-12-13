"""Encode the KingGath Bards College + Sigil Eleonora lines (manifest from make_voice.py) and add them to the
unpacked public FOMOD as two new mod options (DBReV + DBVO halves each). Dry run unless --go.
Touches only _staging (the public FOMOD), never mods/ or profiles/. 2026-11-11."""
import json, os, re, shutil, sys
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\eleonora-dbvo")
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\eleonora-hjertesten")
from dbvoname import dbvo_name, markup
from stage_fomod_enc import encode

MAN = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\12 - KINGGATH BARDS COLLEGE + SIGIL\manifest.json"
ROOT = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261111\Eleonora - Player Voice"
XML = os.path.join(ROOT, "fomod", "ModuleConfig.xml")
MODS = [("kinggathcreations_bard.esm", "Bards College (KingGath Creations)", "Mod patches A-D"),
        ("kinggathcreations_spirit.esm", "Sigil (KingGath Creations)", "Mod patches N-S")]
GO = "--go" in sys.argv

xml = open(XML, encoding="utf-8").read()
man = json.load(open(MAN, encoding="utf-8"))
nums = sorted(int(n) for n in re.findall(r'flag name="mod_M(\d+)"', xml))
nxt = nums[-1] + 1
fuz_of, nolip = {}, 0
if GO:
    for i, m in enumerate(man):
        fuz_of[m["number"]], ok = encode(m["best_file"], m["spoken"]); nolip += not ok
        if i % 200 == 0: print("encoded", i, flush=True)
    print("encoded all", len(man), "| without lips", nolip)

for plugin, option, page in MODS:
    if 'name="%s"' % option in xml: sys.exit("option already in the FOMOD - stopped: " + option)
    mid = "M%03d" % nxt; nxt += 1
    dbrev_dir = os.path.join(ROOT, "DBReV", "m", mid, "Sound", "DBReV", "eleonora", plugin)
    dbvo_dir = os.path.join(ROOT, "DBVO", "m", mid, "Sound", "DBVO", "elnordvoice")
    n_rev = n_vo = 0; seen = set()
    for m in man:
        for r in m["records"]:
            if r["plugin"].lower() != plugin: continue
            n_rev += 1
            if GO:
                os.makedirs(dbrev_dir, exist_ok=True)
                shutil.copy2(fuz_of[m["number"]], os.path.join(dbrev_dir, "dbrev_line_%s.fuz" % r["formid"]))
            if markup(r["shown_text"]): continue          # token lines have no stable DBVO name
            name = dbvo_name(r["shown_text"])
            if name.lower() in seen: continue
            seen.add(name.lower()); n_vo += 1
            if GO:
                os.makedirs(dbvo_dir, exist_ok=True)
                shutil.copy2(fuz_of[m["number"]], os.path.join(dbvo_dir, name))
    print(mid, option, "| DBReV files", n_rev, "| DBVO files", n_vo)
    plugin_xml = ('<plugin name="%s"><description>Eleonora lines for %s. Plugins: %s. Pre-ticked when any of them is active.'
                  '</description><image path="fomod\\images\\eleonora.jpg" /><conditionFlags><flag name="mod_%s">On</flag>'
                  '</conditionFlags><typeDescriptor><dependencyType><defaultType name="Optional"/><patterns><pattern>'
                  '<dependencies operator="Or"><fileDependency file="%s" state="Active"/></dependencies><type name="Recommended"/>'
                  '</pattern></patterns></dependencyType></typeDescriptor></plugin>') % (option, option, plugin, mid, plugin)
    files_xml = ''.join('<pattern><dependencies operator="And"><flagDependency flag="%s" value="On"/><flagDependency flag="mod_%s" '
                        'value="On"/></dependencies><files><folder source="%s\\m\\%s" destination="" priority="0" /></files></pattern>'
                        % (fw, mid, src, mid) for fw, src in (("fw_dbrev", "DBReV"), ("fw_dbvo", "DBVO")))
    g = xml.index('<group name="%s' % page); gend = xml.index('</plugins>', g); pos = gend
    for mm in re.finditer(r'<plugin name="([^"]+)"', xml[g:gend]):
        if mm.group(1).replace("&apos;", "'").lower() > option.lower():
            pos = g + mm.start(); break
    xml = xml[:pos] + plugin_xml + xml[pos:]
    c = xml.index('</patterns>', xml.index('<conditionalFileInstalls>'))
    xml = xml[:c] + files_xml + xml[c:]

xml = xml  # info.xml version is bumped separately
if GO:
    shutil.copy2(XML, XML + ".bak-20261111-kg")
    open(XML, "w", encoding="utf-8", newline="").write(xml)
    I = os.path.join(ROOT, "fomod", "info.xml")
    i = open(I, encoding="utf-8").read()
    open(I, "w", encoding="utf-8", newline="").write(re.sub(r"<Version>.*?</Version>", "<Version>1.2</Version>", i))
print("WROTE" if GO else "dry run")

"""Encode the Khajiit Will Follow + More to Say Eleonora lines and add them to the unpacked public FOMOD as four
new mod options (DBReV + DBVO halves each). Lines the pack already holds (reuse.json) are copied, not re-voiced.
Dry run unless --go. Touches only _staging (the public FOMOD), never mods/ or profiles/. 2026-11-24."""
import json, os, re, shutil, sys
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\eleonora-dbvo")
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\eleonora-hjertesten")
from dbvoname import dbvo_name, markup
from stage_fomod_enc import encode

HERE = os.path.dirname(os.path.abspath(__file__))
MAN = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\15 - KHAJIIT WILL FOLLOW + MORE TO SAY\manifest.json"
ROOT = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261111\Eleonora - Player Voice"
XML = os.path.join(ROOT, "fomod", "ModuleConfig.xml")
PAGE = "Mod patches H-N"
MTS = ["moretosaycityguards.esp", "moretosayfalkreath.esp", "moretosaygeneric.esp", "guardencounters.esp",
       "moretosaykarthwasten.esp", "moretodo.esp", "priestsgrantblessings.esp", "moretosayriften.esp",
       "moretosayriverwood.esp", "moretosayrorikstead.esp", "secretofrorikstead.esp", "moretosayshorsstone.esp",
       "moretosaywhiterun.esp", "moretosaywinterhold.esp"]
MODS = [(["KhajiitWillFollow.esp"], "Khajiit Will Follow"),
        (["KWFPatch_FC.esp"], "Khajiit Will Follow - The Forgotten City Patch"),
        (["KWFPatch_Vigilant.esp"], "Khajiit Will Follow - Vigilant Patch"),
        (MTS, "More to Say")]
GO = "--go" in sys.argv

xml = open(XML, encoding="utf-8").read()
plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))["lines"]
reuse = {int(k): v for k, v in json.load(open(os.path.join(HERE, "reuse.json"), encoding="utf-8")).items()}
man = {m["number"]: m for m in json.load(open(MAN, encoding="utf-8"))}
lost = [e["number"] for e in plan if e["number"] not in reuse and e["number"] not in man]
if lost: sys.exit("lines with no audio - stopped: %d %s" % (len(lost), lost[:10]))
nums = sorted(int(n) for n in re.findall(r'flag name="mod_M(\d+)"', xml))
nxt = nums[-1] + 1
fuz_of, nolip = dict(reuse), 0
if GO:
    for i, (n, m) in enumerate(sorted(man.items())):
        fuz_of[n], ok = encode(m["best_file"], m["spoken"]); nolip += not ok
        if i % 300 == 0: print("encoded", i, flush=True)
    print("encoded all", len(man), "| without lips", nolip, "| reused", len(reuse))

for plugins, option in MODS:
    if 'name="%s"' % option in xml: sys.exit("option already in the FOMOD - stopped: " + option)
    mid = "M%03d" % nxt; nxt += 1
    low = {p.lower(): p for p in plugins}
    dbvo_dir = os.path.join(ROOT, "DBVO", "m", mid, "Sound", "DBVO", "elnordvoice")
    n_rev = n_vo = 0; seen = set(); used = set()
    for e in plan:
        for r in e["records"]:
            if r["plugin"].lower() not in low: continue
            n_rev += 1; used.add(low[r["plugin"].lower()])
            if GO:
                d = os.path.join(ROOT, "DBReV", "m", mid, "Sound", "DBReV", "eleonora", low[r["plugin"].lower()])
                os.makedirs(d, exist_ok=True)
                shutil.copy2(fuz_of[e["number"]], os.path.join(d, "dbrev_line_%s.fuz" % r["formid"]))
            if markup(r["shown_text"]): continue          # token lines have no stable DBVO name
            name = dbvo_name(r["shown_text"])
            if name.lower() in seen: continue
            seen.add(name.lower()); n_vo += 1
            if GO:
                os.makedirs(dbvo_dir, exist_ok=True)
                shutil.copy2(fuz_of[e["number"]], os.path.join(dbvo_dir, name))
    print(mid, option, "| plugins", len(used), "| DBReV files", n_rev, "| DBVO files", n_vo)
    deps = ''.join('<fileDependency file="%s" state="Active"/>' % p for p in plugins)
    plugin_xml = ('<plugin name="%s"><description>Eleonora lines for %s. Plugins: %s. Pre-ticked when any of them is active.'
                  '</description><image path="fomod\images\eleonora.jpg" /><conditionFlags><flag name="mod_%s">On</flag>'
                  '</conditionFlags><typeDescriptor><dependencyType><defaultType name="Optional"/><patterns><pattern>'
                  '<dependencies operator="Or">%s</dependencies><type name="Recommended"/>'
                  '</pattern></patterns></dependencyType></typeDescriptor></plugin>') % (option, option, ", ".join(plugins), mid, deps)
    files_xml = ''.join('<pattern><dependencies operator="And"><flagDependency flag="%s" value="On"/><flagDependency flag="mod_%s" '
                        'value="On"/></dependencies><files><folder source="%s\m\%s" destination="" priority="0" /></files></pattern>'
                        % (fw, mid, src, mid) for fw, src in (("fw_dbrev", "DBReV"), ("fw_dbvo", "DBVO")))
    g = xml.index('<group name="%s' % PAGE); gend = xml.index('</plugins>', g); pos = gend
    for mm in re.finditer(r'<plugin name="([^"]+)"', xml[g:gend]):
        if mm.group(1).replace("&apos;", "'").lower() > option.lower():
            pos = g + mm.start(); break
    xml = xml[:pos] + plugin_xml + xml[pos:]
    c = xml.index('</patterns>', xml.index('<conditionalFileInstalls>'))
    xml = xml[:c] + files_xml + xml[c:]

if GO:
    shutil.copy2(XML, XML + ".bak-20261124-kwf-mts")
    open(XML, "w", encoding="utf-8", newline="").write(xml)
    I = os.path.join(ROOT, "fomod", "info.xml")
    i = open(I, encoding="utf-8").read()
    open(I, "w", encoding="utf-8", newline="").write(re.sub(r"<Version>.*?</Version>", "<Version>1.3</Version>", i))
print("WROTE" if GO else "dry run")

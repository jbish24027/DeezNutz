"""Encode the Hjertesten Hall Eleonora lines (manifest from make_voice.py) and add them to the unpacked
public FOMOD as a new mod option (DBReV + DBVO legacy halves). Dry run unless --go.
Touches only _staging (the public FOMOD), never mods/ or profiles/."""
import json, os, re, shutil, subprocess, sys, hashlib
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\eleonora-dbvo")
from dbvoname import dbvo_name, markup

MAN = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\9 - HJERTESTEN HALL\manifest.json"
ROOT = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261024\Eleonora - Player Voice"
XML = os.path.join(ROOT, "fomod", "ModuleConfig.xml")
PLUGIN = "dt_hjertesten hall.esp"          # filename exactly as Thay ships it
OPTION = "Thay's Hjertesten Hall"
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBVO crap\- DBReV\DBVReV\bin"
if not os.path.isdir(BIN):
    BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in
    ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
ENC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enc")
GO = "--go" in sys.argv


def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def encode(wav, text):
    os.makedirs(ENC, exist_ok=True)
    base = os.path.join(ENC, hashlib.md5((wav + "|" + text).encode()).hexdigest()[:12])
    fuz, xwm, lip, w16 = base + ".fuz", base + ".xwm", base + ".lip", base + "_16k.wav"
    if os.path.exists(fuz):
        return fuz, os.path.exists(lip)
    rc, out = run([XWMA, "/b", "48000", wav, xwm])
    if rc or not os.path.exists(xwm): raise RuntimeError("xWMAEncode failed: " + out)
    run([FFMPEG, "-y", "-i", wav, "-ar", "16000", "-ac", "1", "-sample_fmt", "s16", w16])
    rc2, _ = run([FACEFX, "Skyrim", "USEnglish", FONIX, w16, lip, " ".join(text.replace('"', "").split())], timeout=90)
    lip_ok = rc2 == 0 and os.path.exists(lip) and os.path.getsize(lip) > 0
    rc, out = run([BMLFUZ, fuz, xwm, lip] if lip_ok else [BMLFUZ, "-nolip", fuz, xwm])
    if rc or not os.path.exists(fuz): raise RuntimeError("BmlFuzEncode failed: " + out)
    return fuz, lip_ok


xml = open(XML, encoding="utf-8").read()
if 'name="%s"' % OPTION in xml.replace("&apos;", "'"):
    sys.exit("option already in the FOMOD - stopped")
nums = sorted(int(n) for n in re.findall(r'flag name="mod_M(\d+)"', xml))
mid = "M%03d" % (nums[-1] + 1)
dbrev_dir = os.path.join(ROOT, "DBReV", "m", mid, "Sound", "DBReV", "eleonora", PLUGIN)
dbvo_dir = os.path.join(ROOT, "DBVO", "m", mid, "Sound", "DBVO", "elnordvoice")
print("new option", mid, "->", OPTION)

man = json.load(open(MAN, encoding="utf-8"))
n_rev = n_vo = n_lip = 0
dbvo_seen = set()
for m in man:
    fuz, lip_ok = encode(m["best_file"], m["spoken"]) if GO else (None, None)
    n_lip += bool(lip_ok)
    for r in m["records"]:
        n_rev += 1
        if GO:
            os.makedirs(dbrev_dir, exist_ok=True)
            shutil.copy2(fuz, os.path.join(dbrev_dir, "dbrev_line_%s.fuz" % r["formid"]))
        if markup(r["shown_text"]):
            continue                     # token lines have no stable DBVO name
        name = dbvo_name(r["shown_text"])
        if name.lower() in dbvo_seen: continue
        dbvo_seen.add(name.lower()); n_vo += 1
        if GO:
            os.makedirs(dbvo_dir, exist_ok=True)
            shutil.copy2(fuz, os.path.join(dbvo_dir, name))
print("DBReV files", n_rev, "| DBVO files", n_vo, "| with lips", n_lip if GO else "n/a (dry run)")

opt = OPTION.replace("'", "&apos;")
plugin_xml = ('<plugin name="%s"><description>Eleonora lines for %s. Plugins: %s. Pre-ticked when any of them is active.'
              '</description><image path="fomod\\images\\eleonora.jpg" /><conditionFlags><flag name="mod_%s">On</flag>'
              '</conditionFlags><typeDescriptor><dependencyType><defaultType name="Optional"/><patterns><pattern>'
              '<dependencies operator="Or"><fileDependency file="%s" state="Active"/></dependencies><type name="Recommended"/>'
              '</pattern></patterns></dependencyType></typeDescriptor></plugin>') % (opt, opt, PLUGIN, mid, PLUGIN)
files_xml = ''.join('<pattern><dependencies operator="And"><flagDependency flag="%s" value="On"/><flagDependency flag="mod_%s" '
                    'value="On"/></dependencies><files><folder source="%s\\m\\%s" destination="" priority="0" /></files></pattern>'
                    % (fw, mid, src, mid) for fw, src in (("fw_dbrev", "DBReV"), ("fw_dbvo", "DBVO")))
# place alphabetically inside the T-Y page
g = xml.index('<group name="Mod patches T-Y')
gend = xml.index('</plugins>', g)
pos = gend
for mm in re.finditer(r'<plugin name="([^"]+)"', xml[g:gend]):
    if mm.group(1).replace("&apos;", "'").lower() > OPTION.lower():
        pos = g + mm.start(); break
xml2 = xml[:pos] + plugin_xml + xml[pos:]
c = xml2.index('</patterns>', xml2.index('<conditionalFileInstalls>'))
xml2 = xml2[:c] + files_xml + xml2[c:]
if GO:
    shutil.copy2(XML, XML + ".bak-20261104")
    open(XML, "w", encoding="utf-8", newline="").write(xml2)
print(("WROTE" if GO else "dry run:") + " ModuleConfig.xml (+%d chars), backup .bak-20261104" % (len(xml2) - len(xml)))

"""FOMOD config edits for the names split (2026-11-11): new unticked 'experimental' option + install rule,
DDF description back to plain, info.xml version / name / website. Run once after split_names.py --go."""
import os, re, shutil
ROOT = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261111\Eleonora - Player Voice"
X, I = os.path.join(ROOT, "fomod", "ModuleConfig.xml"), os.path.join(ROOT, "fomod", "info.xml")
x = open(X, encoding="utf-8").read()
assert 'ddf_names' not in x
old = ", plus spoken partner names for about 200 followers and spouses in the name lines."
assert old in x; x = x.replace(old, ".")
group = ('<group name="DDF extras (only used with the DDF choice above)" type="SelectAny"><plugins order="Explicit">'
         '<plugin name="DDF - spoken partner names (EXPERIMENTAL)"><description>EXPERIMENTAL and not yet confirmed in game. '
         'Leave this unticked unless you want to test it. Needs the DDF choice above and the DDF Official Dialogue Pack. '
         'In the 7 DDF lines that use the partner&apos;s name, Eleonora says the name out loud for about 200 followers and '
         'spouses (base game, DLC and popular follower mods). It adds a small dialogue file that sets the name timing for '
         'those 7 lines, and replaces those 7 recordings with versions that leave a pause for the name. If those lines go '
         'silent or the pause sounds wrong, reinstall without this option.</description>'
         '<image path="fomod\\images\\eleonora.jpg" /><conditionFlags><flag name="ddf_names">On</flag></conditionFlags>'
         '<typeDescriptor><type name="Optional"/></typeDescriptor></plugin></plugins></group>')
g = x.index('<group name="Which player-voice framework do you use?"')
e = x.index('</group>', g) + len('</group>')
x = x[:e] + group + x[e:]
ddf_pat = ('<pattern><dependencies operator="And"><flagDependency flag="fw_ddf" value="On"/></dependencies>'
           '<files><folder source="DDF" destination="" priority="0" /></files></pattern>')
assert ddf_pat in x
x = x.replace(ddf_pat, ddf_pat + '<pattern><dependencies operator="And"><flagDependency flag="fw_ddf" value="On"/>'
              '<flagDependency flag="ddf_names" value="On"/></dependencies><files><folder source="DDFNames" destination="" '
              'priority="10" /></files></pattern>')
open(X, "w", encoding="utf-8", newline="").write(x)

i = open(I, encoding="utf-8").read()
i = re.sub(r"<Name>.*?</Name>", "<Name>Eleonora Voice Suite - Player Voice for DBReV, DBVO2 and DDF</Name>", i)
i = re.sub(r"<Version>.*?</Version>", "<Version>1.1</Version>", i)
i = i.replace("mods/141689", "mods/196631")
i = i.replace("for Dragonborn ReVoiced and Dragonborn Voice Over 2, with an optional PC Head Tracking voice.",
              "for Dragonborn ReVoiced and Dragonborn Voice Over 2, with an optional PC Head Tracking voice and an optional "
              "Dynamic Dialogue Framework (OStim) player voice.")
open(I, "w", encoding="utf-8", newline="").write(i)
print(i)

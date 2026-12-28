"""Build 'Authoria - BF Pregnant Sitting': OAR submods inside MFSAO's replacer folder
that make the PLAYER use MFSAO's non-armoured (hands-in-lap) chair/misc-chair/bench
poses during Beeing Female 2nd/3rd trimester (ParentFaction 0x8448 rank >= 5), whatever
armour is worn. No .hkx copied: overrideAnimationsFolder points at MFSAO's own folders.
Usage: python -I build.py <out_mod_dir>
"""
import json, os, sys, copy

MFSAO = r"C:\1. AUTHORIA\mods\Modern Female Sitting Animations Overhaul\meshes\actors\character\animations\OpenAnimationReplacer\SDB MFSAO"
OUT_REL = r"meshes\actors\character\animations\OpenAnimationReplacer\SDB MFSAO"
SOURCES = ["a1MISC_Chairs_NA", "a1MISC_Chairs_NA_HH", "b1CHAIRS_NA", "b1CHAIRS_NA_HH", "c1BENCHES_NA", "c1BENCHES_NA_HH"]
BASE_PRIORITY = 810180  # above every MFSAO submod (max 810171), below Drunk (6002107)

BF_RANK = {
    "condition": "FactionRank", "requiredVersion": "1.0.0.0",
    "Faction": {"pluginName": "BeeingFemale.esm", "formID": "8448"},
    "Comparison": ">=", "Numeric value": {"value": 5.0},
}

out = os.path.join(sys.argv[1], OUT_REL)
for i, src in enumerate(SOURCES):
    cfg = json.load(open(os.path.join(MFSAO, src, "config.json"), encoding="utf-8-sig"))
    new = copy.deepcopy(cfg)
    new["name"] = "zz Authoria BF Pregnant " + cfg["name"]
    new["description"] = f"Player, Beeing Female 2nd/3rd trimester: MFSAO non-armoured pose ({src}) in any armour."
    new["priority"] = BASE_PRIORITY + i
    new["overrideAnimationsFolder"] = src
    conds = []
    for c in new["conditions"]:
        if c.get("condition") == "HasKeyword" and c.get("Keyword", {}).get("editorID") == "PlayerKeyword":
            c.pop("disabled", None)  # player only
        conds.append(c)
    conds.append(BF_RANK)
    new["conditions"] = conds
    d = os.path.join(out, "zz_AuthBFPregnant_" + src)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "config.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(new, f, indent=4)
    print(new["priority"], d)

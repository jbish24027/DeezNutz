"""Turn records_manifest.json overrides into housecarl_apply ops for the baby ESL (into= the patch)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MAN = json.load(open(os.path.join(HERE, "..", "design", "finalize", "records_manifest.json"), encoding="utf-8"))
VOLI = json.load(open(os.path.join(HERE, "voli_formids.json")))
ESL = "Authoria - Patch - Picta x Astralite.esp"
RFCT = {"PXA_Distant_Mounts_Lite": "00080C:" + ESL, "PXA_Distant_Mounts_Heavy": "00080E:" + ESL,
        "PXA_Distant_Mounts_Rain": "000810:" + ESL}
ARTO_RENAME = {"00080B:" + ESL: "PXA_Distant_Mounts_Lite_Art", "00080D:" + ESL: "PXA_Distant_Mounts_Heavy_Art",
               "00080F:" + ESL: "PXA_Distant_Mounts_Rain_Art"}

ops, expect = [], {}
for fid, art in ARTO_RENAME.items():
    ops.append(dict(formid=fid, field_path="EditorID", value=art))
for fid, rec in MAN["overrides"].items():
    exp = expect.setdefault(fid, {})
    for o in rec["ops"]:
        f = o["field"]
        if f.startswith("DirectionalAmbientLightingColors."):
            r, g, b = o["new"]
            v = f"{r},{g},{b},0"
            ops.append(dict(formid=fid, field_path=f, value=v)); exp[f] = v
        elif f.startswith("VolumetricLighting."):
            v = VOLI[o["new"]]
            ops.append(dict(formid=fid, field_path=f, value=v)); exp[f] = v
        elif f == "VisualEffect":
            v = RFCT[o["new"]]
            ops.append(dict(formid=fid, field_path=f, value=v)); exp[f] = v
        elif f in ("VisualEffectBegin", "VisualEffectEnd"):
            v = repr(float(o["new"]))
            ops.append(dict(formid=fid, field_path=f, value=v)); exp[f] = v
        elif f == "SkyStatics" and o.get("op") == "add":
            for s in o["new"]:
                ops.append(dict(formid=fid, field_path="SkyStatics", op="Add", value=s))
            exp["SkyStatics+"] = o["new"]
        else:
            raise SystemExit(f"unhandled op {fid} {o}")
json.dump(ops, open(os.path.join(HERE, "apply_ops.json"), "w"), indent=0)
json.dump(expect, open(os.path.join(HERE, "apply_expected.json"), "w"), indent=1)
print(len(ops), "ops;", sum(1 for o in ops if o["field_path"] == "SkyStatics"), "SkyStatics adds")

"""Build the housecarl_create spec for the 11 PXA_LAM_* VOLI copies.

Every field = the PBR-lane winning version of the source VOLI (Astralite ENB.esp where it overrides, else Astralite
Weathers.esp), read with houseCARL 2026-10-17; Intensity + SamplingRepartitionRangeFactor from records_manifest.json.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MAN = json.load(open(os.path.join(HERE, "..", "design", "finalize", "records_manifest.json"), encoding="utf-8"))

# source editorid -> (formid, winner plugin, fields)  (values as read from houseCARL, PBR winner)
SRC = {
    "LAM_DayVL": ("000814:Astralite Weathers.esp", "Astralite ENB.esp",
                  dict(ColorR="0.49803922", ColorG="0.49803922", ColorB="0.49803922", CustomColorContribution="0.75",
                       DensityContribution="0.85", DensityFallingSpeed="1", DensitySize="15", DensityWindSpeed="5",
                       PhaseFunctionContribution="1", PhaseFunctionScattering="0.988")),
    "LAM_FogVL_Blue": ("000861:Astralite Weathers.esp", "Astralite ENB.esp",
                       dict(ColorR="0.1882353", ColorG="0.22745098", ColorB="0.3647059", CustomColorContribution="1",
                            DensityContribution="1", DensityFallingSpeed="3", DensitySize="1", DensityWindSpeed="15",
                            PhaseFunctionContribution="1", PhaseFunctionScattering="0.85")),
    "LAM_FogVL": ("00085D:Astralite Weathers.esp", "Astralite Weathers.esp",
                  dict(ColorR="0.23529412", ColorG="0.23529412", ColorB="0.23529412", CustomColorContribution="1",
                       DensityContribution="1", DensityFallingSpeed="3", DensitySize="1", DensityWindSpeed="15",
                       PhaseFunctionContribution="1", PhaseFunctionScattering="0.85")),
    "LAM_GoldVL": ("00082D:Astralite ENB.esp", "Astralite ENB.esp",
                   dict(ColorR="1", ColorG="0.60784316", ColorB="0", CustomColorContribution="0.75",
                        DensityContribution="0.9", DensityFallingSpeed="3", DensitySize="30", DensityWindSpeed="15",
                        PhaseFunctionContribution="1", PhaseFunctionScattering="0.975")),
    "LAM_PeachVL": ("00086F:Astralite Weathers.esp", "Astralite Weathers.esp",
                    dict(ColorR="1", ColorG="0.54901963", ColorB="0.43137255", CustomColorContribution="0.75",
                         DensityContribution="0.9", DensityFallingSpeed="3", DensitySize="30", DensityWindSpeed="15",
                         PhaseFunctionContribution="1", PhaseFunctionScattering="0.975")),
    "LAM_PureVL": ("000821:Astralite ENB.esp", "Astralite ENB.esp",
                   dict(ColorR="0.49803922", ColorG="0.49803922", ColorB="0.49803922", CustomColorContribution="0.75",
                        DensityContribution="0.9", DensityFallingSpeed="3", DensitySize="30", DensityWindSpeed="15",
                        PhaseFunctionContribution="1", PhaseFunctionScattering="0.975")),
    "LAM_StormVL": ("00085A:Astralite Weathers.esp", "Astralite Weathers.esp",
                    dict(ColorR="0.5019608", ColorG="0.5019608", ColorB="0.5019608", CustomColorContribution="0.5",
                         DensityContribution="0.9", DensityFallingSpeed="60", DensitySize="30", DensityWindSpeed="60",
                         PhaseFunctionContribution="0.75", PhaseFunctionScattering="0.75")),
    "LAM_YellowVL": ("000810:Astralite Weathers.esp", "Astralite ENB.esp",
                     dict(ColorR="0.69411767", ColorG="0.56078434", ColorB="0", CustomColorContribution="0.75",
                          DensityContribution="0.9", DensityFallingSpeed="3", DensitySize="30", DensityWindSpeed="15",
                          PhaseFunctionContribution="1", PhaseFunctionScattering="0.975")),
}

spec, check = [], []
for r in MAN["new_records"]:
    if r["type"] != "VOLI":
        continue
    base = r["editorid"][len("PXA_"):]
    for suf in ("_R100", "_R80"):
        if base.endswith(suf):
            base = base[: -len(suf)]
    fid, winner, fields = SRC[base]
    assert fid == r["create_from"], (r["editorid"], fid, r["create_from"])
    vals = dict(fields)
    vals["Intensity"] = repr(float(r["set"]["Intensity"]))
    vals["SamplingRepartitionRangeFactor"] = repr(float(r["set"]["SamplingRepartitionRangeFactor"]))
    spec.append(dict(record_type="VolumetricLighting", editorid=r["editorid"],
                     ops=[dict(field_path=k, value=v) for k, v in vals.items()]))
    check.append(dict(editorid=r["editorid"], source=fid, winner=winner, expected=vals))
json.dump(spec, open(os.path.join(HERE, "voli_create.json"), "w"), indent=1)
json.dump(check, open(os.path.join(HERE, "voli_expected.json"), "w"), indent=1)
print(len(spec), "VOLI specs:", [s["editorid"] for s in spec])

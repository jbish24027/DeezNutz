"""Stage 3: make the order inside Piggyback's topics irrelevant. The mod's own lines get 'Farkas OR Vilkas';
our lines already carry GetIsID Kaidan/Val/Gore. Restore the originals' own PNAM and chain ours after them."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
P = "PiggyBackRide.esp"
ID = {}
for ln in open(os.path.join(HERE, "created.jsonl"), encoding="utf-8"):
    r = json.loads(ln)
    if "editorid" in r and "formid" in r:
        ID[r["editorid"]] = r["formid"]
FARKAS, VILKAS = "01A692:Skyrim.esm", "01A694:Skyrim.esm"


def isid(npc, orflag):
    c = {"type": "ConditionFloat", "fields": {"CompareOperator": "EqualTo", "ComparisonValue": "1"},
         "sets": [{"path": "Data", "compose": {"type": "GetIsIDConditionData", "fields": {"Object": npc}}}]}
    if orflag:
        c["fields"]["Flags"] = "OR"
    return c


ops = []
orig_reordered = ["000014", "00001A", "000010", "00001D", "00001B", "00001C", "00001E"]
for o in orig_reordered:
    ops.append({"formid": o + ":" + P, "field_path": "PreviousDialog", "op": "CopyFrom", "from_source": P})
for o in ["000014", "000010", "000011", "000012", "000013", "00001D", "00001B", "00001C", "00001E"]:
    ops.append({"formid": o + ":" + P, "field_path": "Conditions", "op": "Add", "composes": [isid(FARKAS, True), isid(VILKAS, False)]})
# our groups go after the mod's lines: ask after "You look pretty strong", put-down after our ask group
ops.append({"formid": ID["AuthCarry_Ask_K1"], "field_path": "PreviousDialog", "value": "00001A:" + P})
ops.append({"formid": ID["AuthCarry_Down_K16"], "field_path": "PreviousDialog", "value": ID["AuthCarry_Ask_G5"]})
ops.append({"formid": ID["AuthCarry_Go_K"], "field_path": "PreviousDialog", "value": "000013:" + P})
for style, src in (("back", "00001D"), ("arms", "00001B"), ("chest", "00001C"), ("shoulders", "00001E")):
    ops.append({"formid": ID["AuthCarry_Style_%s_K" % style], "field_path": "PreviousDialog", "value": src + ":" + P})
json.dump(ops, open(os.path.join(HERE, "ops2.json"), "w", encoding="utf-8"), indent=1)
print(len(ops), "ops")

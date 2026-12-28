"""Stage 2: copy Piggyback's fragments + links onto the new lines, set branch starts, re-chain the originals.
Reads created.jsonl (editorid -> FormID of the stage-1 records) -> ops.json for housecarl_apply into the patch."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
P = "PiggyBackRide.esp"
ID = {}
for ln in open(os.path.join(HERE, "created.jsonl"), encoding="utf-8"):
    r = json.loads(ln)
    if "editorid" in r and "formid" in r:
        ID[r["editorid"]] = r["formid"]
REQ_DOWN, REQ_ASK = "000014:" + P, "00001A:" + P
CTRL_FIRST = "000010:" + P
STYLE_INFO = {"back": "00001D:" + P, "arms": "00001B:" + P, "chest": "00001C:" + P, "shoulders": "00001E:" + P}
FARKAS, VILKAS = "01A692:Skyrim.esm", "01A694:Skyrim.esm"

ops = []
cp = lambda tgt, src, f: ops.append({"formid": tgt, "field_path": f, "op": "CopyFrom", "from": src})
setv = lambda tgt, f, v: ops.append({"formid": tgt, "field_path": f, "value": v})

for e, fid in ID.items():
    if e.startswith("AuthCarry_Ask_"):
        cp(fid, REQ_ASK, "VirtualMachineAdapter"); cp(fid, REQ_ASK, "LinkTo")
    elif e.startswith("AuthCarry_Down_"):
        cp(fid, REQ_DOWN, "VirtualMachineAdapter")
    elif e.startswith("AuthCarry_Style_"):
        src = STYLE_INFO[e.split("_")[2]]
        cp(fid, src, "VirtualMachineAdapter"); cp(fid, src, "LinkTo")
    elif e.startswith("AuthCarry_Go_"):
        cp(fid, CTRL_FIRST, "VirtualMachineAdapter")
cp(ID["AuthCarry_Yes"], REQ_ASK, "LinkTo")
setv(ID["AuthCarryBranchYes"], "StartingTopic", ID["AuthCarryYes"])
setv(ID["AuthCarryBranchNo"], "StartingTopic", ID["AuthCarryNo"])

# order inside the mod's topics: [our put-down lines] -> mod's put-down -> [our ask lines] -> mod's ask line
setv(REQ_DOWN, "PreviousDialog", ID["AuthCarry_Down_G10"])
setv(ID["AuthCarry_Ask_K1"], "PreviousDialog", REQ_DOWN)
setv(REQ_ASK, "PreviousDialog", ID["AuthCarry_Ask_G5"])
for style, src in STYLE_INFO.items():
    setv(src, "PreviousDialog", ID["AuthCarry_Style_%s_G" % style])
setv(CTRL_FIRST, "PreviousDialog", ID["AuthCarry_Go_G"])

# the mod's own "You look pretty strong..." now only for Farkas or Vilkas
def isid(npc, orflag):
    c = {"type": "ConditionFloat", "fields": {"CompareOperator": "EqualTo", "ComparisonValue": "1"},
         "sets": [{"path": "Data", "compose": {"type": "GetIsIDConditionData", "fields": {"Object": npc}}}]}
    if orflag:
        c["fields"]["Flags"] = "OR"
    return c
ops.append({"formid": REQ_ASK, "field_path": "Conditions", "op": "Add", "composes": [isid(FARKAS, True), isid(VILKAS, False)]})

json.dump(ops, open(os.path.join(HERE, "ops.json"), "w", encoding="utf-8"), indent=1)
print(len(ops), "ops;", len(ID), "ids")

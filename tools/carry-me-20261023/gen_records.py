"""Builds the housecarl_create records for 'Authoria - Carry Me.esp' (stage 1) -> records.json.
Stage 2 (gen_ops.py) copies the Piggyback fragments/links onto the new lines and re-chains the originals."""
import json, os
from lines import L

HERE = os.path.dirname(os.path.abspath(__file__))
PBR = "PiggyBackRide.esp"
T_REQ, T_CTRL = "000015:" + PBR, "00000F:" + PBR
T_STYLE = {"back": "000016:" + PBR, "arms": "000017:" + PBR, "chest": "000018:" + PBR, "shoulders": "000019:" + PBR}
NPC = {"Kaidan": "002F9A:0Kaidan.esp", "Val Serano": "00AA0F:AX ValSerano.esp", "Gore": "000D63:GORE.esp"}
TAGP = {"Kaidan": "K", "Val Serano": "V", "Gore": "G"}
K04 = "06D900:0Kaidan.esp"
VAL_LOVE = "577EB8:AX ValSerano.esp"
GORE_ROM1 = "6EA61A:GORE.esp"
ENABLE = "00000D:" + PBR


def cond(arm, fields=None, op="EqualTo", val="1", orflag=False, sets=None):
    c = {"type": "ConditionFloat", "fields": {"CompareOperator": op, "ComparisonValue": str(val)},
         "sets": [{"path": "Data", "compose": {"type": arm, "fields": fields or {}, "sets": sets or []}}]}
    if orflag:
        c["fields"]["Flags"] = "OR"
    return c


def is_id(sp):
    return cond("GetIsIDConditionData", {"Object": NPC[sp]})


def romance(sp, tag):
    if tag == "ANY":
        return []
    rom = tag == "ROM"
    if sp == "Kaidan":
        return [cond("GetStageConditionData", {"Quest": K04}, "GreaterThanOrEqualTo" if rom else "LessThan", 50)]
    g = VAL_LOVE if sp == "Val Serano" else GORE_ROM1
    return [cond("GetGlobalValueConditionData", {"Global": g}, "EqualTo", 1 if rom else 0)]


def response(text):
    return {"type": "DialogResponse", "fields": {"Emotion": "Neutral", "EmotionValue": "50", "ResponseNumber": "1"},
            "sets": [{"path": "Text", "value": text}]}


def info(edid, parent, text=None, prompt=None, conds=(), flags=None, prev=None):
    ops = []
    if prompt:
        ops.append({"field_path": "Prompt", "value": prompt})
    if text:
        ops.append({"field_path": "Responses", "op": "Add", "compose": response(text)})
    if conds:
        ops.append({"field_path": "Conditions", "op": "Add", "composes": list(conds)})
    if flags:
        ops.append({"field_path": "Flags", "compose": {"type": "DialogResponseFlags", "fields": {"Flags": flags}}})
    if prev:
        ops.append({"field_path": "PreviousDialog", "value": prev})
    return {"record_type": "DialogResponses", "editorid": edid, "parent": parent, "ops": ops}


R = []
# ---- my quest, global, topics ----
R.append({"record_type": "GlobalShort", "editorid": "AuthCarryOfferPending", "ops": [{"field_path": "Data", "value": "0"}]})
R.append({"record_type": "Quest", "editorid": "AuthCarryMe", "ops": [
    {"field_path": "Name", "value": "Authoria - Carry Me"},
    {"field_path": "Flags", "value": "StartGameEnabled"},
    {"field_path": "Priority", "value": "95"},
    {"field_path": "VirtualMachineAdapter", "compose": {"type": "QuestAdapter", "sets": [
        {"path": "Scripts", "verb": "Add", "compose": {"type": "ScriptEntry", "fields": {"Name": "AuthCarryMeQuest"}, "sets": [
            {"path": "Properties", "verb": "Add", "compose": {"type": "ScriptObjectProperty", "fields": {"Name": "PlayerRef", "Object": "000014:Skyrim.esm", "Alias": "-1"}}},
            {"path": "Properties", "verb": "Add", "compose": {"type": "ScriptObjectProperty", "fields": {"Name": "AuthCarryOfferPending", "Object": "@AuthCarryOfferPending", "Alias": "-1"}}},
            {"path": "Properties", "verb": "Add", "compose": {"type": "ScriptObjectProperty", "fields": {"Name": "PBR_EnableDialog", "Object": ENABLE, "Alias": "-1"}}},
            {"path": "Properties", "verb": "Add", "compose": {"type": "ScriptObjectProperty", "fields": {"Name": "PBR_CanIRideYouSpell", "Object": "000D63:" + PBR, "Alias": "-1"}}},
        ]}}]}},
]})
R.append({"record_type": "DialogTopic", "editorid": "AuthCarryHello", "ops": [
    {"field_path": "Quest", "value": "@AuthCarryMe"}, {"field_path": "Category", "value": "Misc"},
    {"field_path": "Subtype", "value": "Hello"}, {"field_path": "Priority", "value": "50"}]})
for key, name in (("Yes", "Alright. Carry me."), ("No", "I can walk.")):
    # branch first; its StartingTopic is set in stage 2 (gen_ops.py) - same-call links only point backwards
    R.append({"record_type": "DialogBranch", "editorid": "AuthCarryBranch" + key, "ops": [
        {"field_path": "Quest", "value": "@AuthCarryMe"}, {"field_path": "Category", "value": "Player"},
        {"field_path": "Flags", "value": "TopLevel"}]})
    R.append({"record_type": "DialogTopic", "editorid": "AuthCarry" + key, "ops": [
        {"field_path": "Quest", "value": "@AuthCarryMe"}, {"field_path": "Category", "value": "Topic"},
        {"field_path": "Subtype", "value": "Custom"}, {"field_path": "Priority", "value": "50"},
        {"field_path": "Name", "value": name}, {"field_path": "Branch", "value": "@AuthCarryBranch" + key}]})

pending_any = cond("GetGlobalValueConditionData", {"Global": "@AuthCarryOfferPending"}, "GreaterThanOrEqualTo", 1)


def chain(rows, parent, prefix, prompt=None, base_conds=None, flags_each="Random", flags_last="Random, RandomEnd", text_key=5):
    prev = None
    out = []
    for i, row in enumerate(rows):
        lid, sp = row[0], row[1]
        edid = "AuthCarry_%s_%s" % (prefix, lid)
        cs = [is_id(sp)] + (base_conds(row) if base_conds else []) + romance(sp, row[3])
        fl = flags_last if i == len(rows) - 1 else flags_each
        out.append(info(edid, parent, row[text_key], prompt, cs, fl, "@" + prev if prev else None))
        prev = edid
    return out


def by(slot, sp=None, extra=None):
    return [r for r in L if r[2] == slot and (sp is None or r[1] == sp) and (extra is None or r[4] == extra)]


# ---- Request topic: DOWN group (before the mod's own put-down line), ASK group (before "You look pretty strong...") ----
alias_mount = lambda row: [cond("GetGlobalValueConditionData", {"Global": ENABLE}),
                           cond("GetIsAliasRefConditionData", {"ReferenceAliasIndex": "0"})]
R += chain(by("DOWN"), T_REQ, "Down", "Can you put me down?", alias_mount, "Goodbye, Random", "Goodbye, Random, RandomEnd")
R += chain(by("ASK"), T_REQ, "Ask", "You look pretty strong...")

# ---- style topics: one line per speaker per style (silent where no line was written) ----
for style, topic in T_STYLE.items():
    prev = None
    for sp in ("Kaidan", "Val Serano", "Gore"):
        row = (by("STYLE", sp, style) or [None])[0]
        edid = "AuthCarry_Style_%s_%s" % (style, TAGP[sp])
        R.append(info(edid, topic, row[5] if row else None, None, [is_id(sp)], "InvisibleContinue", "@" + prev if prev else None))
        prev = edid

# ---- control topic: silent goodbye that runs the mod's carry fragment, no Speech check for these three ----
prev = None
for sp in ("Kaidan", "Val Serano", "Gore"):
    edid = "AuthCarry_Go_" + TAGP[sp]
    cs = [is_id(sp), cond("GetGlobalValueConditionData", {"Global": ENABLE}),
          cond("DoesNotExistConditionData", {}, sets=[{"path": "RunOnType", "value": "QuestAlias"}, {"path": "RunOnTypeIndex", "value": "0"}])]
    R.append(info(edid, T_CTRL, None, None, cs, "Goodbye, CanMoveWhileGreeting", "@" + prev if prev else None))
    prev = edid

# ---- Kaidan's offer (Hello while AuthCarryOfferPending = 1 hurt / 2 tired) ----
rows = by("HURT") + by("TIRED")
prev = None
for i, row in enumerate(rows):
    why = 1 if row[2] == "HURT" else 2
    last = i == len(rows) - 1 or rows[i + 1][2] != row[2]
    edid = "AuthCarry_Offer_" + row[0]
    cs = [is_id("Kaidan"), cond("GetGlobalValueConditionData", {"Global": "@AuthCarryOfferPending"}, "EqualTo", why)] + romance("Kaidan", row[3])
    R.append(info(edid, "AuthCarryHello", row[5], None, cs, "Random, RandomEnd" if last else "Random", "@" + prev if prev else None))
    prev = edid

# ---- Luna's answers ----
R.append(info("AuthCarry_Yes", "AuthCarryYes", None, "Alright. Carry me.", [is_id("Kaidan"), pending_any]))
R += chain(by("NO"), "AuthCarryNo", "No", "I can walk.", lambda row: [pending_any], "Goodbye, Random", "Goodbye, Random, RandomEnd")

json.dump(R, open(os.path.join(HERE, "records.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(R), "records")

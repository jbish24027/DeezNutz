r"""Auri (11th follower): turn the six 64* trigger sheets into spec\64.json, add her to spec\TRIGGERS.json and
append her 501 rows to talks.jsonl. Old rows are never touched. Run once from build-auri. 2026-12-20."""
import json, re, os, glob, sys
H = os.path.dirname(os.path.abspath(__file__)); FB = os.path.dirname(H)
D = "Devotion.esp"; A = "018Auri.esp"
PATHS = dict(living=("BOS", "LIVING"), oldc=("BOS", "OLDC"), exch=("BOS", "EXCH"), bandit=("BOS", "BANDIT"),
             green=("BRE", "GREEN"), knight=("BRE", "KNIGHT"), hidden=("BRE", "HIDDEN"))
BOS = [p for p in PATHS if PATHS[p][0] == "BOS"]; BRE = [p for p in PATHS if PATHS[p][0] == "BRE"]
TELL = dict(living="AU26", oldc="AU66", exch="AU93", bandit="AU120", green="AU147", knight="AU173", hidden="AU190")
OR = lambda xs: "(" + " | ".join(xs) + ")"
F = lambda q, p: '(flag("au_left_%s") & polls_since("au_left_%s") == polls_since("au_%s"))' % (q, q, p)   # q left on the poll p began
codes, flags = {}, []
def C(n, e, st="exact", note=""): codes[n] = {"expr": e, "status": st, "note": note}
def FL(n, s, c=None): flags.append({"name": n, "set_on": s, "clear_on": c})

C("AURI", "follows(Auri)"); C("NO_AURI", "!follows(Auri)")
C("PDV_BOS", 'plugin("%s") & glob(02C5C6:%s) == 4' % (D, D)); C("PDV_BRE", 'plugin("%s") & glob(02C5C6:%s) == 2' % (D, D))
C("BOS_SET", 'sint("PDV.Bosmer.SetupComplete") == 1'); C("BRE_SET", 'sint("PDV.Breton.SetupComplete") == 1')
for n, v in (("OLDC", 0), ("LIVING", 1), ("EXCH", 2), ("BANDIT", 3)):
    C(n, "code(PDV_BOS) & code(BOS_SET) & glob(0499D1:%s) == %d" % (D, v))
for n, v in (("KNIGHT", 0), ("HIDDEN", 1), ("GREEN", 2)):
    C(n, 'code(PDV_BRE) & code(BRE_SET) & sint("PDV.Breton.Tradition") == %d' % v)
def served(n):
    bos = '(code(PDV_BOS) & code(BOS_SET) & sint("PDV.PatronState") != 2 & sint("PDV.Bosmer.Favor.SignalCount") >= %d)' % n
    return [bos] + ['(code(%s) & sint("PDV.Breton.%s") >= %d)' % (c, k, n) for c, k in
                    (("GREEN", "GreenWayCount"), ("KNIGHT", "KnightlyVowCount"), ("HIDDEN", "HiddenArtCount"))]
N = "patron god's level, or with no patron Devotion's own service count (3 Observant, 6 Faithful)"
C("TIER1+", OR(["glob(00945B:%s) >= 1" % D] + served(3)), note=N)
C("TIER2+", OR(["glob(00945B:%s) >= 2" % D] + served(6)), note=N)
C("TIER3", '(glob(00945B:%s) == 3 | (flag("au_broad_faithful") & hours_since("au_broad_faithful") >= 168))' % D,
  note="no-patron payoff = 7 game days at Faithful (user, Dec 19)")
C("LAPSED", 'code(PDV_BOS) & sint("PDV.Bosmer.LapsedFromPact") == 1')
C("TOLD_BOS", OR("heard(%s)" % TELL[p] for p in BOS)); C("TOLD_BRE", OR("heard(%s)" % TELL[p] for p in BRE))
C("TOLD", "code(TOLD_BOS) | code(TOLD_BRE)")
for p, (g, c) in PATHS.items():
    C("TELL_" + c, "code(%s) & !code(TOLD_%s)" % (c, g))
    C("CHG_" + c, 'flag("au_%s") & code(%s) & flag("au_told_%s") & polls_since("au_told_%s") > polls_since("au_%s")' % (p, c, g.lower(), g.lower(), p),
      note="Luna moved onto this road after Auri had been told a road")
intro = dict(living="AU26 AU207 AU208", oldc="AU66 AU209 AU210", exch="AU93 AU211 AU215", bandit="AU120 AU212 AU213",
             green="AU147 AU225", knight="AU173 AU227 AU229", hidden="AU190 AU228 AU230")
for p, ids in intro.items():
    x = ["heard(%s)" % i for i in ids.split()] + (['flag("au_i214_%s")' % p] if p in ("oldc", "exch", "bandit") else [])
    C("INTRO_" + PATHS[p][1], OR(x))
C("CHANGED_RECENT", OR('polls_since("au_left_%s") in 0..119' % p for p in PATHS))
C("FAITH_ON", OR(["code(BOS_SET)", "code(BRE_SET)", 'sint("PDV.PatronState") >= 1'] + ['sint("PDV.%s.SetupComplete") == 1' % r for r in ("Nord", "Orc", "Redguard")]))
C("AURI_FIRE_TOLD", "done(03E4B1:%s,40)" % A, note="FriendQuest, Ancestor Glade talk")
C("AURI_OOZE", OR(["code(AURI_FIRE_TOLD)"] + ["heard(AU%d)" % n for n in (31, 35, 58, 60, 84, 90, 107, 163, 187, 204, 301, 396, 403)]))
C("FALLBACK", '(!plugin("%s") | !(glob(02C5C6:%s) in [2,4]))' % (D, D)); C("GREENISH", "code(OLDC) | code(GREEN)")
# places and surroundings
C("CITYLEAVE", OR('on(NEW,"LEAVELOC:%s:Skyrim.esm")' % x for x in ("018A56", "018A57", "018A58", "018A59", "018A5A")))
C("FALKREATH_WOODS", "exterior & inloc(01676F:Skyrim.esm)"); C("REACH", "inloc(016769:Skyrim.esm)")
C("FOREST", "exterior & !code(CITY) & !loctype(039793:Skyrim.esm) & (inloc(01676F:Skyrim.esm) | inloc(01676C:Skyrim.esm))", "fallback", "outdoors in Falkreath hold or the Rift")
C("MARSH", "exterior & !code(CITY) & inloc(01676E:Skyrim.esm)"); C("GRAVE", "loctype(01CD58:Skyrim.esm) | code(CRYPT)")
C("TEMPLE", "loctype(01CD56:Skyrim.esm)"); C("THISTLEFOOT", "nearnpc(0D1701:%s,2000)" % A)
C("SPRIGGAN", "nearkw(013204:Skyrim.esm,3000)")
C("GILDERGREEN", "ws(01A26F:Skyrim.esm) & (nearobj(0461C9:Skyrim.esm,2000) | nearobj(023611:Skyrim.esm,2000))")
C("STONE", "exterior & " + OR("nearobj(0D23%02X:Skyrim.esm,1500)" % x for x in range(0x2D, 0x3A)))
C("SHRINE", OR("nearobj(%s,700)" % s for s in ["071854:Skyrim.esm", "0D987B:Skyrim.esm", "0D987D:Skyrim.esm", "0D987F:Skyrim.esm", "0D9881:Skyrim.esm",
  "0D9883:Skyrim.esm", "0D9885:Skyrim.esm", "0D9887:Skyrim.esm", "100780:Skyrim.esm", "1F9478:LegacyoftheDragonborn.esm", "00C86B:Dawnguard.esm"]))
C("SUNNY", "exterior & pleasant & hour in 8..17"); C("EVENING", "hour in 17..20"); C("LOTD_GALLERY", "inloc(1432E2:LegacyoftheDragonborn.esm)")
C("LOOTED", 'exterior & !code(CITY) & hours_since("au_in_cave") in 0..6', "fallback", "outdoors within 6 game hours of entering a cave or crypt")
C("VAL_MORA_OPEN", "!completed(49DC31:AX ValSerano.esp)"); C("DG_JOINED", "done(00352A:Dawnguard.esm,10)", note="Isran took Luna on")
C("REMY_MET", "done(C07BE9:Ashe - Fire and Blood.esp,10)"); C("SCRAP", "near(885448:HLIORemi.esp,3000)")
C("RC_HOMESICK", "code(62::RC_HOMESICK)"); C("ASHE_REVEAL", "done(1A9DEE:Ashe - Fire and Blood.esp,70)")
for k in ("A_ANY", "DG_SCROLL_CARRIED", "DG_CAIRN_BACK"): C(k, "code(20::%s)" % k)
C("COAST", "code(47b::COAST)"); C("PARTY3", "(" + " + ".join("follows(%s)" % f for f in "Kaidan Gore Val Remi Xelzaz Inigo Lucien Redcap Serana Ashe Auri".split()) + ") >= 3")

# flags: roads first, then 'left', then everything that reads them
for p, (g, c) in PATHS.items(): FL("au_" + p, "code(%s)" % c)
for p, (g, c) in PATHS.items():
    FL("au_left_" + p, 'count("au_%s") >= 1 & code(PDV_%s) & code(%s_SET) & !code(%s)' % (p, g, g, c))
for g in ("BOS", "BRE"): FL("au_told_" + g.lower(), "code(TOLD_%s)" % g)
any214 = " | ".join('flag("au_i214_%s")' % p for p in ("oldc", "exch", "bandit"))
for p in ("oldc", "exch", "bandit"): FL("au_i214_" + p, "on(STATE) & heard(AU214) & code(%s) & !(%s)" % (PATHS[p][1], any214))
FL("au_told_wait", "on(STATE) & follows(Auri) & (code(BOS_SET) | code(BRE_SET))")
FL("au_broad_faithful", 'sint("PDV.PatronState") != 2 & ' + OR(served(6)))
on = "(code(BOS_SET) | code(BRE_SET))"
FL("au_t1", on + " & code(TIER1+)"); FL("au_t2", on + " & code(TIER2+)"); FL("au_t3", on + " & code(TIER3)")
FL("au_t0", on + ' & count("au_t1") >= 1 & !code(TIER1+)'); FL("au_t3_lost", on + ' & count("au_t3") >= 1 & !code(TIER3)')
for p, n in (("living", "au_devoted"), ("oldc", "au_oldc_dev"), ("exch", "au_exch_dev"), ("bandit", "au_bandit_dev"), ("green", "au_green_dev"), ("knight", "au_knight_dev"), ("hidden", "au_hidden_dev")):
    FL(n, "code(%s) & code(TIER3)" % PATHS[p][1])
FL("au_pact_pen", 'code(OLDC) & sint("PDV.Bosmer.GreenPactPenaltyActive") == 1')
FL("au_frayed", 'code(GREEN) & sint("PDV.Breton.DruidicStanding") in 0..29')
for n, v in (("druid", 1), ("wolf", 2), ("betrayed", 3)): FL("au_fork_" + n, "code(PDV_BRE) & glob(0714EC:%s) == %d" % (D, v))
FL("au_exposed_half", 'on(STATE) & code(HIDDEN) & sint("PDV.Breton.WitchcraftExposure") >= 50')
FL("au_exposed", 'on(STATE) & code(PDV_BRE) & sint("PDV.Breton.WitchcraftExposure") >= 100')
FL("au_ktog", "code(K_TOG)"); FL("au_in_cave", "interior & (loctype(0130DB:Skyrim.esm) | code(CRYPT))")
FL("au_with_xelzaz", "follows(Auri) & follows(Xelzaz)"); FL("au_with_serana", "follows(Auri) & follows(Serana)")

# ---------------------------------------------------------------- rows
PRIO, G, E = [], {}, {}
CH = lambda p: "code(CHG_%s)" % PATHS[p][1]
IN = lambda p: "code(INTRO_%s)" % PATHS[p][1]
w = lambda f, n: 'polls_since("%s") <= %d' % (f, n)
first = lambda f, k, n=119, op="==": 'flag("%s") & count("%s") %s %d & %s' % (f, f, op, k, w(f, n))
def P(i, g): G[i] = g; E[i] = None; PRIO.append(i)
P("AU1", "code(AURI) & code(PDV_BOS)"); P("AU15", "code(AURI) & code(PDV_BRE)"); P("AU482", "code(AURI) & code(FALLBACK)")
for p, i in TELL.items():
    P(i, 'flag("au_told_wait") & hours_since("au_told_wait") >= 48 & code(AURI) & code(TELL_%s) & played(%s)' % (PATHS[p][1], "AU1" if p in BOS else "AU15"))
no214 = lambda p: "!(%s & !heard(AU214))" % F("living", p)
P("AU207", "%s & !%s & !%s" % (CH("living"), IN("living"), F("oldc", "living")))
P("AU208", "%s & %s" % (CH("living"), F("oldc", "living")))
P("AU209", "%s & !%s & !%s & %s" % (CH("oldc"), IN("oldc"), F("bandit", "oldc"), no214("oldc")))
P("AU210", "%s & %s" % (CH("oldc"), F("bandit", "oldc")))
P("AU211", "%s & !%s & !%s & %s" % (CH("exch"), IN("exch"), F("oldc", "exch"), no214("exch")))
P("AU212", "%s & !%s & !%s & %s" % (CH("bandit"), IN("bandit"), F("oldc", "bandit"), no214("bandit")))
P("AU213", "%s & %s" % (CH("bandit"), F("oldc", "bandit")))
P("AU214", OR("(%s & %s)" % (CH(p), F("living", p)) for p in ("oldc", "exch", "bandit")))
P("AU215", "%s & %s" % (CH("exch"), F("oldc", "exch")))
spec = dict(living=[("oldc", "AU208")], oldc=[("bandit", "AU210"), ("living", "AU214")], exch=[("oldc", "AU215"), ("living", "AU214")], bandit=[("oldc", "AU213"), ("living", "AU214")])
for p in BOS:
    C("BACK_" + PATHS[p][1], " & ".join([CH(p), 'count("au_%s") >= 2' % p, w("au_" + p, 119), IN(p)] + ['!(%s & hours_since("played:%s") <= hours_since("au_%s"))' % (F(q, p), x, p) for q, x in spec[p]]),
      note="back on a road Auri knows, and no from-a-particular-road talk waiting or just played")
P("AU216", OR("code(BACK_%s)" % PATHS[p][1] for p in BOS))
P("AU225", "%s & (!%s | %s)" % (CH("green"), IN("green"), w("au_green", 119)))
P("AU226", OR("(%s & %s & %s)" % (CH(p), F("green", p), w("au_" + p, 119)) for p in ("knight", "hidden")))
P("AU227", "%s & !%s & !%s" % (CH("knight"), IN("knight"), F("hidden", "knight")))
P("AU228", "%s & !%s & !%s" % (CH("hidden"), IN("hidden"), F("knight", "hidden")))
P("AU229", "%s & %s" % (CH("knight"), F("hidden", "knight"))); P("AU230", "%s & %s" % (CH("hidden"), F("knight", "hidden")))
for i, f, p in (("AU60", "au_devoted", "living"), ("AU90", "au_oldc_dev", "oldc"), ("AU115", "au_exch_dev", "exch"), ("AU142", "au_bandit_dev", "bandit"),
                ("AU170", "au_green_dev", "green"), ("AU187", "au_knight_dev", "knight"), ("AU205", "au_hidden_dev", "hidden")):
    P(i, 'flag("%s") & %s' % (f, IN(p)))
for i, x in (("AU115", "AU107"), ("AU142", "AU133"), ("AU187", "AU174"), ("AU205", "AU191")): G[i] += " & played(%s)" % x
P("AU85", first("au_pact_pen", 1, 29) + " & code(INTRO_OLDC)"); P("AU86", first("au_pact_pen", 2, 29, ">=") + " & code(INTRO_OLDC)")
P("AU163", 'flag("au_frayed") & %s & code(INTRO_GREEN)' % w("au_frayed", 29)); P("AU164", 'count("au_frayed") >= 1 & !flag("au_frayed") & code(GREEN) & heard(AU163)')
P("AU165", 'flag("au_fork_druid") & %s & code(INTRO_GREEN)' % w("au_fork_druid", 59)); P("AU167", 'flag("au_fork_betrayed") & %s & code(INTRO_GREEN)' % w("au_fork_betrayed", 59))
P("AU203", 'flag("au_exposed") & %s & code(INTRO_HIDDEN)' % w("au_exposed", 59))
T = " & code(TOLD)"; STEADY = " & !code(CHANGED_RECENT)"
P("AU232", first("au_t1", 1) + T); P("AU234", first("au_t2", 1) + T); P("AU236", first("au_t0", 1) + T + STEADY)
P("AU239", first("au_t3_lost", 1) + " & code(TIER1+)" + T + STEADY); P("AU240", first("au_t1", 2) + " & !code(TIER3)" + T + STEADY); P("AU241", first("au_t3", 2) + T + STEADY)
P("AU261", first("au_t1", 3, 119, ">=") + T + " & code(MORNING)" + STEADY); P("AU266", 'flag("au_ktog") & played(AU262)')
for i, s in (("AU238", ""), ("AU256", " & code(PDV_BRE) & code(TOLD_BRE)"), ("AU257", " & code(PDV_BOS) & code(TOLD_BOS)")):
    G[i] = 'flag("au_t0") & code(TOLD)' + s + STEADY + (" & played(AU236)" if i == "AU238" else "")
G["AU237"] = 'flag("au_t0") & hours_since("au_t0") >= 168 & code(MORNING) & code(TOLD) & played(AU236)'
G["AU166"] = 'flag("au_fork_wolf") & code(INTRO_GREEN)'
G["AU202"] = 'flag("au_exposed_half") & !flag("au_exposed") & code(HIDDEN) & code(CITY) & code(INTRO_HIDDEN)'
chg = lambda g: " + ".join('count("au_left_%s")' % p for p in g)
G["AU217"] = "code(TOLD_BOS) & (%s) >= 3" % chg(BOS); G["AU218"] = "code(TOLD_BOS) & code(NIGHT) & (%s) >= 1" % chg(BOS); G["AU231"] = "code(TOLD_BRE) & (%s) >= 2" % chg(BRE)
paid = OR("heard(%s)" % i for i in ("AU60", "AU90", "AU115", "AU142", "AU170", "AU187", "AU205"))
G["AU255"] = "code(TOLD) & code(TIER3) & code(NIGHT) & " + paid; G["AU260"] = "code(TOLD) & code(TIER3) & code(MORNING) & " + paid
G["AU38"] = "code(LIVING) & code(PARTY3) & code(INTRO_LIVING)"
G["AU84"] = "code(OLDC) & code(FOREST) & played(AU70) & code(INTRO_OLDC)"
G["AU111"] = "code(AURI) & code(EXCH) & code(LOOTED) & code(INTRO_EXCH)"; E["AU111"] = None
G["AU271"] = "(rain | snow) & played(AU262)"; G["AU318"] = "(code(COAST) | code(WATER)) & played(AU313)"
G["AU330"] = "code(SCRAP) & played(AU329)"; G["AU333"] = "(code(DWEMER) | code(CAVE)) & played(AU329)"
P("AU344", '(snow | hours_since("au_with_xelzaz") >= 72)'); P("AU386", '(code(SUNNY) | hours_since("au_with_serana") >= 24)')
G["AU347"] = "played(AU344)"; G["AU375"] = "code(TOLD_BRE) & (heard(AU147) | heard(AU190) | heard(AU225) | heard(AU228)) & played(AU372)"
E["AU350"] = 'on(AFTERFIGHT,"necromancer","undead")'; G["AU350"] = "played(AU344)"
G["AU269"] = "played(AU262)"; E["AU269"] = None
G["AU469"] = "snow & ((code(PDV_BOS) & code(BOS_SET)) | code(GREEN))"
G["AU499"] = "code(FALLBACK) & (code(CITY) | code(INN)) & played(AU482)"
G["AU500"] = "code(FALLBACK) & level >= 25 & played(AU482)"
PLACE = {"AU73": "SPRIGGAN", "AU74": "GILDERGREEN", "AU148": "STONE", "AU258": "SHRINE", "AU279": "RAIN", "AU339": "RAIN", "AU488": "SHRINE"}
for i in (262, 283, 298, 313, 329, 358, 372, 400): PRIO.append("AU%d" % i)       # pair first talks come in through 'meets'; listed for the report

INTROFOR = {v: "INTRO_" + PATHS[k][1] for k, v in TELL.items()}
CODEOK = set(codes) | set(json.load(open(os.path.join(H, "spec", "TRIGGERS.json"), encoding="utf-8"))["codes"])
ROW = re.compile(r"^\|\s*(AU\d+)\s*\|([^|]*)\|([^|]*)\|(.*)\|\s*$")
EV = {"T": None, "CAMP": "on(STATE) & code(CAMP)", "CAMP+NIGHT": "on(STATE) & code(CAMP) & code(NIGHT)", "on(LOCCHANGE)": "on(LOCCHANGE)", "AFTERFIGHT": "on(AFTERFIGHT)",
      "SPIDER": 'on(AFTERFIGHT,"spider")', "NECRO": 'on(AFTERFIGHT,"necromancer")', "CITYLEAVE": codes["CITYLEAVE"]["expr"][1:-1], "SPELLCAST": "on(SPELL)", "COMBAT": "on(COMBAT)", "on(BOUNTY)": "on(BOUNTY)", "on(JAILOUT)": "on(JAILOUT)"}
del codes["CITYLEAVE"]
rows, sheet, trouble = {}, {}, []
for p in sorted(glob.glob(os.path.join(FB, "triggers", "64*.md"))):
    for ln in open(p, encoding="utf-8"):
        m = ROW.match(ln)
        if not m: continue
        i, spk, typ, gates = m.group(1), m.group(2).strip(), m.group(3).strip(), m.group(4).strip()
        sheet[i] = (os.path.basename(p), spk, typ, gates)
        if i not in G:
            parts = []
            for t in re.split(r",\s*(?![^()]*\))", re.sub(r"\*\*\[UNC.*?\]\*\*", "", gates)):
                t = t.strip()
                t = re.sub(r"\s+\((?!CITY|RAIN|DWEMER|COAST|PDV).*\)$", "", t).strip()
                if not t or t.startswith("("): continue
                m2 = re.fullmatch(r"after:(AU\d+)", t)
                if m2:
                    parts.append("code(%s)" % INTROFOR[m2.group(1)] if m2.group(1) in INTROFOR else "played(%s)" % m2.group(1))
                elif t in ("exterior",): parts.append(t)
                elif t == "not CITY": parts.append("!code(CITY)")
                elif t == "CITY:*": parts.append("code(CITY)")
                elif t.startswith("!") and t[1:] in CODEOK: parts.append("!code(%s)" % t[1:])
                elif t in CODEOK: parts.append("code(%s)" % t)
                else: trouble.append((i, t))
            n = int(i[2:])
            if 482 < n <= 501: parts += ["code(FALLBACK)", "played(AU482)"]
            if 483 == n: parts = [x for k, x in enumerate(parts) if x not in parts[:k]]
            G[i] = " & ".join(dict.fromkeys(parts)) or "true"
        if i not in E:
            k = re.sub(r"^E |\s*\([^)]*\)$", "", typ) if not typ.startswith("E on(") else typ[2:]
            if i in PLACE: E[i] = "on(STATE) & code(%s)" % PLACE[i]
            elif k in EV: E[i] = EV[k]
            elif k.startswith("AFTERFIGHT:"): E[i] = 'on(AFTERFIGHT,"%s")' % k.split(":")[1]
            else: trouble.append((i, "event " + typ))
        if E.get(i) == "on(LOCCHANGE)": pass
        rows[i] = [G[i], E.get(i), "exact", ""]
print("rows", len(rows), "trouble", trouble, "unused overrides", sorted(set(G) - set(rows)))
if trouble: sys.exit(1)
PRIO = sorted(set(PRIO), key=lambda s: int(s[2:]))
# flags are not qualified by merge_specs, so name the owning spec here
trig = set(json.load(open(os.path.join(FB, "build", "spec", "TRIGGERS.json"), encoding="utf-8"))["codes"])
def q(e):
    def f(m):
        n = m.group(1)
        if "::" in n: return m.group(0)
        assert n in codes or n in trig, n
        return "code(%s::%s)" % ("64" if n in codes else "TRIGGERS", n)
    return re.sub(r"code\(([^()]+)\)", f, e) if e else e
for f in flags: f["set_on"] = q(f["set_on"]); f["clear_on"] = q(f["clear_on"])
faith = [["TELL_" + PATHS[p][1], TELL[p]] for p in PATHS]
json.dump({"file": "64 AURI (all six sheets)", "codes": codes, "rules": [], "rows": rows, "flags": flags, "new_events": [], "resolved": [],
           "priority": PRIO, "faith_ask": faith}, open(os.path.join(H, "spec", "64.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
tp = os.path.join(H, "spec", "TRIGGERS.json"); t = json.load(open(os.path.join(FB, "build", "spec", "TRIGGERS.json"), encoding="utf-8"))
t["followers"]["Auri"] = {"npc": "000D63:" + A, "ref": "3139C8:" + A, "voice_edid": "018AuriVoice", "voice": "00183F:" + A}
t["free"]["Auri"] = {"following": "glob(508FC3:%s) == 1" % A, "busy": ["glob(596C78:%s) <= 1" % A, "stage(03E4B1:%s) == 60" % A],
                     "note": "018AuriRecruited. Her quests always run, so only stages/globals are used (never running())."}
t["meets"].update({"K+U": "AU262", "I+U": "AU283", "G+U": "AU298", "V+U": "AU313", "R+U": "AU329", "X+U": "AU344", "L+U": "AU358", "C+U": "AU372", "S+U": "AU386", "A+U": "AU400"})
json.dump(t, open(tp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
# talks.jsonl: old lines verbatim + Auri's
old = open(os.path.join(FB, "build", "talks.jsonl"), encoding="utf-8").read()
sys.path.insert(0, H)
import build_table as bt
sc = bt.script_talks()
with open(os.path.join(H, "talks.jsonl"), "w", encoding="utf-8", newline="\n") as f:
    f.write(old)
    for i in sorted(rows, key=lambda s: int(s[2:])):
        fn, spk, typ, gates = sheet[i]; s = sc[i]
        tspk = [bt.LETTER[x] if x != "U" else "Auri" for x in spk.split()]
        if set(tspk) != set(s["speakers"]): print("speakers differ", i, tspk, s["speakers"])
        f.write(json.dumps({"id": i, "file": fn, "type": "T" if typ.startswith("T") else "E", "event": typ, "gates": gates, "codes": [], "after": [], "meets": False,
            "luna": "Luna" in s["speakers"], "speakers": [x for x in s["speakers"] if x != "Luna"], "trigger_speakers": tspk, "lines": s["lines"], "in_script": True, "prims": [], "unc": []}, ensure_ascii=False) + "\n")

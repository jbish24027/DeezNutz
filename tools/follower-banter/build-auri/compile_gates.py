r"""Compile talk_table.json (gate language) into the data file the Papyrus controller reads with JContainers:
SKSE\Plugins\FollowerBanter\talks.json. Each expression becomes a flat instruction list (stack machine, see
OPS below; FB_Controller.psc implements the same numbers). Also applies file rules, folds file-level 'quiet all'
rules into WorldQuiet, turns concrete custom events into state edges, and parks what has no hook.
Writes build\data\talks.json + build\data\compile_report.txt."""
import json, os, re, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from merge_specs import tokenize, norm

H = os.path.dirname(os.path.abspath(__file__))
PLUGIN = "Authoria - Follower Banter.esp"
FOLLOWERS = ["Kaidan", "Gore", "Val", "Remi", "Xelzaz", "Inigo", "Lucien", "Redcap", "Serana", "Ashe", "Auri"]
LETTER = dict(K="Kaidan", G="Gore", V="Val", R="Remi", X="Xelzaz", I="Inigo", L="Lucien", C="Redcap", S="Serana", A="Ashe", SE="Serana", AS="Ashe", U="Auri")
# speaker numbers: 0-9 the first ten, 10 = player, 11 = target, 12 = Auri (19 Dec 2026)
FIDX = {n: i for i, n in enumerate(FOLLOWERS[:10])}; FIDX["Auri"] = 12
ACTOR = dict(FIDX); ACTOR.update(player=10, target=11)
# ---- instruction numbers (keep in sync with FB_Controller.psc) ----
OPS = dict(NUM=1, DONE=2, STAGE=3, RUNNING=4, COMPLETED=5, GLOB=6, RANK=7, INFAC=8, DEAD=9, DISABLED=10, INLOC=11,
           LOCTYPE=12, WS=13, CELL=14, INTERIOR=15, EXTERIOR=16, NEAR=17, NEARNPC=18, NEARKW=19, FOLLOWS=20, ITEM=21,
           SPELL=22, HASKW=23, RACE=24, AV=25, AVPCT=26, RAIN=27, SNOW=28, PLEASANT=29, CLOUDY=30, WEATHER=31,
           WIND=32, HOUR=33, MONTH=34, DAY=35, SNEAKING=36, RIDING=37, SWIMMING=38, SLEEPING=39, VAMPIRE=40,
           WEREWOLF=41, LEVEL=42, PLUGIN=43, FLAG=44, COUNT=45, HOURS_SINCE=46, PLAYED=47, CODE=48, FALSE=49, ON=50,
           SCENE=51, PKG=52, RESTRAINED=53, LAY=54, TEAMMATE=55, OBJD=57, OBJC=58, EQUIPPED=59, NAME=60,
           BOSS=61, MOVING=62, MGEF=63, TRUE=64, POLLS_SINCE=65, HEARD=66, SINT=67, NEAROBJ=68,
           NOT=100, AND=101, OR=102, EQ=103, NE=104, GE=105, LE=106, GT=107, LT=108, ADD=109, SUB=110, MUL=111,
           INRANGE=112, INSET=113)
EVENTS = dict(STATE=1, LOCCHANGE=2, FIRSTVISIT=3, AFTERFIGHT=4, COMBAT=5, STAGE=6, ITEM=7, READ=8, SHOUT=9, SOUL=10,
              SLEEP=11, CRAFT=12, SPELL=13, LEVELUP=14, JAILOUT=15, FASTTRAVEL=16, MOUNT=17, DISMOUNT=18, TRANSFORM=19,
              BOUNTY=20, PICKPOCKET=21, KILL=22, TALKED=23, BARTER=24, STAT=25, SKILLUP=26, LEAVELOC=27, WAIT=28, HIT_LOW=29)
BARE = {"interior": "INTERIOR", "exterior": "EXTERIOR", "rain": "RAIN", "snow": "SNOW", "pleasant": "PLEASANT",
        "cloudy": "CLOUDY", "wind": "WIND", "hour": "HOUR", "month": "MONTH", "day": "DAY", "sneaking": "SNEAKING",
        "riding": "RIDING", "swimming": "SWIMMING", "sleeping": "SLEEPING", "vampire": "VAMPIRE",
        "werewolf": "WEREWOLF", "level": "LEVEL", "true": "TRUE", "false": "FALSE", "boss": "BOSS", "moving": "MOVING",
        "weather": "WEATHER"}


def _edids():
    import glob
    out = {}
    for p in glob.glob(os.path.join(H, "edid_core.jsonl")):
        with open(p, encoding="utf-8") as f:
            next(f)
            for l in f:
                r = json.loads(l)
                if r["type"] == "Quest" and r.get("editorid"):
                    out[r["editorid"].lower()] = r["formid"]
    return out


EDID = _edids()


class Park(Exception):
    pass


class C:
    def __init__(self):
        self.forms, self.fidx = [], {}
        self.codes, self.cidx = [], {}
        self.talk_index = {}
        self.parked = collections.Counter()
        self.todo = 0
        self.deps = set()                      # unsettable flags/counts met while compiling the current thing
        self.code_deps = {}
        self.settable_flags = set()

    def form(self, fid):
        m = re.match(r"([0-9A-Fa-f]{6}):(.+)$", fid.strip())
        key = (int(m.group(1), 16), m.group(2).strip())
        if key not in self.fidx:
            self.fidx[key] = len(self.forms)
            self.forms.append("__formData|%s|0x%X" % (key[1], key[0]))
        return self.fidx[key]


def compile_expr(c, expr, codes_src, ev=False):
    """Returns the instruction list (list of numbers/strings; forms as ['F', index])."""
    toks = tokenize(norm(expr))
    pos = [0]
    out = []

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else (None, None)

    def eat(v=None):
        t = toks[pos[0]]; pos[0] += 1
        if v and t[1] != v:
            raise Park("syntax: expected %s" % v)
        return t

    def emit(*xs):
        out.extend(xs)

    def arg_actor():
        k, x = eat()
        if k == "id" and x in ACTOR:
            return ACTOR[x]
        if k == "fid":
            return 1000 + c.form(x)
        raise Park("actor " + str(x))

    def arg_form_or_list():
        k, x = peek()
        if x == "[":
            eat(); fs = []
            while peek()[1] != "]":
                fs.append(["F", c.form(eat()[1])])
                if peek()[1] == ",": eat()
            eat("]")
            return fs
        k, x = eat()
        if k == "fid":
            return [["F", c.form(x)]]
        if k == "str":
            return [x.strip("\"'")]
        if k == "id":
            return [x]
        if k == "num":
            return [float(x)]
        raise Park("arg " + str(x))

    def atom(name):
        eat("(")
        if name in ("done", "objd", "objc"):
            q = eat()[1]; eat(","); n = float(eat()[1]); eat(")")
            emit(OPS[name.upper()], ["F", c.form(q)], n); return
        if name in ("stage", "running", "completed", "glob", "disabled", "inloc", "loctype", "ws", "cell", "item", "spell", "weather", "equipped"):
            k, x = eat(); eat(")")
            if k != "fid":
                raise Park("%s(%s)" % (name, x))
            emit(OPS[name.upper()], ["F", c.form(x)]); return
        if name == "dead":
            k, x = eat()
            if k == "id" and x in ACTOR:
                eat(")"); emit(OPS["DEAD"], ACTOR[x]); return
            eat(")"); emit(OPS["DEAD"], 1000 + c.form(x)); return
        if name in ("rank", "infac", "haskw", "race"):
            a = arg_actor(); eat(","); k, x = eat(); eat(")")
            if k != "fid":
                raise Park("%s form %s" % (name, x))
            emit(OPS[name.upper()], a, ["F", c.form(x)]); return
        if name in ("av", "avpct"):
            a = arg_actor(); eat(","); s = eat()[1].strip("\"'"); eat(")")
            emit(OPS[name.upper()], a, s); return
        if name == "name":
            a = arg_actor(); eat(")")
            if peek()[1] != "contains":
                raise Park("name without contains")
            eat(); s = eat()[1].strip("\"'")
            emit(OPS["NAME"], a, s); return "done"
        if name in ("near", "nearnpc", "nearkw", "nearobj"):
            k, x = eat(); eat(","); d = float(eat()[1]); eat(")")
            if k != "fid":
                raise Park("%s %s" % (name, x))
            emit(OPS[name.upper()], ["F", c.form(x)], d); return
        if name in ("follows", "teammate"):
            k, x = eat(); eat(")")
            if x not in ACTOR:
                raise Park("follows " + x)
            emit(OPS[name.upper()], ACTOR[x]); return
        if name == "plugin":
            s = eat()[1].strip("\"'"); eat(")"); emit(OPS["PLUGIN"], s); return
        if name in ("flag", "count", "hours_since", "polls_since"):
            s = eat()[1].strip("\"'"); eat(")")
            if not s.startswith("played:"):
                s = s.lower()
            emit(OPS[name.upper()], s)
            if not settable(c, name, s):
                c.deps.add(s)
            return
        if name == "sint":                                    # an integer another mod keeps in StorageUtil (None, key); -1 = not set
            s = eat()[1].strip("\"'"); eat(")"); emit(OPS["SINT"], s); return
        if name in ("played", "heard"):                       # heard = really played (no waiting-too-long or missing-speaker way round)
            x = eat()[1]; eat(")")
            if x not in c.talk_index:
                raise Park("played unknown " + x)
            emit(OPS[name.upper()], c.talk_index[x]); return
        if name == "code":
            x = eat()[1]; eat(")")
            emit(OPS["CODE"], code_ref(c, x, codes_src)); return
        if name == "todo":
            depth = 1
            while depth:
                x = eat()[1]
                depth += (x == "(") - (x == ")")
            c.todo += 1
            emit(OPS["FALSE"]); return
        if name in ("scene", "restrained", "lay"):
            a = arg_actor() if peek()[1] != ")" else 10; eat(")"); emit(OPS[name.upper()], a); return
        if name == "pkg":
            a = arg_actor(); eat(","); k, x = eat(); eat(")"); emit(OPS["PKG"], a, ["F", c.form(x)]); return
        if name == "vmvar":
            raise Park("vmvar")
        if name == "on":
            kind = eat()[1]
            args = []
            while peek()[1] == ",":
                eat(); args += arg_form_or_list()
            eat(")")
            if kind == "NEW":
                return new_event(args)
            if kind not in EVENTS:
                raise Park("event " + kind)
            if kind == "STAGE" and len(args) == 2:          # a stage being set = the stage-done state turning true
                emit(OPS["ON"], EVENTS["STATE"], 0, OPS["DONE"], args[0], args[1], OPS["AND"]); return
            if kind == "FIRSTVISIT":
                kind = "LOCCHANGE"
            emit(OPS["ON"], EVENTS[kind], len(args), *args); return
        raise Park("atom " + name)

    def new_event(args):
        a = args[0] if args else ""
        if not isinstance(a, str):
            raise Park("NEW form")
        k, _, rest = a.partition(":")
        parts = [p for p in rest.split("|") if p]

        def fids(lst):
            return [["F", c.form(p)] for p in lst]
        if k == "talked" and parts:
            emit(OPS["ON"], EVENTS["TALKED"], len(parts), *fids(parts)); return
        if k == "barter_closed" and parts:
            emit(OPS["ON"], EVENTS["BARTER"], len(parts), *fids(parts)); return
        if k in ("QUEST_DONE",) and parts:
            emit(OPS["ON"], EVENTS["STATE"], 0, OPS["COMPLETED"], ["F", c.form(parts[0])], OPS["AND"]); return
        if k == "WS_ENTER" and parts:
            emit(OPS["ON"], EVENTS["STATE"], 0, OPS["WS"], ["F", c.form(parts[0])], OPS["AND"]); return
        if k == "LEAVELOC" and parts:
            emit(OPS["ON"], EVENTS["LEAVELOC"], 1, ["F", c.form(parts[0])]); return
        if k == "magic_effect_gained" and parts:
            emit(OPS["ON"], EVENTS["STATE"], 0, OPS["MGEF"], ["F", c.form(parts[0])], OPS["AND"]); return
        if k in ("STAGE_ANY", "OBJ_DONE", "OBJ_SHOWN") and parts:
            emit(OPS["ON"], EVENTS["STATE"], 0)
            op = {"STAGE_ANY": "DONE", "OBJ_DONE": "OBJC", "OBJ_SHOWN": "OBJD"}[k]
            for i, p in enumerate(parts):
                m = re.match(r"([0-9A-Fa-f]{6}:.+?\.(?:esm|esp|esl)):(\d+)$", p)
                if not m:
                    raise Park(k + " arg")
                emit(OPS[op], ["F", c.form(m.group(1))], float(m.group(2)))
                if i:
                    emit(OPS["OR"])
            emit(OPS["AND"]); return
        if k == "we_done" and parts:
            q = EDID.get(parts[0].lower())
            if not q:
                raise Park("we_done unknown")
            emit(OPS["ON"], EVENTS["STATE"], 0, OPS["COMPLETED"], ["F", c.form(q)], OPS["AND"]); return
        if k == "quest_stop" and len(args) > 1 and not isinstance(args[1], str):
            emit(OPS["ON"], EVENTS["STATE"], 0, OPS["RUNNING"], args[1], OPS["NOT"], OPS["AND"]); return
        if k == "stat" and rest:
            emit(OPS["ON"], EVENTS["STAT"], 1, rest); return
        if k == "skillup" and rest:
            emit(OPS["ON"], EVENTS["SKILLUP"], 1, rest); return
        raise Park("NEW:" + k)

    def prim():
        k, x = eat()
        if x == "(":
            orx(); eat(")"); return
        if x == "[":
            raise Park("bare list")
        if k == "num":
            emit(OPS["NUM"], float(x)); return
        if k == "str":
            raise Park("bare string")
        if k == "id":
            if peek()[1] == "(":
                return atom(x)
            if x in BARE:
                if x == "weather":
                    raise Park("weather set")
                emit(OPS[BARE[x]]); return
            raise Park("word " + x)
        raise Park("token " + str(x))

    def arith():
        prim()
        while peek()[1] in ("+", "-", "*"):
            op = eat()[1]; prim(); emit(OPS[{"+": "ADD", "-": "SUB", "*": "MUL"}[op]])

    def cmp():
        arith()
        k, x = peek()
        if x in ("==", "!=", ">=", "<=", ">", "<"):
            eat(); arith(); emit(OPS[{"==": "EQ", "!=": "NE", ">=": "GE", "<=": "LE", ">": "GT", "<": "LT"}[x]])
        elif x == "in":
            eat()
            if peek()[1] == "[":
                eat(); n = 0
                while peek()[1] != "]":
                    arith(); n += 1
                    if peek()[1] == ",": eat()
                eat("]"); emit(OPS["INSET"], n)
            else:
                arith(); eat(".."); arith(); emit(OPS["INRANGE"])

    def un():
        if peek()[1] == "!":
            eat(); un(); emit(OPS["NOT"])
        else:
            cmp()

    def andx():
        un()
        while peek()[1] == "&":
            eat(); un(); emit(OPS["AND"])

    def orx():
        andx()
        while peek()[1] == "|":
            eat(); andx(); emit(OPS["OR"])
    orx()
    if pos[0] != len(toks):
        raise Park("trailing")
    return out


BUILTIN_FLAGS = {"player_in_combat", "menu_dialogue", "controls_move_off", "controls_fight_off", "ostim_scene",
                 "lowhp_fight", "item_from_container", "item_from_dead", "book_read_recent", "beggar_coin_recent",
                 "camp_fire_near", "in_water", "kid_near", "serana_following", "ashe_following",
                 "py_night_story_played", "lt_museum_talk"}
BUILTIN_COUNTS = {"walk_min", "ride_min", "lost_talks_today"}
BUILTIN_TIMES = {"first_talk_day"}


def settable(c, kind, name):
    if kind == "hours_since" and (name.startswith("played:") or name in c.settable_flags):
        return True
    if kind == "polls_since" and name in c.settable_flags:          # 25 Oct: poll stamped when the flag turns on
        return True
    if kind == "flag" and (name in BUILTIN_FLAGS or name in c.settable_flags):
        return True
    if kind == "count" and (name in BUILTIN_COUNTS or name in c.settable_flags):   # 25 Oct: count("x") = times flag x turned on
        return True
    if kind == "hours_since" and name in BUILTIN_TIMES:
        return True
    return False


def code_ref(c, name, codes_src):
    if name in c.cidx:
        c.deps |= c.code_deps.get(name, set())
        return c.cidx[name]
    outer = c.deps; c.deps = set()
    if name not in codes_src:
        raise Park("undefined code " + name)
    c.cidx[name] = len(c.codes)
    c.codes.append(None)                          # reserve (recursion)
    try:
        prog = compile_expr(c, codes_src[name].get("expr") or "false", codes_src)
    except Park as e:
        prog = [OPS["FALSE"]]                     # a code that can't be built is simply false
        c.parked["code:" + str(e).split(" ")[0]] += 1
    c.codes[c.cidx[name]] = prog
    c.code_deps[name] = c.deps
    c.deps = outer | c.deps
    return c.cidx[name]


def applies(rule, t, spk):
    a = rule.get("applies", "all")
    exc = re.search(r"except:([\w,]+)", a)
    if exc and t["id"] in exc.group(1).split(","):
        return False
    a = re.sub(r"\s*except:[\w,]+", "", a).strip()
    if a == "all":
        return True
    if a.startswith("speaker:"):
        return LETTER.get(a[8:]) in spk
    if a.startswith("ids:"):
        return t["id"] in a[4:].split(",")
    if a.startswith("range:"):
        lo, hi = a[6:].split("-")
        p, n = re.match(r"([A-Z]+)(\d+)", t["id"]).groups()
        return p == re.match(r"[A-Z]+", lo).group(0) and int(re.search(r"\d+", lo).group(0)) <= int(n) <= int(re.search(r"\d+", hi).group(0))
    if a.startswith("rows_with:"):
        return re.search(r"::%s\)" % re.escape(a[10:]), (t["gate"] or "") + (t["event"] or "")) is not None
    if a.startswith("rows_without:"):
        return re.search(r"::%s\)" % re.escape(a[13:]), (t["gate"] or "") + (t["event"] or "")) is None
    return False


def enc(prog):
    """JSON form: numbers stay numbers, strings stay strings, forms become {'f': index}."""
    return [x[1] if isinstance(x, list) else x for x in prog]


CLASSES = {
    "dragon": ["035D59:Skyrim.esm"], "undead": ["013796:Skyrim.esm"], "animal": ["013798:Skyrim.esm"],
    "dwemer": ["01397A:Skyrim.esm"], "vampire": ["0A82BB:Skyrim.esm", "027242:Skyrim.esm", "00283A:Dawnguard.esm"],
    "bandit": ["01BCC0:Skyrim.esm"], "Thalmor": ["039F26:Skyrim.esm"], "draugr": ["000D53:Skyrim.esm"],
    "spider": ["0131F8:Skyrim.esm"], "troll": ["013205:Skyrim.esm"], "giant": ["0131F9:Skyrim.esm"],
    "falmer": ["0131F4:Skyrim.esm"], "hagraven": ["0131FB:Skyrim.esm"], "dremora": ["0131F0:Skyrim.esm"],
    "daedra": ["013797:Skyrim.esm"], "werewolf": ["0CDD84:Skyrim.esm"], "forsworn": ["043599:Skyrim.esm"],
    "silverhand": ["0AA0A4:Skyrim.esm"], "necromancer": ["034B74:Skyrim.esm"], "witch": ["026724:Skyrim.esm"],
    "hunter": ["003375:Dawnguard.esm"],
    # 12 Nov: classes the fight talks name but nothing defined (135 talks could never match)
    "thalmor": ["039F26:Skyrim.esm"], "dragonpriest": ["0131EF:Skyrim.esm"], "icewraith": ["0131FE:Skyrim.esm"],
    "centurion": ["0131F1:Skyrim.esm"], "sphere": ["0131F2:Skyrim.esm"], "vampirelord": ["00283A:Dawnguard.esm"],
    "sprigganmatron": ["0F3903:Skyrim.esm", "013B77:Dawnguard.esm"],
    "spriggan": ["013204:Skyrim.esm", "0F3903:Skyrim.esm", "09AA44:Skyrim.esm", "013B77:Dawnguard.esm"],
    "chaurushunter": ["0051FB:Dawnguard.esm"], "horker": ["0131FC:Skyrim.esm"], "mudcrab": ["0BA545:Skyrim.esm"],
    "skeever": ["013201:Skyrim.esm", "0C3EDF:Skyrim.esm"],
    "sabrecat": ["013200:Skyrim.esm", "013202:Skyrim.esm", "00D0B6:Dawnguard.esm"],
    "bear": ["0131E7:Skyrim.esm", "0131E8:Skyrim.esm", "0131E9:Skyrim.esm"],
    "atronach": ["0131F5:Skyrim.esm", "0131F6:Skyrim.esm", "0131F7:Skyrim.esm"],
    "slaughterfish": ["013203:Skyrim.esm"], "mammoth": ["0131FF:Skyrim.esm"], "wolf": ["01320A:Skyrim.esm"],
    "wisp": ["013208:Skyrim.esm", "013209:Skyrim.esm", "0F1182:Skyrim.esm"], "wispmother": ["013208:Skyrim.esm"],
    "chicken": ["0A919D:Skyrim.esm"], "horse": ["0131FD:Skyrim.esm"]}
# classes told by a word in the enemy's display name (FB_Controller.ClassesOf)
NAMECLASSES = {
    "draugrboss": ["Deathlord", "Overlord", "Scourge"], "deathlord": ["Deathlord"],
    "banditchief": ["Bandit Chief", "Chief"], "necromaster": ["Master Necromancer", "Arch Necromancer"],
    "justiciar": ["Justiciar"], "falmershadow": ["Shadowmaster"], "dremoralord": ["Valkynaz", "Markynaz", "Dremora Lord"],
    "frostgiant": ["Frost Giant"], "briarheart": ["Briarheart"], "guard": ["Guard"], "ogre": ["Ogre"],
    "dragon:blood": ["Blood Dragon"], "dragon:frost": ["Frost Dragon"], "dragon:elder": ["Elder Dragon"],
    "dragon:ancient": ["Ancient Dragon"], "dragon:revered": ["Revered Dragon"], "dragon:legendary": ["Legendary Dragon"]}
SKILLS = ["OneHanded", "TwoHanded", "Marksman", "Block", "Smithing", "HeavyArmor", "LightArmor", "Pickpocket",
          "Lockpicking", "Sneak", "Alchemy", "Speechcraft", "Alteration", "Conjuration", "Destruction", "Illusion",
          "Restoration", "Enchanting"]


def argc(op, prog, pc):
    """Slots that follow an op (mirror of FB_Controller.ArgCount)."""
    if op >= 100:
        return 1 if op in (113, 115, 116) else 0
    if op in (1, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 20, 21, 22, 31, 43, 44, 45, 46, 47, 48, 51, 53, 54, 55, 59, 63, 65, 66, 67):
        return 1
    if op in (2, 7, 8, 17, 18, 19, 23, 24, 25, 26, 52, 57, 58, 60, 68):
        return 2
    if op == 50:
        return 2 + int(prog[pc + 2])
    return 0


def remap_played(prog, pos):
    if not prog:
        return prog
    out, pc = [], 0
    while pc < len(prog):
        op = prog[pc]
        if op == 47:
            ref = prog[pc + 1]
            out += [47, pos[ref]] if ref in pos else [OPS["TRUE"]]
            pc += 2
            continue
        if op == 66:
            ref = prog[pc + 1]
            out += [66, pos[ref]] if ref in pos else [OPS["FALSE"]]
            pc += 2
            continue
        n = argc(op, prog, pc)
        out += prog[pc:pc + 1 + n]
        pc += 1 + n
    return out


def finalize(c, data):
    """Columnar talk arrays + trigger buckets (Papyrus walks flat int arrays, not maps), enemy classes, stats."""
    T = data.pop("talks")
    pos = {t["i"]: k for k, t in enumerate(T)}
    for t in T:
        t["gate"] = remap_played(t["gate"], pos)
        t["ev"] = remap_played(t["ev"], pos)
        t["after"] = [pos[a] for a in t["after"] if a in pos]
    data["codes"] = [remap_played(p, pos) for p in data["codes"]]
    data["quiet"] = [remap_played(p, pos) for p in data["quiet"]]
    for fr in data["free"].values():
        fr["following"] = remap_played(fr["following"], pos)
        fr["busy"] = [remap_played(p, pos) for p in fr["busy"]]
    for f in data["flagdefs"]:
        f["set"] = remap_played(f["set"], pos)
        f["clear"] = remap_played(f["clear"], pos)
    import hashlib
    data["datahash"] = hashlib.md5(",".join(t["id"] for t in T).encode()).hexdigest()
    data["ntalks"] = len(T)
    cols = {k: [t[k] for t in T] for k in ("i", "scene", "mask", "trig", "gate", "ev", "after", "bark", "luna")}
    data["t"] = cols
    data["tid"] = [t["id"] for t in T]
    buckets = collections.defaultdict(list)
    for k, t in enumerate(T):
        buckets[str(t["trig"])].append(k)
    data["buckets"] = buckets
    data["classes"] = {k: [c.form(f) for f in v] for k, v in CLASSES.items()}
    data["nameclasses"] = NAMECLASSES
    data["skills"] = SKILLS
    stats = set()
    for t in T:
        e = t["ev"] or []
        if len(e) > 3 and e[0] == OPS["ON"] and e[1] == EVENTS["STAT"]:
            stats.add(e[3])
    data["stats"] = sorted(stats)
    pf = {}
    for k, t in enumerate(T):
        n = re.match(r"([A-Z]+)(\d+)", t["id"])
        if n.group(1) == "PY" and t["ev"] and "CAMP" in json.dumps(t.get("evsrc", "")) and "NIGHT" in json.dumps(t.get("evsrc", "")):
            pf[k] = ["py_night_story_played"]
        if n.group(1) == "LT" and 241 <= int(n.group(2)) <= 390:
            pf[k] = ["lt_museum_talk"]
        if n.group(1) == "N" and t["id"] in ["N%d" % i for i in range(1, 11)]:
            pf[k] = ["#lost_talks_today"]
    data["playflags"] = {str(k): v for k, v in pf.items()}
    data["maxphase"] = max([p[0] for t in T for p in t["luna"]] + [0])
    dep = collections.Counter(d for t in T for d in t["deps"])
    data["_report_deps"] = [len([t for t in T if t["deps"]]), dep.most_common(60)]


def main():
    tab = json.load(open(os.path.join(H, "talk_table.json"), encoding="utf-8"))
    plan = json.load(open(os.path.join(H, "plan", "plan.json"), encoding="utf-8"))
    codes_src = tab["codes"]
    c = C()
    talks = [t for t in tab["talks"] if t["status"] != "ungateable"]
    for i, t in enumerate(talks):
        c.talk_index[t["id"]] = i
    scen = {s["talk"]: s for s in plan["SCEN"]}
    marker = {m["sndr"]: m["fid"] for m in plan.get("SOUN", [])}
    rules = [r for r in tab["rules"] if not r.get("policy") and r.get("kind") in ("gate", "quiet")]
    quiet_src = [q["expr"] for q in tab["world_quiet"]]
    file_rules = collections.defaultdict(list)
    for r in rules:
        if r["kind"] == "quiet" and r.get("applies", "all") == "all":
            quiet_src.append(r["expr"])
        else:
            file_rules[r["file"]].append(r)
    flagdefs = []
    for f in tab.get("flags", []):
        if not isinstance(f, dict) or not f.get("name"):
            continue
        try:
            sp = enc(compile_expr(c, f["set_on"], codes_src)) if f.get("set_on") else None
        except Park:
            sp = None
        except Exception:
            sp = None
        assert sp or not f["name"].startswith("au_"), "Auri flag did not compile: " + f["name"]
        if sp:
            c.settable_flags.add(f["name"].lower())
            try:
                cp = enc(compile_expr(c, f["clear_on"], codes_src)) if f.get("clear_on") else None
            except Exception:
                cp = None
            flagdefs.append({"name": f["name"].lower(), "set": sp, "clear": cp, "ev": 1 if sp and sp[0] == OPS["ON"] else 0})
    quiet = []
    quiet_names = []  # same order as quiet: the Papyrus log prints "quiet rule #N", look N up in data/quiet_rules.txt
    for q in dict.fromkeys(quiet_src):
        try:
            quiet.append(enc(compile_expr(c, q, codes_src)))
            quiet_names.append(q)
        except Park as e:
            c.parked["quiet:" + str(e)[:30]] += 1
    free = {}
    busy_names = {}
    for who in FOLLOWERS:
        fr = tab["free"].get(who, {})
        busy = []
        busy_names[who] = []
        for b in fr.get("busy", []):
            e = b if isinstance(b, str) else b.get("expr")
            try:
                busy.append(enc(compile_expr(c, e, codes_src)))
                busy_names[who].append(e)
            except Park as x:
                c.parked["busy:" + str(x)[:30]] += 1
        try:
            fol = enc(compile_expr(c, fr.get("following") or "true", codes_src))
        except Park as x:
            fol = [OPS["TRUE"]]; c.parked["following:" + str(x)[:30]] += 1
        free[who] = {"following": fol, "busy": busy}
    meets = tab.get("meets", {})
    out_talks, parked_talks = [], []
    for i, t in enumerate(talks):
        spk = t["speakers"]
        mask = sum(1 << FIDX[s] for s in spk if s in FOLLOWERS)
        fkey = re.match(r"(\d+[a-z]?|TRIGGERS)", t["file"]).group(1)
        gate = t["gate"] or "true"
        extra = []
        for r in file_rules.get(fkey, []):
            if applies(r, t, spk):
                extra.append(("!(%s)" if r["kind"] == "quiet" else "(%s)") % r["expr"])
        if "MEETS)" in gate:
            pairs = []
            for a in spk:
                for b in spk:
                    if a < b:
                        la = [k for k, v in LETTER.items() if v == a and len(k) == 1][0]
                        lb = [k for k, v in LETTER.items() if v == b and len(k) == 1][0]
                        m = meets.get(la + "+" + lb) or meets.get(lb + "+" + la)
                        if m and m != t["id"] and m in c.talk_index:
                            pairs.append("played(%s)" % m)
            gate = re.sub(r"code\([\w]*::MEETS\)", "(" + (" & ".join(pairs) or "true") + ")", gate)
        g = " & ".join(["(%s)" % gate] + extra)
        c.deps = set()
        try:
            gp = enc(compile_expr(c, g, codes_src))
            ep = enc(compile_expr(c, t["event"], codes_src)) if t["event"] else None
        except Park as e:
            parked_talks.append((t["id"], str(e))); c.parked["talk:" + str(e).split(" ")[0][:25]] += 1
            continue
        trig = 0
        if ep:
            trig = ep[1] if ep[0] == OPS["ON"] else EVENTS["STATE"]
        after = re.findall(r"played\((\w+)\)", t["gate"] or "")
        s = scen[t["id"]]
        luna = [[k, c.form("%06X:%s" % (marker[p["sndr"]] & 0xFFFFFF, PLUGIN)), p["text"]] for k, p in enumerate(s["phases"]) if p["kind"] == "luna"]
        out_talks.append({"i": i, "id": t["id"], "scene": c.form("%06X:%s" % (s["fid"] & 0xFFFFFF, PLUGIN)),
                          "mask": mask, "trig": trig, "gate": gp, "ev": ep, "after": [c.talk_index[a] for a in after if a in c.talk_index],
                          "bark": 1 if "on(COMBAT" in (t["event"] or "") else 0, "luna": luna,
                          "deps": sorted(c.deps), "evsrc": t["event"] or ""})
    quests = [c.form("%06X:%s" % (q["fid"] & 0xFFFFFF, PLUGIN)) for q in plan["QUST"] if q["edid"].startswith("FBQ_")]
    fol = {}
    for who in FOLLOWERS:
        f = tab["followers"][who]
        fol[who] = {"npc": c.form(f["npc"]), "ref": c.form(f["ref"]) if f.get("ref") else None}
    data = {"version": 1, "forms": c.forms, "codes": [enc(p) for p in c.codes], "quiet": quiet, "free": free,
            "followers": fol, "quests": quests, "talks": out_talks, "ntalks": len(talks)}
    os.makedirs(os.path.join(H, "data"), exist_ok=True)
    data["flagdefs"] = flagdefs
    gl = {g["edid"]: g["fid"] for g in plan["GLOB"]}
    aq = [q for q in plan["QUST"] if q["edid"] == "FB_AskParty"][0]
    loc = lambda f: c.form("%06X:%s" % (f & 0xFFFFFF, PLUGIN))
    data["ask"] = {"quest": loc(aq["fid"]), "state": loc(gl["FB_AskState"]), "ktog": loc(gl["FB_AskKTog"]),
                   "ashe": loc(gl["FB_AskAsheSecret"]), "code_ktog": code_ref(c, "TRIGGERS::K_TOG+", codes_src),
                   "code_ashe": code_ref(c, "20::ASHE_REVEAL", codes_src),
                   "fstate": loc(gl["FB_AskFaith"]), "faith": [[code_ref(c, "64::" + cd, codes_src), m] for cd, m in tab["faith_ask"]]}
    finalize(c, data)
    for f in data["ask"]["faith"]:
        f[1] = data["tid"].index(f[1])
    import opt_pass  # 12 Nov: short-circuit + cheap-first rewrite, quiet/quest index, event groups
    opt_rep = opt_pass.run(data)
    # 12 Nov (4th pass): first-meeting talks, so the controller can play an intro ahead of everything else
    data["meet"] = sorted(data["tid"].index(m) for m in set(meets.values()) | set(tab.get("priority", [])) if m in data["tid"])
    mx = max(opt_pass.depth(p) for p in data["codes"] + data["quiet"] + [g for g in data["t"]["gate"] if g] + data["evp"])
    assert mx <= 11, mx
    print("speed pass:", opt_rep, "max stack", mx)
    nd, dep = data.pop("_report_deps")
    # 20 Dec 2026: the fingerprint covers the whole file, so any data change refreshes a save's caches
    import hashlib
    data.pop("datahash", None)
    data["datahash"] = hashlib.md5(json.dumps(data, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    json.dump(data, open(os.path.join(H, "data", "talks.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    rep = ["talks compiled %d, parked %d, codes %d, forms %d, quiet rules %d" % (len(out_talks), len(parked_talks), len(c.codes), len(c.forms), len(quiet)),
           "talks needing a state with no detector yet (compile, but stay silent until it exists): %d" % nd,
           "flag rules compiled %d, max Luna phase %d, stats %s" % (len(data["flagdefs"]), data["maxphase"], data["stats"]),
           "file size %.1f MB" % (os.path.getsize(os.path.join(H, "data", "talks.json")) / 1e6), "",
           "PARK REASONS:"] + ["%5d %s" % (v, k) for k, v in c.parked.most_common()] + ["", "PARKED TALKS:"] + ["%s  %s" % p for p in parked_talks] + ["", "UNDETECTED STATES (talks):"] + ["%5d %s" % (v, k) for k, v in dep]
    open(os.path.join(H, "data", "compile_report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    # lookup for the Papyrus log lines "quiet rule #N" and "<Follower> busy #N" (debug, 25 Oct)
    dbg = ["QUIET RULES (log: quiet rule #N)"] + ["%3d  %s" % (n, q) for n, q in enumerate(quiet_names)]
    for who in FOLLOWERS:
        dbg += ["", "%s BUSY RULES (log: %s busy #N)" % (who, who)] + ["%3d  %s" % (n, q) for n, q in enumerate(busy_names[who])]
    open(os.path.join(H, "data", "quiet_rules.txt"), "w", encoding="utf-8").write("\n".join(dbg) + "\n")
    print("\n".join(rep[:2])); print("\n".join(rep[3:40]))


if __name__ == "__main__":
    main()

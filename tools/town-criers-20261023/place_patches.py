import sys; sys.path.insert(0, r"C:\1. AUTHORIA\_tools\mod-install-helpers")
from profile_edit import Profiles
LIVE = "DEEZ CS NUTZ - PICTA"
P = Profiles()
MODS = [
  ("houseCARL - Authoria - Patch - Requiem - Immersive Magic Brooms", "houseCARL - Authoria - Patch - Requiem - IDE Dawnguard Vigilants", "above"),
  ("houseCARL - Authoria - Patch - Mirele - Brooms and Flying Books", "Authoria - Mirele Price Tweak", "above"),
  ("houseCARL - Authoria - Patch - Skyrim Town Criers", "Skyrim Town Criers - HPH", "above"),
]
PLUGINS = [
  ("Authoria - Patch - Requiem - Immersive Magic Brooms.esp", "Authoria - Patch - Requiem - IDE Dawnguard Vigilants.esp", "below", "Authoria - Custom Patches"),
  ("Authoria - Patch - Mirele - Brooms and Flying Books.esp", "Sonders_Mirele_Bismath_BathxEVG_Addon.esp", "below", "Quests and Newlands - Houses"),
  ("Authoria - Patch - Skyrim Town Criers.esp", "towncriers - HPH.esp", "below", "Quests - Vanilla expansions"),
]
for p in P:
    live = (p.name == LIVE)
    for mod, anchor, where in MODS:
        try: p.add_mod(mod, anchor, where, enabled=live)
        except KeyError as e: print("SKIP", e)
    if live:
        for plug, anchor, where, group in PLUGINS:
            p.add_plugin(plug, anchor, where, group=group, active=True)
P.save(suffix=".bak-brooms-criers-20261023")
print("written")

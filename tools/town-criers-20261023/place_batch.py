import sys; sys.path.insert(0, r"C:\1. AUTHORIA\_tools\mod-install-helpers")
from profile_edit import Profiles
LIVE = "DEEZ CS NUTZ - PICTA"
P = Profiles()
# (mod, anchor, where)  -- file order is descending priority; 'above' = higher priority than anchor
MODS = [
  ("Immersive Magic Brooms", "Immersive Flying Books", "above"),
  ("Immersive Magic Brooms - My Tweaks by Xtudo", "Immersive Magic Brooms", "above"),
  ("Immersive Magic Brooms - HPP patch by Xtudo", "Immersive Magic Brooms - My Tweaks by Xtudo", "above"),
  ("Immersive Magic Brooms - LOTD patch by Xtudo", "Immersive Magic Brooms - HPP patch by Xtudo", "above"),
  ("Rain Splashes SKSE", "Wet and Cold SE", "above"),
  ("Skyrim Town Criers", "A new Debt Alternate Routes", "above"),
  ("Skyrim Town Criers - Alternate Start", "Skyrim Town Criers", "above"),
  ("Skyrim Town Criers - HPH", "Skyrim Town Criers - Alternate Start", "above"),
  ("PiggybackRide", "Offset Movement Animation- Modders Resource", "above"),
]
DISABLED_EVERYWHERE = {"PiggybackRide"}
PLUGINS = [  # (plugin, anchor, where, group)
  ("FA03MagicBroom.esp", "ImmersiveFlyingBooks - JKEEKArcadia Patch.esp", "below", "Visuals - Cities and Towns"),
  ("FA03LOTDBroomPatch.esp", "FA03MagicBroom.esp", "below", "Visuals - Cities and Towns"),
  ("towncriers.esp", "Unmasking Sybille.esp", "below", "Quests - Vanilla expansions"),
  ("towncriers - alternate perspective.esp", "towncriers.esp", "below", "Quests - Vanilla expansions"),
  ("towncriers - HPH.esp", "towncriers - alternate perspective.esp", "below", "Quests - Vanilla expansions"),
]
for p in P:
    live = (p.name == LIVE)
    for mod, anchor, where in MODS:
        try:
            p.add_mod(mod, anchor, where, enabled=(live and mod not in DISABLED_EVERYWHERE))
        except KeyError as e:
            print("SKIP", e)
    if live:
        for plug, anchor, where, group in PLUGINS:
            p.add_plugin(plug, anchor, where, group=group, active=True)
P.save(suffix=".bak-brooms-criers-20261023")
print("written")

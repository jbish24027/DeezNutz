---
name: wheel-of-stamina-dragonborn-reskin-20261018
description: "Wheel of Stamina restyled to match Dragonborn Reskin TrueHUD bars 10-18 - own override mod above it, rebuild script in the session scratchpad; in-game check owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 9ff69f76-197d-4706-9ac9-751fae0a8ab4
  modified: 2026-10-18T16:47:31.691Z
---

2026-10-18: the user asked for the Wheel of Stamina ring to look like the Dragonborn Reskin TrueHUD health/stamina bars.
Installed `mods\Authoria - Wheel of Stamina - Dragonborn Reskin` directly above `Wheel Of Stamina SKSE`
(enabled in PICTA + Preset Studio HPH, listed disabled in every other profile; modlist backups `*.bak-wheel-reskin-20261018`).

How the wheel works: `StaminaRing.swf` holds 12 sprites (3 rings x bk/gr/or/r layers), each 100 pre-drawn arc shapes
(1%..100%). The DLL loads it into `_root.StaminaRingHolder`, does `gotoAndStop` on the layers and `Color.setRGB` on `gr`
with RingColor/ExhaustedColor - so anything placed inside `gr` gets tinted too. Ring radii: 12-30, 32.5-38, 40.5-46 px.

The override redraws all 1200 shapes (same ids, radii, steps): quarter divider gaps in gr/or/r, dark rim stroke on bk,
burn layers white/cream, ini RingColor=568573 ExhaustedColor=AB2B2F (the reskin's TrueHUD stamina/health colours).
If Wheel of Stamina updates its SWF, rerun the rebuild (scratchpad `reskin_ring.py <orig.swf> <out.swf>`) on the new file.

**Why:** colours alone would not read as the reskin; its look is the dark border + segment marks.
**How to apply:** user still owes the in-game look check; tune GAP_PX / RIM_PX in the script if the marks read too heavy.

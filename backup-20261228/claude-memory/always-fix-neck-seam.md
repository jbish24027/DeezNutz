---
name: always-fix-neck-seam
description: User standing order 10-18 - "always fix the neck seam on everything that makes sense": every new or updated UBE body-included mesh gets the neck-seam fix without asking
metadata:
  type: feedback
---

2026-10-18, while planning the Authoria UBE 2.9.10 update (whose new BodySlide meshes lack the 07-31 fix), the user said: "yes always fix the neck seam on everything that makes sense".

**Why:** the seam came back every time new UBE meshes arrived without the fix; the user does not want to be asked again.

**How to apply:** whenever UBE body-included meshes are added or rebuilt (BodySlide output, converter output, a new UBE outfit/NPC mod), run the neck-seam fix from [[ube-neck-seam-fix]] on them as part of the install, and report it as done. Skip only meshes with no body/neck geometry.

**10-25 extension (confirmed in game 10-29):** UBE NPC facegen heads must also match the NPC's RUNTIME weight. After any new or regenerated UBE woman facegen, or any weight patch (GMS body weights.ini etc.), run `_tools/ube-neck-pin/bake_weight.py` LAST, after the pin + head_dblside. See [[ube-neck-seam-fix]].

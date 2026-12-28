---
name: lydia-masculine-idles-oar
description: 2026-10-12 Lydia given male idles/sitting via an OAR mod gated on her actor base; NOGA NG is why she was feminine
metadata:
  node_type: memory
  type: project
  originSessionId: 590167a1-8150-4679-96c0-503fdc3ef1b6
  modified: 2026-10-12T12:45:11.463Z
---

2026-10-12: user asked for Lydia to use masculine idle and sit animations. Cause: vanilla flags her
"opposite gender anims", and No Opposite Gender Animations NG (DLL, no config, no exclusions) strips
that flag from everyone, so she reads `animations\female\` and every IsFemale OAR mod hits her.

Fix built: mod `Authoria - Lydia Masculine Idles and Sitting` (all 8 profiles, above Seamless Varied
Feminine Idles). OAR submods gated `IsActorBase Skyrim.esm A2C8E` put the male files on her female
path and copy the male-only submods (Male Furniture Animation Pack chairs/throne/cross-legged) with
the "not female" gate removed - including MFAP's OR group "male OR listed opposite-gender women".
Builder + scan in `_tools\lydia-masculine\`; README in the mod. Not covered: walk/run, talk gestures,
table leaning, hand warming. Untested in game as of build.

**How to apply:** the same builder works for Mjoll/Uthgerd/female orcs by swapping the actor base.
Re-run oar_scan.py before rebuilding - twin priorities depend on the current feminine mods.

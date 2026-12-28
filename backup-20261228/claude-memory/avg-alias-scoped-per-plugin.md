---
name: avg-alias-scoped-per-plugin
description: "PROVEN from ActorValueGenerator.log 2026-09-25: two AVG tomls using the same alias (TK Dodge RE Addon and Everdamned both claim Variable01/Variable02) do NOT collide - AVG converts the alias per source plugin/keyword into separate extra values"
metadata:
  node_type: memory
  type: reference
  originSessionId: bf3c79ed-44eb-4283-94f2-f8f013bdf4a6
  modified: 2026-09-25T08:19:55.634Z
---

TK Dodge RE Addon's `DodgeCostModifier_AVG.toml` aliases Variable01/Variable02; Everdamned's
`Everdamned_AVG.toml` aliases the same two (Icy Winds, Flames proc). Looked like a clash. The AVG log
(`Documents\My Games\Skyrim Special Edition\SKSE\ActorValueGenerator.log`, AVG 2.2.9.4) shows each value gets
its own ID and data offset, and the `[Include]` scope decides per form: "Actor Value kVariable01 has been
converted into Extra Value DodgeCostModifier for FE63080B" versus "... ED_IcyWindsSelf for C92B7A8A". Records
our patch overrides still convert (C98CA195/6 -> ED_BloodPool), so AVG keys on the FormID's defining plugin,
not the winning file.

**How to apply:** before calling an AVG alias overlap a conflict, grep the log for "has been converted into
Extra Value" lines for each side. Only a shared plugin/keyword scope would collide. Related:
[[everdamned-bundle-authoria-299]].

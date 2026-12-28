---
name: everdamned-vitae-bar-skin
description: "Everdamned's Vitae bar looked vanilla because its meter.swf IS SkyUI's stock 2013 meter byte-for-byte; swapped to Vel'dun's reskinned meter (already owned). Primary red is hardcoded in Papyrus, not a global"
metadata:
  type: project
---

**Why it looked vanilla (proven 2026-08-27):** `Everdamned\Interface\exported\Widgets\Everdamned\meter.swf`
was **byte-identical to SkyUI's stock 2013 generic meter** (md5 cf037224622a71a93af35b15f8b6366a,
16982 bytes, matches OStim's bundled `skyui/meter.swf`). Everdamned didn't draw a bar — it copied
SkyUI's. It rides the **SkyUI Widget Framework** (`ED_BloodMeterWidget extends SKI_WidgetBase`), NOT
TrueHUD.

**FIXED by a zero-plugin skin swap:** replaced it with the reskinned SkyUI meter already shipped and
enabled by **"Vel'dun UI Overhauls - Patches"** at `Interface\Exported\Widgets\frostfall\chargemeter.swf`
(md5 1072adaad4045bb21725c281c51c7ce1). It exposes the full MeterWidget API — a superset of every call
ED's scripts and DLL make — so it's a clean drop-in. Now matches the Frostfall exposure meter.
Stock file kept as `meter.swf.bak-stock-skyui-20260827`; **an ED update restores stock art, re-apply.**
Any SkyUI-meter reskin from any mod drops in the same way.

**Baked into "Authoria - Patch - Everdamned - Requiem.esp"** (globals; apply to NEW saves only, which
suits the always-fresh-save workflow): X 62→52, Y 640→648, Scale 100→58 (matches the TrueHUD bars'
left edge + width), LowBonusColor→0x4D0F0F, HighBonusColor→0xAB2B2F (their exact TrueHUD health colour).

**HARD LIMITS found — don't promise these:**
- The bar's **dominant red is hardcoded in Papyrus**, not a global: `ED_BloodPoolManager_Script.psc:332`
  `SetColors(11141120, blendColor)` where 11141120 = 0xAA0000, plus a second hardcode in
  `ED_BloodMeterWidget.psc`'s PrimaryColor getter. The two colour globals only tint the gradient's
  **second stop**. Changing the main colour needs a script recompile (sources ARE shipped).
- **Aspect ratio is locked**: `UpdateMeterBasicSettings` derives BOTH dimensions from the single Scale
  global (292.8 x 25.2 at 100) and re-runs on every load + every MCM click, so a hand-set Width/Height
  silently reverts. Anchors are hardcoded bottom-left.
- **TrueHUD reroute is impossible**: its special bar needs another DLL to claim it (its own MCM text
  says so), and ED's DLL contains no TrueHUD string. Its only ini schema is [BossRecognition].
- ED ships `evd metercolors` console commands, but the **CustomConsole SKSE plugin is not installed**
  (scanned all 355 DLLs) — no live colour trialling.
- Widget coords are a **virtual 1280x720 canvas** (SkyUI framework), anchored to the bar's bottom-left
  corner; at 3840x2160 that's a clean 1:3 map. SkyUI caps at **128 widgets** (separate from the MCM cap).

Related: [[everdamned-install-plan]] [[mcm-128-slot-ceiling]] [[veldun-ui-fomod-choices-and-dbvo-carryover]]

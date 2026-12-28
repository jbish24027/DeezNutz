---
name: reshade-before-ui-plugin
description: "HARD-WON 10-13: ReShade's depth blur only smeared the UI once ReShade got real depth (Bottled 1.0.11 dropped frame gen); fix = my own SKSE/ReShade add-on that renders effects before the UI (82084+0x17A), CS blocks the original helper by file name"
metadata:
  node_type: memory
  type: project
  originSessionId: 5d4e206c-02a2-415b-a991-88488f69ab10
  modified: 2026-10-13T08:25:18.708Z
---

**Why the UI never smeared before (user: "we had reshade running before with no UI smear"):** in the
PureDark era `mRenderReShadeBeforeUpscaling=true` made PureDark run ReShade's effects BEFORE the UI; in the
Picta lane up to 10-11 ReShade sat on a frame-generation D3D12 swap chain with no scene depth, so MagicDOF
did nothing. Bottled 1.0.11 has no frame gen -> ReShade on the plain D3D11 chain WITH depth -> DOF ran
after the UI and blurred it. The three extra DOFs (Matso/Ring/GP65, added via the overlay while
PerformanceMode=0 + AutoSavePreset=1) also caused the "double vision in the distance" (10-12).

**Fix built 10-13:** `_tools\reshade-before-ui` (README, src, build.cmd, install.py). Mod
`Authoria - ReShade Before UI` (+ PICTA / Preset Studio, - elsewhere) = `SKSE\Plugins\AuthoriaReShadeBeforeUI.dll`:
wraps the call at ID 82084 +0x17A (1.6.1170 RVA 0xFA507A, target ID 77247) and calls
`render_effects` there; ReShade 6.7.3 skips its Present pass and restores D3D11 state. Same method as
doodlum/PureDark's SSE ReShade Helper, which CS/Bottled list as an INCOMPATIBLE DLL BY FILE NAME (do not
install the original). Picta-lane preset back to MagicDOF + GaussianBlur (backup `.bak-beforeui-20261013`).
Launch owed: check `SKSE\AuthoriaReShadeBeforeUI.log` + ReShade.log ("Registered add-on").

**Tools learned:** SkyrimSE.exe .text is SteamStub-encrypted (entropy 8.0); decrypt a scratch copy with
scratchpad `s19_unstub.py` (AES key/IV in the 0xF0 header before the entry point) to disassemble; WER dumps do
not hold code pages. Address Library v2 bin parser in `s19_addrlib.py`.

**How to apply:** if DLSS/upscaling, frame gen (dlss-unlocked proxy test) or CS HDR is switched on, re-test
the UI and look at the plugin log - it stands aside on a D3D12 runtime. Game or ReShade update -> rebuild /
re-verify bytes. Related: [[picta-111-update-20261012]], [[upscaler-b14h2-install-20260902]], [[dlss-unlocked-optiscaler-on-bottled]].

**VERIFIED 10-13 04:28 launch:** plugin log = hook installed, registered, first pre-UI pass; ReShade.log lists the add-on.
**10-13 later:** lane preset = the ORIGINAL Northman II 1.0 byte copy (user ask); MagicDOF off at start on Scroll Lock (Northman design),
Ctrl+Delete = GloomAO + RadiantGI; lane KeyEffects back to none. PerformanceMode 0 + AutoSavePreset 1 means overlay edits overwrite
the preset - pristine copy `Northman II.ini.original-159125-1.0` beside it.

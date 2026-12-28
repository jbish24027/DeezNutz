---
name: interior-shadow-detail-inumfocusshadow
description: "Interior fire shadow detail loss traced to iNumFocusShadow=0 in the CS profile (restored to 4); the richer remembered shadows were EVLaS, which Effects 11 hard-blocks"
metadata: 
  node_type: memory
  type: project
  originSessionId: d5eb6ef6-cd7c-47a5-9f3a-14fd496af7af
  modified: 2026-08-20T15:47:36.037Z
---

Diagnosed 2026-08-14 after the user reported inn/hearth fires casting far less DETAILED shadows than during their early Community Shaders sessions. Six-lane read-only investigation with adversarial verification; one cause survived, four were refuted.

**The real regression, fixed.** `profiles\DEEZ CS NUTZ\SkyrimPrefs.ini` line 91 read `iNumFocusShadow =0`. Restored to `4`. Evidence it was anomalous: seven other copies in the instance read 4 (the three other MO2 profiles, the 2026-08-09 pre-Astralite backup, Documents\My Games, the rootbuilder Steam backup, CreationKitPrefs). Bethesda's own ladder is Low=1 / Medium=2 / High=4 / Ultra=4, and BethINI Pie's floor ("Bethini Poor") is 1 — so 0 is below every preset and was a hand edit, not a tool artifact. A full diff against the pre-CS backup returned only 7 changed lines and this was the ONLY shadow key among them. No file under `mods\` supplies this key, so nothing overrides it at runtime.

BethINI's own tooltip is the only on-disk documentation: *"Sets the maximum number of objects to use very highly detailed shadows based on where you are looking."* So it governs per-object high-detail shadow allocation, which is why 0 reads as "shadows still there but coarse" rather than "shadows gone." Backup at `backups\SkyrimPrefs.ini.bak-pre-focusshadow-20260814`. The game rewrites SkyrimPrefs.ini on exit and BethINI would re-tier this key, so re-check the value after any BethINI run.

**DRIFT 2026-08-20: the key reads `iNumFocusShadow =0` again** in `profiles\DEEZ CS NUTZ\SkyrimPrefs.ini` — the predicted rewrite happened (game exit or a tool). Flagged to the user, not re-edited by me. Whatever keeps setting it to 0 has now done so at least twice; if it recurs after a manual restore to 4, diff the file's other keys to fingerprint which tool wrote it.

**CONFIRMED 2026-08-15 by modlist snapshot diff + the user's own recollection ("last saw the shadow correctly ~August 10th").** `profile-backup-pre-astralite-cs-20260809\modlist.txt` reads `+Enhanced Volumetric Lighting and Shadows`; `profiles\DEEZ CS NUTZ\modlist.txt.bak-rmf-retint` (2026-08-11 08:22) reads `-Enhanced Volumetric Lighting and Shadows`. So EVLaS went off between Aug 9 and Aug 11 08:22 — the user's Aug 10 memory sits inside that window. The SAME snapshot pair shows the entire ENB→CS migration in one move: `ENB Binary Files`, `KiLoader`, `Silent Horizons 2 - Shader Core`, `AMON ENB REBORN`, `Parallax Occlusion Mapping`, `Terrain Helper for ENB`, `NAT-ENB Bizarre Shadow Fix` all `+`→`-`, and `[NoDelete] Community Shaders AIO`, `[NoDelete] Astralite Weathers`, `[NoDelete] Soul Core *`, `[NoDelete] Lux CS` all added. Note `[NoDelete] Effects 11` shows as disabled ONLY because the AIO build bundles it — Effects11 is live at runtime (CommunityShaders.log: "Loading Feature: 'Effects11'", "[EFFECTS11] Created texture copy shaders successfully"), so the EVLaS incompatibility is still binding.

**The richer shadows the user remembers are almost certainly EVLaS, and it cannot come back.** `Enhanced Volumetric Lighting and Shadows` (EVLaS.dll) is disabled, deliberately, per `ASTRALITE-CS-SWAP-PLAN.md` line 217. Line 125-126 states the reason: Effects 11 replaces ENBSeries entirely and its **hard incompatibilities are ENB binary, KiLoader, and EVLaS**. Effects11 is confirmed live in CommunityShaders.log (hooks + texture shaders created). So restoring EVLaS-grade per-light shadows means giving up Effects 11 and the Silent Horizons 2 preset lane. That is an architecture decision, not a settings fix. See [[shadowcasting-lights-patch]] for why the record-flag route is NOT an alternative.

**Refuted with evidence (do not re-chase):**
1. Light Placer shadowless fill. Light Placer's DLL only went live 2026-08-14 05:24, activating Lux CS's dormant JSONs, but the Candlehearth hearth (`0E92C2:Embers XD.esp`, base FXfireWithEmbersLogs03) is driven only by `embersxd_fire.json`, not the Lux CS Embers config, and added flat fill changes brightness, not shadow fidelity.
2. `MAX_CLUSTER_LIGHTS` 256→128 in the AIO build's `LightLimitFix\Common.hlsli`. Real file delta, but it is a PER-CLUSTER cap over a 16³ grid, and the fire's light travels the StrictLights cbuffer path which bypasses clustering entirely.
3. Lux CS's 444-entry `[LightBlackList]` in `LightPlacer\Lux CS.ini`. It is shipped by design; every vanilla Candlehearth fire light is already `InitiallyDisabled` by `Lux - JK's Candlehearth Hall patch.esp` and the room runs on Lux refs whose origin files are not blacklisted.
4. CS settings wipe on 2026-08-11. Real (per the swap plan), but the pre-deletion backup is 77 bytes holding only a Menu block, so nothing was lost. Also **CS "Screen Space Shadows" is exterior-only** — `Lighting.hlsl` gates it behind `if (!SharedData::InInterior && dirLightAngle >= 0.0)`, so it never touches an inn fire. Point lights use LightLimitFix ContactShadows instead.

**Record chain is clean.** `031A28:Lux.esp` Lux_WindhelmEmberFireOmni (ShadowOmnidirectional, radius 512) is still placed and still wins in Candlehearth. Nothing was patched away.

**Caveat on the baseline.** `CommunityShaders_ImGui.ini` holds saved window geometry for CS 1.4.0/1.4.2/1.4.4/1.4.6. If "first trying out CS" means those sessions, that build is no longer on disk and cannot be diffed. Current build is a Discord AIO dev build dated 2026-08-09, swapped in over the official 1.8.3 (now disabled).

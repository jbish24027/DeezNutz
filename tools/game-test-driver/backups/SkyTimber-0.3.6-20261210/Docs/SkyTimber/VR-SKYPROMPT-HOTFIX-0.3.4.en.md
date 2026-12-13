# SkyTimber 0.3.4 — VR interaction hotfix 2

VR-only test update for the **Skyrim VR** option of SkyTimber 0.3.4. The DLL identifies itself as **0.3.4.2**, and the first line of SkyTimber.log says `VR SkyPrompt hotfix 2`. Replace hotfix 1 with this archive. This is a candidate for headset testing; the original symptoms have not been retested in a headset.

## Changes

- Fixed a VR-specific TESObjectREFR virtual-table declaration mismatch in the pinned CommonLib headers and rebuilt CommonLib. Hotfix 1's binary called slot 0x9B for IsDead, while Skyrim VR uses 0x9A; this could reject a living player before publishing any prompts. Its saved-cell lookup also used 0x99 instead of 0x98. The additional flat-runtime declaration is now excluded from the VR-only layout. Steam/GOG binaries are not changed.
- Detached-log restoration now uses cached world/cell identifiers. It no longer asks a detached reference to recover its saved parent cell. The cache also preserves those identifiers when saving while pieces are unloaded.
- Physics and prompt updates wait through loading screens and resume when the player's cell is attached.
- Added an occluded physics-ray fallback from each controller and the headset when native activation picks find no eligible log. The nearest physical hit still has to pass SkyTimber's ownership, distance and work checks.
- Pickup requests can use the other HIGGS hand if the aimed hand is busy; both unavailable hands still refuse pickup. Added target, control-gate and pickup diagnostics.
- Log actions inspect the right controller, left controller and headset independently. An unrelated object in one hand's aim no longer hides a log targeted by the other hand.
- Physical collision owners are resolved even if Skyrim supplies no native activation reference for that controller.
- Prompt selection checks both HIGGS-held objects, rather than Skyrim's desktop grab state. Holding an unrelated object in one hand no longer hides a log held in the other.
- A held log displays a non-interactive release-grip hint. HIGGS continues to own dropping and throwing; SkyTimber does not consume the grip through a fake desktop Drop action.
- A held log's distant centre cannot by itself suppress its release hint. World/cell checks remain, and normal interactions retain their distance and motion checks.
- Added VR-specific control text in English, Russian and Brazilian Portuguese. The user's SkyPrompt bindings are preserved.

## Installation

Close Skyrim VR. Install this archive as a separate mod **after SkyTimber 0.3.4**, allowing its DLL and translation files to win. Choose the same SkyTimber language as before. Keep the base mod enabled. This hotfix contains no ESP, models, audio, settings INI or other mods' binaries. Disable the hotfix to restore the base DLL and translations. Do not install it into Skyrim SE/AE/GOG.

Requirements remain Skyrim VR 1.4.15, SKSEVR 2.0.12, VR Address Library, HIGGS and the VR-compatible SKSE Menu Framework. For SkyPrompt actions, use **SkyPrompt 2.4.2**, **ImGui Icons** and **ImGui VR Helper**, with their own requirements. The helper must connect successfully for prompts to appear inside the headset. Merely seeing them on the desktop mirror is insufficient. No VR game or headset is available in this development environment.

## Controller setup and test

1. In SkyPrompt's Controls page, select VR and check that the device is enabled. Configure its activation button and **Navigation Modifier**. The inspected SkyPrompt code uses the modifier with the **left stick/trackpad**: up/down selects actions; left/right switches prompt clients. Avoid assigning the same button to activation, navigation and client cycling. SkyTimber does not replace these global bindings.
2. Load a copy of a manual save. Fell a small supported tree and aim each hand at a log, with the other hand pointing at unrelated scenery. Check Push, Lift and collection actions; branch removal additionally needs branches and an axe. A moving log offers Push and Wait until its motion is safe. A long log still requires cutting before pickup/collection.
3. Hold a log with either HIGGS hand, including while the other holds an unrelated item. Confirm that the release hint appears. Drop/throw using normal HIGGS controls. Then test action selection and a hold-to-collect action after release, and verify that resources are not awarded twice.
4. Test quick changes between logs and save/load. Prompts should clear when there is no eligible log and reappear when a valid log is targeted.

If actions are still missing, send **SkyTimber.log**, **SkyPrompt.log** and **sksevr.log** from the same session, plus SkyPrompt / ImGui VR Helper versions and controller type. In SkyTimber.log check `client=...`, `listTheme=true`, `VR interaction target`, `VR prompt gate`, `SkyPrompt timber target`, `SkyPrompt accepted timber action` and `VR log pickup requested`. Target/control diagnostics are rate-limited. In SkyPrompt.log check `ImGui VR Helper connected for prompt rendering.`; `prompts will only appear on the desktop` means the headset rendering dependency did not connect. A missing theme is a separate installation problem. The default Lift action still respects MaximumCarryLength; a long trunk needs shorter cuts. Grip-release remains HIGGS's action.

## Validation and limits

Validation includes a fresh VR CommonLib/plugin build, five standalone CTest suites (compiled VR virtual dispatch, interaction selection/ray bounds/cached cell identity, timber work, runtime policy and VR Address Library fixture), exported SKSE Query, translations and installer checks. The real-header ABI fixture executes the compiled IsDead and GetSaveParentCell dispatches against stub slots; neighbouring slots are canaries. These tests do not execute SKSE Load, render prompts, simulate actual controllers, reproduce a real fast-travel transition or validate HIGGS constraints in Skyrim. Large-tree freeze reports remain a separate unresolved issue. No claim of Wardenwood VR gameplay compatibility is made by this update. See VR-CRASH-2026-10-30.ru.md for the supplied crash-to-symbol analysis.

Sources: [SkyPrompt requirements and VR support](https://www.nexusmods.com/skyrimspecialedition/mods/148703), [SkyPrompt's public implementation](https://github.com/QTR-Modding/SkyPrompt), [HIGGS public API](https://github.com/adamhynek/higgs), [CommonLib's explicit VR virtual dispatch](https://github.com/alandtse/CommonLibSSE-NG/blob/ng/src/RE/T/TESObjectREFR.cpp).

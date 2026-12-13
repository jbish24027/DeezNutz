# SkyTimber 0.3.6.1

Complete installation for Steam/GOG and Skyrim VR, including all updates after 0.3.5. No previous SkyTimber installation or separate hotfix download is required.

## Changes since 0.3.5

- Optional wind felling uses live Skyrim wind, including Dynamic Wind changes. Configure the minimum strength, exposure and cooldown in World events. Thin, notched and charred trees are less resistant. The minimum continuous exposure is five real seconds; thick healthy trees can need longer. Paused/loading time does not accumulate exposure, and cooldown starts after a successful fall. Dynamic Wind is optional.
- Wind discovery includes persistent and sky-cell reference sets. The existing persistent-tree opt-in applies; quest aliases remain protected. The animation's bend direction is captured when the tree breaks and retained during the asynchronous split. Tilted trunks receive rotation perpendicular to their own axis.
- A shared target filter rejects models in standard architecture, furniture, clutter and other non-tree asset directories, even when represented as TREE forms by other mods. Spells originating from Hail.esp no longer count as destructive magic hits in SkyTimber; native hail behavior is unchanged.
- Nordskog 2.0 mixed wood/foliage meshes are supported. Cut trunks, branches and saved stumps no longer interpret vertex animation weights as transparency; texture alpha masks and vertex RGB shading are retained. Saved pieces receive the conversion when restored.
- Maximum splinter length on broken cuts scales with trunk thickness.
- VR includes HIGGS collection improvements and the Show SkyPrompt actions (VR) switch. A collectible short log can be held near the chest/headset and released after the hint, independently of SkyPrompt. Normal resource and length rules still apply.
- Plugin record corrections for Wrye Bash are included.

## Installing or updating

Install this complete FOMOD through your mod manager and choose your game, plugin type, language and optional patches. When updating, close Skyrim, replace the old main installation and disable older separate SkyTimber DLL hotfixes. Keep the ESP/ESL type already used by your save and preserve custom INI settings. The co-save format and plugin record FormIDs are unchanged from 0.3.5. Wind felling starts disabled in a new installation.

Dependencies and runtime choices are unchanged: matching SKSE and Address Library plus Precision and SKSE Menu Framework for Steam/GOG; Skyrim VR 1.4.15, SKSEVR, VR Address Library, HIGGS and a VR-compatible SKSE Menu Framework for VR. SkyPrompt, Woodcutting Tweaks and the separately selected compatibility patches are optional. VR SkyPrompt rendering also needs its VR UI dependencies. No third-party dependency DLLs are bundled.

## Validation and current limits

Wind felling was confirmed by the user on Steam 1.6.1170 using 0.3.5.9. The 0.3.6 baseline passed 21 Steam/GOG and 24 VR standalone suites. The additional prop/weather guard passed the updated WorldImpacts suite and exported SKSE compatibility checks for both binaries. This package validates every installer selection and .NET/Vortex XML handling. These checks do not constitute native testing of every supported runtime or a local headset test.

The exact reported Hail/market-stall interaction has not been reproduced; the added guard is preventive. A custom tree stored in a non-tree asset directory may need a targeted compatibility rule. The update does not automatically undo existing cuts or reconstruct already-damaged props. For that incident, test from a save made before the damage.

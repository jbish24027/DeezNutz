# SkyTimber 0.3.6

This complete release includes the fixes published after 0.3.5. Separate 0.3.5 hotfix downloads are no longer needed.

## Wind felling

Enable **Wind can break trees** in SkyTimber's World events settings. It uses live Skyrim wind, including changes made by Dynamic Wind. Dynamic Wind is optional. Configure the minimum wind strength, storm exposure and cooldown. Five real seconds is the minimum continuous exposure; thick healthy trees can need longer. Thin trees, existing axe damage and charring reduce resistance. The cooldown starts only after a successful fall. Paused menus and loading do not accumulate exposure.

Wind searches nearby loaded exterior trees, including references stored in the worldspace's persistent and sky cells. The existing **Allow persistent trees** setting applies; quest aliases remain protected. Shrubs, ivy, vines and recently rejected meshes are excluded. The tree animation direction is captured at the breaking point and retained during the asynchronous split, so a later wind change does not redirect that fall. Tilted trees receive rotation perpendicular to their trunk axis.

## Geometry and VR fixes

Nordskog 2.0 mixed wood/foliage meshes can be cut. Generated static pieces no longer interpret vertex animation weights as transparency; bark shading and the foliage texture's alpha mask are retained. Existing saved pieces and stumps receive the material conversion when restored. Maximum splinter length on broken cuts scales with trunk thickness.

VR includes the HIGGS collection improvements and **Show SkyPrompt actions (VR)**. Disable that setting to hide SkyTimber's SkyPrompt list while retaining HIGGS chest/headset collection. Hold a collectible short log near your chest/headset, wait for the prompt and release both grips. Collection still uses normal length, burning-state and resource accounting rules. Wrye Bash plugin record corrections are included.

## Updating and requirements

Close Skyrim and replace the previous main mod with this full FOMOD. Disable/remove separate old SkyTimber hotfix overlays so an older DLL cannot override 0.3.6. Select the same ESP or ESL option already used by your save and retain your custom INI settings. New installations keep wind felling disabled until enabled in the menu. The co-save format and record FormIDs are unchanged from 0.3.5.

Steam/GOG: matching SKSE64 and Address Library, Precision and SKSE Menu Framework with their dependencies. Supported runtime selections remain Steam 1.5.97, 1.6.640, 1.6.1170, 1.7.99, 1.7.104 and GOG 1.6.1179. VR: Skyrim VR 1.4.15, SKSEVR 2.0.12, VR Address Library, HIGGS and a VR-compatible SKSE Menu Framework; PLANCK is recommended. SkyPrompt is optional; its VR display also needs its VR UI dependencies. Woodcutting Tweaks and the independent optional patches are optional. No dependency DLLs are bundled.

## Validation

The user confirmed wind felling works on the Steam 1.6.1170 installation using 0.3.5.9. Version 0.3.6 promotes that exact gameplay code with version metadata changes only. Release validation runs the registered standalone tests, exported SKSE compatibility queries, translation checks and all installer selections, including .NET/Vortex XML validation. This does not constitute native testing of every supported runtime. VR is built and tested offline; no headset was used locally.

# SkyTimber 0.2.27 — shared Steam/GOG DLL (experimental)

Choose Steam/GOG for Steam 1.5.97, 1.6.640, 1.6.1170, 1.7.99, 1.7.104,
or GOG 1.6.1179. All six use the same SkyTimber.dll, built with CommonLib 14.0.1
and both SE/AE runtime selection enabled. Choose VR only for Skyrim VR 1.4.15;
it retains its separate HIGGS backend and the VR MenuFix.

Matching SKSE, Address Library, Precision, SKSE Menu Framework and compatible
dependency DLLs are still required for each game version. One SkyTimber DLL
does not make other mods' DLLs universal. The minimum matching SKSE versions
are 2.0.20 (1.5.97), 2.2.3 (1.6.640), 2.2.6 (1.6.1170/GOG 1.6.1179),
2.3.0 (1.7.99) and 2.3.1 (1.7.104). The flat DLL rejects VR, unsupported game
versions, and obsolete SKSE versions before installing hooks.

English, Portuguese (Brazil) and Russian are available. Existing optional
patch selection and cleanup/respawn timers are unchanged. 0 disables the
corresponding timer. Woodcutting Tweaks is optional; without it collecting
suitable pieces gives firewood directly.

The game assets, ESP, settings, sounds, translations and co-save format stay
at 0.2.27. Vortex-compatible XML declarations are included. Install with the
game closed, keep one SkyTimber copy and back up the matching ESS/SKSE pair.

This unified DLL is experimental and has NOT been tested in Skyrim. Offline
checks cover binary Query/SKSE gates, menu state, SE/AE dispatch, reader formats
1/2/5 and versioned offset selection. Synthetic 640/104 fixtures do not verify
real engine addresses. Keep version-specific packages as testing fallbacks.

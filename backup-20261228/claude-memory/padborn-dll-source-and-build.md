---
name: padborn-dll-source-and-build
description: "Padborn.dll (Authoria - Padborn, Nexus 99978) source is NOT lost - the shipped Authoria Padborn.zip carries it under Source\; now extracted to _tools\padborn\Source with CommonLibSSE-NG junctioned from D:\Mods\Code; build.cmd + install.py + repack.py; 2.1.0 adds the first-person block (Camera.cpp)"
metadata:
  type: project
  modified: 2026-09-08
---

**Where the source is:** `C:\1. AUTHORIA\_tools\padborn\Source` (CMakeLists.txt, vcpkg.json, src\*.cpp).
It was recovered 2026-09-08 from `D:\1. MOD STUFF\1. SKYRIM FILES\authoria own mods and patches\Authoria
Padborn.zip`, whose `Source\` folder ships the DLL's code (the FOMOD does not install it). `D:\Mods\Code`
had been wiped AGAIN (second time, see [[racemenu-sex-disabler-never-runs]]) - check the shipped archive
before declaring any Authoria DLL source lost. The zip entry names use backslashes: `unzip` patterns miss
them; use Python zipfile and normalise `\` to `/`.

**Build (works 2026-09-08):** `_tools\padborn\build.cmd` -> log `D:\Mods\Code\padborn-build.log`.
CommonLibVR branch `ng` (7.4.0) at `D:\Mods\Code\CommonLibVR`, junctioned as `Source\extern\CommonLibSSE-NG`;
vcpkg at `D:\Mods\Code\vcpkg`, baseline `ee12231b...` (CommonLibVR's own; deps directxmath/directxtk/fmt/
nlohmann-json/rapidcsv/simpleini/spdlog/toml11/xbyak + imgui[dx11,win32] + detours). VS 17 2022 generator,
`x64-windows-static-md`, `COMMONLIB_ENABLE_IPO=OFF` (LTCG crashes cl.exe). Output
`D:\Mods\Code\padborn-build\Release\Padborn.dll` + `.pdb`. `install.py` copies into the mod + bumps
meta.ini; `repack.py` rebuilds the zip (keeps 3.0.0 beside it). Recipe in `_tools\padborn\BUILD.md`.

**2.1.0 = the first-person block** (`src\Camera.cpp`, config `"camera"` in Padborn.json, default ON):
Detours no-op on `PlayerCamera::ForceFirstPerson` (49858/50790), Detours redirect in `TESCamera::SetState`
(32290/33026) FirstPersonState -> ThirdPersonState, vfunc swallow of `TogglePOVHandler::ProcessButton`
(VTABLE idx 4), per-frame watchdog in `PlayerCamera::Update` (VTABLE idx 2). `allowManualToggle` lets
keyboard F through. Why engine-level: 81 loose .pex on the list call `Game.ForceFirstPerson()` (Immersive
Interactions, EAS, Campfire, OStim, Alternate Perspective, FPI...) - per-script patching is hopeless.

**2026-09-13: D:\Mods is GONE ENTIRELY (third wipe)** - CommonLibVR, vcpkg and padborn-build all missing; the Source junction dangles. Still present: git, CMake, VS 2022 BuildTools, vcpkg binary cache in %LOCALAPPDATA%cpkgrchives (41 files, 59 MB). Found while the user reported scroll-wheel zoom can no longer enter first person: layer 1 (ForceFirstPerson no-op) catches the zoom-in - Padborn.log showed 20 'ForceFirstPerson blocked' in bursts. allowManualToggle cannot fix it (only covers the Toggle POV handler). Options put to the user: rebuild with a zoom-in exception, or config blockFirstPerson=false.

**2026-09-13 zoom-in exception (Padborn.dll 2.2.0 / package 3.2.0) - user chose REBUILD over config-off.** Toolchain re-cloned: CommonLibVR ng HEAD is now 8.0.0 (was 7.4.0), shallow + openvr submodule; vcpkg full clone (baseline ee12231b present); bootstrap-vcpkg.bat must run from PowerShell (cmd //c from Bash fails). Design: BSTEventSink<InputEvent*> at kInputLoaded stamps mouse wheel up (idCode 8) or the Zoom In user event; layers 1-2 let a first-person request through within 750 ms (logged 'camera: zoom-in to first person allowed'); flag g_playerZoomedIn keeps the watchdog off until the camera leaves first person. Json key camera.allowZoomIn (default true). Source backup _tools/padborn/_bak-src-2.1.0 (outside Source so repack skips it); patch script is re-runnable-safe (asserts single matches). Also bumped: Padborn.json (+ .bak-zoomin-20260913), README (+ .bak-3.1.0), fomod/info.xml 3.2.0, install.py (2.2.0 banner + zoom-in check, meta 3.1.0->3.2.0), repack.py (keeps 3.1.0 zip; binary/text controlmap asserts accept already-fixed archive). Bash heredocs with apostrophes inside long python can fail to parse - write patch scripts with Write instead. Build OK 07:04 against CommonLibVR 8.0.0 (no source changes needed for 8.0.0). Installed (DLL backup Padborn.dll.bak-2.1.0-20260913, meta 3.2.0); archive repacked as 3.2.0 (3.1.0 kept; repack.py now REPLACES Padborn.pdb when the old archive has it instead of adding a duplicate). Verified: DLL strings present, zip 84 entries no duplicates, DLL == build. IN-GAME TEST PENDING: after launch read Padborn.log for 'zoom-in watcher registered' and 'zoom-in to first person allowed'; if scroll still fails, the zoom may reach first person outside the 750 ms window or the wheel may not arrive as a ButtonEvent - check the log counters first.

**Why:** the user's ruling 2026-09-08 "I WANT PADBORN AND NO FIRST PERSON SWITCH" after the R3 lock-on
flip ([[tdm-target-lock-pov-trap]]). Padborn is the home for controller/camera behaviour on this list.
**How to apply:** any Padborn change = edit `_tools\padborn\Source`, run build.cmd, install.py, repack.py,
and bump README/info.xml versions (3.1.0 now). Padborn.dll version string is separate (2.1.0).

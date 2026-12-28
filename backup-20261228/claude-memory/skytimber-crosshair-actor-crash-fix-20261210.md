---
name: skytimber-crosshair-actor-crash-fix-20261210
description: "SkyTimber crashes when an NPC is under the crosshair (game fn 26003 from WorkTarget); patched DLL installed 12-10, proven 5/5; any SkyTimber update overwrites it"
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-10T19:38:45.680Z
---

**Crash:** `SkyrimSE.exe+0E82760` (also +0E82724, +0E8C256, +0E82440) inside game fn 26003 (FindCollidableRef), called from `SkyTimber.dll` `WorkTarget()` via `timber::prompts::Tick`. WorkTarget casts the crosshair pick's `targetCollider->referencedObject` to `hkpWorldObject`. With an actor under the crosshair the collider is a character controller, so the cast reads garbage. Every crash log had `(Character*) "Gore"` on the stack. Seen on Save17 (party in Sleeping Giant Inn, Gore in front of the player) 6 of 9 runs on 0.3.6 and 2 of 4 on stock 0.4.2.

**Fix (12-10, proven 5 of 5 clean where the same 5 routes all crashed):** in `Plugin.cpp` (WorkTarget, and a second same-pattern site ~line 1707) only trust the collider when the reference is not an Actor and `targetCollider->AsBhkRigidBody() != nullptr`. Installed DLL in `mods\SkyTimber\SKSE\Plugins\SkyTimber.dll` is my build of the author's 0.4.2 source.

- Source + build: `C:\stb\src` (author's source zip), build with `C:\stb\ninja.bat` (Ninja; the Visual Studio generator crashes CL.exe on this machine). Map file `C:\stb\n\SkyTimber-Release.map`.
- Patched files copied to `D:\1. MOD STUFF\authoria-repo\mods\SkyTimber-crash-guard\` (not committed).
- Backups: stock 0.4.2 DLL `_tools\game-test-driver\backups\SkyTimber-0.4.2-stock.dll`; old 0.3.6 mod folder `_tools\game-test-driver\backups\SkyTimber-0.3.6-20261210`.
- SEH `__try/__except` around the call does NOT help: the crash logger catches the first-chance exception (5 of 5 still crashed).

**How to apply:** if SkyTimber is updated, the patched DLL is replaced; rerun `partywalk` on Save17 and reapply the two-line fix if it crashes. Worth reporting to the SkyTimber author (user posts, not me). Related: [[unattended-game-test-runs]], [[cpp-toolchain-available]].

**12-11 FIX 2 (current installed DLL, 2,855,936 bytes):** fix 1's `AsBhkRigidBody()` virtual call on `pick->targetCollider` crashed once in 13 regression routes (tour4, `coc HelgenKeep01` from Bleak Falls Barrow: RIP=0 null call at `TargetTree+0x144` from `PublishMenuState`, stale collider from the previous cell, LoadingMenu on stack). Replaced in both sites by `AuthoriaIsRigidBody()` = compare the object's vtable address to `RE::VTABLE_bhkRigidBody[0]` / `VTABLE_bhkRigidBodyT[0]`, no virtual call. Proven: tour4 x3 + partywalk + events1 + partywalk2 all clean (chain `results\day-20261211-O-fix2.txt`). Fix 1 DLL kept at `_tools\game-test-driver\backups\SkyTimber-0.4.2-authoria-fix1-20261210.dll`. Lesson: never make a virtual call on a possibly stale game pointer; check the vtable address instead.

---
name: cpp-toolchain-available
description: "This machine CAN build SKSE plugins - MSVC Build Tools 2022 lives under Program Files (x86), not Program Files"
metadata:
  type: reference
---

Checking `C:\Program Files\Microsoft Visual Studio` finds nothing and reads as "no compiler".
The install is in the **x86** path:

- `C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools` (vswhere confirms)
- MSVC toolset **14.44.35207**, `cl.exe` at `VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64\cl.exe`
- Windows SDK **10.0.26100.0** (`C:\Program Files (x86)\Windows Kits\10`)
- ninja ships with BuildTools: `Common7\IDE\CommonExtensions\Microsoft\CMake\Ninja\ninja.exe`
- cmake 4.3.1 on PATH, git + python 3.12 on PATH

vcpkg's **binary + download cache survives** at `C:\Users\User\AppData\Local\vcpkg`
(archives/ + downloads/, populated 2026-07-24) even though the vcpkg root itself is gone.
It already holds the whole CommonLibSSE-NG dependency set (spdlog 1.17, fmt 12.1, xbyak 7.28,
CLibUtil, magic_enum, nlohmann-json, Detours, DirectXMath/TK/Tex, rapidcsv, catch2), so a
rebuild reuses it instead of recompiling from scratch.

**Why:** a wrong "there is no compiler" call turned a fixable DLL into an unfixable one for a
whole session. Check BOTH Program Files paths, and check `vswhere.exe` at
`C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe`.
**How to apply:** any "the source is gone / it can't be rebuilt" conclusion about a custom SKSE
DLL is wrong on this machine. See [[racemenu-sex-disabler-never-runs]].

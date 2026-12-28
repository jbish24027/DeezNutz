---
name: synthesis-temp-build-missing-createdump
description: "Requiem-Experience 'runtimepack ... createdump.exe was not found' = .exe vanished from Synthesis's cached Temp build; copy it back from NuGet cache"
metadata:
  node_type: memory
  type: project
  originSessionId: 49a409b3-eea2-4a75-9bd1-f05aac537382
  modified: 2026-10-21T15:52:23.557Z
---

2026-10-21: Requiem-Experience errored in 0.1s with "assembly specified in the
application dependencies manifest (Requiem-Experience.deps.json) was not found:
runtimepack.Microsoft.NETCore.App.Runtime.win-x64 5.0.17, path createdump.exe".

Cause: Synthesis reuses a cached self-contained build under
`%TEMP%\Synthesis\<id>\Git\<id>\Runner\Requiem-Experience\bin\Release\net5.0-windows7.0\win-x64`
(built 10-13). Every file was present except createdump.exe — something (not Defender;
its history was clean) removed .exe files from Temp. All other deps were intact.

Fix applied: copied `%USERPROFILE%\.nuget\packages\microsoft.netcore.app.runtime.win-x64\5.0.17\runtimes\win-x64\native\createdump.exe`
into that folder. `dotnet Requiem-Experience.dll --help` then reached the patcher's own
argument parser (runtime loads). If it recurs, repeat the copy, or delete that bin/obj
so Synthesis rebuilds. See [[synthesis-0366-net10-and-pin-semantics]].

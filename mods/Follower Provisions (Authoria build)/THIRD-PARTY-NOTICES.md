# Third-party notices - Follower Provisions

Follower Provisions is GPL-3.0-or-later (LICENSE-GPL-3.0.txt). FollowerProvisions.dll is built from these components:

- CommonLibSSE-NG (statically linked): https://github.com/CharmedBaryon/CommonLibSSE-NG - GPL-3.0-or-later WITH its Modding
  Exception and GPL-3.0 Linking Exception.
- SKSE Menu Framework header: from https://github.com/Thiago099/SKSE-Menu-Framework-3-Example (MIT, Copyright (c) 2024 Thiago
  Kaique). The framework itself (MIT, Copyright (c) 2024 Ege Yilmaz) is a runtime requirement, not bundled. The header declares
  the Dear ImGui API (MIT, Copyright (c) 2014-2024 Omar Cornut); no ImGui code is bundled.
- nlohmann/json (MIT, Copyright (c) 2013-2024 Niels Lohmann) - reads and writes FollowerProvisions.json.

Credit, nothing copied:
- SunHelm - Individual Follower Needs (Nexus 192664): this mod is an add-on for it and reads its settings file
  (SunHelmFollowerNeeds.json) to share its excluded-follower list.
- SunHelm Survival by Sevrin Ash - the survival system both mods build on.


Authoria build 1.0.3-authoria: compiled against alandtse/CommonLibVR branch ng (commit dec1be18b188, same GPL-3.0-or-later license with exceptions), not the CharmedBaryon checkout named above.

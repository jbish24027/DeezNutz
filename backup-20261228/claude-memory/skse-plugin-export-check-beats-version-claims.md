---
name: skse-plugin-export-check-beats-version-claims
description: "PROVEN 2026-09-24: a mod page's 'requires framework vX+' is testable offline - resolve the plugin DLL's referenced export names against the installed framework DLL's export table (Animated Bound Weapons: 32 of 32 SKSE Menu Framework exports exist in 3.8, page said 3.17+, so no framework update)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-24T21:55:42.442Z
---

Animated Bound Weapons 1.3.1 (192288) states "SKSE Menu Framework 3.17 or later"; installed is 3.8 and
19 enabled SKSE plugins hang off it, 3.15+ also pulls in a new dependency (ImGui Icons) and 3.17
changes font handling. Before updating a shared framework for one consumer: parse the framework DLL's
export table (PE export directory, python struct) and scan the consumer DLL for those names. ABW
references 32 exports (`AddSectionItem` + 31 `ig*` ImGui functions) and every one exists in 3.8; its
translation loading is SKSE's own `Translation::Translate`, not the framework's. Installed on 3.8; the
framework update (3.18 = file 806684) stays the lever only if the menu page never appears.

**Why:** a version gate on a page is often the author's build environment, not an ABI need; blindly
updating a framework shared by 19 mods is the bigger risk.

**How to apply:** for any "needs X vN+" claim, check imports/GetProcAddress names against the installed
export table first; only update the framework when a name is genuinely missing. Note the runtime is
still unverified until the first launch (the check proves loadability, not behaviour).

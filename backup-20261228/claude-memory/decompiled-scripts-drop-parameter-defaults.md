---
name: decompiled-scripts-drop-parameter-defaults
description: "houseCARL decompiles lose parameter defaults (= None / literals); recompiling fails with 'argument X is not specified and has no default value' when the script's own callers omit it - restore the default on the DECLARATION, never pad the call sites"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3b59e6a4-bd33-4c0c-a564-71a6d4a8af30
  modified: 2026-09-05T10:09:32.664Z
---

A `.pex` carries no parameter defaults. When a function was declared `actor TenderActor = None` and a caller in the
same script omits the argument, the decompile shows the declaration WITHOUT the default and the call with one
argument short. The CK compiler then refuses: `argument tenderactor is not specified and has no default value`, plus a
follow-on `type mismatch` on the assignment. Hit 2026-09-05 re-porting the Rovan's Market Stall 1.3.1 inventory
script (`CalculateRetailPrice(form, actor)` called with one argument from `GetItemValue` and the stock scan), and it
blocked all three compiles because the controller and the bag effect import that script.

**Why:** the compiler bakes the default at every call site, so the bytecode is identical whether the default lives on
the declaration or the caller passes it. Restoring the declaration is the zero-risk fix and keeps the author's call
sites untouched.

**How to apply:** on a decompiled-then-recompiled script, expect this error class first. Add `= None` (or the baked
literal) back on the declaration, note it in the ledger and leave the archived decompile untouched. Keep the compile
import order as: the patch's own `Source\Scripts` first, then the decompiled folder, then SKSE `Scripts\Source`, so the
patched copy of a script wins over its untouched decompile. Related: [[rovan-market-stall-install]],
[[compact-plugin-renumbers-by-type-group]].

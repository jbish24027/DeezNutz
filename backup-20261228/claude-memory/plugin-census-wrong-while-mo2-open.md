---
name: plugin-census-wrong-while-mo2-open
description: Never quote a plugin slot count taken while MO2 is open; diff against the .bak files instead
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c9eb9fab-2e2b-4e07-8e13-1980300e47d1
  modified: 2026-08-18T23:09:18.203Z
---

`_tools\mod-install-helpers\plugin_census.py` resolves winners from `modlist.txt`, so a reading taken
while MO2 is **running** reflects whatever MO2 last flushed, plus any change the user is mid-way
through. On 2026-08-18 I quoted **253/254 full slots** from such a reading and told the user Ninirim
would consume their last slot — that framed a real install decision. The settled figure was
**237/254**, 17 free. The 21-plugin swing was the reverted ESL sweep described in
[[ask-before-batch-load-order-writes]], not a tool bug.

**Why:** a wrong slot count changes what the user chooses to install, and two totals taken at
different moments can hide compensating changes — here +1 full and 4 new light plugins presented as
"+5 full".

**How to apply:** close MO2 before quoting any slot count. Then prefer an apples-to-apples **diff**
rather than two absolute totals: run the census logic once against the `.bak-*` copies of
`modlist.txt` / `plugins.txt` and once against current, and report the delta plus which plugins
changed classification. That surfaces the real cause instead of a misleading net number.

---
name: kaidan-sos-patch-restored
description: Kaidan SOS patch textures were silently broken (body diffuse in genital slot) and restored 2026-08-09 from the Downloads 7z; backup of the broken state kept
metadata: 
  node_type: memory
  type: project
  originSessionId: 53cc5e6b-e7fe-4f90-8ca7-dc3262c76b58
  modified: 2026-08-09T10:53:59.329Z
---

`mods/Authoria - Kaidan SOS Patch` (houseCARL-generated Jul 25, esp edited Jul 27) was found
broken on 2026-08-09: on 2026-07-27 ~13:28-14:30 someone saved Kaidan's full BODY diffuse
(Bits & Pieces skin, blue tattoos, watermark) over `malegenitals_kaidan_1.dds`, while `_msn`/`_s`
stayed genital-layout (spec re-encoded slightly brighter, avg 5.9 vs 2.0). Result in game:
Kaidan's SOS mesh sampled body pixels — garbled genitals. ESP and `_sk` were never wrong.

User's `Downloads/Authoria - Kaidan SOS Patch.7z` (packed Jul 27 morning, downloaded Aug 7) held
the last coherent set; "add" on 2026-08-09 was executed as a restore: 3 texture files copied back,
hash-verified against the archive. No profile files touched — the mod was already enabled in all
four (modlist/plugins/loadorder/plugingroups, group "Authoria - Late Custom Patches"). No other
mod or overwrite provides `malegenitals_kaidan_*` files.

Pre-restore state preserved at `_backups/2026-08-09 - Kaidan SOS genital diffuse rollback/`
(with README) — if the user ever says a deliberate gloss tweak went missing, it's there.

**Why:** another confirmation of [[fomod-install-diff-check]] — same byte sizes, same names,
totally different content; only a hash/visual diff caught it. Texture slots can hold the wrong
KIND of texture (body vs genital UV layout) and nothing errors until it renders in game.
**How to apply:** when a "reinstall/add" targets an already-installed mod, hash-diff first and
eyeball any differing DDS before assuming update direction; newer mtime does not mean better.

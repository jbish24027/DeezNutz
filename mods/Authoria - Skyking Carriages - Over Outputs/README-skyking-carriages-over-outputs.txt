Authoria - Skyking Carriages - Over Outputs (rebuilt 2026-10-17 from the SC Horses carriage patch; first built 2026-10-12)

Sits where Authoria - Carriage PBR Wood Fix sat: directly above the PG outputs, enabled in every profile.
Why: both PG outputs ship copies of every carriage mesh, so Skyking Carriages placed anywhere lower never shows.

1. Animated Carriage meshes: the 24 carriages from "Animated Carriage - SC Horses Patch" (carriage01, carriage02,
   carriageb01, carriageb02, each plain, _shadow, _Appa, _Black, _Gray and _Palomino; the coloured ones are what the
   SC patch's carriage activators point at), plus CartA/CartB/CartATEST from "Animated Carriage" 1.2.1.
   Every shape on the vanilla prisoner-carriage atlas, Markarth wood, farmhouse wood wall or Riften canal planks
   now carries a byte copy of the matching Skyking material from Skyking's prisonercarriage01.nif
   (EnvMap/complex-material shader + textures\skyking\carriage\* d/n/m). Target name string and vertex-colour bit kept.
   Everything else, including the SC horse and harness shapes, is byte-identical to the SC patch.
   Wheels keep their own animated geometry (Skyking's high-poly wheels are not grafted).
   The cart-horse meshes (clutter\vicn\cart\horse\) are not in this folder: the SC patch provides them.
   Until 2026-10-17 part 1 was built from "Animated Carriage - Witcher Horses" (now disabled); that build is backed up
   in _backups\2026-10-17 - sc horses switch - skyking.
2. Skyking Carriages 1.2 parallax meshes + the Skyking Embers XD patch burnt cart, verbatim, also at the PG duplicate paths.

If the carriage horses change again (new horse mod meshes): rebuild part 1 from the new meshes.
Scripts: _tools\carriages\skyking_ac_sc.py (this SC Horses build) and skyking_ac.py (the old Witcher build), nifrw toolkit.

3. Added 2026-10-18: the 22 Snazzy Diverse Carriages carts (GM_cartfurnstatic01A-D, plain / _Covered01 / _Covered01_Snow /
   _Covered02 / _Misc / _CC), built from "Snazzy Diverse Carriages - JS Knapsacks Patch", also at the 8 PG duplicate paths.
   Why: Snazzy swaps the stable carts (Whiterun etc.) for these; they kept hold woods + Snazzy's old carriage atlas, and the PG
   output turned that wood into env-mapped complex material = bleached white wood next to PBR clutter (user screenshot 10-18).
   Cart body (Carriage01:0-3, :2.001, seat wood + irons, wheel, nails, leather, Object01:4) = byte copy of the Skyking
   materials as in part 1. SMIM metalwork/hooks/rings, seat cushions, canopy hoops, sign/lamp posts and all clutter untouched.
   Script: _tools\carriages\snazzy_skyking.py (dry run by default, --out <dir> to write).

4. 2026-10-22 shine off (user screenshot: the Pelagia/Whiterun prisoner cart read bleached white-grey;
   user: "fix the carriage wood (remove the shine, keep the Skyking wood)"). The Skyking wood material is an
   EnvironmentMap shader, and Community Shaders' dynamic cubemaps wash it out. Every shape whose diffuse is
   textures\skyking\carriage\* (or farmhouse woodwall01) now has a Default shader: 753 shader blocks in all 70 meshes.
   Textures and every other byte unchanged; metal/lantern/weapon/eye shine kept.
   Script: _tools\carriages\shine_off.py. Backup: _backups6-10-22 - carriage shine off\meshes.
   RE-RUN shine_off.py after any rebuild of parts 1-3 (skyking_ac_sc.py / snazzy_skyking.py write the shiny material).

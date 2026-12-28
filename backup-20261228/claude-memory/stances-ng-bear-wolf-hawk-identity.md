---
name: stances-ng-bear-wolf-hawk-identity
description: "Authoria's Bear/Wolf/Hawk are Stances NG's High/Mid/Low - Bear is HIGH (slow, heavy), Hawk is LOW (fast). The animal names invert the intuitive ordering, so any 'low/mid/high -> bear/wolf/hawk' pairing is backwards."
metadata: 
  node_type: memory
  type: project
  originSessionId: 1129ae27-b9cc-4f65-80de-79a17b5ec024
  modified: 2026-09-09T19:24:13.431Z
---

**Bear = HIGH stance. Wolf = MID. Hawk = LOW.** Proven from `StancesNG.esp`'s own MGEF
EditorIDs, which name the stance and the animal separately:

| Magic effect | EditorID | Name |
|---|---|---|
| `000803` | `APO_HighStanceEffect` | Aspect of the Bear |
| `000805` | `APO_MidStanceEffect` | Aspect of the Wolf |
| `000806` | `APO_LowStanceEffect` | Aspect of the Hawk |

The OAR submod folders key off those effect FormIDs, so `Greatsword - Bear` is literally
the High-stance greatsword folder.

**Why this trips people up.** "Low, mid, high" and "bear, wolf, hawk" are natural to pair
in written order, which gives low->bear and high->hawk. That is backwards. Bear is the
SLOW heavy stance and Hawk is the FAST one, so pairing by order puts fast animations on
the slow stance and vice versa. Confirmed against Nolvus's published stance effects, which
Authoria shares: High = normal attacks +30%, movement and attack speed -20%; Mid = block
+10%, damage reduction +5%, attack power -10%; Low = attack speed +20%, movement +10%,
attack power -20%.

**Authoria and Nolvus run the same three stances.** Same framework lineage, same animal
naming - Stances NG ships `bear_icon.dds` / `wolf_icon.dds` / `hawk_icon.dds` and Nolvus
ships "Stances - Animal Themed Combat Icons". A Nolvus stance maps 1:1 onto an Authoria
one; only the moveset assignment ever needed deciding.

**Layout.** Three mods, `Authoria - Stances - Bear` / `- Wolf` / `- Hawk`, each with OAR
submods under `...\OpenAnimationReplacer\Stances NG\<Weapon> - <Stance>`. 21 weapon types
per stance, so 63 base folders, plus directional siblings named `<Weapon> - <Stance> - dir*`
that are gated on Keytrace magic effects. Swapping a moveset means replacing the animation
files in one folder - no plugin, no load order change, nothing a save can notice.

**Some folders are BFCO-named, not MCO.** `Polearm - Hawk` was entirely `BFCO_Attack*`
and `Dual Sword - Wolf` carried both sets. A `BFCO_`-named file SHADOWS the `MCO_` one, so
dropping an MCO moveset into such a folder does nothing until the BFCO files are removed.
Most folders are MCO-only and work fine, which is the proof that MCO naming is live here.

**Reading animation length.** The `.txt` sidecars beside the stance `.hkx` files are hkanno
dumps carrying `# duration:`. For sources without sidecars, the duration is readable from
the hkx directly: scan for `int32 type (0-5), float32 duration, int32 transformTracks,
int32 floatTracks` and take the first plausible hit - validated exactly against the
sidecars. Useful for placing a moveset by measured pace instead of by reputation.

Related: [[dynamic-wind-overrides-tree-cnam]] [[never-launch-mo2-or-game]]

**AUTHORIA'S STANCES CHANGE ATTACKS; NOLVUS'S ALSO CHANGE POSTURE.** This is the single
biggest difference and the thing that makes a swap "not look like Nolvus". Nolvus's OAR
Stance MOVEMENT Framework carries **662 submods** and defines four idle poses per weapon
(`Sword Neutral / Low / Mid / High Combat Idle Start`, each with a Non Combat twin), plus
per-stance movement, blocking, equipping and sprint variants. Authoria has no such layer -
a stance only gets a posture of its own if its attack folder happens to contain an idle
(`1hm_idle.hkx` etc.). **So when swapping a moveset in, always carry the pack's idle
across too, or the stance will swing differently but stand identically.**

**Nolvus's real Fantasy roster is readable** from a genuine Awakening v6 modlist on
loadorderlibrary.com (`/lists/nolvus-awakening-v6`): section `6.2.1 ATTACK ANIMATIONS` is
**76 mods**, `6.2.2 MOVEMENT ANIMATIONS` another 39. The page is Cloudflare-gated against
WebFetch (403) but loads fine in the in-app browser; the file contents sit behind a
collapsible - click the `[data-slot=collapsible-trigger]` whose text matches `modlist.txt`,
then read `document.body.innerText`. Nolvus fills each stance from a DIFFERENT pack, which
is why its four stances look nothing alike.

**2026-09-09.** Eleven Fantasy movesets installed across 11 of the 63 folders, placed by
measured duration. Then revised for sword after the user reported it "didn't look
acrobatic": Nolvus ships TWO Witcher packs, and the acrobatic sword look is Witcher's
Combat - Bear got its Geralt (male) variant, Hawk got the Ciri (female) variant including
its **28.25s dynamic flourish idle** (source folder `9000021`), Wolf got The Witcher MCO.
Write-up in `STANCES-NOLVUS-FANTASY-20260909.md`; backups in
`_backups\2026-09-09 - Stances pre-Nolvus-Fantasy` and `...-09-09b - Sword stances pre-Witcher`.
Nolvus's OWN per-stance assignment is still unrecovered - it lives in the installer's
`InstallPackage.xml` behind an authenticated endpoint, and the three framework archives are
empty folder scaffolds with zero animations.

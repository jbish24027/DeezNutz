# AutoCombat (SKSE plugin)

The player automatically finds hostile actors (bandits, etc.) within a configurable radius and fights them.
Built from the SKSE_template_QY template; settings live in **SKSE Menu Framework** > *Auto Combat* > *Settings*.

## How it works
- Every *scan interval* the plugin looks at nearby loaded actors and picks the **nearest valid hostile** within the radius
  (alive, not a teammate, not a guard if "Ignore guards" is on, hostile to the player by the game's own faction rules).
- Optional **faction filter**: only actors in the listed factions are attacked (`Plugin|LocalFormID`, e.g. `Skyrim.esm|0001BCC0`).
  Verify form IDs in xEdit; the menu shows whether each entry resolved.
- It draws the weapon, alerts the target (`Actor.StartCombat`), and then **auto-pilots** the player with simulated
  keyboard/mouse input: it turns the view toward the target (closed-loop mouse movement), holds your *Forward* key
  until in range, and attacks with your *attack* binding. Melee weapons/fists, bows/crossbows and spells/staves each
  get their own approach distance and attack timing. If the player is stuck it hops.
- Control is returned when nothing hostile is left in range, when a target takes longer than the configured time
  (it is then ignored for 30 s), when the player is mounted/sitting/downed, or when you press the **hotkey**
  (default End) / untick *Enabled*.
- If the player turns away from enemies instead of toward them, tick *Invert turning* (the mod also tries to detect
  and flip this by itself).

## Safety
Disabled by default. The auto-pilot adds to your own input rather than replacing it; use the hotkey to stop it at any time.

## Build
Same as the template: set `COMMONLIB_SSE_FOLDER` and `VCPKG_ROOT`, then configure with the `release` CMake preset.
`include/SKSEMenuFramework.h` is the SDK header from SKSE Menu Framework 3.
Install: copy `dist/SKSE` to `Data/SKSE` (the DLL goes in `Data/SKSE/Plugins`). Requires SKSE Menu Framework.

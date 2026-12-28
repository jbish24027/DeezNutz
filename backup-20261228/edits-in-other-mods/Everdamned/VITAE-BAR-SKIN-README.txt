Vitae bar skin swap - 2026-08-27 (Claude)

Everdamned shipped Interface\exported\Widgets\Everdamned\meter.swf as a BYTE-IDENTICAL copy of
SkyUI's stock 2013 generic meter widget (md5 cf037224622a71a93af35b15f8b6366a). That is why the
Vitae bar "looked vanilla" - it was not a custom bar, it was SkyUI's.

Replaced with the reskinned SkyUI meter already shipped (and enabled) by "Vel'dun UI Overhauls -
Patches" at Interface\Exported\Widgets\frostfall\chargemeter.swf (md5 1072adaad4045bb21725c281c51c7ce1).
That file exposes the full SkyUI MeterWidget ActionScript API (initNumbers/initStrings/initCommit/
setPercent/setColor/setColors/setFillDirection/setWidth/setHeight/startFlash/setFlashColor/setAlpha/
fadeTo), a superset of every call Everdamned's scripts and its DLL make - so it is a clean drop-in.
It matches the Frostfall exposure meter (same skin family). It does NOT match the Dragonborn Reskin
TrueHUD health/magicka/stamina bars; those are a different skin family and this build already mixes
the two.

Original stock file kept beside it as meter.swf.bak-stock-skyui-20260827. To revert, copy the .bak
back over meter.swf.

NOTE: an Everdamned update will restore the stock SkyUI art over this file. Re-apply after updating.

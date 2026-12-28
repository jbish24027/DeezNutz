# One command: start a route in its own hidden window so it survives long runs.
#   go.ps1                       -> first route from the AutoTestStart save
#   go.ps1 -Route first-newgame  -> first route on a brand-new game
# Prints the results folder. When DONE.txt appears there, the run is over.
param([string]$Route = 'first', [string]$Profile = 'DEEZ CS NUTZ - AZURITE E11 TEST')
$d = $PSScriptRoot
$routeFile = Join-Path $d "routes\$Route.route.txt"
if (-not (Test-Path $routeFile)) { throw "no such route: $routeFile" }
if (Get-Process SkyrimSE, ModOrganizer -ErrorAction SilentlyContinue) { throw 'MO2 or the game is already running' }
$res = Join-Path $d ("results\{0}-{1}" -f (Get-Date).ToString('yyyyMMdd-HHmm'), $Route)
Start-Process powershell -WindowStyle Hidden -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$d\runroute.ps1`" -Route `"$routeFile`" -ResultsDir `"$res`" -Profile `"$Profile`""
$res

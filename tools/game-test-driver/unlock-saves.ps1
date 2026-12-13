# Removes the read-only lock a test run put on the save files, if a run was cut short.
# Only works while MO2 and the game are closed.
$d = $PSScriptRoot
$saves = 'C:\1. AUTHORIA\profiles\DEEZ CS NUTZ - AZURITE E11 TEST\saves'
$list = Join-Path $d 'saves-locked.txt'
if (-not (Test-Path $list)) { 'nothing is locked'; return }
if (Get-Process SkyrimSE, ModOrganizer -ErrorAction SilentlyContinue) { 'MO2 or the game is open; close them first'; return }
$n = 0
foreach ($name in (Get-Content $list)) { $p = Join-Path $saves $name; if (Test-Path -LiteralPath $p) { (Get-Item -LiteralPath $p).IsReadOnly = $false; $n++ } }
Remove-Item $list -Force
"unlocked $n save files"

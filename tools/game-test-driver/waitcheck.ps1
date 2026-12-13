# Wait (max ~9 min) for a run to finish, then print a short health summary.
param([string]$Res, [int]$MaxSec = 540)
$sw = [Diagnostics.Stopwatch]::StartNew()
while (-not (Test-Path -LiteralPath (Join-Path $Res 'DONE.txt')) -and $sw.Elapsed.TotalSeconds -lt $MaxSec) { [Threading.Thread]::Sleep(10000) }
if (-not (Test-Path -LiteralPath (Join-Path $Res 'DONE.txt'))) { "NOT DONE YET after $([int]$sw.Elapsed.TotalSeconds)s"; return }
"DONE: " + ((Get-Content -LiteralPath (Join-Path $Res 'DONE.txt') -ErrorAction SilentlyContinue) -join ' | ')
$start = (Get-Item -LiteralPath $Res).CreationTime
$docs = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Skyrim Special Edition\SKSE'
"snaps: " + @(Get-ChildItem -LiteralPath $Res -Recurse -Include *.png,*.jpg -ErrorAction SilentlyContinue).Count
$ml = Join-Path $docs 'Magelight.log'
if (Test-Path -LiteralPath $ml) { $ev = @(Select-String -LiteralPath $ml -Pattern 'no frame presented for (\d+)'); "stall events: " + $ev.Count + "  (ms: " + (($ev | ForEach-Object { $_.Matches[0].Groups[1].Value }) -join ', ') + ")" }
$su = Join-Path $docs 'SkyrimUpscaler.log'
if (Test-Path -LiteralPath $su) {
  "LOADHANG lines: " + @(Select-String -LiteralPath $su -Pattern 'LOADHANG').Count
  Select-String -LiteralPath $su -Pattern 'SU_PROFILE_MODE' | Select-Object -Last 1 | ForEach-Object { $_.Line.Substring(0, [Math]::Min(260, $_.Line.Length)) }
}
$cr = @(Get-ChildItem -LiteralPath $docs -Filter 'crash-*.log' -ErrorAction SilentlyContinue | Where-Object LastWriteTime -gt $start)
"new crash logs: " + $cr.Count
foreach ($c in $cr) { $c.Name; Get-Content -LiteralPath $c.FullName -TotalCount 6 | Select-Object -Skip 2 }
$st = Join-Path $docs 'SkyTimber.log'
if (Test-Path -LiteralPath $st) { "skytimber log lines: " + @(Get-Content -LiteralPath $st).Count }
"gpu faults (nvlddmkm) since start: " + @(Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='nvlddmkm'; StartTime=$start} -ErrorAction SilentlyContinue).Count
"bugchecks since start: " + @(Get-WinEvent -FilterHashtable @{LogName='System'; Id=1001; StartTime=$start} -ErrorAction SilentlyContinue).Count
"game still running: " + [bool](Get-Process SkyrimSE -ErrorAction SilentlyContinue)
Get-ChildItem -LiteralPath $Res -File | ForEach-Object Name

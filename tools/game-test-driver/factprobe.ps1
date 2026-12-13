# Start the hold route, wait until the game stands at the tower, then list the faction table from memory (read-only attach).
$t = $PSScriptRoot
$r = & "$t\go.ps1" -Route darklight-hold
$sw = [Diagnostics.Stopwatch]::StartNew(); $seen = $false
while ($sw.Elapsed.TotalSeconds -lt 900) {
  [Threading.Thread]::Sleep(5000)
  if ((Test-Path -LiteralPath "$r\run.log") -and (Select-String -LiteralPath "$r\run.log" -Pattern 'snap \d+-dark-0' -Quiet)) { $seen = $true; break }
  if (Test-Path -LiteralPath "$r\DONE.txt") { break }
}
if ($seen) {
  [Threading.Thread]::Sleep(20000)
  $gp = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($gp) {
    $dbg = Start-Process -FilePath 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe' -ArgumentList @('-pv', '-p', $gp.Id, '-cf', "`"$t\factprobe.cdb`"") -RedirectStandardOutput "$r\factions-memory.txt" -WindowStyle Hidden -PassThru
    if (-not $dbg.WaitForExit(170000)) { Stop-Process -Id $dbg.Id -Force -ErrorAction SilentlyContinue; 'probe timed out' }
  }
}
$k = [Diagnostics.Stopwatch]::StartNew()
while (-not (Test-Path -LiteralPath "$r\DONE.txt") -and $k.Elapsed.TotalSeconds -lt 600) { [Threading.Thread]::Sleep(5000) }
if (Get-Process SkyrimSE -ErrorAction SilentlyContinue) { 'game still up after route; closing'; Get-Process SkyrimSE | Stop-Process -Force; [Threading.Thread]::Sleep(8000); & "$t\unlock-saves.ps1" | Out-Null }
"RESULT $r seen=$seen"
if (Test-Path -LiteralPath "$r\DONE.txt") { Get-Content -LiteralPath "$r\DONE.txt" -TotalCount 2 }
if (Test-Path -LiteralPath "$r\factions-memory.txt") { (Get-Content -LiteralPath "$r\factions-memory.txt" | Select-String -Pattern '^(DH|F) ').Count }


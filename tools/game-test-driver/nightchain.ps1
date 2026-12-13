# Runs a list of routes back to back and writes one summary file. Used for unattended overnight testing.
param([string[]]$Routes, [string]$Out = (Join-Path $PSScriptRoot ('results\night-' + (Get-Date -Format 'yyyyMMdd-HHmm') + '.txt')), [int]$MaxSec = 2700)
$t = $PSScriptRoot
$live = Join-Path $env:USERPROFILE 'Documents\My Games\Skyrim Special Edition\Logs\Script\Papyrus.0.log'
foreach ($route in $Routes) {
  # never start on top of a running game
  $k = [Diagnostics.Stopwatch]::StartNew()
  while ((Get-Process SkyrimSE, ModOrganizer, skse64_loader -ErrorAction SilentlyContinue) -and $k.Elapsed.TotalSeconds -lt 180) { [Threading.Thread]::Sleep(3000) }
  if (Get-Process SkyrimSE, ModOrganizer, skse64_loader -ErrorAction SilentlyContinue) {
    Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object CommandLine -match 'runroute' | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Get-Process SkyrimSE, skse64_loader, ModOrganizer -ErrorAction SilentlyContinue | Stop-Process -Force
    [Threading.Thread]::Sleep(8000)
    & "$t\unlock-saves.ps1" | Out-Null
    Add-Content -LiteralPath $Out -Value ("{0}  had to close a leftover game before {1}" -f (Get-Date).ToString('HH:mm:ss'), $route)
  }
  $line = & "$t\oneload.ps1" -Route $route -MaxSec $MaxSec
  Add-Content -LiteralPath $Out -Value $line
  $leaf = ($line -split '\s+')[-1]
  $res = Join-Path "$t\results" $leaf
  if (Test-Path -LiteralPath $res) {
    if ($line -match 'TIMEOUT') {
      Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object CommandLine -match 'runroute' | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
      Get-Process SkyrimSE -ErrorAction SilentlyContinue | Stop-Process -Force
      [Threading.Thread]::Sleep(8000); & "$t\unlock-saves.ps1" | Out-Null
    }
    if (Test-Path -LiteralPath $live) { Copy-Item -LiteralPath $live -Destination (Join-Path $res 'Papyrus.night.log') -Force }
    $last = Get-Content -LiteralPath (Join-Path $res 'run.log') -Tail 1 -ErrorAction SilentlyContinue
    Add-Content -LiteralPath $Out -Value ("    " + $last)
    $pl = Join-Path $res 'Papyrus.night.log'
    if (Test-Path -LiteralPath $pl) {
      $b = Select-String -LiteralPath $pl -Pattern '\[FollowerBanter\]' | Where-Object { $_.Line -notmatch 'slow poll' } | ForEach-Object { '    ' + $_.Line }
      if ($b) { Add-Content -LiteralPath $Out -Value $b }
      $lastp = Get-Content -LiteralPath $pl -Tail 1
      Add-Content -LiteralPath $Out -Value ("    papyrus last line: " + $lastp)
    }
    $cr = Get-ChildItem -LiteralPath $res -Recurse -Filter 'crash-*.log' -ErrorAction SilentlyContinue
    foreach ($c in $cr) { Add-Content -LiteralPath $Out -Value ("    CRASH LOG " + $c.Name + " : " + ((Select-String -LiteralPath $c.FullName -Pattern 'Unhandled exception' | Select-Object -First 1).Line)) }
  }
}
Add-Content -LiteralPath $Out -Value ("{0}  CHAIN DONE" -f (Get-Date).ToString('HH:mm:ss'))

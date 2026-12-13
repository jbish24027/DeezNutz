# Run one route and report OK / FREEZE / CRASH. A frozen game (window not responding for 75 s) is killed and saves unlocked.
param([string]$Route = 'loadonly', [int]$MaxSec = 560)
$t = $PSScriptRoot
$r = & "$t\go.ps1" -Route $Route
$sw = [Diagnostics.Stopwatch]::StartNew(); $bad = 0; $result = 'TIMEOUT'
while ($sw.Elapsed.TotalSeconds -lt $MaxSec) {
  [Threading.Thread]::Sleep(5000)
  if (Test-Path -LiteralPath (Join-Path $r 'DONE.txt')) { $result = (Get-Content -LiteralPath (Join-Path $r 'DONE.txt') -TotalCount 1); break }
  $g = Get-Process SkyrimSE -ErrorAction SilentlyContinue
  if ($g -and -not $g.Responding) { $bad += 5 } else { $bad = 0 }
  if ($bad -ge 75) {
    $result = 'FREEZE'
    Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object CommandLine -match 'runroute' | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    # Evidence first: thread stacks of the hung game and the two logs that record stalls. All read-only on the game.
    try {
      $skse = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Skyrim Special Edition\SKSE'
      foreach ($n in 'Magelight.log', 'SkyrimUpscaler.log', 'NSR.log') { Copy-Item -LiteralPath (Join-Path $skse $n) -Destination (Join-Path $r "freeze-$n") -ErrorAction SilentlyContinue }
      $cdb = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe'
      $gp = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
      if ($gp -and (Test-Path -LiteralPath $cdb)) {
        $dmp = Join-Path $env:TEMP 'authoria-freeze.dmp'; Remove-Item -LiteralPath $dmp -ErrorAction SilentlyContinue
        $dbg = Start-Process -FilePath $cdb -ArgumentList @('-pv', '-p', $gp.Id, '-c', "`"~*kn 40; .dump /m $dmp; q`"") -RedirectStandardOutput (Join-Path $r 'freeze-stacks.txt') -WindowStyle Hidden -PassThru
        if (-not $dbg.WaitForExit(240000)) { Stop-Process -Id $dbg.Id -Force -ErrorAction SilentlyContinue }
        if (Test-Path -LiteralPath $dmp) { Move-Item -LiteralPath $dmp -Destination (Join-Path $r 'freeze.dmp') -Force }
      }
    } catch { "freeze evidence step failed: $_" | Set-Content -LiteralPath (Join-Path $r 'freeze-evidence-error.txt') }
    Get-Process SkyrimSE -ErrorAction SilentlyContinue | Stop-Process -Force
    $k = [Diagnostics.Stopwatch]::StartNew(); while ((Get-Process SkyrimSE, ModOrganizer, skse64_loader -ErrorAction SilentlyContinue) -and $k.Elapsed.TotalSeconds -lt 60) { [Threading.Thread]::Sleep(2000) }
    & "$t\unlock-saves.ps1" | Out-Null
    break
  }
}
$pex = (Get-FileHash -LiteralPath 'C:\1. AUTHORIA\mods\Authoria - Follower Banter\Scripts\FB_Controller.pex' -Algorithm MD5).Hash.Substring(0, 8)
"{0}  {1}  script={2}  {3}" -f (Get-Date).ToString('HH:mm:ss'), $result, $pex, (Split-Path $r -Leaf)

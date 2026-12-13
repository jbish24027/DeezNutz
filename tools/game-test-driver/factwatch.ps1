# Attach a debugger just after the load and watch the two follower factions; the first write to either prints the call stack.
param([string]$Route = 'darklight-hold')
$t = $PSScriptRoot
$r = & "$t\go.ps1" -Route $Route
$sw = [Diagnostics.Stopwatch]::StartNew()
while ($sw.Elapsed.TotalSeconds -lt 900) {
  if (Test-Path -LiteralPath "$r\DONE.txt") { break }
  if ((Test-Path -LiteralPath "$r\run.log") -and (Select-String -LiteralPath "$r\run.log" -Pattern 'in game \(HUD seen\)' -Quiet)) { break }
  [Threading.Thread]::Sleep(1000)
}
$dbg = $null
$gp = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
if ($gp -and -not (Test-Path -LiteralPath "$r\DONE.txt")) {
  $dbg = Start-Process -FilePath 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe' -ArgumentList @('-G', '-p', $gp.Id, '-cf', "`"$t\factwatch.cdb`"") -RedirectStandardOutput "$r\fact-watch.txt" -WindowStyle Hidden -PassThru
  "attached $((Get-Date).ToString('HH:mm:ss'))"
}
$k = [Diagnostics.Stopwatch]::StartNew()
while (-not (Test-Path -LiteralPath "$r\DONE.txt") -and $k.Elapsed.TotalSeconds -lt 700) { [Threading.Thread]::Sleep(5000) }
[Threading.Thread]::Sleep(5000)
if ($dbg -and -not $dbg.HasExited) { Stop-Process -Id $dbg.Id -Force -ErrorAction SilentlyContinue; 'debugger closed by script' }
[Threading.Thread]::Sleep(5000)
if (Get-Process SkyrimSE -ErrorAction SilentlyContinue) { Get-Process SkyrimSE | Stop-Process -Force; [Threading.Thread]::Sleep(8000); 'game closed by script' }
& "$t\unlock-saves.ps1" | Select-Object -Last 1
"RESULT $r"
Get-Content -LiteralPath "$r\run.log" -Tail 3
(Select-String -LiteralPath "$r\fact-watch.txt" -Pattern '^(WATCH|HIT_)' | ForEach-Object Line) | Select-Object -First 20

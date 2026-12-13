# Probe the faction table (read-only attach) at three moments of one run: main menu, just after the load, at the tower.
$t = $PSScriptRoot
$r = & "$t\go.ps1" -Route darklight-prid
$stages = @(@('loaded','in game \(HUD seen\)',5), @('tower','snap \d+-dark-0',25), @('tower-late','snap \d+-dark-0',100))
$sw = [Diagnostics.Stopwatch]::StartNew()
foreach ($s in $stages) {
  while ($sw.Elapsed.TotalSeconds -lt 1100) {
    if (Test-Path -LiteralPath "$r\DONE.txt") { break }
    if ((Test-Path -LiteralPath "$r\run.log") -and (Select-String -LiteralPath "$r\run.log" -Pattern $s[1] -Quiet)) { break }
    [Threading.Thread]::Sleep(2000)
  }
  if (Test-Path -LiteralPath "$r\DONE.txt") { break }
  [Threading.Thread]::Sleep(1000 * $s[2])
  $gp = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($gp) {
    $out = "$r\fact-$($s[0]).txt"
    $dbg = Start-Process -FilePath 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe' -ArgumentList @('-pv', '-p', $gp.Id, '-cf', "`"$t\factprobe2.cdb`"") -RedirectStandardOutput $out -WindowStyle Hidden -PassThru
    if (-not $dbg.WaitForExit(120000)) { Stop-Process -Id $dbg.Id -Force -ErrorAction SilentlyContinue }
    "== $($s[0]) $((Get-Date).ToString('HH:mm:ss'))"; Get-Content -LiteralPath $out | Select-String -Pattern '^(DH|DEAD|PROBE)' | ForEach-Object Line
  }
}
$k = [Diagnostics.Stopwatch]::StartNew()
while (-not (Test-Path -LiteralPath "$r\DONE.txt") -and $k.Elapsed.TotalSeconds -lt 600) { [Threading.Thread]::Sleep(5000) }
if (Get-Process SkyrimSE -ErrorAction SilentlyContinue) { Get-Process SkyrimSE | Stop-Process -Force; [Threading.Thread]::Sleep(8000); & "$t\unlock-saves.ps1" | Out-Null; 'game closed by probe script' }
"RESULT $r"

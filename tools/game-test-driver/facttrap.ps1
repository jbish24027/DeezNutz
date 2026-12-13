# Just after the load, mark the memory page holding CurrentFollowerFaction read-only (from outside the game).
# The first write to it then crashes the game and the crash logger records who did it. Test-only; nothing on disk changes.
param([string]$Route = 'darklight-hold', [int]$Index = 507)
$t = $PSScriptRoot
Add-Type -Namespace W -Name K -MemberDefinition @'
[DllImport("kernel32.dll", SetLastError=true)] public static extern IntPtr OpenProcess(uint a, bool b, int pid);
[DllImport("kernel32.dll", SetLastError=true)] public static extern bool ReadProcessMemory(IntPtr h, IntPtr addr, byte[] buf, IntPtr n, out IntPtr read);
[DllImport("kernel32.dll", SetLastError=true)] public static extern bool VirtualProtectEx(IntPtr h, IntPtr addr, IntPtr size, uint prot, out uint old);
[DllImport("kernel32.dll")] public static extern bool CloseHandle(IntPtr h);
'@
function Read-Ptr($h, [long]$a) { $b = New-Object byte[] 8; $n = [IntPtr]::Zero; if (-not [W.K]::ReadProcessMemory($h, [IntPtr]$a, $b, [IntPtr]8, [ref]$n)) { throw "read failed at $('{0:X}' -f $a)" }; [BitConverter]::ToInt64($b, 0) }
$r = & "$t\go.ps1" -Route $Route
$sw = [Diagnostics.Stopwatch]::StartNew()
while ($sw.Elapsed.TotalSeconds -lt 900) {
  if (Test-Path -LiteralPath "$r\DONE.txt") { break }
  if ((Test-Path -LiteralPath "$r\run.log") -and (Select-String -LiteralPath "$r\run.log" -Pattern 'in game \(HUD seen\)' -Quiet)) { break }
  [Threading.Thread]::Sleep(1000)
}
$gp = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
if ($gp -and -not (Test-Path -LiteralPath "$r\DONE.txt")) {
  $h = [W.K]::OpenProcess(0x0438, $false, $gp.Id)
  $base = $gp.MainModule.BaseAddress.ToInt64()
  $dh = Read-Ptr $h ($base + 0x20F6320); $arr = Read-Ptr $h ($dh + 0x118); $f = Read-Ptr $h ($arr + 8 * $Index)
  $vt = (Read-Ptr $h $f) - $base
  $page = $f -band (-bnot 0xFFF); $old = 0
  $ok = [W.K]::VirtualProtectEx($h, [IntPtr]$page, [IntPtr]0x1000, 0x02, [ref]$old)
  "trap set $((Get-Date).ToString('HH:mm:ss')) form=$('{0:X}' -f $f) vtable=SkyrimSE+$('{0:X}' -f $vt) page=$('{0:X}' -f $page) ok=$ok old=$old" | Tee-Object -FilePath "$r\fact-trap.txt"
  [W.K]::CloseHandle($h) | Out-Null
}
$w = [Diagnostics.Stopwatch]::StartNew()
while ($w.Elapsed.TotalSeconds -lt 400 -and -not (Test-Path -LiteralPath "$r\DONE.txt") -and -not (Select-String -LiteralPath "$r\run.log" -Pattern 'snap \d+-dark-0' -Quiet)) { [Threading.Thread]::Sleep(2000) }
[Threading.Thread]::Sleep(60000)
$gp = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
if ($gp -and -not (Test-Path -LiteralPath "$r\DONE.txt")) {
  $dbg = Start-Process -FilePath 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe' -ArgumentList @('-pv', '-p', $gp.Id, '-cf', "`"$t\factprobe2.cdb`"") -RedirectStandardOutput "$r\fact-late.txt" -WindowStyle Hidden -PassThru
  if (-not $dbg.WaitForExit(120000)) { Stop-Process -Id $dbg.Id -Force -ErrorAction SilentlyContinue }
  '== late probe'; Get-Content -LiteralPath "$r\fact-late.txt" | Select-String -Pattern '^(DH|DEAD|PROBE)' | ForEach-Object Line
}
$k = [Diagnostics.Stopwatch]::StartNew()
while (-not (Test-Path -LiteralPath "$r\DONE.txt") -and $k.Elapsed.TotalSeconds -lt 700) { [Threading.Thread]::Sleep(5000) }
[Threading.Thread]::Sleep(8000)
if (Get-Process SkyrimSE -ErrorAction SilentlyContinue) { Get-Process SkyrimSE | Stop-Process -Force; [Threading.Thread]::Sleep(8000); 'game closed by script' }
& "$t\unlock-saves.ps1" | Select-Object -Last 1
"RESULT $r"
Get-Content -LiteralPath "$r\run.log" -Tail 3
$skse = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Skyrim Special Edition\SKSE'
$c = Get-ChildItem $skse -Filter 'crash-*.log' | Sort-Object LastWriteTime -Descending | Select-Object -First 1
"newest crash log: $($c.Name) $($c.LastWriteTime)"

param([string]$Action = "snap", [string]$Arg = "", [int]$Hold = 60)
$out = Join-Path $PSScriptRoot "shots"
New-Item -ItemType Directory -Force $out | Out-Null
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class GD {
  [StructLayout(LayoutKind.Sequential)] public struct KEYBDINPUT { public ushort wVk; public ushort wScan; public uint dwFlags; public uint time; public IntPtr dwExtraInfo; }
  [StructLayout(LayoutKind.Explicit)] public struct INPUT { [FieldOffset(0)] public uint type; [FieldOffset(8)] public KEYBDINPUT ki; [FieldOffset(8)] public long pad1; [FieldOffset(16)] public long pad2; [FieldOffset(24)] public long pad3; [FieldOffset(32)] public long pad4; }
  [DllImport("user32.dll", SetLastError=true)] public static extern uint SendInput(uint n, INPUT[] inp, int size);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern short VkKeyScan(char c);
  [DllImport("user32.dll")] public static extern uint MapVirtualKey(uint code, uint type);
  public static void Scan(ushort sc, bool up) {
    INPUT[] a = new INPUT[1]; a[0].type = 1; a[0].ki.wScan = sc; a[0].ki.dwFlags = 0x0008u | (up ? 0x0002u : 0u);
    uint r = SendInput(1, a, Marshal.SizeOf(typeof(INPUT)));
    if (r != 1) Console.WriteLine("SendInput FAILED err=" + Marshal.GetLastWin32Error());
  }
}
"@
[GD]::SetProcessDPIAware() | Out-Null

function Snap([string]$name) {
  $bmp = New-Object System.Drawing.Bitmap 3840, 2160
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen(0, 0, 0, 0, $bmp.Size)
  $small = New-Object System.Drawing.Bitmap 1280, 720
  $g2 = [System.Drawing.Graphics]::FromImage($small)
  $g2.InterpolationMode = 'HighQualityBicubic'
  $g2.DrawImage($bmp, 0, 0, 1280, 720)
  $p = Join-Path $out "$name.jpg"
  $small.Save($p, [System.Drawing.Imaging.ImageFormat]::Jpeg)
  $g.Dispose(); $g2.Dispose(); $bmp.Dispose(); $small.Dispose()
  $p
}
function Focus {
  $s = Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1
  if (-not $s) { "NO GAME PROCESS"; return $false }
  if ($s.MainWindowHandle -eq 0) { "NO WINDOW YET"; return $false }
  [GD]::SetForegroundWindow($s.MainWindowHandle) | Out-Null
  Start-Sleep -Milliseconds 400
  $ok = ([GD]::GetForegroundWindow() -eq $s.MainWindowHandle)
  if (-not $ok) { "FOCUS FAILED" }
  return $ok
}
function Tap([int]$sc, [int]$ms = 60) { [GD]::Scan([uint16]$sc, $false); Start-Sleep -Milliseconds $ms; [GD]::Scan([uint16]$sc, $true); Start-Sleep -Milliseconds 60 }
function TypeText([string]$t) {
  foreach ($ch in $t.ToCharArray()) {
    $vk = [GD]::VkKeyScan($ch); $shift = (($vk -shr 8) -band 1) -eq 1
    $sc = [GD]::MapVirtualKey([uint32]($vk -band 0xFF), 0)
    if ($shift) { [GD]::Scan(0x2A, $false); Start-Sleep -Milliseconds 30 }
    Tap $sc 35
    if ($shift) { [GD]::Scan(0x2A, $true); Start-Sleep -Milliseconds 30 }
  }
}
switch ($Action) {
  "snap"    { Snap $Arg }
  "status"  { Get-Process SkyrimSE -ErrorAction SilentlyContinue | ForEach-Object { "pid=$($_.Id) title='$($_.MainWindowTitle)' responding=$($_.Responding) mem=$([int]($_.WorkingSet64/1MB))MB" } }
  "key"     { if (Focus) { Tap ([int]$Arg) $Hold; "sent scan $Arg" } }
  "console" { if (Focus) { Tap 0x29; Start-Sleep -Milliseconds 700; TypeText $Arg; Start-Sleep -Milliseconds 300; Tap 0x1C; Start-Sleep -Milliseconds 500; Tap 0x29; "console: $Arg" } }
  "consolekeep" { if (Focus) { Tap 0x29; Start-Sleep -Milliseconds 700; TypeText $Arg; Start-Sleep -Milliseconds 300; Tap 0x1C; "console (left open): $Arg" } }
}


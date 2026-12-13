# Shared helpers for the unattended game test driver. Dot-source this file.
# Keys go out as SCANCODES through SendInput (the INPUT struct must be 40 bytes on x64).
Add-Type -AssemblyName System.Drawing
if (-not ("GD2" -as [type])) {
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class GD2 {
  [StructLayout(LayoutKind.Sequential)] public struct KEYBDINPUT { public ushort wVk; public ushort wScan; public uint dwFlags; public uint time; public IntPtr dwExtraInfo; }
  [StructLayout(LayoutKind.Sequential)] public struct MOUSEINPUT { public int dx; public int dy; public uint mouseData; public uint dwFlags; public uint time; public IntPtr dwExtraInfo; }
  [StructLayout(LayoutKind.Explicit, Size=40)] public struct INPUT { [FieldOffset(0)] public uint type; [FieldOffset(8)] public KEYBDINPUT ki; [FieldOffset(8)] public MOUSEINPUT mi; }
  [DllImport("user32.dll", SetLastError=true)] public static extern uint SendInput(uint n, INPUT[] inp, int size);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern short VkKeyScan(char c);
  [DllImport("user32.dll")] public static extern uint MapVirtualKey(uint code, uint type);
  public static bool Scan(ushort sc, bool up, bool ext) {
    INPUT[] a = new INPUT[1]; a[0].type = 1; a[0].ki.wScan = sc;
    a[0].ki.dwFlags = 0x0008u | (up ? 0x0002u : 0u) | (ext ? 0x0001u : 0u);
    return SendInput(1, a, Marshal.SizeOf(typeof(INPUT))) == 1;
  }
  public static bool Mouse(int dx, int dy, uint flags) {
    INPUT[] a = new INPUT[1]; a[0].type = 0; a[0].mi.dx = dx; a[0].mi.dy = dy; a[0].mi.dwFlags = flags;
    return SendInput(1, a, Marshal.SizeOf(typeof(INPUT))) == 1;
  }
  public static bool Wheel(int notches) {
    INPUT[] a = new INPUT[1]; a[0].type = 0; a[0].mi.mouseData = unchecked((uint)(notches * 120)); a[0].mi.dwFlags = 0x0800;
    return SendInput(1, a, Marshal.SizeOf(typeof(INPUT))) == 1;
  }
}
"@
}
[GD2]::SetProcessDPIAware() | Out-Null

$script:KeyMap = @{
  'esc'=0x01; '1'=0x02; '2'=0x03; '3'=0x04; '4'=0x05; '5'=0x06; '6'=0x07; '7'=0x08; '8'=0x09; '9'=0x0A; '0'=0x0B
  'backspace'=0x0E; 'tab'=0x0F; 'q'=0x10; 'w'=0x11; 'e'=0x12; 'r'=0x13; 't'=0x14; 'y'=0x15; 'enter'=0x1C; 'ctrl'=0x1D
  'a'=0x1E; 's'=0x1F; 'd'=0x20; 'f'=0x21; 'shift'=0x2A; 'c'=0x2E; 'v'=0x2F; 'n'=0x31; 'm'=0x32
  'space'=0x39; 'tilde'=0x29; 'f5'=0x3F; 'f11'=0x57; 'f12'=0x58; 'i'=0x17; 'b'=0x30; 'num1'=0x4F
}
$script:ExtMap = @{ 'up'=0x48; 'down'=0x50; 'left'=0x4B; 'right'=0x4D; 'pgup'=0x49; 'pgdn'=0x51; 'home'=0x47; 'end'=0x4F; 'del'=0x53 }

function Get-Game { Get-Process SkyrimSE -ErrorAction SilentlyContinue | Select-Object -First 1 }

function Focus-Game {
  $s = Get-Game
  if (-not $s -or $s.MainWindowHandle -eq 0) { return $false }
  $h = $s.MainWindowHandle
  if ([GD2]::GetForegroundWindow() -eq $h) { return $true }
  # tapping Alt first lets a background process take the foreground
  [GD2]::Scan(0x38, $false, $false) | Out-Null; [GD2]::Scan(0x38, $true, $false) | Out-Null
  if ([GD2]::IsIconic($h)) { [GD2]::ShowWindow($h, 9) | Out-Null }
  [GD2]::SetForegroundWindow($h) | Out-Null
  Start-Sleep -Milliseconds 500
  return ([GD2]::GetForegroundWindow() -eq $h)
}

function Send-Tap([string]$key, [int]$holdMs = 60) {
  $k = $key.ToLower(); $ext = $false
  if ($script:ExtMap.ContainsKey($k)) { $sc = $script:ExtMap[$k]; $ext = $true }
  elseif ($script:KeyMap.ContainsKey($k)) { $sc = $script:KeyMap[$k] }
  elseif ($k -match '^(0x[0-9a-f]+|\d+)$') { $sc = [int]$k }
  else { throw "unknown key '$key'" }
  if (-not [GD2]::Scan([uint16]$sc, $false, $ext)) { throw "SendInput failed" }
  Start-Sleep -Milliseconds $holdMs
  [GD2]::Scan([uint16]$sc, $true, $ext) | Out-Null
  Start-Sleep -Milliseconds 80
}

function Send-Text([string]$t) {
  # 2026-12-09: Caps Lock ON makes the game read every typed character with Shift flipped (load "X" became LOAD 'x@)@^), so
  # every console command failed and three runs sat at the main menu. Turn it off before typing.
  try { if ([System.Windows.Forms.Control]::IsKeyLocked([System.Windows.Forms.Keys]::CapsLock)) { [GD2]::Scan(0x3A, $false, $false) | Out-Null; Start-Sleep -Milliseconds 60; [GD2]::Scan(0x3A, $true, $false) | Out-Null; Start-Sleep -Milliseconds 150 } } catch {}
  foreach ($ch in $t.ToCharArray()) {
    $vk = [GD2]::VkKeyScan($ch); $shift = (($vk -shr 8) -band 1) -eq 1
    $sc = [GD2]::MapVirtualKey([uint32]($vk -band 0xFF), 0)
    if ($shift) { [GD2]::Scan(0x2A, $false, $false) | Out-Null; Start-Sleep -Milliseconds 30 }
    [GD2]::Scan([uint16]$sc, $false, $false) | Out-Null; Start-Sleep -Milliseconds 30
    [GD2]::Scan([uint16]$sc, $true, $false) | Out-Null; Start-Sleep -Milliseconds 35
    if ($shift) { [GD2]::Scan(0x2A, $true, $false) | Out-Null; Start-Sleep -Milliseconds 30 }
  }
}

# True when the console is on screen. The console draws a pure white line across the whole
# width at 60% of the screen height; nothing else in the game does.
function Test-ConsoleOpen {
  # The console draws a pure white line across the width at 60% of the screen height, with its
  # darkened panel right below. Both are needed: a white sky alone must not count as "open".
  $scr = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $y0 = [int]($scr.Height * 0.6) - 8
  $bmp = New-Object System.Drawing.Bitmap $scr.Width, 40
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen(0, $y0, 0, 0, $bmp.Size); $g.Dispose()
  function RowStat($y) {
    $min = 255; $sum = 0; $n = 0
    for ($x = 40; $x -lt $scr.Width - 40; $x += 24) { $c = $bmp.GetPixel($x, $y); $l = 0.3 * $c.R + 0.59 * $c.G + 0.11 * $c.B; if ($l -lt $min) { $min = $l }; $sum += $l; $n++ }
    return @($min, ($sum / $n))
  }
  $open = $false
  for ($y = 0; $y -lt 16 -and -not $open; $y++) {
    $s = RowStat $y
    if ($s[0] -ge 195) { $below = RowStat ($y + 14); if ($below[1] -lt ($s[0] - 35)) { $open = $true } }   # 2026-12-09: was 235 / 215; after the upscaler settings were lost the line renders at ~228, not ~247
  }
  $bmp.Dispose()
  return $open
}function Open-Console {
  for ($try = 0; $try -lt 4; $try++) {
    if (Test-ConsoleOpen) { return $true }
    Send-Tap 'tilde'
    for ($i = 0; $i -lt 8; $i++) { Start-Sleep -Milliseconds 300; if (Test-ConsoleOpen) { Start-Sleep -Milliseconds 300; return $true } }
  }
  return $false
}
function Close-Console {
  for ($try = 0; $try -lt 4; $try++) {
    if (-not (Test-ConsoleOpen)) { return $true }
    Send-Tap 'tilde'
    for ($i = 0; $i -lt 6; $i++) { Start-Sleep -Milliseconds 300; if (-not (Test-ConsoleOpen)) { return $true } }
  }
  return $false
}
# Types one console command. It never types unless the console is confirmed open on screen
# (typing with the console closed fires random hotkeys). Returns $false if it could not open.
function Send-Console([string]$cmd, [switch]$KeepOpen) {
  if (-not (Open-Console)) { return $false }
  Send-Text $cmd; Start-Sleep -Milliseconds 300
  Send-Tap 'enter'; Start-Sleep -Milliseconds 700
  if (-not $KeepOpen) { Close-Console | Out-Null }
  return $true
}

function Send-MouseMove([int]$dx, [int]$dy) { [GD2]::Mouse($dx, $dy, 0x0001) | Out-Null }
function Send-Wheel([int]$n) { $step = if ($n -lt 0) { -1 } else { 1 }; 1..[Math]::Abs($n) | ForEach-Object { [GD2]::Wheel($step) | Out-Null; Start-Sleep -Milliseconds 120 } }
function Send-Click { [GD2]::Mouse(0,0,0x0002) | Out-Null; Start-Sleep -Milliseconds 60; [GD2]::Mouse(0,0,0x0004) | Out-Null }

# Saves the screen twice: a 1280x720 copy for reading and a 2560x1440 copy for detail.
function Save-Shot([string]$dir, [string]$name) {
  $scr = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $scr.Width, $scr.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen(0, 0, 0, 0, $bmp.Size); $g.Dispose()
  foreach ($spec in @(@{w=1280;h=720;sub=''}, @{w=2560;h=1440;sub='full'})) {
    $d = if ($spec.sub) { Join-Path $dir $spec.sub } else { $dir }
    New-Item -ItemType Directory -Force $d | Out-Null
    $small = New-Object System.Drawing.Bitmap $spec.w, $spec.h
    $g2 = [System.Drawing.Graphics]::FromImage($small)
    $g2.InterpolationMode = 'HighQualityBicubic'
    $g2.DrawImage($bmp, 0, 0, $spec.w, $spec.h); $g2.Dispose()
    $small.Save((Join-Path $d "$name.jpg"), [System.Drawing.Imaging.ImageFormat]::Jpeg); $small.Dispose()
  }
  $bmp.Dispose()
}
Add-Type -AssemblyName System.Windows.Forms

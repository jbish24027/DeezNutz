# Set key=value pairs in an ini (keeps encoding/line ends). Refuses while MO2 or the game runs.
#   setkeys.ps1 -File x.ini -Set 'A=0','B=1'      or   -RestoreFrom backup.ini
param([string]$File, [string[]]$Set, [string]$RestoreFrom)
if (Get-Process SkyrimSE, ModOrganizer, skse64_loader -ErrorAction SilentlyContinue) { throw 'MO2 or the game is running - nothing written' }
if ($RestoreFrom) { Copy-Item -LiteralPath $RestoreFrom -Destination $File -Force; "restored from $RestoreFrom"; return }
$bytes = [IO.File]::ReadAllBytes($File)
$enc = if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) { New-Object Text.UTF8Encoding($true) } else { New-Object Text.UTF8Encoding($false) }
$text = [IO.File]::ReadAllText($File, $enc)
foreach ($kv in $Set) {
  $k, $v = $kv -split '=', 2
  $rx = "(?m)^(\s*" + [regex]::Escape($k) + "\s*=\s*)[^\r\n]*"
  if ($text -notmatch $rx) { throw "key not found: $k" }
  $text = [regex]::Replace($text, $rx, ('${1}' + $v))
}
[IO.File]::WriteAllText($File, $text, $enc)
foreach ($kv in $Set) { $k = ($kv -split '=', 2)[0]; (Select-String -LiteralPath $File -Pattern ("^\s*" + [regex]::Escape($k) + "\s*=")).Line }

# Unattended test route runner.
#   runroute.ps1 -Route routes\first.route.txt
# Launches the game through MO2, waits for the main menu, runs the route file, quits with qqq,
# and collects logs + screenshots into results\<date>-<route>\ .
#   -Attach  : the game is already running; skip launch and the start step
#   -NoQuit  : leave the game running at the end (for building routes step by step)
# It takes over the screen, keyboard and mouse while it runs.
param(
  [Parameter(Mandatory)][string]$Route,
  [switch]$Attach, [switch]$NoQuit,
  [string]$ResultsDir = "",
  [string]$Profile = 'DEEZ CS NUTZ - AZURITE E11 TEST'   # 2026-12-20: -Profile LUMINA for the Auri tests
)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'lib.ps1')

$Instance = 'C:\1. AUTHORIA'
$Shortcut = 'moshortcut://:Play Authoria - Requiem Reforged'
$Docs     = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Skyrim Special Edition'
$SavesDir = Join-Path $Instance "profiles\$Profile\saves"
$MenuLog  = Join-Path $Docs 'SKSE\Magelight.log'   # records the first time each menu opens

if (-not (Test-Path $Route)) { $Route = Join-Path $PSScriptRoot $Route }
$routeName = [IO.Path]::GetFileNameWithoutExtension($Route) -replace '\.route$',''
$t0 = Get-Date
if (-not $ResultsDir) { $ResultsDir = Join-Path $PSScriptRoot ("results\{0}-{1}" -f $t0.ToString('yyyyMMdd-HHmm'), $routeName) }
New-Item -ItemType Directory -Force $ResultsDir | Out-Null
$RunLog = Join-Path $ResultsDir 'run.log'
function Log([string]$m) { $line = "[{0}] {1}" -f (Get-Date).ToString('HH:mm:ss'), $m; Add-Content -Path $RunLog -Value $line -Encoding utf8; $line }
function Fail([string]$m) { Log "FAILED: $m"; Set-Content (Join-Path $ResultsDir 'DONE.txt') "FAILED: $m"; throw $m }

function Save-Listing { Get-ChildItem $SavesDir -File | ForEach-Object { "{0}|{1}|{2}" -f $_.Name, $_.Length, $_.LastWriteTimeUtc.Ticks } }
function Menu-Seen([string]$name) {
  if (-not (Test-Path $MenuLog)) { return $false }
  if ((Get-Item $MenuLog).LastWriteTime -lt $t0 -and -not $Attach) { return $false }
  return [bool](Select-String -Path $MenuLog -SimpleMatch "menu '$name'" -Quiet)
}
function Wait-Menu([string]$name, [int]$maxSec) {
  $end = (Get-Date).AddSeconds($maxSec)
  while ((Get-Date) -lt $end) {
    if (Menu-Seen $name) { return $true }
    if (-not (Get-Game)) { return $false }
    Start-Sleep -Seconds 3
  }
  return $false
}
function Need-Focus { if (-not (Get-Game)) { Fail 'the game is not running (crash or closed)' }; if (-not (Focus-Game)) { Log 'warning: could not bring the game to the front' } }

# ---------- read the route ----------
# "include other.steps.txt" pulls in another file from the routes folder.
# "@Name" is replaced by the runtime ID stored in refs.json (IDs that depend on the load order).
$routeDir = Split-Path $Route -Parent
$refs = Get-Content (Join-Path $PSScriptRoot 'refs.json') -Raw | ConvertFrom-Json
function Read-Steps([string]$file) {
  foreach ($l in (Get-Content $file)) {
    $l = $l.Trim()
    if (-not $l -or $l.StartsWith('#')) { continue }
    if ($l -match '^include\s+(.+)$') { Read-Steps (Join-Path $routeDir $Matches[1].Trim()); continue }
    [regex]::Replace($l, '@([A-Za-z0-9_]+)', { param($m) $r = $refs.ids.($m.Groups[1].Value); if ($r) { $r } else { $m.Value } })
  }
}
$steps = @(Read-Steps $Route)
$start = ($steps | Where-Object { $_ -match '^start\s' } | Select-Object -First 1)
if (-not $start) { $start = 'start continue' }
$checks = New-Object System.Collections.ArrayList
Log "route $routeName, $($steps.Count) steps, start = '$start'"

# ---------- launch ----------
$savesBefore = Save-Listing
# SAFETY: every save that exists before the run is made read-only until the game has closed,
# so nothing (autosave, a mod's own start save, a slip of mine) can overwrite it.
$LockList = Join-Path $PSScriptRoot 'saves-locked.txt'
function Unlock-Saves {
  if (-not (Test-Path $LockList)) { return }
  if (Get-Process SkyrimSE, ModOrganizer -ErrorAction SilentlyContinue) { Log 'saves stay read-only: MO2 or the game is still open (run unlock-saves.ps1 later)'; return }
  foreach ($nme in (Get-Content $LockList)) { $pth = Join-Path $SavesDir $nme; if (Test-Path -LiteralPath $pth) { (Get-Item -LiteralPath $pth).IsReadOnly = $false } }
  # Read-only does NOT stop the game's autosave: it renames the old file to <name>.bak and writes a new one
  # (seen 2026-11-30, AutoRotate slot). Put the original back and move the run's autosave into the results.
  foreach ($nme in (Get-Content $LockList)) {
    $bak = Join-Path $SavesDir ($nme + '.bak')
    if ((Get-Content $LockList) -contains ($nme + '.bak')) { continue }   # that .bak existed before the run
    if (Test-Path -LiteralPath $bak) {
      $cur = Join-Path $SavesDir $nme
      if (Test-Path -LiteralPath $cur) { Move-Item -LiteralPath $cur -Destination (Join-Path $ResultsDir ('displaced-' + $nme)) -Force }
      (Get-Item -LiteralPath $bak).IsReadOnly = $false
      Rename-Item -LiteralPath $bak -NewName $nme
      Log "RESTORED original save over a run autosave: $nme"
    }
  }
  Remove-Item $LockList -Force; Log 'saves unlocked'
}
if (-not $Attach) {
  if (Get-Process SkyrimSE, ModOrganizer -ErrorAction SilentlyContinue) { Fail 'MO2 or the game is already running; close them first' }
  $sel = Select-String -Path (Join-Path $Instance 'ModOrganizer.ini') -Pattern '^selected_profile=' | Select-Object -First 1
  if ($sel.Line -notmatch [regex]::Escape($Profile)) { Fail "MO2's selected profile is not '$Profile': $($sel.Line)" }
  # Git's mingw64 on PATH makes MO2 load the wrong libssl and die
  $env:PATH = (($env:PATH -split ';') | Where-Object { $_ -and $_ -notmatch 'Git\\mingw64' }) -join ';'
  Unlock-Saves   # left over from a run that was cut short
  $toLock = @(Get-ChildItem $SavesDir -File | Where-Object { -not $_.IsReadOnly })
  Set-Content $LockList ($toLock | ForEach-Object Name) -Encoding utf8
  $toLock | ForEach-Object { $_.IsReadOnly = $true }
  Log "locked $($toLock.Count) existing save files (read-only) for this run"
  Log 'launching through MO2'
  # 2026-12-09: a PATH carrying Git's mingw64\bin makes MO2 load Git's libcurl-4.dll and stop on an 'Entry Point Not Found' box
  $env:PATH = (($env:PATH -split ';') | Where-Object { $_ -and $_ -notmatch '\\Git\\|/Git/|mingw64|\\usr\\bin' }) -join ';'
  Start-Process -FilePath (Join-Path $Instance 'ModOrganizer.exe') -ArgumentList "`"$Shortcut`"" -WorkingDirectory $Instance
  $end = (Get-Date).AddMinutes(15)   # 2026-12-09: a CRDW cache rebuild after an interrupted launch takes longer than 4 min
  while (-not (Get-Game) -and (Get-Date) -lt $end) { Start-Sleep -Seconds 3 }
  if (-not (Get-Game)) { Fail 'the game process never appeared' }
  Log 'game process is up; waiting for the main menu'
  if (-not (Wait-Menu 'Main Menu' 900)) { Fail 'main menu did not appear within 15 minutes' }
  Log 'main menu reported; settling 25 s'
  Start-Sleep -Seconds 25
  Need-Focus
  Save-Shot $ResultsDir '00-main-menu'

  # ---------- start step ----------
  if ($start -match '^start\s+continue') {
    Send-Tap 'enter'; Start-Sleep -Seconds 2; Send-Tap 'enter'
  } elseif ($start -match '^start\s+load\s+(.+)$') {
    if (-not (Send-Console ('load "{0}"' -f $Matches[1].Trim()))) { Fail 'console would not open at the main menu' }
  } elseif ($start -match '^start\s+manual') {
    Log 'start manual: the route does the main menu itself'
  } else { Fail "unknown start line: $start" }
  if ($start -notmatch 'manual') {
    if (-not (Wait-Menu 'HUD Menu' 600)) { Save-Shot $ResultsDir '00-load-failed'; Fail 'the save did not load within 10 minutes' }
    Log 'in game (HUD seen); settling 20 s'
    Start-Sleep -Seconds 20
    Need-Focus; Send-Tap 'w' 80; Start-Sleep -Seconds 3   # un-pause after the load
  }
}

# ---------- run the steps ----------
# A console step never types blind: if the console will not open, press E once (a popup may be in the way) and retry.
function Run-Console([string]$cmd, [bool]$keep) {
  # Never types blind. If the console will not open (usually a loading screen), keep trying for 3 minutes.
  Need-Focus
  $ok = $false
  for ($try = 0; $try -lt 12 -and -not $ok; $try++) {
    $ok = if ($keep) { Send-Console $cmd -KeepOpen } else { Send-Console $cmd }
    if (-not $ok) {
      if ($try -eq 0) { Log "console would not open for '$cmd'; waiting (loading screen?)"; Save-Shot $ResultsDir ("zz-console-blocked-{0}" -f (Get-Date).ToString('HHmmss')) }
      if (-not (Get-Game)) { throw 'the game closed' }
      Start-Sleep -Seconds 12; Need-Focus; Send-Tap 'w' 80
    }
  }
  if (-not $ok) { throw "console could not be opened for '$cmd'" }
  Log "console$(if ($keep) { ' (left open)' }): $cmd"
}$keepOpen = $false
$needWake = $false
$n = 0
try {
foreach ($s in $steps) {
  if ($s -match '^start\s') { continue }
  $n++
  $verb, $rest = $s -split '\s+', 2
  if ($null -eq $rest) { $rest = '' }
  switch ($verb.ToLower()) {
    'console' { Run-Console $rest $false; if ($rest -match '^(coc|cow|load|player\.moveto)\b') { $needWake = $true } }
    'consolekeep' { Run-Console $rest $true; $keepOpen = $true }
    'wait'    {
      Log "wait $rest s"; Start-Sleep -Seconds ([int]$rest); if (-not (Get-Game)) { Fail 'the game closed during a wait (crash?)' }
      # After a load this setup freezes the world ("Time holds its breath") until the player presses a key.
      if ($needWake) { Need-Focus; Close-Console | Out-Null; Send-Tap 'w' 80; Start-Sleep -Seconds 3; $needWake = $false; Log 'woke the game after a load (tapped W)' }
    }
    'wake'    { Need-Focus; Close-Console | Out-Null; Send-Tap 'w' 80; Start-Sleep -Seconds 2; Log 'wake (tapped W)' }
    'combo'   { Need-Focus; $p = $rest -split '\s+'; Close-Console | Out-Null; $m = $script:KeyMap[$p[0].ToLower()]; [GD2]::Scan([uint16]$m, $false, $false) | Out-Null; Start-Sleep -Milliseconds 250; Send-Tap $p[1] 120; Start-Sleep -Milliseconds 150; [GD2]::Scan([uint16]$m, $true, $false) | Out-Null; Log "combo $rest" }
    'key'     { Need-Focus; $p = $rest -split '\s+'; if ($p[0] -ne 'tilde') { Close-Console | Out-Null } else { $keepOpen = $false }; $hold = if ($p.Count -gt 1) { [int]$p[1] } else { 60 }; Send-Tap $p[0] $hold; Log "key $rest" }
    'text'    { Need-Focus; Send-Text $rest; Log "text: $rest" }
    'mouse'   { Need-Focus; $p = $rest -split '\s+'; Send-MouseMove ([int]$p[0]) ([int]$p[1]); Log "mouse $rest" }
    'wheel'   { Need-Focus; Close-Console | Out-Null; Send-Wheel ([int]$rest); Log "wheel $rest" }
    'click'   { Need-Focus; Send-Click; Log 'click' }
    'clickat' {
      # clickat X Y : menu cursor to a spot given in 1280x720 screenshot pixels, then click.
      # The cursor is first pushed into the top-left corner so the move is exact.
      Need-Focus; $p = $rest -split '\s+'
      Send-MouseMove -4000 -4000; Start-Sleep -Milliseconds 400
      Send-MouseMove ([int]$p[0]) ([int]$p[1]); Start-Sleep -Milliseconds 500
      Send-MouseMove 2 2; Start-Sleep -Milliseconds 200; Send-MouseMove -2 -2; Start-Sleep -Milliseconds 400
      Send-Click; Log "clickat $rest"
    }
    'waitmenu' { $p = $rest -split '\s*;\s*'; $max = if ($p.Count -gt 1) { [int]$p[1] } else { 300 }; $ok = Wait-Menu $p[0] $max; Log "waitmenu $($p[0]): $ok" }
    'snap'    {
      # snap <name> ; <checklist row id> ; <what to look for>
      $p = $rest -split '\s*;\s*', 3
      $name = "{0:d2}-{1}" -f $n, $p[0]
      Need-Focus; if (-not $keepOpen) { Close-Console | Out-Null }; Save-Shot $ResultsDir $name
      [void]$checks.Add([ordered]@{ kind='shot'; shot="$name.jpg"; row=$(if ($p.Count -gt 1) { $p[1] } else { '' }); ask=$(if ($p.Count -gt 2) { $p[2] } else { '' }); time=(Get-Date).ToString('HH:mm:ss') })
      Log "snap $name"
    }
    'logcheck' {
      # logcheck <row id> ; <papyrus|nsr|menu> ; <regex> ; <what it means>   (counted after the run)
      $p = $rest -split '\s*;\s*', 4
      [void]$checks.Add([ordered]@{ kind='log'; row=$p[0]; file=$p[1]; pattern=$p[2]; ask=$(if ($p.Count -gt 3) { $p[3] } else { '' }) })
    }
    'dismiss' {
      # Clears a message box if one is up. Looks at the sky first so E cannot activate anything.
      Run-Console 'player.setangle x -85' $false; Start-Sleep -Seconds 1
      Need-Focus; Send-Tap 'e'; Start-Sleep -Seconds 2
      Run-Console 'player.setangle x 0' $false; Log 'dismiss (E while looking at the sky)'
    }
    'mark'    { Log "MARK $rest" }
    default   { Log "skipped unknown step: $s" }
  }
}
} catch { Log "route stopped early: $($_.Exception.Message)" }

# ---------- quit ----------
$crashed = -not (Get-Game)
if (-not $NoQuit -and -not $crashed) {
  Focus-Game | Out-Null
  if (Send-Console 'qqq' -KeepOpen) { Log 'sent qqq' } else { Log 'console would not open for qqq' }
  $end = (Get-Date).AddSeconds(90)
  while ((Get-Game) -and (Get-Date) -lt $end) { Start-Sleep -Seconds 2 }
  if (Get-Game) { Log 'game did not close after qqq; stopping the game process'; Get-Game | Stop-Process -Force }
  $end = (Get-Date).AddSeconds(60)
  while ((Get-Process ModOrganizer -ErrorAction SilentlyContinue) -and (Get-Date) -lt $end) { Start-Sleep -Seconds 2 }
  if (Get-Process ModOrganizer -ErrorAction SilentlyContinue) { Log 'note: MO2 is still open' } else { Log 'MO2 closed itself' }
}

# ---------- collect ----------
$logDir = Join-Path $ResultsDir 'logs'; New-Item -ItemType Directory -Force $logDir | Out-Null
$grab = @{ papyrus = (Join-Path $Docs 'Logs\Script\Papyrus.0.log'); nsr = (Join-Path $Docs 'SKSE\NSR.log'); menu = $MenuLog }
foreach ($k in $grab.Keys) { if (Test-Path $grab[$k]) { Copy-Item $grab[$k] (Join-Path $logDir ([IO.Path]::GetFileName($grab[$k]))) -Force } }
$crashLogs = @(Get-ChildItem (Join-Path $Docs 'SKSE') -Filter 'crash-*.log' | Where-Object { $_.LastWriteTime -ge $t0 })
$crashLogs | ForEach-Object { Copy-Item $_.FullName $logDir -Force }
foreach ($c in $checks) {
  if ($c.kind -ne 'log') { continue }
  $f = $grab[$c.file]
  if ($f -and (Test-Path $f)) {
    $m = @(Select-String -Path $f -Pattern $c.pattern)
    $c['count'] = $m.Count
    $c['sample'] = @($m | Select-Object -First 3 | ForEach-Object { $_.Line.Substring(0, [Math]::Min(220, $_.Line.Length)) })
  } else { $c['count'] = -1 }
}
if (-not $NoQuit) { Unlock-Saves }
$savesAfter = Save-Listing
$changed = @(Compare-Object $savesBefore $savesAfter | ForEach-Object { "$($_.SideIndicator) $(($_.InputObject -split '\|')[0])" })
$summary = [ordered]@{
  route = $routeName; started = $t0.ToString('yyyy-MM-dd HH:mm:ss'); finished = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
  profile = $Profile; start = $start; crashed = $crashed; crashLogs = @($crashLogs | ForEach-Object Name)
  saveChanges = $changed; checks = $checks
}
$summary | ConvertTo-Json -Depth 6 | Set-Content (Join-Path $ResultsDir 'summary.json') -Encoding utf8
Log ("finished. crashed={0} crashLogs={1} saveChanges={2}" -f $crashed, $crashLogs.Count, $changed.Count)
Set-Content (Join-Path $ResultsDir 'DONE.txt') $(if ($crashed) { 'CRASHED' } else { 'OK' })
$ResultsDir

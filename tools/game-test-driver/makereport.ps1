# Builds report.html in a results folder from summary.json (written by runroute.ps1)
# and verdicts.json (written after the screenshots and logs have been looked at).
#   makereport.ps1 -Results results\20261126-0500-first
# verdicts.json: { "<shot file or log row id>": { "v": "pass|problem|unknown", "note": "plain words" }, ... }
param([Parameter(Mandatory)][string]$Results)
$ErrorActionPreference = 'Stop'
if (-not (Test-Path $Results)) { $Results = Join-Path $PSScriptRoot $Results }
$sum = Get-Content (Join-Path $Results 'summary.json') -Raw | ConvertFrom-Json
$vf = Join-Path $Results 'verdicts.json'
$ver = if (Test-Path $vf) { Get-Content $vf -Raw | ConvertFrom-Json } else { [pscustomobject]@{} }
$rows = Get-Content (Join-Path $PSScriptRoot 'rows.json') -Raw | ConvertFrom-Json   # checklist row id -> title
function ConvertTo-Html2([string]$s) { [System.Net.WebUtility]::HtmlEncode($s) }
function Verdict($key) { $v = $ver.$key; if ($v) { $v } else { [pscustomobject]@{ v = 'unknown'; note = 'Not looked at yet.' } } }
$label = @{ pass = 'Pass'; problem = 'Problem'; unknown = 'Could not judge' }

$count = @{ pass = 0; problem = 0; unknown = 0 }
$body = New-Object System.Text.StringBuilder
$groups = $sum.checks | Group-Object { if ($_.row) { $_.row } else { '_general' } }
foreach ($g in $groups) {
  $title = if ($g.Name -eq '_general') { 'General' } elseif ($rows.($g.Name)) { $rows.($g.Name) } else { $g.Name }
  [void]$body.Append("<section><h2>$(ConvertTo-Html2 $title)</h2>")
  foreach ($c in $g.Group) {
    $key = if ($c.kind -eq 'shot') { $c.shot } else { "log:$($c.row):$($c.pattern)" }
    $v = Verdict $key
    $count[$v.v]++
    [void]$body.Append("<div class='item'>")
    if ($c.kind -eq 'shot') {
      [void]$body.Append("<a href='full/$(ConvertTo-Html2 $c.shot)'><img src='$(ConvertTo-Html2 $c.shot)' loading='lazy' alt=''></a>")
    } else {
      $smp = ($c.sample | ForEach-Object { ConvertTo-Html2 $_ }) -join '<br>'
      [void]$body.Append("<div class='log'><b>Log check:</b> $($c.count) matching lines<br><small>$smp</small></div>")
    }
    [void]$body.Append("<div class='txt'><span class='v $($v.v)'>$($label[$v.v])</span><p class='ask'>$(ConvertTo-Html2 $c.ask)</p><p>$(ConvertTo-Html2 $v.note)</p></div></div>")
  }
  [void]$body.Append("</section>")
}
$crash = if ($sum.crashed -or $sum.crashLogs.Count) { "<p class='v problem'>The game froze or closed early at some point: $(ConvertTo-Html2 ($sum.crashLogs -join ', '))</p>" } else { "<p>No crash. The game quit cleanly.</p>" }
$saves = if ($sum.saveChanges.Count) { "<p class='v problem'>Save files changed during the run: $(ConvertTo-Html2 ($sum.saveChanges -join '; '))</p>" } else { "<p>No save file was written or changed.</p>" }
$html = @"
<!doctype html><html><head><meta charset="utf-8"><title>Test route report</title>
<style>
body{font:16px/1.5 Segoe UI,system-ui,sans-serif;max-width:1100px;margin:24px auto;padding:0 16px;background:#f4f5f4;color:#182022}
h1{margin:0 0 4px} h2{margin:28px 0 8px;border-bottom:2px solid #182022;padding-bottom:4px;font-size:20px}
.meta{color:#55646a} .tally span{display:inline-block;margin-right:10px}
.item{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:16px;padding:12px 0;border-bottom:1px solid #cdd6d6;align-items:start}
.item img{width:100%;border-radius:4px;display:block} .log{background:#fff;padding:10px;border-radius:4px;overflow-wrap:anywhere}
.v{display:inline-block;font-weight:600;padding:2px 10px;border-radius:999px}
.v.pass{background:#dcefe1;color:#23603a} .v.problem{background:#f6e2dc;color:#9a3520} .v.unknown{background:#e6e3d6;color:#6b5514}
.ask{color:#55646a;margin:6px 0 2px} p{margin:6px 0}
@media(max-width:700px){.item{grid-template-columns:1fr}}
</style></head><body>
<h1>Test route report</h1>
<p class="meta">Route <b>$(ConvertTo-Html2 $sum.route)</b> &middot; profile $(ConvertTo-Html2 $sum.profile) &middot; $(ConvertTo-Html2 $sum.started) to $(ConvertTo-Html2 $sum.finished) &middot; start: $(ConvertTo-Html2 $sum.start)</p>
<p class="tally"><span class="v pass">$($count.pass) pass</span><span class="v problem">$($count.problem) problem</span><span class="v unknown">$($count.unknown) could not judge</span></p>
$crash
$saves
<p class="meta">Sound, voices and how things feel cannot be judged by this route. Click a picture to see it larger.</p>
$($body.ToString())
</body></html>
"@
$out = Join-Path $Results 'report.html'
Set-Content $out $html -Encoding utf8
$out

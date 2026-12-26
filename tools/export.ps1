$ErrorActionPreference = "Stop"
$pp = New-Object -ComObject PowerPoint.Application
$path = Join-Path $PSScriptRoot "..\presentation\luminaos-1.1-briefing.pptx"
$out = Join-Path $PSScriptRoot "..\build\pptx-shots"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$pres = $pp.Presentations.Open($path, $true, $false, $false)
$i = 1
foreach ($slide in $pres.Slides) {
  $slide.Export((Join-Path $out ("s{0:D2}.png" -f $i)), "PNG", 1920, 1080)
  $i++
}
$pres.Close()
$pp.Quit()
Write-Output "exported $($i-1) slides"

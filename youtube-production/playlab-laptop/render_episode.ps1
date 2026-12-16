param(
  [Parameter(Mandatory=$true)][string]$ProjectFolder
)
$ErrorActionPreference = 'Stop'
$p = (Resolve-Path -LiteralPath $ProjectFolder).Path
if (-not (Get-Command py -ErrorAction SilentlyContinue)) { throw 'Install Python Launcher for Windows, then reopen PowerShell.' }
foreach ($tool in @('ffmpeg','ffprobe')) {
  if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "$tool is missing from PATH. Check the setup in README.md." }
}
$intro = Test-Path -LiteralPath (Join-Path $p 'intro.mp4') -PathType Leaf
$outro = Test-Path -LiteralPath (Join-Path $p 'outro.mp4') -PathType Leaf
if ($intro -xor $outro) { throw 'Only one bookend exists. Add the other or move the old one before creating both.' }
if (-not $intro) {
  & py (Join-Path $PSScriptRoot 'make_cards.py') $p
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
& py (Join-Path $PSScriptRoot 'render_playlab.py') (Join-Path $p 'project.json')
exit $LASTEXITCODE

# Handling: Unclassified - public
# One-click reader for the Middle Powers Space Supply Chain Map vault (Windows).
#   Double-click "Start Supply Chain Galaxy.cmd" in the repository root.
#   -Stop   stop the reader
# Serves vault/ read-only on this computer only (127.0.0.1). No account, nothing uploaded.
# First run downloads SilverBullet (MIT) from its official release and checks its SHA-256.
param([switch]$Stop, [switch]$NoBrowser, [int]$Port = 3100)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$Version = '3.0.1'
$Url  = "https://github.com/silverbulletmd/silverbullet/releases/download/$Version/silverbullet-server-windows-x86_64.zip"
$Hash = 'd34ffbfcc9e11e53ca559491b3fa44de8604420911c5342f0804a0aa051ff458'   # published by GitHub for this file

$Repo  = Split-Path $PSScriptRoot -Parent
$Vault = Join-Path $Repo 'vault'
$Cache = Join-Path $env:LOCALAPPDATA 'SupplyChainGalaxy'
$Tools = Join-Path $Cache "silverbullet-$Version"
$PidFile = Join-Path $Cache 'reader.pid'

function Get-Reader { if (Test-Path $PidFile) { Get-Process -Id ([int](Get-Content $PidFile)) -ErrorAction SilentlyContinue | Where-Object ProcessName -like 'silverbullet*' } }

if ($Stop) {
    $p = Get-Reader
    if ($p) { Stop-Process -Id $p.Id; Write-Host 'Stopped.' } else { Write-Host 'Not running.' }
    return
}
if (-not (Test-Path (Join-Path $Vault 'Home.md'))) { throw "vault/Home.md not found in $Repo. Run this from a full copy of the repository." }

$exe = Get-ChildItem $Tools -Filter 'silverbullet*.exe' -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $exe) {
    Write-Host "First run: downloading SilverBullet $Version from its official release..."
    $dl = Join-Path $Cache "download-$Version"
    New-Item -ItemType Directory -Force -Path $dl, $Tools | Out-Null
    $zip = Join-Path $dl 'server.zip'
    Invoke-WebRequest -Uri $Url -OutFile $zip -UseBasicParsing
    $got = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
    if ($got -ne $Hash) { Remove-Item $dl -Recurse -Force; throw "Checksum mismatch ($got). Download deleted. Nothing was installed." }
    Expand-Archive -Path $zip -DestinationPath $Tools -Force
    Remove-Item $dl -Recurse -Force
    $exe = Get-ChildItem $Tools -Filter 'silverbullet*.exe' -Recurse | Select-Object -First 1
}

if (-not (Get-Reader)) {
    $p = Start-Process $exe.FullName -ArgumentList 'publish', '-L', '127.0.0.1', '-p', $Port, "`"$Vault`"" -WindowStyle Hidden -PassThru
    $p.Id | Set-Content $PidFile
    for ($i = 0; $i -lt 20; $i++) {
        Start-Sleep -Milliseconds 500
        try { Invoke-WebRequest "http://127.0.0.1:$Port/" -UseBasicParsing -TimeoutSec 2 | Out-Null; break } catch {}
    }
}
$link = "http://localhost:$Port/"
Write-Host "Supply Chain Galaxy notes are at $link (this computer only, read-only). Stop: tools\start-galaxy.ps1 -Stop"
if (-not $NoBrowser) { Start-Process $link }

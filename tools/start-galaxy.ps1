# Handling: Unclassified - public
# One-click reader for the Middle Powers Space Supply Chain Map vault (Windows).
#   Double-click "Start Supply Chain Galaxy.cmd" in the repository root.
#   -Stop   stop the reader and the map server
# Serves vault/ (SilverBullet, port 3100) and the map (port 3101) read-only on this computer only (127.0.0.1).
# The map links to each record's note, and each note links back to the record on the map.
# No account, nothing uploaded.
# First run downloads SilverBullet (MIT) from its official release and checks its SHA-256.
param([switch]$Stop, [switch]$NoBrowser, [int]$Port = 3100, [int]$MapPort = 3101)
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
$MapPid = Join-Path $Cache 'map.pid'

function Get-Map { if (Test-Path $MapPid) { Get-Process -Id ([int](Get-Content $MapPid)) -ErrorAction SilentlyContinue | Where-Object ProcessName -like 'powershell*' } }
function Get-Reader { if (Test-Path $PidFile) { Get-Process -Id ([int](Get-Content $PidFile)) -ErrorAction SilentlyContinue | Where-Object ProcessName -like 'silverbullet*' } }

if ($Stop) {
    $p = Get-Reader; $m = Get-Map
    if ($p) { Stop-Process -Id $p.Id }
    if ($m) { Stop-Process -Id $m.Id }
    if ($p -or $m) { Write-Host 'Stopped.' } else { Write-Host 'Not running.' }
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
if (-not (Get-Map)) {
    $m = Start-Process powershell -ArgumentList '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSScriptRoot\serve-map.ps1`"", '-Port', $MapPort, '-NotesPort', $Port, '-Vault', "`"$Vault`"" -WindowStyle Hidden -PassThru
    $m.Id | Set-Content $MapPid
    for ($i = 0; $i -lt 20; $i++) {
        Start-Sleep -Milliseconds 500
        try { Invoke-WebRequest "http://127.0.0.1:$MapPort/galaxy-config.json" -UseBasicParsing -TimeoutSec 2 | Out-Null; break } catch {}
    }
}
$link = "http://localhost:$Port/"
$map = "http://127.0.0.1:$MapPort/"
Write-Host "Milky Way notes: $link   Map: $map   (this computer only, read-only). Stop: tools\start-galaxy.ps1 -Stop"
if (-not $NoBrowser) { Start-Process $map }

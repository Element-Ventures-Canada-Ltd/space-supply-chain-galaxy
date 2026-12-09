# Handling: Unclassified - public
# Local map server for the Middle Powers Space Supply Chain Map (Windows).
# Serves the map and its reference viewer on this computer only (127.0.0.1), read-only.
# Started by "Start Supply Chain Galaxy.cmd". No account, no upload, no tracking.
# It serves a fixed list of files only: index.html, data/reference/tp-mlv-ref/*.html, brand/*.svg|png,
# and galaxy-config.json (built here, so the map can link to the notes).
# Local feed (docs/api-feed.md): GET /feed/ lists CSV and JSON files in feeds/ (template.csv excluded);
# GET /feed/<name> serves one of them. Read-only, 20 MB cap, no CORS headers.
# Requests whose Host header is not this computer's loopback address are refused (DNS-rebinding guard).
param([int]$Port = 3101, [int]$NotesPort = 3100, [string]$Vault = '', [string]$Feeds = '')
$ErrorActionPreference = 'Stop'
$Repo = Split-Path $PSScriptRoot -Parent
$Types = @{ '.html' = 'text/html; charset=utf-8'; '.svg' = 'image/svg+xml'; '.png' = 'image/png'; '.json' = 'application/json; charset=utf-8' }
$FeedDir = if ($Feeds) { $Feeds } else { Join-Path $Repo 'feeds' }
$FeedName = '^[A-Za-z0-9._-]+\.(csv|json)$'
$FeedMax = 20MB
$Hosts = @("127.0.0.1:$Port", "localhost:$Port")
$Types['.csv'] = 'text/csv; charset=utf-8'
$Allowed = @('^/index\.html$', '^/data/reference/tp-mlv-ref/[A-Za-z0-9._-]+\.html$', '^/brand/[A-Za-z0-9._-]+\.(svg|png)$')

$cfg = @{ notes = "http://localhost:$NotesPort/"; vault = $Vault } | ConvertTo-Json -Compress
$l = New-Object System.Net.HttpListener
$l.Prefixes.Add("http://127.0.0.1:$Port/")
$l.Start()
while ($l.IsListening) {
    $c = $l.GetContext()
    try {
        $path = [Uri]::UnescapeDataString($c.Request.Url.AbsolutePath)
        if ($path -eq '/') { $path = '/index.html' }
        $c.Response.Headers.Add('Cache-Control', 'no-store')
        $c.Response.Headers.Add('X-Content-Type-Options', 'nosniff')
        if ($Hosts -notcontains $c.Request.Headers['Host']) { $c.Response.StatusCode = 403 }
        elseif ($c.Request.HttpMethod -ne 'GET' -and $c.Request.HttpMethod -ne 'HEAD') { $c.Response.StatusCode = 405 }
        elseif ($path -eq '/feed/') {
            $list = @()
            if (Test-Path -LiteralPath $FeedDir -PathType Container) {
                $list = @(Get-ChildItem -LiteralPath $FeedDir -File | Where-Object { $_.Name -match $FeedName -and $_.Name -ne 'template.csv' -and $_.Length -le $FeedMax } |
                    Sort-Object Name | ForEach-Object { @{ name = $_.Name; size = $_.Length; modified = $_.LastWriteTimeUtc.ToString('o') } })
            }
            $b = [Text.Encoding]::UTF8.GetBytes((@{ files = $list } | ConvertTo-Json -Compress -Depth 3)); $c.Response.ContentType = $Types['.json']
            $c.Response.OutputStream.Write($b, 0, $b.Length)
        }
        elseif ($path.StartsWith('/feed/')) {
            $name = $path.Substring(6)
            $f = Join-Path $FeedDir $name
            if ($name -notmatch $FeedName -or $name -eq 'template.csv' -or -not (Test-Path -LiteralPath $f -PathType Leaf) -or (Get-Item -LiteralPath $f).Length -gt $FeedMax) { $c.Response.StatusCode = 404 }
            else {
                $b = [IO.File]::ReadAllBytes($f)
                $c.Response.ContentType = $Types[[IO.Path]::GetExtension($f).ToLower()]
                $c.Response.OutputStream.Write($b, 0, $b.Length)
            }
        }
        elseif ($path -eq '/galaxy-config.json') {
            $b = [Text.Encoding]::UTF8.GetBytes($cfg); $c.Response.ContentType = $Types['.json']
            $c.Response.OutputStream.Write($b, 0, $b.Length)
        }
        elseif ($path.Contains('..') -or -not ($Allowed | Where-Object { $path -match $_ })) { $c.Response.StatusCode = 404 }
        else {
            $f = Join-Path $Repo ($path.TrimStart('/') -replace '/', [IO.Path]::DirectorySeparatorChar)
            if (-not (Test-Path -LiteralPath $f -PathType Leaf)) { $c.Response.StatusCode = 404 }
            else {
                $b = [IO.File]::ReadAllBytes($f)
                $c.Response.ContentType = $Types[[IO.Path]::GetExtension($f).ToLower()]
                $c.Response.OutputStream.Write($b, 0, $b.Length)
            }
        }
    } catch { try { $c.Response.StatusCode = 500 } catch {} }
    finally { try { $c.Response.Close() } catch {} }
}

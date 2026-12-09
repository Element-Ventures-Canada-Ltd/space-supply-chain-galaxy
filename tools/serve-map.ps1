# Handling: Unclassified - public
# Local map server for the Middle Powers Space Supply Chain Map (Windows).
# Serves the map and its reference viewer on this computer only (127.0.0.1), read-only.
# Started by "Start Supply Chain Galaxy.cmd". No account, no upload, no tracking.
# It serves a fixed list of files only: index.html, data/reference/tp-mlv-ref/*.html, brand/*.svg|png,
# and galaxy-config.json (built here, so the map can link to the notes).
param([int]$Port = 3101, [int]$NotesPort = 3100, [string]$Vault = '')
$ErrorActionPreference = 'Stop'
$Repo = Split-Path $PSScriptRoot -Parent
$Types = @{ '.html' = 'text/html; charset=utf-8'; '.svg' = 'image/svg+xml'; '.png' = 'image/png'; '.json' = 'application/json; charset=utf-8' }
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
        if ($c.Request.HttpMethod -ne 'GET' -and $c.Request.HttpMethod -ne 'HEAD') { $c.Response.StatusCode = 405 }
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

Handling: Unclassified — public

# API feed: local-only design (recommended)

Status: design, for owner review. The `API feed` tile stays **Planned** until phase 1 ships.

## Answer first

The API feed runs on the user's own computer and never leaves it. A small connector on that computer reads the organisation's own database, writes records in the map's existing record format to a local folder, and the existing local server (`tools/serve-map.ps1`) serves that folder to the map at `127.0.0.1`. Element Ventures runs no hosted API, receives no data and holds no credentials.

This keeps the map's current promise ("never uploaded, nothing sent anywhere") true, and keeps Element Ventures out of custody of anyone's supply data and any export-controlled detail in it.

## Why this shape

| Option | Verdict | Reason |
|---|---|---|
| Hosted EV API that receives uploads | Rejected for now | EV becomes custodian of third-party supply data; export-control, privacy and breach liability; breaks the published promise. |
| Browser connects straight to the database | Rejected | Puts database credentials in a web page; browsers cannot speak most database protocols; widens the attack surface. |
| **Local connector writes files; local server serves them read-only** | **Recommended** | Database credentials stay in the connector; the map only reads files; works with any database that can run a query or export CSV; reuses the existing server. |

## How it works

```
Organisation database  --(read-only query)-->  Connector (on their computer)
                                                    |
                                                    v
                                     feeds/  (local folder, never committed)
                                                    |
                                   tools/serve-map.ps1  GET /feed/*.json  (127.0.0.1 only)
                                                    |
                                                    v
                                     Map: "Your data" layer, graded and dated
```

1. **Connector** (`tools/feed-connector.py`, phase 2). Runs a SQL query file the organisation writes, maps columns to the record schema, validates, and writes `feeds/<name>.json` plus `feeds/index.json`. Uses a read-only database account. Credentials come from environment variables or the operating system's credential store, never from a file in the repository.
2. **Local server** (`tools/serve-map.ps1`, extended). Adds one allowlisted route, `GET /feed/[A-Za-z0-9._-]+\.json`, served from the `feeds/` folder. Stays GET-only and bound to `127.0.0.1`.
3. **Map** (`index.html`). On load, fetches `/feed/index.json`. If present, it validates each record and merges it as a "Your data" layer, using the same fields, grades and dates as the "Add your data" form. If absent, the map behaves exactly as today.

## Record schema (`galaxy-feed/v1`)

Same fields as the "Add your data" form, so one format serves the form, the export and the feed.

| Field | Required | Values |
|---|---|---|
| `schema` | yes | `galaxy-feed/v1` (on the file) |
| `handling` | yes | Handling mark (on the file), for example `Unclassified — internal` |
| `id` | yes | Stable ID from the source system |
| `name` | yes | Text, up to 200 characters |
| `linkTo` | no | ID of an existing map node, for example `crc` |
| `workflow` | no | `1` to `5` |
| `grade` | yes | `speculative`, `inferred`, `reported`, `confirmed` |
| `asAt` | yes | ISO date |
| `source` | yes | Link or citation |
| `hs` | no | Customs (HS) code |
| `exportStatus` | no | `not-recorded`, `no-licence`, `licence-required`, `controlled`, `under-review` |
| `compliance` | no | `not-recorded`, `evidence-on-file`, `gap-found`, `under-review` |

Unknown fields are dropped. Records that fail validation are listed in a "Rejected" panel with the reason. They are not drawn.

## Security requirements

- **Loopback only.** Keep the `127.0.0.1` binding. Reject any request whose `Host` header is not `127.0.0.1:<port>` or `localhost:<port>`. This blocks DNS-rebinding attacks from other websites.
- **No CORS headers.** Other origins cannot read the feed.
- **Read-only everywhere.** GET and HEAD only on the server; a read-only account on the database; the map never writes back.
- **No credentials in the map, the feed files or the repository.** The connector reads them from the environment or the credential store.
- **Never committed.** Add `feeds/` to `.gitignore`. The data-handling guard in CI should also fail any pull request that adds a file under `feeds/`.
- **Render as text.** Feed values are escaped before display; no HTML from feed data reaches the page.
- **Size limits.** Cap each file (for example 20 MB) and each record count (for example 50,000), so a bad export cannot freeze the map.
- **Export control.** Records marked `controlled` or `licence-required` are drawn locally but left out of "Download data (JSON)" unless the user confirms it. Any export keeps the file's handling mark.

## Phases

| Phase | Scope | Unlocks |
|---|---|---|
| 1. File drop | Server route, `.gitignore`, map loader and validator, "Rejected" panel. Users write `feeds/*.json` by hand or from any CSV export. | Any organisation can load its own data the same day. |
| 2. Connector kit | `tools/feed-connector.py` with a sample query file; reads PostgreSQL, SQL Server and any ODBC source; writes `galaxy-feed/v1`. Tests in `tools/`. | Repeatable pulls straight from their database. |
| 3. Live refresh | Map re-reads `index.json` on a timer (ETag); the connector runs on a schedule. The Time lens shows what changed. | Feeds the planned **Learn** stage: re-graded links with new as-at dates. |
| Later | Optional, consented contribution of selected records to the public map, by pull request as today. Still no hosted API. | Community growth without EV holding data. |

## Open decisions for the owner

- Default handling mark for feed files.
- Which databases the phase 2 connector supports first.
- Whether phase 1 also accepts CSV directly, or JSON only.

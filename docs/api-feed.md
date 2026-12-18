Handling: Unclassified — public

# API feed: local-only design (recommended)

Status: phase 1 (file drop) built; the `API feed` tile reads **In build**. Phases 2 and 3 are design only.

## Answer first

The API feed runs on the user's own computer and never leaves it. A small connector on that computer reads the organisation's own database, writes records in the map's existing record format to a local folder, and the existing local server (`tools/serve-map.ps1`) serves that folder to the map at `127.0.0.1`. Element Ventures runs no hosted API, receives no data and holds no credentials.

This keeps the map's current promise ("never uploaded, nothing sent anywhere") true, and keeps Element Ventures (Canada) Ltd. out of custody of anyone's supply data and any export-controlled detail in it.

## Why this shape

| Option | Verdict | Reason |
|---|---|---|
| Hosted API run by Element Ventures (Canada) Ltd. that receives uploads | Rejected for now | Element Ventures (Canada) Ltd. becomes custodian of third-party supply data; export-control, privacy and breach liability; breaks the published promise. |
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

1. **Feed files** (phase 1). Users place CSV (default) or JSON files in `feeds/`. A blank `feeds/template.csv` ships with the column headers, so no one needs to know JSON.
2. **Connector** (`tools/feed-connector.py`, phase 2). Runs a SQL query file the organisation writes, maps columns to the record schema, validates, and writes `feeds/<name>.json` plus `feeds/index.json`. Uses a read-only database account. Credentials come from environment variables or the operating system's credential store, never from a file in the repository.
3. **Local server** (`tools/serve-map.ps1`, extended). Adds one allowlisted route, `GET /feed/[A-Za-z0-9._-]+\.json`, served from the `feeds/` folder. Stays GET-only and bound to `127.0.0.1`.
4. **Map** (`index.html`). On load, fetches `/feed/index.json`. If present, it validates each record and merges it as a "Your data" layer, using the same fields, grades and dates as the "Add your data" form. If absent, the map behaves exactly as today.

## Record schema (`galaxy-feed/v1`)

Same fields as the "Add your data" form and its "Export my records" file, so one format serves the form, the export and the feed. Field names are the ones the map already exports. The user guide is `feeds/README.md`.

| Field | Required | Values |
|---|---|---|
| `schema` | yes | `galaxy-feed/v1` (on the file) |
| `handling` | yes | Handling mark (on the file), for example `Unclassified — internal` |
| `id` | yes | Stable ID from the source system |
| `type` | no | `supplier` (default), `part`, `service`, `tech`, `input`, `compliance` |
| `name` | yes | Text, up to 120 characters |
| `link` | no | ID of the record this one supplies: an existing map node (for example `crc-pr`) or another record in any feed file. Empty means Canada Rocket Company, as in the form. Chaining records builds tier 1 to tier N. |
| `relation` | no | `supplies` (default), `owns`, `controls`, `funds`, `trains` |
| `workflow` | no | `1` to `5` |
| `grade` | yes | `speculative`, `inferred`, `reported`, `confirmed` |
| `as_at` | yes | ISO date |
| `source` | yes | Link or citation |
| `hs` | no | Customs (HS) code |
| `export_status` | no | `not-recorded`, `no-licence`, `licence-required`, `controlled`, `under-review` |
| `compliance_status` | no | `not-recorded`, `evidence-on-file`, `gap-found`, `under-review` |

**Tier 1 to tier N.** The feed builds supply chains of any depth. Each record names the record it supplies (`link`). A supplier linked to a map node is tier 1. A supplier linked to that tier-1 record is tier 2, and so on to tier N. Users never type a tier number: the map computes it by counting links back to the prime or programme node, so tiers stay correct when a link is added or corrected. One CSV row is one link, so a deep chain is simply more rows.

- **Drill-down.** Clicking a node opens its next tier down; the path back up stays visible. This extends the map's existing subsystem, supplier, input and customs-code drill-down past its current fixed depth.
- **Weakest link wins.** A tier-N chain is only as strong as its weakest evidence grade and oldest as-at date; the map shows both for the whole path.
- **Guards.** Loops (A supplies B supplies A) are flagged in the "Rejected" panel, not drawn. A record whose `link` target is missing is shown as an orphan to fix. Drill-down runs one tier at a time from the side panel. Collapsing the canvas view to three tiers is deferred to phase 3.
- **Bottlenecks.** The existing bottleneck mark (single source, or no Canadian-controlled source) is applied at every tier, not only tier 1.

**Formats.** CSV is the default: one row per record, headers matching the field names, UTF-8, with the handling mark in a first line `# Handling: ...`. JSON carries the same fields in a `records` array. Excel (.xlsx) is accepted from phase 2.

**Handling mark.** A label that tells anyone holding the file how they may share it. Default for feed files: `Unclassified — internal` (not secret; for the owning organisation only). The owner may change it per file, for example to `Unclassified — public` before contributing to the open map. The map shows the mark on the "Your data" layer and carries it into every export. Files bearing any government security marking are rejected: that data stays out of this tool.

Unknown fields are dropped. Records that fail validation are listed in a "Rejected" panel with the reason. They are not drawn.

## Security requirements

- **Loopback only.** Keep the `127.0.0.1` binding. Reject any request whose `Host` header is not `127.0.0.1:<port>` or `localhost:<port>`. This blocks DNS-rebinding attacks from other websites.
- **No CORS headers.** Other origins cannot read the feed.
- **Read-only everywhere.** GET and HEAD only on the server; a read-only account on the database; the map never writes back.
- **No credentials in the map, the feed files or the repository.** The connector reads them from the environment or the credential store.
- **Never committed.** Add `feeds/` to `.gitignore`. The data-handling guard in CI should also fail any pull request that adds a file under `feeds/` other than `README.md` and `template.csv` (a `.github/` change: owner to make).
- **Render as text.** Feed values are escaped before display; no HTML from feed data reaches the page.
- **CSV formula injection.** Cells beginning `=`, `+`, `-` or `@` are shown as text; the map exports JSON only, so no spreadsheet formula can run from a map export. If CSV export is added, the leading character must be neutralised.
- **Size limits.** Cap each file (for example 20 MB) and each record count (for example 50,000), so a bad export cannot freeze the map.
- **Export control.** Records marked `controlled` or `licence-required` are drawn locally but left out of "Export my records" unless the user confirms it. Any export keeps the file's handling mark.

## Phases

| Phase | Scope | Unlocks |
|---|---|---|
| 1. File drop | Server route, `.gitignore`, `feeds/template.csv`, CSV and JSON loader and validator, "Rejected" panel. Users fill the template or export CSV from Excel or their ERP. | Any organisation can load its own data the same day. |
| 2. Connector kit | `tools/feed-connector.py` with a sample query file; writes `galaxy-feed/v1`; adds Excel (.xlsx) input. Sources in priority order below. Tests in `tools/`. | Repeatable pulls straight from their database. |
| 3. Live refresh | Map re-reads `index.json` on a timer (ETag); the connector runs on a schedule. The Time lens shows what changed. | Feeds the planned **Learn** stage: re-graded links with new as-at dates. |
| Later | Optional, consented contribution of selected records to the public map, by pull request as today. Still no hosted API. | Community growth without Element Ventures (Canada) Ltd. holding data. |

## Decisions (owner, 9 Dec 2026)

1. **Formats.** Phase 1 accepts CSV and JSON. CSV is the default, with a blank template. Excel (.xlsx) follows in phase 2.
2. **Default handling mark.** `Unclassified — internal`, changeable per file by the owner.
3. **Connector sources, in order.** Order reflects the expected users (Canadian launch firms, mid-size suppliers and machine shops, government buyers); it is an Element Ventures (Canada) Ltd. judgment, not market-share data.

| Priority | Source | Why |
|---|---|---|
| 1 | Excel / CSV export | Every supplier can produce it, whatever system they run. Phase 1. |
| 2 | Microsoft SQL Server | Common database behind mid-market manufacturing ERP systems (for example Dynamics, Epicor, SYSPRO, SAP Business One), where supplier, part and purchase-order data usually sits. |
| 3 | PostgreSQL | Common in newer firms' own systems and the likely choice for Element Ventures (Canada) Ltd. tools. |
| 4 | Generic ODBC | One driver path for Oracle, MySQL and others without per-database code. |
| Later | Cloud systems (for example SAP S/4HANA Cloud, NetSuite, Salesforce) | Web APIs with their own sign-in handling, not databases. Deferred until a user asks. |

The connector uses a read-only login and runs only the query the organisation writes. It never touches an ERP's write paths.

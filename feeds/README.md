Handling: Unclassified — public

# feeds/

Put your organisation's own records here as CSV or JSON files. The local map server ("Start Supply Chain Galaxy.cmd") serves this folder to the map on this computer only (127.0.0.1). Nothing is uploaded. Files you add here are ignored by git and must never be committed.

## Quick start

1. Copy `template.csv` to a new name, for example `my-suppliers.csv`.
2. Delete the three EXAMPLE rows and add your own, one row per link.
3. Reload the map. Open **Feed report** to see what was placed and what was rejected, with the reason for each row.

## Columns

| Column | Required | Meaning |
|---|---|---|
| `id` | yes | Your own stable ID for this record, for example a supplier number. |
| `type` | no | `supplier` (default), `part`, `service`, `tech`, `input`, `compliance`. |
| `name` | yes | Name shown on the map. |
| `link` | no | The ID of what this record supplies: a map node (for example `crc-pr`, CRC propulsion) or another `id` in your file. Empty means Canada Rocket Company, the map's worked example. |
| `relation` | no | `supplies` (default), `owns`, `controls`, `funds`, `trains`. |
| `grade` | yes | `speculative`, `inferred`, `reported` or `confirmed`. |
| `as_at` | yes | Date the record was true, for example `2026-12-01`. |
| `source` | yes | Where it comes from: a document, a purchase order number, a link. |
| `hs` | no | Customs (HS) code. |
| `export_status` | no | `not-recorded`, `no-licence`, `licence-required`, `controlled`, `under-review`. |
| `compliance_status` | no | `not-recorded`, `evidence-on-file`, `gap-found`, `under-review`. |
| `workflow` | no | `1` to `5`, the map's five workflows. |

## Tier 1 to tier N

A row whose `link` is a map node is tier 1. A row whose `link` is a tier-1 `id` is tier 2, and so on. You never type the tier: the map works it out. A supplier that serves two customers is two rows with the same `id`.

## Handling mark

The first line `# Handling: ...` says how the file may be shared. If it is missing, the map uses `Unclassified — internal`. Files carrying a government security marking are rejected: that data does not belong in this tool.

JSON files use the same fields in a `records` array, with `schema: "galaxy-feed/v1"` and a `handling` field. "Export my records" in the map writes this format.

Maximum 20 MB per file and 50,000 records.

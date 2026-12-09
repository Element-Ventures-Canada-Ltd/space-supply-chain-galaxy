Handling: Unclassified — public

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/ev-mark-water-dark.svg"><img src="brand/ev-mark-water.svg" alt="Element Ventures mark" width="96" height="96"></picture></p>

# Middle Powers Space Supply Chain Map

An open map of space and launch supply chains. It shows who supplies what, who owns and controls each supplier, and the dated, graded evidence behind each record.

One HTML file. No server, no account, no outbound calls. Your own records stay in your browser.

**Status, 7 Dec 2026.** Viewer: Built (public preview). Scoring, alerts and agent-proposed records: Planned, undated. A seed map, not a census.

https://github.com/user-attachments/assets/fb637256-1f28-4db2-84d6-43fee11042dc

[Run it](#run-it) · [Contribute a record](#contributing) · [Correct a record](#naming-a-company) · [Status by layer](docs/status.md)

Mapping of public sources. Not a platform, scoring service, determination of ownership or control, source of export-controlled or technical data, or legal advice.

## What you get

- **A dated, graded map to start from.** Every object carries an evidence grade (Confirmed, Reported, Inferred, Speculative), an as-at date and a source. Colour is the grade, read as a likelihood, never as a certainty. Diamonds mark jurisdictions of ownership and control.
- **Your own data on top, kept local.** Add suppliers, parts, services and technologies for the session, link them to any object, then export as JSON. Nothing is uploaded.
- **Drill-down and chokepoints.** Step from subsystem to supplier, input, customs code and part. Chokepoints carry Build, Partner or Buy options. The turbopump shows reference-model part codes and names only.
- **Ownership and control beyond shares.** Related-party and governance signals appear as graded indicators, never determinations. See [docs/ownership-and-control.md](docs/ownership-and-control.md).

Detail on every layer, with counts and status: [docs/status.md](docs/status.md). Notes tools: [docs/notes-integration.md](docs/notes-integration.md).

A modelled automotive-and-space launch pilot (tier S) shows how a workforce plan reads on the map. It is a model; host companies are candidate stakeholders. See [docs/pilot-model.md](docs/pilot-model.md).

## Run it

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Or open `index.html` directly in any browser. Use "Download data (JSON)" to export the graph in an open format.

On Windows, the notes vault opens with one double-click on `Start Supply Chain Galaxy.cmd`. Check what you download first: [Verify before you run](docs/verify-and-bill-of-materials.md).

## Ownership layer

An ownership layer lists who owns and controls each entry, with the jurisdiction of ownership and control, the evidence tier and the as-at date: [ownership-layer.html](ownership-layer.html), [data/backbone_ownership_layer.json](data/backbone_ownership_layer.json), [docs/ownership-layer.md](docs/ownership-layer.md). 11 entries, 9 Dec 2026.

## Naming a company

Real public names appear because the map records public facts with citations. A name is never a finding. Where a firm is only a candidate, the text says "candidate stakeholder". To correct or remove a record, open an issue or write to the address in SECURITY.md.

## What is not here, by design

No risk scores, criteria, scales, prices, client material, technical data on how any part is designed, made or performs (see CONTRIBUTION-SCOPE.md), and any trade dataset whose licence does not allow redistribution. Build, Partner or Buy bands are graded readings, not determinations.

## Open and closed

Open (Apache-2.0 code, OGL-Canada-2.0 data): grammar, schema, validator, this viewer, mapping data. Closed: evidence engine and criteria, the decision platform, ratings, prices, client work. See LICENSING.md.

## Data licences

| Material | Licence |
|---|---|
| Viewer code | Apache-2.0 |
| Registry and digital-thread records | OGL-Canada-2.0, public sources cited per record |
| Trade context (product complexity, Canada export value and comparative advantage) | Harvard Growth Lab, Atlas of Economic Complexity, CC0 1.0, HS92 4-digit, 2024, retrieved 6 Dec 2026. Cite as: Growth Lab at Harvard University, The Atlas of Economic Complexity |
| Other trade datasets | Not included. Licences differ and are not cleared for redistribution here |

The code and the data licences are separate. See NOTICE and LICENSING.md. The code has no AGPL dependency: it is plain JavaScript in one file.

See also [docs/crosswalk.md](docs/crosswalk.md) (mapping to FollowTheMoney, the Beneficial Ownership Data Standard and the Legal Entity Identifier) and [docs/positioning-and-outreach.md](docs/positioning-and-outreach.md).

## The trade

| | Gives | Gets |
|---|---|---|
| An organisation | Runs it on its own machine. May share public-source records or corrections. Keeps its own data local | A dated, graded public map to start from, with its own data on top. No server, account or outbound calls |
| A contributor | A cited public-source record, a correction or code. Signs the CLA once. Contributions are unpaid; there are no bounties | Credit in the repository history. A map that others correct and extend. A shared record format |
| Together | Evidence, dated and cited | One open, evidence-graded picture of the space supply chain, with a right of correction for every record. Mapping only: no risk scores, criteria or prices |

## Contributing

Contributions arrive as structured records, each with an ID, a public source, an as-of date and an evidence grade, and pass maintainer review (the pattern used by open supply-map projects). Read CONTRIBUTING.md and CONTRIBUTION-SCOPE.md. Sign the CLA on your first pull request. Export-control questions follow EXPORT-CONTROL.md. A contribution never carries ratings, criteria or client material. No steering committee exists yet. Useful first contributions: a public citation for a record, a customs-code check, a missing public supplier, a translation of a source.

---

© 2026 Element Ventures (Canada) Ltd. Code under Apache-2.0 (see LICENSE); data under OGL-Canada-2.0. This is a mapping of public sources, not a determination of ownership or control. Records are as at the dates shown, and every record has a right of correction: open an issue. Not legal or investment advice.

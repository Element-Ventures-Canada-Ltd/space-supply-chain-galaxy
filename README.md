Handling: Unclassified — public

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/ev-mark-water-dark.svg"><img src="brand/ev-mark-water.svg" alt="Element Ventures mark" width="96" height="96"></picture></p>

# Middle Powers Space Supply Chain Map

An open map of space and launch supply chains. It shows who supplies what, who owns and controls each supplier, and the dated, graded evidence behind each record.

The map is one HTML file. No server and no account. Your own records stay in your browser.

**Status, 9 Dec 2026.** Map viewer, linked notes vault and Windows launcher: Built. Local API feed: In build ([docs/api-feed.md](docs/api-feed.md)). Scoring, alerts and agent-proposed records: Planned, undated.

https://github.com/user-attachments/assets/fb637256-1f28-4db2-84d6-43fee11042dc

[Run it](#run-it) · [Contribute a record](#contributing) · [Correct a record](#naming-a-company) · [Status by layer](docs/status.md)

## What you get

- **A dated, graded map to start from.** Every object carries an evidence grade (Confirmed, Reported, Inferred, Speculative), an as-at date and a source. Colour is the grade, read as a likelihood. Diamonds mark jurisdictions of ownership and control.
- **Your own data on top, kept local.** Add suppliers, parts, services and technologies for the session, link them to any object, then export as JSON. Nothing is uploaded.
- **Drill-down and chokepoints.** Step from subsystem to supplier, input, customs code and part. Chokepoints carry Build, Partner or Buy options. The turbopump shows reference-model part codes and names only.
- **Ownership and control beyond shares.** Related-party and governance signals appear as graded indicators. See [docs/ownership-and-control.md](docs/ownership-and-control.md).

Detail on every layer, with counts and status: [docs/status.md](docs/status.md). Notes tools: [docs/notes-integration.md](docs/notes-integration.md).

A modelled automotive-and-space launch pilot (tier S) shows how a workforce plan reads on the map. It is a model; host companies are candidate stakeholders. See [docs/pilot-model.md](docs/pilot-model.md).

## Run it

You need a modern browser (Chrome, Edge, Firefox or Safari). Nothing else is required to open the map.

### Windows, one double-click (map and linked notes)

1. On this page choose **Code**, then **Download ZIP**, and extract it (right-click, **Extract All**). Keep the folder together.
2. Double-click `Start Supply Chain Galaxy.cmd`.
3. Your browser opens the map at http://127.0.0.1:3101/. Each record links to its note, and each note links back to the map. Notes run at http://127.0.0.1:3100/.
4. To stop, run `powershell -ExecutionPolicy Bypass -File tools\start-galaxy.ps1 -Stop` in that folder.

The first run downloads SilverBullet 3.0.1 once from its official release and checks its SHA-256 before use. After that the map and notes run only on this computer, read-only, with no account. Check what you download first: [Verify before you run](docs/verify-and-bill-of-materials.md).

Windows may warn about an unknown publisher, because the scripts are not yet code-signed. Choose **More info**, then **Run anyway**, only for a copy from this repository.

### Any system, map only

Open `index.html` in a browser. Or serve the folder locally:

```bash
git clone https://github.com/element-ventures-canada-ltd/space-supply-chain-galaxy.git
cd space-supply-chain-galaxy
python3 -m http.server 8000
```

Then open http://localhost:8000. Use **Download data (JSON)** in the map to export the graph in an open format.

### Troubleshooting

- Port in use: run `tools\start-galaxy.ps1 -Port 3200 -MapPort 3201`.
- Browser did not open: go to http://127.0.0.1:3101/ yourself.
- Blank page from an extracted ZIP: extract all files first; do not open `index.html` from inside the ZIP.

### Check your copy (contributors)

```bash
python3 tools/build_notes_vault.py --check
python3 tools/test_notes_vault.py
python3 workforce-efile/test_workforce_efile.py
```

These are the same checks CI runs. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Ownership layer

An ownership layer lists who owns and controls each entry, with the jurisdiction of ownership and control, the evidence tier and the as-at date: [ownership-layer.html](ownership-layer.html), [data/backbone_ownership_layer.json](data/backbone_ownership_layer.json), [docs/ownership-layer.md](docs/ownership-layer.md). 11 entries, 9 Dec 2026.

## Naming a company

Real public names appear because the map records public facts with citations. A name is never a finding. Where a firm is only a candidate, the text says "candidate stakeholder". To correct or remove a record, open an issue or write to the address in SECURITY.md.

## Scope

What the map accepts and leaves out is set in [CONTRIBUTION-SCOPE.md](CONTRIBUTION-SCOPE.md).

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

## Acknowledgements and sources

**Data.**
- Harvard Growth Lab, *The Atlas of Economic Complexity* (CC0 1.0): trade context. Cite as: Growth Lab at Harvard University, The Atlas of Economic Complexity.
- Global Legal Entity Identifier Foundation (GLEIF), Level 1 and Level 2 records (CC0 1.0): legal entity names and parent readings.
- U.S. Securities and Exchange Commission, EDGAR: filings used for parent and subsidiary readings.
- USAspending.gov, U.S. Department of the Treasury: federal award records.
- Companies House (UK): company records. Contains public sector information licensed under the Open Government Licence v3.0.
- Government of Canada open data (open.canada.ca), Corporations Canada (ISED) and OrgBook BC: Canadian registry records, cited per record.

Each record carries its own source link and as-at date. Full attribution text: [NOTICE](NOTICE) and [docs/ownership-layer.md](docs/ownership-layer.md).

**Software.**
- [Foam](https://github.com/foambubble/foam) and [SilverBullet](https://github.com/silverbulletmd/silverbullet) (both MIT): the linked notes vault. SilverBullet 3.0.1 is fetched from its official release by the Windows launcher.
- [three.js](https://threejs.org) r128 and OrbitControls (MIT): the reference turbopump viewer. Licence text in `data/reference/tp-mlv-ref/LICENSE-three.txt`.

**Standards and background reading.**
- [FollowTheMoney](https://followthemoney.tech), [Beneficial Ownership Data Standard](https://standard.openownership.org) (Open Ownership) and the [Legal Entity Identifier](https://www.gleif.org) (ISO 17442): the identifier and ownership vocabularies this map lines up with. See [docs/crosswalk.md](docs/crosswalk.md).
- Open Government Licence – Canada 2.0, which covers this repository's data.

Trademarks and names belong to their owners.

See also [docs/crosswalk.md](docs/crosswalk.md) (mapping to FollowTheMoney, the Beneficial Ownership Data Standard and the Legal Entity Identifier) and [docs/positioning-and-outreach.md](docs/positioning-and-outreach.md).

## The trade

| | Gives | Gets |
|---|---|---|
| An organisation | Runs it on its own machine. May share public-source records or corrections. Keeps its own data local | A dated, graded public map to start from, with its own data on top. No server, account or outbound calls |
| A contributor | A cited public-source record, a correction or code. Signs the CLA once. Contributions are unpaid; there are no bounties | Credit in the repository history. A map that others correct and extend. A shared record format |
| Together | Evidence, dated and cited | One open, evidence-graded picture of the space supply chain, with a right of correction for every record. |

## Contributing

Contributions arrive as structured records, each with an ID, a public source, an as-of date and an evidence grade, and pass maintainer review (the pattern used by open supply-map projects). Read CONTRIBUTING.md and CONTRIBUTION-SCOPE.md. Sign the CLA on your first pull request. Export-control questions follow EXPORT-CONTROL.md. A contribution never carries ratings, criteria or client material. No steering committee exists yet. Useful first contributions: a public citation for a record, a customs-code check, a missing public supplier, a translation of a source.

---

© 2026 Element Ventures (Canada) Ltd. Code under Apache-2.0 (see LICENSE); data under OGL-Canada-2.0. Not legal or investment advice.

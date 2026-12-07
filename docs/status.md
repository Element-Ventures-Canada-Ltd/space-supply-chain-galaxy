Handling: Unclassified — public

# What is in the map: status by layer, 7 Dec 2026

A seed map, not a census. Back to the [README](../README.md).

| Layer | Content | Status | Components built |
|---|---|---|---|
| Company, subsystems | Public descriptions of the company and its subsystems | Built | All built |
| Organisations | Named suppliers, candidates, funders and partners, with ownership-and-control notes and "To verify" where unchecked | Built | All built |
| Inputs | Input categories with customs (HS) codes, mappings marked "to verify"; Atlas of Economic Complexity data (CC0, HS92 4-digit, 2024, retrieved 6 Dec 2026): complexity index, top exporters with shares, Canada's rank | Built | All built |
| Jurisdictions | Each organisation linked to the jurisdiction that owns and controls it; foreign parents ringed | Built | All built |
| Other countries' chains | Contribute under `data/` with a provenance file | Planned (undated) | None built |
| Workforce roles | Public job-board roles, including the Supply Chain and Procurement Manager role | Built | All built |
| Home lenses | Capital, Critical input, Supply node, Value at risk, Time. Value at risk shows only an observable fact (foreign parent on record); no scores | Built (scoring Planned) | 5 of 6 built |
| Explorer loop | Sense, Make sense, Decide, Act, Learn are clickable. Sense opens the cluster picker; Make sense opens a node card; Decide shows the Build, Partner or Buy position on record; Act and Learn describe their Planned steps | Sense and Make sense Built; Decide In build; Act and Learn Planned | 2 of 5 built |
| Modelled capital ranges | Yearly capital ranges and FID, COD and launch milestones, placed by date on the Time lens. They are Element Ventures estimates (evidence tier S, speculative), not company statements and not forecasts of any firm's spending. The stated public capital need (about C$500M over 5 to 10 years, tier AS, to verify at source) is shown separately | Built (as at 6 Dec 2026) | All built |
| Guided walk | Opens on Canada, then the five workflows through Sense, Make sense, Decide, Act and Learn, then the Auto-Space Launch Pilot (modelled) and reference launchers (SpaceX, Blue Origin, ULA, Rocket Lab, Relativity: public facts only, each sourced and dated). Skip any time; free exploring stays open | Built | All built |
| Auto-Space Launch Pilot (modelled) | A modelled launch pilot (tier S). Detail in [pilot-model.md](pilot-model.md) | Built (tier S) | 5 of 8 built |
| Role views | Procurement, chief-of-staff and executive-objectives views (illustrative) | Built (preview) | All built (preview) |
| Alerts, what-if scenarios, record editing | | Planned (undated) | 0 of 3 built |
| Privacy-preserving contribution route | An optional way for organisations to contribute evidence without handing over raw records, using federated learning with poisoning defence, designed for pre- and post-quantum security in regulated systems. Interface stub only; no method published | R&D, TRL 4 to 5, in build | Not scored (R&D) |

**"Components built" reads as scope built, not data coverage.** Each figure counts a layer's stated components that are Built on 7 Dec 2026. Eight of 13 scored layers are fully built, three are partial and two have not started; the privacy-preserving route is R&D and is not counted. A built layer is still a seed map, not a census. Coverage outside Canada and the US is thin.

**Six layers of data.** A worked example (the Canada Rocket Company chain, public sources as at 5 Dec 2026); the public registry of the Canadian space sector (`data/registry`, 51 organisations); 397 further organisations from the Element Ventures registry that have a public evidence link (`data/backbone_public_entities.json`; about 380 come from US federal contracting records, shown with no supply link, and presence says nothing about any relationship); two US launchers with public digital-thread records (`data/digital-thread`); global trade in 16 space-relevant product classes, with the top six exporting economies for each in 2024 (`data/atlas_space_inputs_2024.json`); and a modelled pilot. Diamonds mark jurisdictions of ownership and control. Coverage outside Canada and the US is thin: contributions of other countries' chains are open.


---

© 2026 Element Ventures (Canada) Ltd. Code under Apache-2.0 (see LICENSE); data under OGL-Canada-2.0. This is a mapping of public sources, not a determination of ownership or control. Records are as at the dates shown, and every record has a right of correction: open an issue. Not legal or investment advice.

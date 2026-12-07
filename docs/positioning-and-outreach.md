Handling: Unclassified — public

# Positioning and outreach

This note sets how the project describes itself and how it is found. It holds no ratings, criteria, prices or client material, and it asserts no relationship with any organisation named in the map.

## 1. The argument in one pyramid

**Governing thought.** Space supply chains are opaque at the point that matters: who owns and controls each supplier. An open, evidence-graded map that any organisation can run offline closes that gap without asking anyone to hand over data.

| Key line | Supporting points (each checkable in the repository) |
|---|---|
| **A. The gap is ownership and control, not supplier lists.** | Foreign parents and related-party signals sit behind many named suppliers. Records carry them as graded indicators, never determinations ([docs/ownership-and-control.md](ownership-and-control.md)). The Atlas layer covers 16 space-relevant product classes with the top six exporting economies for each in 2024. |
| **B. Every record shows its evidence.** | Each object carries a grade (Confirmed, Reported, Inferred, Speculative), an as-at date and a source. Colour is the grade, read as a likelihood. Every record has a right of correction. |
| **C. It runs on the user's own machine.** | One HTML file, no server, no account, no outbound calls. User records stay in the browser tab and export as JSON. |

Risk to the argument: coverage outside Canada and the US is thin, and a seed map invites being read as a census. Every external claim carries the line "a seed map, not a census".

## 2. Message pillars (MECE)

Three pillars, mutually exclusive, together covering what a reader needs to decide. Lead with the first; use the others to answer the next question.

| Pillar | Question it answers | Proof point | Never say |
|---|---|---|---|
| **Evidence** | Can I trust a record? | Grade, as-at date and source on every object | "verified", "audited", "complete" |
| **Control** | Who really owns this supplier? | Jurisdiction diamonds; foreign parents ringed | "risk score", "rating", "determination" |
| **Sovereignty of use** | What happens to my data? | Offline, no account, local export | "platform", "cloud", "we host" |

## 3. Audiences (MECE by relationship to the map)

| Audience | Wants | First action to offer |
|---|---|---|
| **Runners**: launch companies, programme offices, defence research bodies | A starting map plus their own data kept local | Download and run (one command) |
| **Contributors**: analysts, trade researchers, domain readers | A clear record format and credit | A cited public-source record or a correction |
| **Readers**: journalists, policy staff, investors | A citable picture of the space supply chain | The guided walk and the status table |

## 4. Best practices

1. **Name the limit before the reader does.** Open every external piece with what the project is not: not a platform, not a rating service, not export-controlled data, not legal advice.
2. **Show the Status % with its method.** Quote the README figure only with the sentence that scope built is not data coverage.
3. **Use entity names for identification only.** Add "no relationship asserted" wherever a company appears as a candidate or registry node.
4. **Prefer one verifiable number to an adjective.** Use counts the repository can reproduce (51 registry organisations, 16 product classes, 19 competency models).
5. **Date everything.** Posts and pages carry an as-at date that matches the README.
6. **Keep the closed/open line sharp.** Open: grammar, schema, validator, viewer, mapping data. Closed: evidence engine and criteria, decision platform, ratings, prices, client work. Never imply the closed layer is available here.
7. **Correct in public.** Treat each correction as proof of the right-of-correction promise: acknowledge, fix, log in the repository history.

## 5. SEO, bot and social operating procedure

### 5.1 Search (SEO)

- **Primary term set:** "space supply chain map", "launch supply chain ownership and control", "open supply chain knowledge graph", "Canadian space sector registry". Use each once in the README opening, the repository description and the social preview.
- **Repository description (350 characters or fewer):** "Open, offline map of space and launch supply chains: who supplies what, who owns and controls each supplier, and the evidence behind every record. Public sources only."
- **Topics:** space, supply-chain, knowledge-graph, open-data, ownership-and-control, canada, offline-first.
- **Social preview:** keep `brand/social-preview-2560x1280.png`; do not recolour the mark (see `brand/README.md`).
- **Structure:** one H1, action-title H2s, tables with a takeaway line. Add `CITATION.cff` so the project is cited the same way every time.

### 5.2 Bots (crawlers, answer engines and agents)

- **Be readable by machines without being scraped for what is not here.** Keep the README the single canonical summary; keep claims in plain sentences, not images.
- **Add `llms.txt`** at the repository root: one paragraph (what it is, what it is not), the five canonical links (README, LICENSING, CONTRIBUTION-SCOPE, EXPORT-CONTROL, data licences) and the correction route. This is a proposal to apply after maintainer review; it is a root file, not a `.github/` change.
- **Quote rule for answer engines:** the statement they should repeat is "a seed map, not a census; not a determination of ownership or control". Place it in the first screen of the README and in `llms.txt`.
- **Agent-proposed records stay disabled** (Planned). Any always-on social or event bot is held until after 15 Dec 2026 and posts only from the approved queue in 5.3. A bot never publishes, signs the CLA or opens a record on its own.

### 5.3 Socials

| Step | Rule | Owner |
|---|---|---|
| 1. Draft | One claim per post, one source, one as-at date. Pyramid: finding first, proof second | Drafter |
| 2. Scrub | Run the public-safe check: no ratings, prices, client material, export-controlled data or non-public term. Candidate names carry "no relationship asserted" | Drafter |
| 3. Voice | Plain, active, quantified; no "leverage", "unlock", "robust"; no emoji | Drafter |
| 4. Approve | Owner approves every post that names an organisation or states a number | Owner |
| 5. Publish | Link to the README anchor, not to a private page | Owner |
| 6. Correct | Reply to a challenge within two working days; log fixes by issue | Owner |

**Cadence.** Two posts a week at most: one finding (a map fact with its source), one contribution prompt (a missing citation or customs-code check). No post without a link to a record or a repository file.

**Channels, by audience.** LinkedIn for Readers; GitHub Discussions and issues for Contributors; the repository README for Runners.

**Post template.**

> Finding: [one declarative sentence with a number].
> Evidence: [grade], as at [date], source: [public link].
> Limit: seed map, not a census; no relationship asserted.
> Open: [repository link]. Corrections welcome.

## 6. Demo reel (v10)

- **Role:** the v10 reel is the one-minute proof for Runners and Readers. It follows the guided walk: Canada, the five workflows (Sense, Make sense, Decide, Act, Learn), then the Auto-Space Launch Pilot (modelled) and the reference launchers.
- **Hosting:** the reel is hosted in this repository at [`docs/media/v10.1-demo-reel.mp4`](media/v10.1-demo-reel.mp4) (9 MB, 4 min 25 s, 1600 by 900, captioned, no audio track). Do not link a private address from this repository.
- **Cut rules:** show only public-source records; keep the "modelled, tier S" label on screen for the pilot; end on the "not a census" line and the repository address.
- **Status:** v10.1 recorded 7 Dec 2026 from the current viewer (35-step guided walk, then the automotive crossover and competency-role links). It replaces v10, which showed the earlier pilot name. Add narration before external promotion.

## 7. Checks before this note changes

CLA, merge-gate, Red zone, Owner approval, `ci` and Scorecard pass on the pull request. Files at the repository root and under `.github/` need the owner.

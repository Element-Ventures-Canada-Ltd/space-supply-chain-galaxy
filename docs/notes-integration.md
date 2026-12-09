Handling: Unclassified — public

# Using the Galaxy with Foam and SilverBullet

Status (9 Dec 2026): single-object Markdown export Built; full linked-notes vault Built (generated, checked in CI); live integration with either tool Planned.

Foam and SilverBullet are open-source (MIT) note tools that read plain Markdown with `[[wiki links]]`. The Galaxy page can export any object and its linked objects as Markdown notes, so a team can keep its own working notes next to the map.

## The vault in this repository

The `vault/` folder holds the whole map as linked notes: one page per record and a Home page per workflow, with a `[[wikilink]]` for every link on the map. It is generated from the map data in `index.html` only, and CI fails if it drifts from that data.

**One click (Windows).** Double-click `Start Supply Chain Galaxy.cmd` in the repository root. Your browser opens the vault at http://localhost:3100/. It is read-only, needs no account and listens on this computer only. The first run downloads SilverBullet 3.0.1 from its official release and checks its SHA-256 before use; nothing is installed system-wide. Stop it with `tools\start-galaxy.ps1 -Stop`. Status: Built (Windows only; macOS and Linux Planned, undated).

Or open the folder yourself:

1. Open `vault/` as a Foam workspace (VS Code) or a SilverBullet space, starting at `Home`.
2. Rebuild after a data change: `python3 tools/build_notes_vault.py`. Check it: `python3 tools/build_notes_vault.py --check` and `python3 tools/test_notes_vault.py`.
3. Do not edit generated pages. Put your own notes in a separate folder.

## Export one object

1. Select an object, then click the notes icon in the drill-down strip. The page downloads one `.md` file.
2. Split it on the `# ` headings into one file per note, and put the files in a Foam workspace or a SilverBullet space. Links between notes resolve by title.
3. Add your own notes in the same folder. They stay on your machine.

**Public repository rule.** Use only public or synthetic notes here. Never commit notes from an internal vault. Each exported note carries the source, as-at date and evidence grade of the record, and the line "Indicator, not a determination."

© 2026 Element Ventures (Canada) Ltd.

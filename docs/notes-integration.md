Handling: Unclassified — public

# Using the Galaxy with Foam and SilverBullet

Status (9 Dec 2026): single-object Markdown export Built; full linked-notes vault Built (generated, checked in CI); live two-way link between the map and the notes, through the Windows launcher, In build (code merged on approval; first run on a Windows computer not yet done). Live link on macOS and Linux Planned, undated. Live link with a hosted copy of the map: not offered.

Foam and SilverBullet are open-source (MIT) note tools that read plain Markdown with `[[wiki links]]`. The Galaxy page can export any object and its linked objects as Markdown notes, so a team can keep its own working notes next to the map.

## The vault in this repository

The `vault/` folder holds the whole map as linked notes: one page per record and a Home page per workflow, with a `[[wikilink]]` for every link on the map. It is generated from the map data in `index.html` only, and CI fails if it drifts from that data.

**One click (Windows).** Double-click `Start Supply Chain Galaxy.cmd` in the repository root. Your browser opens the vault at http://localhost:3100/. It is read-only, needs no account and listens on this computer only. The first run downloads SilverBullet 3.0.1 from its official release and checks its SHA-256 before use; nothing is installed system-wide. Stop it with `tools\start-galaxy.ps1 -Stop`. Status: Built (Windows only; macOS and Linux Planned, undated).

**Live link between the map and the notes (Windows, local only).** The launcher also serves the map at http://127.0.0.1:3101/, read-only, next to the notes at http://localhost:3100/. Both listen on this computer only. Nothing is uploaded and nothing is tracked.

- In the map, select a record. Two new icons appear in the drill-down strip: open this record's note in SilverBullet, and open it in Foam (VS Code, when VS Code is installed).
- In every note, the line "On the map" opens the record on the map. The address `http://127.0.0.1:3101/#object=<record id>` works as a bookmark too.
- The map server hands the map one small settings file (`galaxy-config.json`: the notes address and the vault folder). On any other copy of the map, such as a file you opened directly, the two icons do not appear and nothing else changes.
- It serves a fixed list of files only: the map, its reference viewer and the brand images. Stop both with `tools\start-galaxy.ps1 -Stop`.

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

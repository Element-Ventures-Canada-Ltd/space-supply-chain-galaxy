Handling: Unclassified — public

# Verify before you run

Status (9 Dec 2026): signed build provenance and checksum on each release Built (release workflow); signed launcher script (Authenticode) Planned, undated; bundled SilverBullet binary (no download on first run) Planned, undated.

The map is open and the launcher is a short, readable script. You do not need to trust a download: check it.

## Check a release

1. Download the zip and its `.sha256` file from the [Releases page](https://github.com/element-ventures-canada-ltd/space-supply-chain-galaxy/releases).
2. Compare the hash. In PowerShell: `Get-FileHash .\<file>.zip -Algorithm SHA256`, then compare with the `.sha256` file.
3. Check the build provenance, which shows the zip was built by this repository's release workflow from the tagged commit: `gh attestation verify .\<file>.zip --repo Element-Ventures-Canada-Ltd/space-supply-chain-galaxy`.
4. Windows marks files downloaded through a browser and may warn about an unknown publisher, because the scripts are not yet code-signed. After steps 2 and 3 pass, run `Get-ChildItem -Recurse . | Unblock-File` in the unzipped folder. A `git clone` does not trigger the warning.

## What the launcher does

`Start Supply Chain Galaxy.cmd` runs `tools/start-galaxy.ps1`. Read it first; it is about 50 lines. It:

- downloads SilverBullet 3.0.1 from its official release on first run, and refuses to use it unless the SHA-256 below matches;
- serves `vault/` read-only on 127.0.0.1 (this computer only), with no account and no outbound calls after the download;
- installs nothing system-wide; its files sit in `%LOCALAPPDATA%\SupplyChainGalaxy`.

## Bill of materials

| Component | Version | Source | SHA-256 | Licence |
|---|---|---|---|---|
| SilverBullet server, Windows x86-64 | 3.0.1 | github.com/silverbulletmd/silverbullet/releases/tag/3.0.1 | d34ffbfcc9e11e53ca559491b3fa44de8604420911c5342f0804a0aa051ff458 | MIT |

The hash is the SHA-256 GitHub publishes for that release file, checked on 9 Dec 2026. To upgrade, change the version and hash in `tools/start-galaxy.ps1` in a pull request; new package versions wait 30 days after release before adoption.

Report a security issue as described in [SECURITY.md](../SECURITY.md).

© 2026 Element Ventures (Canada) Ltd. Provided as is, without warranty; not legal or security advice.

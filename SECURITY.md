Handling: Unclassified — public

# Security

Report vulnerabilities privately through GitHub's **Report a vulnerability** button on the Security tab of this repository. Do not open a public issue.

Do not submit confidential, export-controlled or personal information to this repository in any form, including in a vulnerability report.

## Verifying a download

Each release bundle is built by GitHub Actions from the tagged commit and carries a signed build-provenance attestation. Before you install a bundle, check it with the GitHub CLI:

```
gh attestation verify space-supply-chain-galaxy-<tag>.zip --repo Element-Ventures-Canada-Ltd/space-supply-chain-galaxy
```

A bundle that fails this check did not come from this repository's release workflow. Do not use it, and report it as above.

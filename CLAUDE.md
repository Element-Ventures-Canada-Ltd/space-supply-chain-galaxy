Handling: Unclassified — public

# CLAUDE.md

Instructions for AI coding agents working in this repository. Human contributors: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Commit identity

`main` requires a signed CLA, passing checks and, for red-zone changes, the owner's approval. Pull request commits do not need to be signed: `main` accepts squash merges only, and GitHub signs every squash commit it creates.

1. **Author commits as the Responsible Person.** [CLA.md](CLA.md) treats a contribution made through an AI agent as made by the person who authorized it. Set the author to that person's GitHub identity, for example `git commit --author="TLS-sys <330289023+TLS-sys@users.noreply.github.com>"`. Never leave the author as the agent's own identity: the CLA bot does not allowlist it.
2. **Credit the agent as co-author.** End the commit message with a `Co-Authored-By:` trailer naming the agent.
3. **Do not use `--no-verify`.** Signing commits is welcome where the session provides a key, but it is not a merge requirement.
4. **Fix a failing pull request on its own branch.** Do not open a replacement pull request for a CLA or check failure.

## Branches and merging

- Never commit or push to `main`. Work on a feature branch and open a pull request.
- Changes under `.github/`, `CODEOWNERS`, licence, governance and handling files need the owner's approval. Do not weaken the CLA, merge-gate, red-zone or owner-approval checks to get a pull request through.
- If the CLA check fails, the contributor posts the signing comment themselves. An agent never signs the CLA on the owner's behalf without an explicit instruction from the owner in that conversation.

## Checks to confirm before reporting a pull request ready

CLA, merge-gate, Red zone, Owner approval, `ci` and Scorecard all pass.

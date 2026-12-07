Handling: Unclassified — public

# CLAUDE.md

Instructions for AI coding agents working in this repository. Human contributors: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Commit identity and signing

`main` requires signed, verified commits and a signed CLA. A pull request whose commits fail either rule cannot merge, and opening a replacement pull request does not fix it. Follow these rules on every branch.

1. **Author commits as the Responsible Person.** [CLA.md](CLA.md) treats a contribution made through an AI agent as made by the person who authorized it. Set the author to that person's GitHub identity, for example `git commit --author="TLS-sys <330289023+TLS-sys@users.noreply.github.com>"`. Never leave the author as the agent's own identity.
2. **Credit the agent as co-author.** End the commit message with a `Co-Authored-By:` trailer naming the agent.
3. **Sign every commit.** Use the signing key the session provides. Do not disable `commit.gpgsign`. Do not use `--no-verify`.
4. **Keep each pull request to one commit** unless the history is meant to be kept. If a pull request holds unverified commits, squash them into one signed commit with the same tree and force-push that feature branch with `--force-with-lease`.
5. **Fix a failing pull request on its own branch.** Do not open a replacement pull request for a signing or CLA failure.

## Branches and merging

- Never commit or push to `main`. Work on a feature branch and open a pull request.
- Changes under `.github/`, `CODEOWNERS`, licence, governance and handling files need the owner's approval. Do not weaken the CLA, merge-gate, red-zone or owner-approval checks to get a pull request through.
- If the CLA check fails, the contributor posts the signing comment themselves. An agent never signs the CLA on the owner's behalf without an explicit instruction from the owner in that conversation.

## Checks to confirm before reporting a pull request ready

CLA, merge-gate, Red zone, Owner approval and `ci` all pass, and the head commit shows as verified.

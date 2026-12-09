#!/usr/bin/env python3
"""Handling: Unclassified — public

Checks on the generated notes vault (vault/): one page per record, every
[[wikilink]] resolves, every page is marked, and banned words are absent.
Run after `python3 tools/build_notes_vault.py`.
"""
import re
import sys
from urllib.parse import quote
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_notes_vault as b  # noqa: E402

BANNED = [r"\boffline\b", r"\bprove[sd]?\b", r"\bproofs?\b", r"\bverified\b", r"second brain"]
LINK = re.compile(r"\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]")


def main():
    data, _ = b.load()
    pages = {p.stem: p.read_text(encoding="utf-8") for p in b.OUT.glob("*.md")}
    errs = []
    for n in data["nodes"]:
        if b.fname(n["id"]) not in pages:
            errs.append("no page for record " + n["id"])
    for n in data["nodes"]:
        text = pages.get(b.fname(n["id"]), "")
        if "(%s#object=%s)" % (b.MAP_URL, quote(n["id"], safe="")) not in text:
            errs.append("%s: no link back to the map" % n["id"])
    for name, text in pages.items():
        if not text.startswith("---\n"):
            errs.append(name + ": missing front matter")
        if b.HANDLING not in text:
            errs.append(name + ": missing handling line")
        for t in LINK.findall(text):
            if t not in pages:
                errs.append("%s: broken link [[%s]]" % (name, t))
        for pat in BANNED:
            if re.search(pat, text, re.I):
                errs.append("%s: banned wording %s" % (name, pat))
    for l in data["links"]:
        a, c = b.fname(l["a"]), b.fname(l["b"])
        if "[[%s|" % c not in pages.get(a, "") or "[[%s|" % a not in pages.get(c, ""):
            errs.append("link not on both pages: %s - %s" % (l["a"], l["b"]))
    if errs:
        print("\n".join(errs[:40]))
        return 1
    print("notes vault tests passed (%d pages, %d links)." % (len(pages), len(data["links"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())

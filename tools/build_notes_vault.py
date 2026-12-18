#!/usr/bin/env python3
"""Handling: Unclassified — public

Builds the Middle Powers Space Supply Chain Map notes vault (`vault/`).

The vault is a folder of plain Markdown pages with [[wikilinks]]. It opens in
Foam (VS Code) or SilverBullet, and in any editor that reads Markdown.

Source: index.html only (the object and link data the map itself draws, plus the
map's own workflow, Build/Partner/Buy and category code, evaluated unchanged).
Nothing else is read. The pages are a generated view: edit the data, not the vault.

    python3 tools/build_notes_vault.py            # write vault/
    python3 tools/build_notes_vault.py --check    # fail if vault/ differs from the data
"""
import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import quote
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "index.html"
OUT = ROOT / "vault"
HANDLING = "Handling: Unclassified — public"
TITLE = "Milky Way"
LEGAL = "Element Ventures (Canada) Ltd."
REPO = "https://github.com/element-ventures-canada-ltd/space-supply-chain-galaxy"
MAP_URL = "http://127.0.0.1:3101/"  # the local map server started by "Start Supply Chain Galaxy.cmd"
DEFAULT_ASOF = "7 Dec 2026"  # as-at date the viewer prints on every Build/Partner/Buy reading

GRADE = {"C": "Confirmed", "R": "Reported", "I": "Inferred", "S": "Speculative", "": "Not graded"}
TYPE = {"cmp": "Milestone (modelled)", "card": "Risk card", "role": "Workforce role", "co": "Company",
        "sub": "Subsystem", "org": "Organisation", "in": "Input with customs code",
        "frame": "Gap or unnamed slot", "fund": "Funder", "pool": "Shared pool"}
LINK_KIND = {"sup": "Supply", "own": "Ownership, control or family", "role": "Occupation",
             "in": "Input", "fund": "Funding", "shared": "Shared"}
BAND = {"H": "High", "M": "Medium", "L": "Low"}
XS = ["Not recorded", "No licence needed", "Licence required", "Controlled item", "Under review"]
CS = ["Not recorded", "Evidence on file", "Gap found", "Under review"]

# Node helper: evaluates the viewer's own definitions so the vault cannot drift from them.
NODE_JS = r"""
const vm=require('vm');const fs=require('fs');
const src=fs.readFileSync(0,'utf8');const {html,nodes}=JSON.parse(src);
function slice(a,b){const i=html.indexOf(a);const j=html.indexOf(b,i);if(i<0||j<0)throw new Error('marker missing: '+a);return html.slice(i,j)}
const ctx={};ctx.window=ctx;vm.createContext(ctx);
vm.runInContext(slice('window.CATS=','window._cimg'),ctx);
vm.runInContext(slice('const WFS=[','let WFK=null;').replace('const WFS=','window.WFS='),ctx);
const out={cats:ctx.window.CATS,vr:ctx.window.VR,wfs:ctx.window.WFS,cat:{}};
nodes.forEach(n=>{out.cat[n.id]=ctx.window.catOf(n)});
process.stdout.write(JSON.stringify(out));
"""


def load():
    html = SRC.read_text(encoding="utf-8")
    i = html.index("const D={")
    data, _ = json.JSONDecoder().raw_decode(html[i + len("const D="):])
    res = subprocess.run(["node", "-e", NODE_JS], input=json.dumps({"html": html, "nodes": data["nodes"]}),
                         capture_output=True, text=True, check=True)
    return data, json.loads(res.stdout)


def fname(node_id):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", node_id).strip("-")


def wl(by_id, node_id):
    n = by_id[node_id]
    return "[[%s|%s]]" % (fname(node_id), re.sub(r"[\[\]|#^]", " ", n["l"]).strip())


def fm(**kw):
    lines = ["---"]
    for k, v in kw.items():
        lines.append("%s: %s" % (k, json.dumps(v, ensure_ascii=False)))
    lines.append("---")
    return "\n".join(lines) + "\n"


def wf_file(i, w):
    slug = re.sub(r"[^a-z0-9]+", "-", w["n"].lower()).strip("-")
    return "Workflow-%d-%s" % (i, slug)


def node_page(n, by_id, nb, cat, ex):
    cats, vr, wfs = ex["cats"], ex["vr"], ex["wfs"]
    k = ex["cat"][n["id"]]
    wi = next(i for i, w in enumerate(wfs, 1) if w["k"] == k) if any(w["k"] == k for w in wfs) else None
    wname = cats[k][0]
    wpage = wf_file(wi, wfs[wi - 1]) if wi else None
    v = vr.get(n["id"])
    grade = GRADE.get(n["g"], "Not graded")
    tags = ["map", "type/" + n["t"], "workflow/" + k] + (["bottleneck"] if v and v[1] == "H" else [])
    out = fm(title=n["l"], id=n["id"], type=TYPE.get(n["t"], n["t"]), workflow=wname,
             evidence_grade=grade, as_at=n["a"], handling="Unclassified — public", tags=tags)
    out += "\n# %s\n\n%s\n\n" % (re.sub(r"[\[\]|#^]", " ", n["l"]).strip(), HANDLING)
    out += n["d"].strip() + "\n\n"
    out += "## Record\n\n"
    out += "- Type: %s\n" % TYPE.get(n["t"], n["t"])
    out += "- Workflow: [[%s|%s]]\n" % (wpage, wname)
    out += "- Evidence grade: %s\n- As at: %s\n- Source: %s\n" % (grade, n["a"], n["s"])
    out += "- On the map: [Open this record on the map](%s#object=%s) (works while Start Supply Chain Galaxy is running)\n" % (MAP_URL, quote(n["id"], safe=""))
    if n.get("ctl"):
        out += "- Ownership and control: %s\n" % n["ctl"]
    if n.get("mb"):
        out += "- Make, partner or buy (as stated): %s\n" % n["mb"]
    if n.get("hs"):
        out += "- Customs code: %s\n" % ", ".join(str(p[0]) for p in n["hs"])
    if n.get("xs"):
        out += "- Export status: %s\n" % XS[n["xs"]]
    if n.get("cs"):
        out += "- Compliance: %s\n" % CS[n["cs"]]
    if n.get("lc"):
        out += "- Launch class: %s\n" % ", ".join(n["lc"])
    if n.get("due"):
        out += "- Date on the map: %s\n" % n["due"]
    out += "\n## Build, Partner or Buy reading\n\n"
    if v:
        out += ("- Reading: **%s**\n- Value at risk: %s\n- Basis: %s\n"
                "- An Element Ventures (Canada) Ltd. reading (tier S, analyst judgment), as at %s. "
                "A signal of value at risk, not a determination, a rating or advice. Open to correction.\n"
                % (v[0], BAND[v[1]], v[2], DEFAULT_ASOF))
    else:
        out += "Unscored: no public basis recorded for a Build, Partner or Buy reading.\n"
    if n.get("xv"):
        out += "\n## Exploded view (reference model, part codes and names only)\n\n"
        for pid, code, name, st, gap in n["xv"]:
            out += "- %s %s: %s%s\n" % (wl(by_id, pid) if pid in by_id else code, name, st, " (gap)" if gap else "")
    if n.get("rp"):
        out += "\n## Related-party signals\n\n"
        for r in n["rp"]:
            out += "- %s: %s (%s, as at %s; source: %s)\n" % (r["k"], r["w"], GRADE.get(r["g"], r["g"]), r["a"], r["s"])
    if n.get("cov"):
        c = n["cov"]
        out += "\n## Coverage\n\n- Organisations in the public-source export: %s\n- With a control jurisdiction on record: %s\n- Naming an ultimate parent: %s\n" % (c["total"], c["ca"], c["parent"])
    out_l, in_l = [], []
    for kind, lab, g, other, direction in nb[n["id"]]:
        line = "- %s: %s%s%s" % (LINK_KIND.get(kind, kind), wl(by_id, other),
                                  (" — " + lab) if lab else "", " (%s)" % GRADE[g] if g else "")
        (out_l if direction == "out" else in_l).append(line)
    for title, lst in (("Links from this record", out_l), ("Links to this record", in_l)):
        if lst:
            out += "\n## %s\n\n%s\n" % (title, "\n".join(sorted(lst)))
    out += "\n---\n\nIndicator, not a determination. Corrections welcome: %s/issues\n" % REPO
    return out


def build():
    data, ex = load()
    nodes, links, watch = data["nodes"], data["links"], data["watch"]
    by_id = {n["id"]: n for n in nodes}
    names = {}
    for n in nodes:
        f = fname(n["id"])
        if f in names:
            raise SystemExit("file name collision: %s and %s" % (names[f], n["id"]))
        names[f] = n["id"]
    nb = defaultdict(list)
    for l in links:
        nb[l["a"]].append((l["k"], l["lab"], l["g"], l["b"], "out"))
        nb[l["b"]].append((l["k"], l["lab"], l["g"], l["a"], "in"))
    files = {}
    for n in nodes:
        files[fname(n["id"]) + ".md"] = node_page(n, by_id, nb, ex["cat"], ex)

    wfs, vr, cats = ex["wfs"], ex["vr"], ex["cats"]
    for i, w in enumerate(wfs, 1):
        k = w["k"]
        mem = [n for n in nodes if ex["cat"][n["id"]] == k]
        page = fm(title="Workflow %d: %s" % (i, w["n"]), handling="Unclassified — public",
                  tags=["map", "workflow/" + k])
        page += "\n# Workflow %d: %s\n\n%s\n\n" % (i, w["n"], HANDLING)
        page += "Objectives served: %s.\n\nHub record: %s\n\n" % (w["o"], wl(by_id, w["hub"]))
        scored = sorted([n for n in mem if n["id"] in vr], key=lambda n: ("HML".index(vr[n["id"]][1]), n["l"]))
        page += "## Build, Partner or Buy readings in this workflow\n\n"
        if scored:
            for n in scored:
                v = vr[n["id"]]
                page += "- %s: **%s**, %s value at risk. %s\n" % (wl(by_id, n["id"]), v[0], BAND[v[1]], v[2])
            page += "\nAn Element Ventures (Canada) Ltd. reading (tier S, analyst judgment), as at %s. A signal of value at risk, not a determination, a rating or advice. Open to correction.\n\n" % DEFAULT_ASOF
        else:
            page += "None: no public basis recorded.\n\n"
        page += "## Workforce roles and simulation fit\n\n"
        for rid, band, txt in w["r"]:
            page += "- %s: %s simulation fit. %s\n" % (wl(by_id, rid), BAND[band], txt)
        page += "\n## All records in this workflow (%d)\n" % len(mem)
        bytype = defaultdict(list)
        for n in mem:
            bytype[TYPE.get(n["t"], n["t"])].append(n)
        for t in sorted(bytype):
            page += "\n### %s (%d)\n\n" % (t, len(bytype[t]))
            page += "\n".join("- " + wl(by_id, n["id"]) for n in sorted(bytype[t], key=lambda n: n["l"])) + "\n"
        page += "\n[[Home]]\n\n---\n\nIndicator, not a determination. Corrections welcome: %s/issues\n" % REPO
        files[wf_file(i, w) + ".md"] = page

    home = fm(title=TITLE, handling="Unclassified — public", tags=["map", "home"])
    home += "\n# %s\n\n%s\n\n" % (TITLE, HANDLING)
    home += ("Milky Way is the Middle Powers Space Supply Chain Map as linked notes. An open map of space and defence critical-input supply chains: who supplies what, the jurisdiction of "
             "ownership and control behind each supplier, and the dated, graded evidence. This folder is the same "
             "map as linked notes: %d pages, one per record, with a wikilink for each link on the map.\n\n"
             % len(nodes))
    home += "## Start from a workflow\n\n"
    for i, w in enumerate(wfs, 1):
        home += "%d. [[%s|%s]]: %s\n" % (i, wf_file(i, w), w["n"], w["o"])
    home += "\n[Open the map](%s) (works while Start Supply Chain Galaxy is running). Each record page links back to its place on the map, and the map opens each record's note here.\n" % MAP_URL
    home += "\n## Dates to watch\n\n"
    for x in watch:
        home += "- %s: %s %s\n" % (x["w"], x["t"], wl(by_id, x["n"]))
    home += ("\n## How to use\n\n"
             "1. Open this folder as a vault in Foam (VS Code) or as a space in SilverBullet, or read the pages in any Markdown editor.\n"
             "2. Each page opens with its evidence grade, as-at date and source. Follow the links.\n"
             "3. Add your own notes in new files next to these. Do not edit generated pages: they are rebuilt from the map data with `python3 tools/build_notes_vault.py`.\n\n"
             "Evidence grades: Confirmed, Reported, Inferred, Speculative. Rank readings are Build, Partner or Buy with a High, Medium or Low value-at-risk band. Records with no public basis are unscored.\n\n"
             "---\n\n© 2026 %s\n" % LEGAL)
    files["Home.md"] = home
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if vault/ differs from the data")
    args = ap.parse_args()
    files = build()
    if args.check:
        have = {p.name: p.read_text(encoding="utf-8") for p in OUT.glob("*.md")} if OUT.is_dir() else {}
        bad = []
        for name in sorted(set(files) | set(have)):
            if name not in have:
                bad.append("missing: " + name)
            elif name not in files:
                bad.append("stale: " + name)
            elif have[name] != files[name]:
                d = "".join(list(difflib.unified_diff(have[name].splitlines(True), files[name].splitlines(True), "vault/" + name, "expected/" + name))[:12])
                bad.append("differs: " + name + "\n" + d)
        if bad:
            print("vault/ does not match index.html data. Run: python3 tools/build_notes_vault.py\n")
            print("\n".join(bad[:20]))
            return 1
        print("vault/ matches the data (%d pages)." % len(files))
        return 0
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8", newline="\n")
    print("wrote %d pages to %s" % (len(files), OUT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

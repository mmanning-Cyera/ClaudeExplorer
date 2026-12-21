#!/usr/bin/env python3
"""Build a single self-contained HTML file from template/index.template.html and a data file.

Usage: python3 build.py data/example.json [-o dist/index.html]
Standard library only. Prints warnings for common data mistakes.
"""
import argparse, html, json, os, sys

TAGS = {"ok", "warn", "bad", "neu"}
ICONS = {"cal","mail","db","note","clock","bot","chat","folder","table","page","plug","layers","star","broom"}

def check(data):
    warns, ids, col_of = [], set(), {}
    for ci, col in enumerate(data.get("columns", [])):
        for p in col:
            for it in p.get("items", []):
                c = it.get("card")
                if not c: continue
                if c.get("id"):
                    if c["id"] in ids: warns.append("duplicate card id: " + c["id"])
                    ids.add(c["id"]); col_of[c["id"]] = ci
                if c.get("icon", "note") not in ICONS: warns.append("unknown icon %r on card %r" % (c.get("icon"), c.get("title")))
                if c.get("tag") and c["tag"][0] not in TAGS: warns.append("unknown tag class %r on card %r" % (c["tag"][0], c.get("title")))
    for e in data.get("edges", []):
        for end in e[:2]:
            if end not in ids: warns.append("edge uses unknown card id: " + end)
        if e[0] in col_of and e[1] in col_of and col_of[e[1]] <= col_of[e[0]]:
            warns.append("edge %s -> %s does not run left to right, so it will not draw" % (e[0], e[1]))
    return warns

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data"); ap.add_argument("-o", "--out", default="dist/index.html")
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = open(os.path.join(here, "template", "index.template.html"), encoding="utf-8").read()
    data = json.load(open(a.data, encoding="utf-8"))
    for w in check(data): print("warning:", w, file=sys.stderr)
    meta = data.get("meta", {})
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    marker = '<script type="application/json" id="setup-data">null</script>'
    if marker not in tpl: sys.exit("template marker not found")
    out = tpl.replace(marker, '<script type="application/json" id="setup-data">' + payload + '</script>')
    out = out.replace("__TITLE__", html.escape(meta.get("title", "Setup explorer")))
    out = out.replace("__DESCRIPTION__", html.escape(meta.get("description", "Interactive map of a Claude setup."), quote=True))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(out)
    print("wrote", a.out, "(%d bytes)" % len(out.encode("utf-8")))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Layout smoke test for a built page. Needs: pip install playwright && playwright install chromium

Usage: python3 tools/check_layout.py dist/example.html
Checks at 1920, 1440 and 1180px wide (wires drawn, no card wider than its panel),
at 1000px (wires hidden), and that click-to-trace highlights wires.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright

path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "dist/example.html").resolve()
bad = False
def ok(cond, msg):
    global bad
    print(("PASS " if cond else "FAIL ") + msg); bad = bad or not cond

with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (1920, 1440, 1180, 1000):
        pg = b.new_page(viewport={"width": w, "height": 1000}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(path.as_uri()); pg.wait_for_timeout(500)
        wires = pg.evaluate("document.querySelectorAll('path.w').length")
        over = pg.evaluate("""[...document.querySelectorAll('details.card')].filter(c=>{
            const pr=c.closest('.panel').getBoundingClientRect(), r=c.getBoundingClientRect(); return r.right>pr.right+1}).length""")
        ok(not errs, "%dpx: no script errors %s" % (w, errs or ""))
        ok(over == 0, "%dpx: no card overflows its panel" % w)
        ok((wires > 0) if w >= 1100 else (wires == 0), "%dpx: %d wires %s" % (w, wires, "drawn" if w >= 1100 else "(hidden below 1100px)"))
        if w == 1440:
            first = pg.evaluate("document.querySelector('path.w').dataset.a")
            pg.click("#%s summary" % first); pg.wait_for_timeout(300)
            ok(pg.evaluate("document.querySelectorAll('path.w.sel').length") > 0, "click-to-trace highlights wires from %s" % first)
            pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
            ok(pg.evaluate("document.querySelectorAll('path.w.sel').length") == 0, "Esc clears the trace")
        pg.close()
sys.exit(1 if bad else 0)

# Spec

What the page is and how it behaves, in enough detail to rebuild it. The reference implementation is `template/index.template.html`.

## Purpose
One self-contained HTML file that maps a person's Claude setup. No external requests, no libraries. Content comes from one embedded JSON block (`<script type="application/json" id="setup-data">`). With no embedded data it fetches `data/example.json` (for local editing only).

## Look
- Dark purple theme. Accent default `#a048d9`, overridden by `meta.accent`. Everything accent-coloured uses `var(--accent)` and `color-mix`.
- Helvetica Neue stack. Base text 14px, scaling with width on large screens.
- Tag colours: ok green, warn amber, bad red, neu grey.

## Structure
- Header: eyebrow, title, intro line, detail-level buttons (Overview, Compact, Cards, Full), usage legend and note.
- Map: a three-column grid (sources, processing, outputs). Each column is a stack of panels. Panels and cards are `<details>` elements.
- Below the map: a separator labelled `meta.referenceLabel`, then reference panels. They sit outside the flow and have no wires.
- Panel header: title, optional `sub`, summary tags when collapsed, chevron.
- Card: icon, title, sub line, tag; body blocks when open (paragraph, meta line, list, chips, tree).

## Detail levels
1. Overview: panels collapsed, summary tags visible.
2. Compact: panels open, cards collapsed.
3. Cards: panels open, cards open without long bodies.
4. Full: everything open.
The current level button gets the accent fill.

## Wires
- SVG overlay positioned over the map, `pointer-events:none`, drawn by JS from `edges`.
- Right-angled paths: leave the source card's right edge, run to a vertical lane in the gutter, run to the target's left edge. Parallel wires get separate lanes so they do not overlap.
- Left to right only. An edge whose target is not in a column to the right is not drawn (and `build.py` warns).
- Dashed, animated (stroke-dashoffset). Animation stops under `prefers-reduced-motion`.
- Arrowhead at the target. For `"bi"` edges, also at the source (`orient="auto-start-reverse"`).
- Redrawn on resize, on panel or card toggle, and after fonts load.

## Click to trace
- Clicking a card selects it. Every edge upstream and downstream is drawn in the accent colour (`sel`), connected cards get `flow`, and all other wires dim.
- Click the same card again, click empty space, or press Esc to clear.
- Clicking inside a card's open body (links, text selection) does not trace.

## Responsive
- Width 1100px and above: three columns with wires.
- Below 1100px: one column, wires hidden, `meta.narrowNote` shown.
- No card may be wider than its panel at any width (`minmax(0,1fr)`, `min-width:0`).

## Accessibility
- Summaries are focusable with visible focus. Buttons are real buttons. Colour is never the only signal: tags carry text.

## Acceptance
`python3 build.py data/example.json -o dist/example.html` is warning free, and `tools/check_layout.py` passes: no script errors, no card overflow at 1920, 1440, 1180 and 1000px, wires drawn at 1100px and above and none below, click-to-trace works, Esc clears.

# Setup explorer

A single-page, interactive map of how your own Claude setup fits together: data sources, scheduled tasks, agents, the pages or files they feed, and what is idle. Panels collapse, animated wires show the flow, and clicking a card traces everything upstream and downstream.

The kit contains no one's data. Claude discovers your setup, builds your page and keeps it on your machine.

## Quick start
1. Open Claude Code in an empty folder.
2. Paste the prompt in [PROMPT.md](PROMPT.md).
3. Answer the five questions it asks (defaults are fine).
4. Open `dist/index.html`, or let Claude publish it to AI Studio (`docs/PUBLISH.md`).

The prompt downloads this kit once. After that everything runs locally and nothing is sent back.

## How it works
1. Download the kit once, then remove its git link.
2. Claude reads what it can see, then asks five short questions.
3. It discovers your setup, writes `private/setup.json`, builds the page and checks it.
4. You review it once: "what looks wrong or missing?"

## What is in here
- `PROMPT.md`: the single prompt.
- `CLAUDE.md`: the brief Claude follows.
- `template/index.template.html`: the page, with no content.
- `build.py`: embeds your data and writes one HTML file. Standard library only.
- `data/example.json`: fictional example of the data format.
- `docs/`: questions, discovery method, scoring, spec, decisions, data format, hosting, refresh.
- `skills/setup-explorer/SKILL.md`: the method as a reusable skill.
- `tools/check_layout.py`: optional layout test (needs Playwright).

## Privacy
- `private/` and `dist/` are git-ignored. Your data file and page stay with you.
- Anything Claude cannot see is listed as "not visible to me", never guessed.
- Keep the page internal. It names your tools and automations.

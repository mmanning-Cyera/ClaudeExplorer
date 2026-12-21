# Claude Explorer

A single-page, interactive map of how your own Claude setup fits together: data sources, scheduled tasks, agents, the pages or files they feed, and what is idle. Panels collapse, animated wires show the flow, and clicking a card traces everything upstream and downstream.

The kit contains no one's data. Claude finds your setup, builds your page and keeps it on your machine.

## Quick start
1. Open Claude Code.
2. Paste the prompt in [PROMPT.md](PROMPT.md).
3. Review the page. It asks one question at the end: what looks wrong or missing.
4. Open `dist/index.html`, or say yes when Claude offers to publish it to AI Studio ([docs/PUBLISH.md](docs/PUBLISH.md)).

Needs `git` and Python 3.9 or later. No other packages and no accounts.

## What it reads
Only what the session can already see. It reads, read only:
- The names of your connected tools, and whether each can read or write.
- Scheduled tasks: name, schedule, last run result, and which tools each one really uses.
- AI Studio agents and pages if that connector is present: names and 7-day run counts.
- Local config: names of skills, plugins, agents, and project and memory files.

## What it does not do
- It does not copy prompts, message text, call content, customer data, personal data or credentials into the page.
- It does not upload, send or publish anything unless you say yes.
- It does not change any tool, task or file outside its own folder.
- It does not guess. Anything it cannot see is listed as "not visible to me".
- Nothing is written back to this repository. The repo is only a one-time source.

## How it works
1. Download the kit once.
2. Claude reads what it can see and builds with sensible defaults. It does not stop to ask first.
3. It finds your setup, writes `private/setup.json`, builds the page and checks it.
4. You review it once: "What looks wrong or missing?"

## What is in here
- `PROMPT.md`: the single prompt.
- `CLAUDE.md`: the brief Claude follows.
- `template/index.template.html`: the page, with no content.
- `build.py`: embeds your data and writes one HTML file. Standard library only.
- `data/example.json`: fictional example of the data format.
- `docs/`: defaults, discovery method, scoring, spec, decisions, data format, hosting, publish, refresh.
- `skills/setup-explorer/SKILL.md`: the method as a reusable skill.
- `tools/check_layout.py`: optional layout test (needs Playwright).

## Privacy
- `private/` and `dist/` are git-ignored. Your data file and page stay with you.
- The page names your tools and automations. Keep it internal.

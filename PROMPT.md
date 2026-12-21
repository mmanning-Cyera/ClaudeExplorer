# The single prompt

Paste this into Claude Code, in an empty folder. It is the only thing you need.

```
I want to build a Setup explorer: a single-page, interactive map of my own Claude setup (sources, scheduled tasks, agents and the pages or files they feed).

1. Download the kit once: run `git clone --depth 1 https://github.com/mmanning-Cyera/channel-se-setup-explorer.git setup-explorer`, then `rm -rf setup-explorer/.git` and `cd setup-explorer`. Removing .git means nothing can be pushed back and the kit runs locally from then on.
2. Read CLAUDE.md in that folder and follow it exactly. It tells you how to read what you can see, ask me five short questions, discover my setup, write private/setup.json, build, check and show me the page.
3. Use only my own setup. Do not invent anything. Anything you cannot see goes under "not visible to me".
4. Keep everything on this machine. Do not commit, push, share or publish anything unless I ask.
```

## Notes for the person pasting it
- Needs `git` and Python 3. Playwright is optional (layout check only).
- The repo has a single branch, `main`. If the repo is renamed, GitHub redirects the old URL, but update the URL here anyway.
- After step 1 the folder is yours. Nothing connects back to where it came from.

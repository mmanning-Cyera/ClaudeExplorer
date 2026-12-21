# The single prompt

Paste this into Claude Code, in any folder:

```
Set up and run Claude Explorer on my computer.
1. Clone https://github.com/mmanning-Cyera/ClaudeExplorer into a new folder.
2. Read README.md and CLAUDE.md, then tell me in two lines what it does and what it reads.
3. Follow CLAUDE.md: ask me five short questions, find my own setup, write private/setup.json, then run python3 build.py private/setup.json -o dist/index.html and open dist/index.html.
Claude Explorer reads only what this session can already see (connected tools, scheduled tasks, agents, local config) and builds a map page on this computer. It uploads nothing and publishes nothing unless I say yes. Don't edit or delete anything in my tools or files outside the new folder, don't install other packages, don't push anything to GitHub, and don't send my data anywhere. If git or python3 is missing, tell me how to install it and stop.
```

## Notes
- Needs `git` and Python 3.9 or later. Playwright is optional (layout check only).
- The repo is only a one-time source. Nothing is written back.

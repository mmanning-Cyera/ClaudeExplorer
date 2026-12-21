# Design decisions

Why it is built this way. Change these only on purpose.

- **One file, no dependencies.** The page is a single HTML file with data embedded. It opens anywhere, offline, and cannot leak requests.
- **Data, not code.** All content is in one JSON file. The template stays generic, so the same kit serves everyone and the data file never needs to be shared.
- **Standard-library build.** `build.py` needs only Python 3. Playwright is optional and only for the layout check.
- **Left to right wires.** Sources, then processing, then outputs. It reads like a sentence and keeps wire routing simple. A back-link is a sign the columns are wrong.
- **Trace, not just lines.** Clicking a card lights its whole upstream and downstream path. With 20 or more wires, the full picture is noise without it.
- **Detail levels.** Overview to answer "what do I have", Full to answer "what exactly is it".
- **Reference panels outside the flow.** Skills, plugins, memory and "not visible to me" matter, but they have no data flow. Drawing them as wires would be false.
- **Evidence only.** A map that guesses is worse than none. Every card says how it is known, and the unseen is listed, not filled in.
- **Private by default.** The data file and built page describe internal tools. They are git-ignored, nothing is pushed, and the kit's `.git` is removed on download.
- **Two-way only when true.** A bidirectional arrow means data really flows both ways (for example read mail and create drafts).
- **Keep the page fresh separately.** A snapshot goes stale. Refreshing is an optional task that edits status text only (`docs/refresh.md`).

# Hosting

`build.py` writes one self-contained HTML file with no external requests. Any of these work.

| Option | Good for | Notes |
|---|---|---|
| Open the file | Just you | Double-click `dist/index.html`. Shows a snapshot. |
| Local server | Editing the template or data | `python3 -m http.server` in the repo, then open `template/index.template.html`. With no embedded data it loads `data/example.json`. |
| Private page or artifact in your Claude app | Day-to-day use with a refresh task | Private by default. |
| AI Studio (Cyera Pages), see [PUBLISH.md](PUBLISH.md) | Sharing with named colleagues | Choose who can open it. Keep it behind sign-in. |
| Public hosting | Not recommended | The page describes your internal tools and automations. |

## Before you share
- Read the page as a stranger would. Names of tools, automations and partners can be sensitive.
- Share with named people first, not everyone.
- Keep the repo private. Share the template, not your data file.
- Hosted copies do not update themselves. Rebuild and re-publish, or use a refresh task on the hosted copy.

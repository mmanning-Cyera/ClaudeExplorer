# Data format

One JSON file with four keys: `meta`, `columns`, `reference`, `edges`. See `data/example.json`.

Text fields may contain simple inline HTML (`<b>`, `<a href>`, `<span class="pick">`). Escape a literal `&` as `&amp;` and `<` as `&lt;`. The file is yours, so it is trusted. Do not paste in text you did not write.

## meta
| Key | Purpose |
|---|---|
| `title` | Page heading and browser tab title |
| `eyebrow` | Small line above the heading, for example `Team · as at 1 Jan 2026, 09:00` |
| `lang` | Page language, for example `en-GB` |
| `accent` | Trace colour, a hex value |
| `intro` | Line under the heading. Wrap the colour name in `<span class="pick">…</span>` |
| `description` | Short description for the page head |
| `referenceLabel` | Text on the separator above the reference panels |
| `note` | Footnote under the usage legend |
| `narrowNote` | Message shown on narrow screens |

## columns
An array of three columns. Each column is an array of panels. Wires run left to right, so put sources on the left, processing in the middle and results on the right.

### panel
| Key | Purpose |
|---|---|
| `id` | Optional |
| `title` | Panel header |
| `sub` | Small text after the title. With `"subOnlyWhenOpen": true` it hides when the panel is closed |
| `summaryTags` | Tags shown only when the panel is collapsed: `[["ok","5 passing"],["warn","1 watch"]]` |
| `open` | `false` to start closed. Default open |
| `items` | List of `{"card": {…}}` or `{"note": "text"}` |

### card
| Key | Purpose |
|---|---|
| `id` | Needed if the card takes part in a wire |
| `icon` | `cal` `mail` `db` `note` `clock` `bot` `chat` `folder` `table` `page` `plug` `layers` `star` `broom` |
| `title`, `sub` | Heading and the small line under it |
| `tag` | `[class, text]`. Classes: `ok` (green), `warn` (amber), `bad` (red), `neu` (grey) |
| `body` | Blocks shown when the card opens, in order |

### body blocks
- `{"p": "text"}`: paragraph.
- `{"meta": "text"}`: small grey line, shown inline.
- `{"ul": ["a", "b"]}`: bullet list.
- `{"chips": [["neu","Created by you"]]}`: small tags.
- `{"tree": [{"icon":"table","title":"orders","sub":"Fed by 07:00"}]}`: indented children, good for data stores under a hub.

## reference
Panels in the same shape, shown below the separator. Cards here normally have no `id` and no wires.

## edges
`[["from-id","to-id"], ["a","b","bi"]]`. A third item `"bi"` draws arrowheads at both ends. Rules:
- Both ids must exist.
- The target must sit in a column to the right of the source. Wires do not run right to left or within a column. `build.py` warns if they do.
- Selecting a card lights every edge upstream and downstream of it.

## Usage tags
Use the same four classes everywhere so the legend stays true: `ok` active, `warn` watch, `bad` idle or stale, `neu` information.

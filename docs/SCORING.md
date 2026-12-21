# Scoring

Scores are a judgement from evidence. Write the rule on the page (`meta.note`) so the scores mean the same next time.

## Usage score, 1 to 5
| Score | Meaning | Evidence needed |
|---|---|---|
| 5 | Runs and its output is used weekly or more | Recent successful runs and a recent change in the output |
| 4 | Runs regularly, output used now and then | Runs on schedule, output touched in the last month |
| 3 | Runs, little sign of use | Runs succeed, output rarely changes |
| 2 | Set up, barely runs | Few or no recent runs |
| 1 | No trace | No runs, no output, no reference anywhere |

Do not score something you cannot see. Leave it unscored and list it under "not visible to me".

## Tags on cards
| Tag class | Label | When |
|---|---|---|
| `ok` | Active | Score 4 or 5, last run passed |
| `warn` | Watch | Score 3, or last run failed once, or sources disagree |
| `bad` | Idle | Score 1 or 2, or paused, or failing repeatedly |
| `neu` | Info | Not scored: reference items, skills, memory, anything you cannot judge |

## Panel summary tags
Count the cards in each class and show them when the panel is collapsed, for example `[["ok","4 active"],["warn","1 watch"]]`.

## Scheduled tasks and agents
Score from list-level status only: enabled or paused, last run result and time, and 7-day run count. A task that is enabled and whose last run succeeded recently is `ok`. A failed last run is `warn` once and `bad` if repeated or paused. Do not leave a task as `neu` just because you did not open its run history. Do not open it.

## Defaults
- Evidence only. No scoring from opinion or from what the person says they intend.
- "Told by you" items are `neu` unless a tool confirms them.
- Say what you based each non-`neu` tag on in one line of the card body.

# expedite-content

Claude Code plugin with Expedite's content tools. Drafts only: nothing in here posts, schedules or sends.

## What's inside

| Path | What it is |
| --- | --- |
| `skills/expedite-ghostwriter/` | Idea in, company LinkedIn post + X version (+ newsletter section on request) out. Runs the voice check, then the roast loop (max 3 passes). |
| `skills/expedite-voice/` | House voice, authors, facts ledger, LinkedIn patterns, `tools/check.py` (claims and voice check) and `tools/humanize.py`. |
| `agents/expedite-roaster.md` | Separate sceptical-founder editor that roasts each draft. Never rewrites. |
| `skills/humanizer`, `copywriting`, `copy-editing`, `social`, `content-strategy` | Writing skills the ghostwriter uses (blader/humanizer, coreyhaines31/marketingskills). |
| `context/product-marketing.md` | Expedite positioning, audience, words to use and avoid. Keep it current. |
| `docs/` | Research report, competitor post examples, sample posts. |

## Install

```
/plugin marketplace add <github-owner>/expedite-content-plugin
/plugin install expedite-content@expedite
```

Then in any folder: "ghostwrite a company post about <idea>". Drafts land in `./expedite-posts/drafts/`.

Local test without GitHub:

```
/plugin marketplace add ~/Desktop/Expedite/expedite-content-plugin
/plugin install expedite-content@expedite
```

## Rules the tools enforce

No prices. No outcome promises or approval rates. No client names without written consent. No individual legal
advice (rule posts end "General information, not legal advice." and need attorney review). No borrowed viral
formats, no italics, no em dashes. Ask before anything is posted.

## Updating

Edit here, bump `version` in `.claude-plugin/plugin.json`, push. Teammates run `/plugin marketplace update expedite`.
Approved posts go in `skills/expedite-ghostwriter/references/examples.md`.

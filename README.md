# Market analysis

Four Claude skills that research a company or a market and build an interactive report page around your question. They explain why the numbers moved and size the risks ahead.

| Skill | Use it for | Ask, for example |
|---|---|---|
| `company-full-report` | A company you don't know yet: economy, industry, competitors, owners and board, financials, valuation, risks | "full report on Mayora" |
| `company-financial-report` | The newest results of a company you already know, with no profile | "laporan keuangan BBCA kuartal ini" |
| `company-event-report` | One extraordinary event, such as a takeover, lawsuit, default or sale, and what it does to the accounts and the ownership | "impact of Unilever Indonesia selling its food business" |
| `market-deep-dive` | Gold and other commodities, currencies, bonds, crypto, indexes and funds | "deep dive on gold" |

Sonnet helpers search and extract the facts. The main chat analyses them and writes the page freely, without a template, with numbered sources. An Opus agent at high effort then fact-checks it once, tries every control and fixes what is wrong. A plugin install sets that effort through `agents/fact-checker.md`; skills uploaded one by one can only ask for it. Run the main chat on Opus at high effort.

**Why it works this way (version 4):** in a blind test of version 3.1.0 against Claude with no skill, judges preferred the page written without the skill both times, although the skill's figures were more accurate and it used about 17 times the tokens. Version 4 keeps the fact-check and drops the template and the staged writing. Version 4.0.0, without helpers, had [one test](development/test-runs/2026-12-25-version-4.md) where two blind judges ranked it first. **Version 4.1.0 puts the helpers and numbered sources back and has not been tested.**

## What's inside

| Path | What it is |
|---|---|
| `skills/` | The four skills. Each folder works alone and holds the guide (`SKILL.md`), more guide pages (`references/`) and a script that the fact-checker runs (`scripts/`). Keep a folder whole. |
| `shared/` | The master copies of the files the skills have in common. Edit them here, then run `node shared/sync.mjs`. |
| `agents/` | The fact-checker the plugin installs, set to Opus at high effort. |
| `.claude-plugin/` | Two small files that let Claude Code install this repository as a plugin. |
| `examples/` | Finished test reports, as web pages. From version 3.0.0: `coffee-2026-12.html`, `brent-2026-12.html` and `lvmh-holding-merger-2026.html`. From version 2: `bbca-results-9m-2026.html`. The other ten are from the first version. Download one and open it in a browser. |
| `development/HOW-IT-WAS-BUILT.md` | How the skill was made, step by step, and what is still weak. |
| `development/HOW-TO-UPDATE.md` | How to change the skills and test the change. |
| `development/FIX-LOG.md` | The worst error in each report, what was left open, and 28 general lessons. |
| `development/test-runs/` | Later runs of the finished skills on new subjects, and how a judge scored them. |
| `development/handoff-3.0.0/` | The judges' instructions and every judgement of version 3.0.0. |
| `development/handoff-3.1.0/` | The one test page of version 3.1.0 as it was judged, with its working files and all judgements. |
| `development/reports/<name>/` | For each of the first ten reports: the data after the review, the data before it, the writer's own check, and the full review with old and new claims and sources. |
| `development/briefs/` | The instructions given to the writers and to the reviewer. |
| `development/format/` | The original toolkit: the report outline, the data format, the page renderer and the checker. |

The `development/` notes up to 3.1 describe the older, heavier skills. Version 3.1.0 is commit `ff0b1ad`.

## Install

Pick one. Installing twice gives Claude two copies of the same skills. If you uploaded `market-deep-dive` by itself before, remove that copy first.

- **Claude Code, as a plugin:** run these two commands inside Claude Code.

  ```
  /plugin marketplace add qweerty21/market-analysis
  /plugin install market-analysis@market-analysis
  ```
- **Claude Code, by hand:** copy the four folders inside `skills/` into `~/.claude/skills/`.
- **Claude app:** open Customize, then Plugins, choose Add, then Add marketplace, and enter `qweerty21/market-analysis`. All four skills come at once. To upload files instead, zip each folder inside `skills/` separately. `SKILL.md` alone is not enough.

## Use

Ask as in the table at the top. Claude picks the skill.

Reports are a reading of public information, not investment advice. The examples use data up to 22 or 23 December 2026.

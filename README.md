# Market analysis

Four Claude skills that research a company or a market and build an interactive, chart-heavy report page. They explain why the numbers moved, tie them to market conditions and size the risks ahead.

| Skill | Use it for | Ask, for example |
|---|---|---|
| `company-full-report` | A company you don't know yet: economy, industry, competitors, owners and board, financials, valuation, risks | "full report on Mayora" |
| `company-financial-report` | The newest results of a company you already know, with no profile | "laporan keuangan BBCA kuartal ini" |
| `company-event-report` | One extraordinary event, such as a takeover, lawsuit, default or sale, and what it does to the accounts and the ownership | "impact of Unilever Indonesia selling its food business" |
| `market-deep-dive` | Gold and other commodities, currencies, bonds, crypto, indexes and funds | "deep dive on gold" |

Helper agents collect the facts. The main chat settles the argument, has it attacked by a second agent, writes the page and has it read twice before you get it. Run the main chat on Opus at high effort. Without helpers the skills still work, only slower.

**How good they are:** in blind tests of versions 3.0.0 and 3.1.0 the reports scored 7 to 8 out of 10 for accuracy, 6 to 7 for reasoning, 7 to 7.5 for sourcing and 5.5 to 7.5 for the page. The figures are nearly always right. Read the explanations of *why* with more care. All scores are in the test records for [3.0.0](development/test-runs/2026-12-24-version-3.md) and [3.1.0](development/test-runs/2026-12-24-version-3.1.md).

## What's inside

| Path | What it is |
|---|---|
| `skills/` | The four skills. Each folder works alone and holds the guide (`SKILL.md`), more guide pages (`references/`), the page template (`assets/`) and the scripts (`scripts/`). Keep a folder whole. |
| `shared/` | The master copies of the files the skills have in common. Edit them here, then run `node shared/sync.mjs`. |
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

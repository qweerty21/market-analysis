# Market analysis

A Claude skill that researches one market instrument and builds an interactive, chart-heavy report page. It explains why the numbers moved, ties them to market conditions and sizes the risks ahead.

It covers companies, banks, insurers, REITs, bonds, currencies, commodities, crypto assets, indexes and ETFs, in any country.

## What's inside

| Path | What it is |
|---|---|
| `skills/market-deep-dive/` | The skill, and all you need to use it: the guide (`SKILL.md`), the page template (`assets/template.html`) and the build script with its checks (`scripts/build.mjs`). Keep the three together. |
| `.claude-plugin/` | Two small files that let Claude Code install this repository as a plugin. |
| `examples/` | The ten finished test reports, as web pages. Download one and open it in a browser. |
| `development/HOW-IT-WAS-BUILT.md` | How the skill was made, step by step, and what is still weak. |
| `development/HOW-TO-UPDATE.md` | How to change the skill and test the change. |
| `development/FIX-LOG.md` | The worst error in each report, what was left open, and 15 general lessons. |
| `development/test-runs/` | Later runs of the finished skill on new subjects, and how a judge scored them. |
| `development/reports/<name>/` | For each report: the data after the review, the data before it, the writer's own check, and the full review with old and new claims and sources. |
| `development/briefs/` | The instructions given to the writers and to the reviewer. |
| `development/format/` | The original toolkit: the report outline, the data format, the page renderer and the checker. |

## Install

Pick one. Installing it twice gives Claude two copies of the same skill.

- **Claude Code, as a plugin:** run these two commands inside Claude Code.

  ```
  /plugin marketplace add qweerty21/market-analysis
  /plugin install market-analysis@market-analysis
  ```
- **Claude Code, by hand:** copy `skills/market-deep-dive` into `~/.claude/skills/`.
- **Claude app:** zip the whole `market-deep-dive` folder inside `skills/` and upload it where you manage your skills. `SKILL.md` alone is not enough.

## Use

Ask for a "deep dive on gold" or "analyze BBCA".

Reports are a reading of public information, not investment advice. The examples use data up to 22 or 23 December 2026.

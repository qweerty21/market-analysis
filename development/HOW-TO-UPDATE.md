# How to update the skills

Each skill uses only the files in its own folder under `skills/`. Files that several skills share have their master in `shared/`. Edit the master, then run `node shared/sync.mjs` to copy it into the skills. `node shared/sync.mjs --check` says whether a copy differs. Changing anything in `development/` does not change a skill.

## Where to make a change

| You want to change | File |
|---|---|
| When a skill starts by itself | `description` at the top of its `SKILL.md` |
| What a kind of report must hold | its `SKILL.md` |
| How to research, write and lay out a page | `shared/references/guide.md` |
| What the helpers do and hand back | `shared/references/collector.md` |
| What the fact-checker does | `shared/references/checker.md` |
| What the checker's script prints | `shared/scripts/states.mjs` |
| Banks, insurers, REITs and other companies | `shared/references/company-types.md` |
| How owners, UBO and insiders are traced | `shared/references/ownership.md` |

Keep the guide short. Version 3 grew a rule for every error it made and ended up writing worse pages than no skill at all. Before adding a rule, ask whether the fact-check would catch the error anyway.

## Test a change

Run a skill and a plain Claude on the same request, with new agents, and have judges who don't know which is which score accuracy, reasoning, sourcing and page. One run is weak evidence.

## Put the change to use

The skills saved in Claude and the ones in this repository can be separate copies. If you uploaded them by hand, upload the changed ones again.

If you installed the plugin, also raise `version` in `.claude-plugin/plugin.json`, then run `claude plugin marketplace update market-analysis` and `claude plugin update market-analysis@market-analysis` in a terminal and restart Claude Code.

## Changes

| Date | Change |
|---|---|
| 23 December 2026 | First version |
| 24 December 2026 | 1.1.0. Template moved out of `SKILL.md`, with a build script. The check now refuses broken or mislabelled sources, under 65% primary sourcing without a stated reason, and data typed inside formulas. Four rules added after two test runs (`test-runs/2026-12-23.md`): income payments, contrary evidence, part year against full year, unexplained remainders |
| 24 December 2026 | 1.2.0. Each question must print the best evidence against its answer (`against`), a page must show price change with total return (`hero.returns`), and four tests must be filled in (`R.tests`). The first two were in the second round of test runs (`test-runs/2026-12-24.md`); the four tests came out of it and have not been run |
| 24 December 2026 | 1.2.1. A section on opening pages: a budget of about 40, one full read per document, notes to work from, and no waiting when refused. Not yet tried in a run |
| 24 December 2026 | 2.0.0. Split into four skills. Three are for companies, with helper agents that hand over facts as checked files. `market-deep-dive` keeps everything that isn't a company. Shared files moved to `shared/`. Tests in `test-runs/2026-12-24-company-skills.md` |
| 24 December 2026 | 2.1.0. Four fresh test runs (`test-runs/2026-12-24-fresh-start.md`). The build checks comparisons made in words (`R.claims`), the headline on a second start date, one-offs, the one-year change and leftover work notes. Helpers flag facts that cut against the story. A fresh reader checks the page text before hand-over. SEC filings are read note by note |
| 24 December 2026 | 3.0.0. The argument is written first (`case.md`), attacked by a second agent (`challenge.md`) and repaired, and the page is made from it. Two referees read the page, and the build refuses to finish without their files. Prices are told month by month. Forecasts stand beside the same latest price. New checks: titles and counter-arguments that contradict each other, talk about our own work, causes and sources older than the move, printed sums that don't add up, source marks on the sentence they prove. Charts with long units work on a phone. Scores levelled off at 7 to 8, reasoning 6 to 7 (`test-runs/2026-12-24-version-3.md`) |
| 24 December 2026 | 3.0.1. The last build compares the page with the versions that the readers named, and refuses lines nobody has read. Merging into an earlier pool keeps the source ids that were given up |
| 24 December 2026 | 3.1.0. Every change names its start or its yardstick, checked by the build, and one sentence has one start. On a finding, the sentence is cut or weakened, not replaced. Length limits raised (words outside folds: market 950 to 1,150, results 850 to 1,000, event 800 to 950, full 1,300 to 1,500), and a caveat may no longer sit only in a fold. The headline is chosen after all facts are read, the largest moves are explained first or called unknown after a search, and the strongest opposing fact stands on the first screen. One test, three judges: accuracy and page a little up, reasoning not (`test-runs/2026-12-24-version-3.1.md`). Four rules added after that test have not been run: search before "cause not known", every cause a source names, a bad case only with its base case, futures compared on one contract |

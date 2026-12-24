# How to update the skills

Each skill uses only the files in its own folder under `skills/`. Files that several skills share have their master in `shared/`. Edit the master, then run `node shared/sync.mjs` to copy it into the skills. `node shared/sync.mjs --check` says whether a copy differs. Changing anything in `development/` does not change a skill.

## Where to make a change

| You want to change | File |
|---|---|
| When a skill starts by itself | `description` at the top of its `SKILL.md` |
| The order of work, the sections of a report, which helpers it uses | its `SKILL.md` |
| How the data file and page blocks work | `shared/references/page.md` |
| How the argument is settled before the page is written | `shared/references/case.md` |
| How a second agent attacks that argument | `shared/references/challenge.md` |
| How it treats risks, checks accuracy, opens pages and writes | `shared/references/method.md` |
| How the main chat briefs helpers and takes over their facts | `shared/references/helpers.md` |
| What a helper does and hands back | `shared/references/collector.md` |
| What the referee of the finished page looks for | `shared/references/review.md` |
| How the collected facts left off the page are gone through | `shared/references/sweep.md` |
| Rules for banks, insurers, REITs and other companies | `shared/references/company-types.md` |
| Rules for bonds, currencies, crypto and so on | `skills/market-deep-dive/SKILL.md` |
| How owners, UBO and insiders are traced | `shared/references/ownership.md` |
| Colors, layout, chart drawing and the page's own checks, with the parts each kind of report must have | `shared/assets/template.html` |
| How the page is put together | `shared/scripts/build.mjs` |
| How collected facts are checked and merged | `shared/scripts/facts.mjs` |

## A good way to improve it

1. Run a skill on a new subject.
2. Have a second, independent agent check the report against its sources. `briefs/reviewer-brief.md` shows how that was done.
3. Ask what rule would have prevented each error. Add it to "Getting it right" in `method.md` only if it would help other subjects too.
4. Prefer rewording a rule to adding another. A long skill gets followed less closely.
5. Write down what changed and why in the table below.

You can also give Claude this folder and say, for example: "Read `development/FIX-LOG.md` and the reviews, then improve the rules for banks."

## Test a change

**The page template.** Build the sample report that sits inside the template. From the repository's top folder:

```bash
sed -n '/===== REPORT/,/^<\/script>/p' skills/market-deep-dive/assets/template.html | sed '1d;$d' > data.js
node skills/market-deep-dive/scripts/build.mjs data.js report.html
```

It should print PASS. Then break something in `data.js`, such as a source address, and see that it is refused. Open the page and look at it, wide and on a phone.

**The original toolkit**, from the `development` folder:

```bash
python3 format/check.py reports/gold/report.json
python3 format/render.py reports/gold/report.json gold.html
```

All ten reports pass this check, both before and after the review. So a PASS means the page is sound, not that its claims are true. The errors in `FIX-LOG.md` were all found by opening the sources.

**The writing and reasoning.** Ask for one of the ten subjects again and compare the result with its `review.md`. Does the new report repeat an error that was fixed?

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

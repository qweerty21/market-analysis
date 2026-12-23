# How to update the skill

The skill uses only the files in `skills/market-deep-dive/`: `SKILL.md`, `assets/template.html` and `scripts/build.mjs`. Changing anything in `development/` does not change the skill.

## Where to make a change

| You want to change | Section of `SKILL.md`, or file |
|---|---|
| When the skill starts by itself | `description` at the top |
| The order of work | Work in this order |
| What the page holds, how long it is, how many charts | The page |
| How it explains a move | Explaining a number |
| How it treats risks | Risks |
| Accuracy rules | Getting it right |
| Tone and wording | Writing |
| Rules for banks, bonds, crypto and so on | By kind of instrument |
| Colors, layout, chart drawing and the page's own checks | `assets/template.html` |
| How the page is put together | `scripts/build.mjs` |

## A good way to improve it

1. Run the skill on a new subject.
2. Have a second, independent agent check the report against its sources. `briefs/reviewer-brief.md` shows how that was done.
3. Ask what rule would have prevented each error. Add it to "Getting it right" only if it would help other subjects too.
4. Prefer rewording a rule to adding another. A long skill gets followed less closely.
5. Write down what changed and why in the table below.

You can also give Claude this folder and say, for example: "Read `development/FIX-LOG.md` and the reviews, then improve the skill's section on banks."

## Test a change

**The page template.** Build the sample report that sits inside the template. From the repository's top folder:

```bash
sed -n '/===== REPORT/,/^<\/script>/p' skills/market-deep-dive/assets/template.html | sed '$d' > data.js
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

The skill saved in Claude and the one in this repository are separate copies. After a change, replace both.

If you installed the plugin, also raise `version` in `.claude-plugin/plugin.json`, then run `claude plugin marketplace update market-analysis` and `claude plugin update market-analysis@market-analysis` in a terminal and restart Claude Code.

## Changes

| Date | Change |
|---|---|
| 23 December 2026 | First version |
| 24 December 2026 | 1.1.0. Template moved out of `SKILL.md`, with a build script. The check now refuses broken or mislabelled sources, under 65% primary sourcing without a stated reason, and data typed inside formulas. Four rules added after two test runs (`test-runs/2026-12-23.md`): income payments, contrary evidence, part year against full year, unexplained remainders |
| 24 December 2026 | 1.2.0. Each question must print the best evidence against its answer (`against`), a page must show price change with total return (`hero.returns`), and four tests must be filled in (`R.tests`). The first two were in the second round of test runs (`test-runs/2026-12-24.md`); the four tests came out of it and have not been run |
| 24 December 2026 | 1.2.1. A section on opening pages: a budget of about 40, one full read per document, notes to work from, and no waiting when refused. Not yet tried in a run |

# How to update the skill

`skills/market-deep-dive/SKILL.md` is the only file the skill uses. Changing anything in `development/` does not change the skill.

## Where to make a change

| You want to change | Section of `SKILL.md` |
|---|---|
| When the skill starts by itself | `description` at the top |
| The order of work | Work in this order |
| What the page holds, how long it is, how many charts | The page |
| How it explains a move | Explaining a number |
| How it treats risks | Risks |
| Accuracy rules | Getting it right |
| Tone and wording | Writing |
| Rules for banks, bonds, crypto and so on | By kind of instrument |
| Colors, layout and chart drawing | Template |

## A good way to improve it

1. Run the skill on a new subject.
2. Have a second, independent agent check the report against its sources. `briefs/reviewer-brief.md` shows how that was done.
3. Ask what rule would have prevented each error. Add it to "Getting it right" only if it would help other subjects too.
4. Prefer rewording a rule to adding another. A long skill gets followed less closely.
5. Write down what changed and why in the table below.

You can also give Claude this folder and say, for example: "Read `development/FIX-LOG.md` and the reviews, then improve the skill's section on banks."

## Test a change

**The page template.** Copy the template from the end of `SKILL.md` into `report.html`, then run the two commands shown under "Before handing over" in `SKILL.md`. It should print PASS. Then open the page and look at it, wide and on a phone.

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

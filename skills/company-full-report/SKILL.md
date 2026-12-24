---
name: company-full-report
description: Builds a full top-down report, as an interactive page, on one company the user wants to get to know, covering economy, industry, competitors, business, directors and commissioners, shareholders to 1%, insiders, ultimate owner (UBO), financials, valuation and risks. Use for a deep dive, full analysis, company profile or ownership research on any listed or private company, bank, insurer or REIT in any country, including open requests such as "analyze BBCA", "bedah saham TLKM", "profil lengkap perusahaan ini", "siapa pemilik MYOR" or "is this a healthy company". This is the default when a company is named without saying which report. Not for its latest results alone (company-financial-report), one event and its impact (company-event-report), gold, currencies, bonds, crypto or indexes (market-deep-dive), a single figure, trade entries or an IPO prospectus.
---

# Full company report

For a reader who doesn't know the company yet and has little finance background. Afterwards they know what it lives from, who controls it, how it compares, why its numbers are what they are and what could go wrong. The value is in the explanation. A page that only lists facts has failed, however complete it is.

Write in English unless asked otherwise. If they only want one part, such as the owners, answer that part in the chat with the same care and skip the page.

Keep this folder whole. `scripts/` and `assets/` make the page, and `references/` holds the parts of this guide. If they are missing, say that the skill is installed incompletely and give the report as a plain document.

## Work in this order

1. **Read** `references/method.md`, `references/helpers.md`, `references/company-types.md` and `references/ownership.md`.
2. **Fix the basis**, then brief the helpers.
3. **Take over the facts**, settle conflicts and reopen the key sources. While the helpers collect, note questions and no headline: a story chosen early hides the facts that don't fit it.
4. **Read the whole pool**, flagged facts first. Write down what speaks against the easy story. Two things that don't seem to fit, such as sales up and profit down, are often the best question of the page.
5. **List the largest moves** (`facts.mjs moves pool.json`), split them, find dated evidence for each, and test the obvious story.
6. **Choose the headline and settle the argument** by `references/case.md`: at least three headlines, each against its worst fact. Write `case.md`, have a new subagent attack it with the documents open, and repair it. This step decides how good the report is, so don't shorten it.
7. **Write the page** from the case by `references/page.md` with `kind:'full'`, the prose last. Then check, have it read by others, look and fix, until the build with `--final` prints READY.

## Helpers

Data collection is split among four helpers, and the main chat does the thinking. `references/helpers.md` says how to brief them, take over their facts and carry on without them. The lead works best on Opus at high effort (Opus 5.6 when this was written). A skill can't switch the main chat's model, so if it runs on a smaller one, mention that in one line and go on.

| Helper | Collects |
|---|---|
| `fin` Financials | Five years and the last eight quarters of the main statements, segments, volumes and prices, debt and maturities, cash flow, dividends with ex dates, share count, share price. In a second round the same few measures for the competitors you chose |
| `own` Ownership | Everything in `references/ownership.md` |
| `mac` Economy and industry | Policy rate, currency, inflation and demand figures that touch this company, market size and growth, market shares, regulation, input prices, and eight to ten candidate competitors with what they sell and where |
| `news` Events | Dated events of the last 24 months, disclosures, lawsuits and sanctions, deals, guidance, what management says caused the results, and the strongest criticism |

Start all four together. Choose the competitors yourself from the candidates, then send the second round for their numbers.

## The page

From the outside in, but the conclusion comes first. Merge or rename freely. Titles state what you found.

1. **Hero:** the answer to their question in one sentence of at most 105 characters, a lead of two or three sentences, how sure that is and the best argument against it (`sure`, `but`), one chart that shows it, four to six key figures, and one line on dates and basis.
   For a listed company the lead says whether the share looks cheap, fair or dear, and against what.
2. **What it is and how it earns money**, with a picture of the parts and what changed them. Three to six dated turning points.
3. **The questions behind the numbers.** The core: three to five questions a sharp reader would ask, each with the answer, the reasoning and a chart. At least one has a bridge. Forces from the economy belong inside these answers, tied to a line of the accounts with a size. Use `references/company-types.md`.
4. **The rivals:** five to eight similar companies on the same three or four measures, period and currency (`is:'peers'`), direct competitors first, and one paragraph on which is the better business and why. Why each is comparable goes behind `fold`.
5. **Who runs it and who owns it**, as in `references/ownership.md`: an `owners` block up to the ultimate owner, and in sight what matters for control: family ties, linked directors, recent sales by insiders. The full tables of directors and commissioners (`is:'board'`) and of holders down to 1% (`is:'holders'`) are complete and behind `fold`.
6. **What the price already assumes:** the multiple against its own history, its rivals and the local government bond, and what must be true for today's price to be fair. Both sides of a multiple use the same kind of profit. The share over a year or more beside its index, in a chart. For a private company, say that there is no price, and stop at what similar companies are worth.
7. **How it could go and what to watch:** a scenario table or heatmap with its assumptions printed (`is:'cases'`), in which one case rests on your own normal year (`R.normal`) and the lowest covers the lowest target or forecast in circulation; two to four risks; dates.
8. **Year-by-year tables**, behind `fold`.

The build refuses more than 1,500 words, 10 charts and 5 questions in sight. A reader has about ten minutes, and each extra claim is one more that can be wrong. The words above 1,300 are there for context, not for another claim: the dates of a change, what it is measured against, and the caveat that changes how a figure is read stand in sight beside it, never only behind `fold`. Don't fill the page up to the limit. What only backs things up goes behind `fold` or away. Every block answers part of the question. One that ends in "no link found" goes.

## Before handing over

Follow the end of `references/page.md`. Also check that the ownership table has one date, that every link in the chain to the UBO has a source or says "not disclosed", that rivals are on the same period, and that no economy or industry claim floats free of the accounts.

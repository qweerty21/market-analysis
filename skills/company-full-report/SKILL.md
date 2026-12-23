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
3. **Find the puzzle** while they collect: two things that don't seem to fit, such as sales up and profit down, or a strong business and a cheap share. It becomes the headline.
4. **Take over the facts**, settle conflicts and reopen the key sources.
5. **Split the big moves**, find dated evidence, and test the obvious story.
6. **Attack your own answers** with the four tests in `references/method.md`, while they can still change.
7. **Write the page** by `references/page.md` with `kind:'full'`, the prose last. Then check, have it read with fresh eyes, look and fix.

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

From the outside in, but the conclusion comes first. Merge or rename freely: each section title states what you found, so no two reports share headings.

1. **Hero:** the most surprising true thing in one sentence, three to five sentences of lead, one chart that shows it, six to ten key figures, dates and basis.
2. **What it is and how it earns money**, with a picture of the parts and three to six dated turning points.
3. **The economy around it.** Only the forces that move this company. Each is tied to a line of its accounts, with a size: "a rupiah 5% weaker adds about … to cost". If you can't tie it to a line, leave it out.
4. **The industry and its rivals.** Size, growth, who has the power to set prices, and where this company stands. A table of five to eight similar companies: direct competitors first, then listed peers at home, then in the region, each with a short reason why it is comparable and the same measures, period and currency (`is:'peers'`). Say which rival is the better business and why.
5. **Who runs it and who owns it** (`owners` block, `is:'board'`, `is:'holders'`), as in `references/ownership.md`.
6. **The questions behind the numbers.** The core: five to eight questions a sharp reader would ask, each with a short answer, the reasoning and a chart. At least one has a bridge. Use `references/company-types.md`.
7. **What the price already assumes:** valuation against its own history, its peers and the local government bond, and what must be true for today's price to be fair. Say in one sentence whether it looks cheap, fair or dear against those, and what that rests on. Both sides of a multiple use the same kind of profit: last twelve months against last twelve months. Show how the share did over a year, beside its index. For a private company, say that there is no price, and stop at what similar companies are worth.
8. **How it could go, risks, dates to watch, and how sure we are.** A heatmap or scenario table with its assumptions printed (`is:'cases'`).
9. **Year-by-year tables and a glossary**, closed with `fold`. Sources and the list of every number are automatic.

Aim for 16 to 26 charts of at least six types and 1,800 to 2,600 words of prose, as the build counts them. Fewer good ones beat padding. Long lists (small holders, profiles, old events) go behind `fold`, so the main line can be read in ten minutes.

## Before handing over

Follow the end of `references/page.md`. Also check that the ownership table has one date, that every link in the chain to the UBO has a source or says "not disclosed", that rivals are on the same period, and that no economy or industry claim floats free of the accounts.

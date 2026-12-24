---
name: market-deep-dive
description: Researches one market instrument that is not a company and builds an interactive, chart-heavy report page that explains why its numbers moved, ties them to real market conditions and sizes the risks ahead. Use this whenever the user asks for a deep dive, in-depth report, full analysis or breakdown of a bond, interest rate, currency pair, commodity, crypto asset, index, fund or ETF in any country, including casual asks such as "deep dive on gold", "kenapa rupiah melemah", "what is going on with the yen", "analisa IHSG" or "is bitcoin still healthy", even if they don't mention a report or charts. Not for a company, bank, insurer or REIT (company-full-report for getting to know it, company-financial-report for its results, company-event-report for one event), a single price or figure, trade entries and chart setups, or an IPO prospectus.
---

# Market deep dive

The result is one page that a curious reader with little finance background can look through and come away knowing why the numbers are what they are. They learn by looking and keep asking "why is growth only that much?". So the value is in the explanation. A page that only reports numbers has failed, however tidy it is.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

Keep this folder whole: `scripts/` and `assets/` make the page, and `references/` holds the parts of this guide. If they are missing, say that the skill is installed incompletely and give the report as a plain document.

## Work in this order

First read `references/method.md`: how to spend page opens, explain a number, size a risk, avoid the usual errors and write.

1. **Find the puzzle.** Get the latest results or data and look for two numbers that don't seem to fit together: sales up and profit down, record profit and a falling share price, a rate cut and a rising yield. That tension becomes the headline, and everything on the page serves it.
2. **Collect facts from primary sources** (filings, the exchange, the central bank, the statistics office, the issuer). Use connected market data tools if there are any, and open the documents themselves. Search snippets are not sources.
3. **Split the big moves** into pieces that add up.
4. **Find dated evidence** for the largest pieces, then test the obvious story.
5. **Attack your own answers before writing**, with the four tests in `references/method.md`, while the answers can still change.
6. **Write the report's data file** for the page template, choosing charts as you go. Write the prose last.
7. **Check, have it read with fresh eyes, look, fix.** `references/page.md` has the data format, the charts, the build command and the checks before handing over.

If data are missing, say so on the page. A gap that is named is fine, and an invented number ruins the rest.

## The page

Merge or rename freely. Each section title states what you found ("Volume did the work and price undid most of it"), so no two reports share headings.

1. **Hero:** the most surprising true thing in one sentence, three to five sentences of lead, one chart that shows the tension, six to ten key figures, and the dates and basis used. If the user's own country or currency matters, give the figure in it here.
2. **What it is and how it makes or loses money.** Short, with a picture of the parts and three to six dated turning points.
3. **The questions behind the numbers.** This is the core: five to nine questions a sharp reader would ask, each with a one or two sentence answer, the reasoning and a chart. At least one has a bridge.
4. **The outside forces:** rates, currency, policy, competition or flows, but only those that move this instrument. Show each beside the thing it moves, on the same dates.
5. **Sections for the kind of instrument** (below).
6. **What the price already assumes:** valuation against its own history, its peers and the safe local alternative, such as a government bond. Say what has to be true for today's price to be fair.
7. **How it could go:** a heatmap or scenario table with its assumptions printed.
8. **Risks, dates to watch, and how sure we are.**
9. **Year-by-year tables and a glossary.** The source list and the table of every number are automatic.

Aim for 16 to 26 charts of at least six types and 1,500 to 2,200 words of prose, as the build counts them. Fewer good ones beat padding. A chart earns its place by answering a question, and the sentence next to it says what to look at.

## By kind of instrument

**Bond.** Name the exact issue. Yield as expected policy rate plus term premium, or real yield plus inflation, plus credit and currency parts. Curve now and a year ago, holders, issuance and auction demand, deficit, interest bill against revenue, price loss per point of yield, hedged return for a foreigner. For a corporate bond add spread, interest cover, seniority, covenants and recovery.

**Currency pair.** Say what a rise means. Interest gap, current account and its funding, portfolio flows, reserves and intervention, real exchange rate, terms of trade, positioning. Compare with a basket of peers to separate the dollar's part from the country's.

**Commodity.** Grade, contract and unit. Supply and demand by year, stocks and days of cover, producers and buyers, cost of the dearest producers, futures curve and roll cost, spare capacity, policy, weather. For gold add real rates, the dollar, central banks and funds.

**Crypto asset.** Who needs to hold it, supply schedule and unlocks, concentration, fees and activity apart from paid-for volume, fund flows, futures funding, yield after new issuance, its link with shares and real rates, regulation, custody and code failures. Times in UTC.

**Index or ETF.** Rules and weights, top holdings, return split into earnings, dividends, multiple and currency, contribution by holding, breadth, valuation against history and bonds, flows. For an ETF add fee, tracking gap, tax, liquidity and premium to asset value.

A corporate bond belongs here when the question is about the bond. If it is about the issuer, one of the company skills fits better.

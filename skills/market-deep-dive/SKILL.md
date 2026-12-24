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

1. **Plan the questions**, not the answer: what moved, when, by how much, who says why, and what speaks against them. Don't note a headline yet, not even as an idea. A story chosen early hides the facts that don't fit it.
2. **Collect facts from primary sources** (filings, the exchange, the central bank, the statistics office, the issuer). Use connected market data tools if there are any, and open the documents themselves. Search snippets are not sources. Save them as `references/collector.md` says, in `facts.json` with an exact quote each, the reasons that sources give as items, the price by day or week for the whole year, and run `node "<skill>/scripts/facts.mjs" merge pool.json facts.json`. The page takes its numbers from `pool.json`, and the readers in step 7 hold everything in it against the page. If you can start subagents, two may collect for you, one the prices and quantities and one the reasons and events.
3. **Read the whole pool**, flagged facts first, then list the largest moves (`facts.mjs moves pool.json`). Give each its dated cause or "not known", and split the change over the year into pieces that add up.
4. **Write down what speaks against** the story everybody tells first, strongest first. Two numbers that don't seem to fit together, such as a rate cut and a rising yield, are often the best question of the page.
5. **Choose the headline and settle the argument** by `references/case.md`: at least three headlines, each against its worst fact. Write `case.md`, have a new subagent attack it with the documents open, and repair it. This step decides how good the report is, so don't shorten it.
6. **Write the page** from the case, as a data file for the template, choosing charts as you go. Write the prose last.
7. **Check, have it read by others, look, fix**, until the build with `--final` prints READY. `references/page.md` has the data format, the charts, the build command and the checks before handing over.

If data are missing, say so on the page. A gap that is named is fine, and an invented number ruins the rest.

## The page

Merge or rename freely. Titles state what you found ("Volume did the work and price undid most of it"), so no two reports share headings.

1. **Hero:** the answer to their question in one sentence of at most 105 characters, a lead of two or three sentences, one sentence on what comes next (`next`), how sure the headline is and the best argument against it (`sure`, `but`), one chart that shows it, four to six key figures, and one line on dates and basis.
   The lead says in passing what the thing is and, if it comes in kinds, which kind the reader is likely to meet (arabica in the café, robusta in instant coffee).
   The figures include the latest close and the change over a year up to that close. If the user's own country or currency matters, give the figure in it here.
2. **The questions behind the numbers.** This is the core: three to five questions a sharp reader would ask, each with the answer, the reasoning and a chart. The first gives the main cause with its size and tells the path of the price over the year (`is:'path'`), month by month where it moved much, with the reasons that a source gives for those months. Use a bridge where parts add up. Rates, currency, policy, flows and competition belong inside these answers, shown beside the thing they move, on the same dates.
3. **What the kind of instrument needs** (below), as far as it bears on the answer.
4. **What the price already assumes:** against its own history, its peers and the safe local alternative, and what has to be true for today's price to be fair, with a figure.
5. **How it could go and what to watch:** where the market and named houses see the price (`is:'views'`), a heatmap or scenario table with its assumptions printed, two to four risks with a size, and the dates ahead. A probability always names its period.
6. **Year-by-year tables**, behind `fold`. The source list and the table of every number are automatic.

The build refuses more than 1,150 words, 8 charts and 4 questions in sight. A reader has about seven minutes, and each extra claim is one more that can be wrong. The words above 950 are there for context, not for another claim: the dates of a change, what it is measured against, and the caveat that changes how a figure is read stand in sight beside it, never only behind `fold`. Don't fill the page up to the limit. What only backs things up goes behind `fold` or away. Every block answers part of the question. One that ends in "no link found" goes.

A chart earns its place by answering a question, and the sentence next to it says what to look at.

## By kind of instrument

**Bond.** Name the exact issue. Yield as expected policy rate plus term premium, or real yield plus inflation, plus credit and currency parts. Curve now and a year ago, holders, issuance and auction demand, deficit, interest bill against revenue, price loss per point of yield, hedged return for a foreigner. For a corporate bond add spread, interest cover, seniority, covenants and recovery.

**Currency pair.** Say what a rise means. Interest gap, current account and its funding, portfolio flows, reserves and intervention, real exchange rate, terms of trade, positioning. Compare with a basket of peers to separate the dollar's part from the country's.

**Commodity.** Grade, contract and unit. Supply and demand by year, stocks and days of cover, producers and buyers, cost of the dearest producers, futures curve and roll cost, spare capacity, policy, weather. For gold add real rates, the dollar, central banks and funds.

**Crypto asset.** Who needs to hold it, supply schedule and unlocks, concentration, fees and activity apart from paid-for volume, fund flows, futures funding, yield after new issuance, its link with shares and real rates, regulation, custody and code failures. Times in UTC.

**Index or ETF.** Rules and weights, top holdings, return split into earnings, dividends, multiple and currency, contribution by holding, breadth, valuation against history and bonds, flows. For an ETF add fee, tracking gap, tax, liquidity and premium to asset value.

A corporate bond belongs here when the question is about the bond. If it is about the issuer, one of the company skills fits better.

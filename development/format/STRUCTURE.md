# How to build a deep-dive report

One spine for any instrument, plus a module for the kind of thing it is. Read this, then SCHEMA.md, then look at example.json. Work in this order: pick the one puzzling number, collect facts from primary sources into `facts`, build the splits, choose charts, and write last.

**The reader** is a curious person with little finance background who learns by looking. They ask "why is growth only that much?" and want the answer tied to what was happening in the world. They know little finance jargon.

## The spine

Use this order. Merge or rename freely; every section heading states what you found, so no two reports share headings.

1. **Hero.** The most surprising true thing about this instrument, in one sentence, usually a tension between two numbers. A lead of three to five sentences, one chart that shows the tension, six to ten key figures, and a line saying which dates and basis the numbers use.
2. **What it is and how it makes or loses money.** Short. A picture of the parts (split, waffle, stacked, ownership chain), three to six dated turning points.
3. **The questions behind the numbers.** The core: five to nine `question` blocks. Ask what a sharp reader would ask on seeing the figure. At least one has a bridge.
4. **The outside forces.** Rates, currency, policy, competition, fund flows: only those that move this instrument. Show each beside the thing it moves, on the same dates.
5. **Module sections** (below).
6. **What the price already assumes.** Valuation against its own history, its peers, and the safe local alternative (government bond or cash yield). Say what has to be true for today's price to be fair.
7. **How it could go.** A sensitivity heatmap or scenario table with its assumptions printed.
8. **Risks, dates to watch, how sure we are.**
9. **Full tables and glossary.** Sources and the list of every number are added for you.

Aim for 18 to 30 charts, at least 14, of six or more types, and 2,500 to 4,500 words. A chart earns its place by answering a question; vary the form because the data differ. Do not put more than two chart rows in sequence without a sentence that tells the reader what to see. Pair charts of similar height.

## Explaining a number

1. **Split it with arithmetic that sums.** Growth into volume, price, currency and one-offs; margin into yield and cost; share price into earnings and multiple; total return into carry, price and currency. Name the leftover "everything else" and keep it visible. If the leftover is larger than the piece you talk about, choose another split.
2. **Attach outside evidence to the largest pieces, with dates.** The policy move, price index, tariff or competitor action, from the body that published it.
3. **Test the obvious story against timing and against others.** Did the cause come first, by a plausible lag? Did peers with the same exposure move too? If the obvious story fails, say so; that is often the best paragraph in the report.
4. **Say how sure we are** with the question's `sure` level, and put into the prose what evidence would prove the explanation wrong.

Correlation on a chart is never written up as a cause. Management's own explanation is a claim, so attribute it.

## Risks

Each risk has a **path** (event, then what changes, then which line or price moves), a **size** (a sensitivity with assumptions, such as the effect of one point on profit), and a **trigger** a reader could see for themselves, dated when a date exists. Rank by damage times odds. Four to seven risks, specific enough that they could not be pasted into another report. Include at least one risk to your own main conclusion. If something cannot be sized, say why.

## Getting the numbers right

- Primary source first: filing, exchange, central bank, statistics office, issuer. Press and brokers fill gaps and are graded `press`.
- Open the document and copy the figure from the table. Search snippets are not sources.
- Compare like with like. Check and record in `note`: group or parent only, reported or adjusted, average or period end, calendar or fiscal year, cumulative or single quarter, currency and rate used, before or after minorities, restated or original, adjusted for splits.
- Every figure has a period or as-of date. Prices, yields and rates are the last close before the report date; name that date.
- Define a ratio the first time it appears, and use one definition throughout.
- Let formulas do the arithmetic. Never type a figure you worked out by hand.
- If a figure cannot be found, leave it out and say so under how sure we are. Never invent or interpolate. Your own model outputs are `estimate`, with the assumption in `note`.
- When two sources disagree, use the primary one and mention the gap if it matters.

## Writing

Plain sentences, most under 25 words, paragraphs under 80. Explain each term once, in passing. Start with the point. Causes and consequences belong inside the sentences: no "Why:", "What it means", "Key takeaway", no bold lead-ins. Say "probably", "we think" or "our estimate" where you interpret. Avoid sales words, drama and advice to buy or sell. Chart titles say what the chart shows, and `sub` gives unit, period and basis.

## Modules

**Operating company.** Revenue by volume × price × currency; segments and customers; margin bridge; cash conversion (operating cash flow less capital spending against net profit); return on invested capital; debt maturity; ownership and board. Drivers: demand index, input cost, capacity, competitors' pricing, regulation. Charts: bridge, stacked segments, scatter of peers' growth against multiple, range of valuation. Sources: annual and quarterly filings, exchange announcements, industry regulator.

**Bank or insurer.** *Bank:* net interest margin split into asset yield and funding cost; loans and deposits by type; low-cost deposit share; bad loans, watch-list loans, coverage, write-offs; capital against its requirement; price to book against return on equity. Compare averages with period ends. Drivers: policy rate with lag, deposit competition, credit cycle. *Insurer:* combined ratio split into claims and costs, new business margin, solvency ratio, investment yield, reserve changes. Charts: bridge of net interest income, line with the policy rate in panel2, waffle of a thousand units of loans, heatmap of rate change against pass-through. Sources: filings, regulatory disclosure (Pillar 3), central bank banking statistics.

**REIT.** Funds from operations per unit, not net profit; net property income split into occupancy, rent change, purchases and currency; lease expiry profile; tenants; property value against the capitalisation rate; debt ratio against its legal cap, share of debt fixed, average cost of debt; payout; yield gap over the government bond; discount to net asset value. Charts: expiry columns, bridge of distribution per unit, gap line, sensitivity of asset value to the capitalisation rate. Sources: manager's reports, valuation reports, the market's REIT rules.

**Government bond.** Name the exact issue or maturity. Yield split into expected policy rate plus term premium, or real yield plus inflation, plus credit and currency parts; yield curve now against a year ago (line with maturities as keys); who holds it (area share); issuance calendar and auction cover; deficit and debt path; interest bill as a share of revenue; duration and the price loss per point of yield; hedged and unhedged return for a foreign buyer. Risks: supply, inflation, central bank buying, rating. Sources: debt office, central bank, finance ministry, statistics office, rating agencies. *Corporate bond:* add spread over the government curve, interest cover, seniority, covenants, maturity wall and recovery.

**Currency pair.** State which way up it is quoted and what a rise means. Interest gap (nominal and real), current account and its funding, portfolio flows, reserves and intervention, real effective exchange rate, terms of trade, positioning. Split a move into dollar-wide and country-specific parts by comparing with a basket of peers. Forward-implied depreciation is what the market charges; compare it with what happened. Charts: index of the pair against peers, line with the rate gap in panel2, balance-of-payments stack, range against history. Sources: both central banks, balance-of-payments statistics, BIS, CFTC positioning.

**Commodity.** Specify grade, contract and unit. Supply and demand balance by year, change in stocks, days of cover; producers and buyers by share; cost curve (bars of cost by producer) to find the price at which supply stops; futures curve and what storing or rolling costs; spare capacity, policy limits, substitution, weather; dollar and real rates for gold. Bridge the change in the balance, not the price. Sources: statistical agencies (EIA, IEA, USDA, USGS), producer groups and study groups, exchanges' stock reports.

**Crypto asset.** What the token is for and who needs to hold it; supply schedule, unlocks, share held by the largest holders and exchanges; fees and activity, separated from incentive-driven volume; fund flows, futures funding and open interest; staking yield net of new issuance; correlation with shares and real rates; rules in main markets; custody, code and governance failures. Ratios such as price to fees need their definition stated. Date and time-stamp prices in UTC. Sources: protocol documents, block explorers, fund issuers' filings, regulators, exchanges' own data.

**Equity index or ETF.** Rules, weighting and rebalancing; top holdings and sector weights; return split into earnings growth, dividends, multiple change and currency; contribution by holding (weight × return); concentration; breadth (equal-weighted against weighted); valuation against history and bond yield; who owns it and flows. For an ETF add fee, tracking gap, replication, tax leakage, liquidity and premium to net asset value. Risks include reclassification and rebalancing. Sources: index provider factsheet and methodology, fund prospectus, exchange.

## Sector overlay

Find the two or three physical or regulatory numbers that lead profit, and chart those before the accounts: same-store sales, load factor, subscribers and churn, order backlog, pipeline and patent expiry, utilisation and yield, reserves and cost, tariff base and allowed return. Use the sector regulator as a source, and compare peers on the sector's own measures.

## Country overlay

Settle these before collecting numbers, and say the ones that matter in `hero.basis` or a note.

- **Accounts:** IFRS, US GAAP or local rules; fiscal year end (March in Japan and India, and many others vary by company); reporting currency and hyperinflation adjustments; how often companies must report.
- **Primary filing site:** US SEC EDGAR; UK Companies House and the National Storage Mechanism; Japan EDINET and TDnet; Korea DART; China CNINFO; Hong Kong HKEXnews; India BSE and NSE; Indonesia IDX and OJK; Singapore SGX; Brazil CVM; Canada SEDAR+; Australia ASX; EU national regulators and issuer sites.
- **Ownership and tax quirks:** foreign limits and dual share classes, state or family control, free float, cross-holdings, dividend withholding, transaction tax, capital controls.
- **Central bank:** what it targets (inflation, currency, credit), its policy rate and last three moves with dates.
- **Searching:** use the local language for the filing name, the ratio and the event ("laporan keuangan", "決算短信", "사업보고서", "resultados trimestrais"), add the ticker, and put the original title in the source. Translate quotes and say they are translated. Check decimal and thousand marks, and local units such as lakh, crore, 億 and 조.

## Lessons from the first ten reports

- **Stress the headline.** Move its weakest input by a tenth. If the sentence stops being true, soften it ("roughly doubled", not "more than doubled") and say which input is soft.
- **Find a second basis.** When a figure is built from a run rate, look for another count in the filings on the same basis and show that it agrees.
- **Test for one-offs before praising a multiple.** Forecast earnings can include releases and write-downs. Compare them with a measure that leaves those out.
- **Name the kind of price.** List, cash, negotiated and realised prices differ, and news reports mix them up.
- **Take exchange rates from the filing.** Companies print average rates. Do not work one out from a news story's conversion.
- **Residual categories are guesses.** If the argument leans on "other" or over-the-counter demand, mark it open.
- **Look at the latest single period, not only the running total.** A nine-month gain hid a third quarter that had already turned (Telkom), and a half-year average hid a fall and a rise (CICT). Check the newest quarter on a year earlier before writing "has recovered" or "is growing".
- **Make an adjustment on both sides.** If a sold business or a one-off comes out of this year, take it out of last year too. Otherwise the growth rate means nothing.
- **Two dates can fake a pattern.** Before saying one thing explains a move, compare at least five or six dates in between, and look for a missing observation.
- **State the order of a split.** When a price is earnings times multiple, or sales are price times volume, the two pieces change with the order. Use the average of both orders, or print the other one in the chart note, and keep only claims that hold either way.
- **Give a guessed input a range.** Print the result for a low and a high value of the softest input, in the text next to the claim. Valuation models need this most: one point on the required return can move the answer more than the whole debate.
- **Look for news on the day.** Before blaming positioning or mood for a sudden move, search the date and what was announced.
- **Check the page against itself.** Several errors were contradicted by a chart, a table or a risk box further down the same page.
- **Relative timing beats correlation.** Several reports found that the usual explanation started after the move it was meant to explain.

## Before you hand over

Run check.py until it passes, then deal with the warnings or be able to say why not. Render, look at the page wide and narrow, light and dark. Read the hero, headings and short answers alone: they should tell the whole story. Reopen the sources for the ten figures the argument rests on.

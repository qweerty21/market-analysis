---
name: market-deep-dive
description: Researches one market instrument and builds an interactive, chart-heavy report page that explains why its numbers moved, ties them to real market conditions and sizes the risks ahead. Use this whenever the user asks for a deep dive, in-depth report, full analysis or breakdown of a company, ticker, stock, bank, insurer, REIT, bond, currency pair, commodity, crypto asset, index or ETF in any country, including casual asks such as "analyze BBCA", "deep dive on gold", "bedah saham TLKM", "what is going on with the yen" or "is this company healthy", even if they don't mention a report or charts. Not for a single price or figure, trade entries and chart setups, or an IPO prospectus.
---

# Market deep dive

The result is one page that a curious reader with little finance background can look through and come away knowing why the numbers are what they are. They learn by looking and keep asking "why is growth only that much?". So the value is in the explanation. A page that only reports numbers has failed, however tidy it is.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

## Work in this order

1. **Find the puzzle.** Get the latest results or data and look for two numbers that don't seem to fit together: sales up and profit down, record profit and a falling share price, a rate cut and a rising yield. That tension becomes the headline, and everything on the page serves it.
2. **Collect facts from primary sources** (filings, the exchange, the central bank, the statistics office, the issuer). Use connected market data tools if there are any, and open the documents themselves. Search snippets are not sources.
3. **Split the big moves** into pieces that add up.
4. **Find dated evidence** for the largest pieces, then test the obvious story.
5. **Attack your own answers before writing.** List the headline and each answer you plan to give. For each, look for the best evidence against it: in its own sources, in the newest data, and in one search for the opposite claim ("copper shortage" if you say surplus). Work out how much of the move your causes explain. Then change the answer, lower its grade, or keep it and print the objection in `against`. Run the four tests in `R.tests` now, while the answers can still change:
   - `basis`: do the figures you compare share a period, a tax treatment and annualising? A sale price after tax over nine months of profit can't be set beside a full-year multiple.
   - `rest`: where a part-year figure meets a full-year forecast, what must the remaining months bring, and is that believable?
   - `second`: does the headline survive another measure, contract, peer or start date? A fall from a peak often shrinks on a second contract.
   - `omitted`: what is the strongest figure in your own sources that disagrees with the page and isn't on it?
6. **Write the report's data file** for the page template, choosing charts as you go. Write the prose last.
7. **Check, look, fix**, as described under "Before handing over".

If data are missing, say so on the page. A gap that is named is fine, and an invented number ruins the rest.

## Opening pages

Opening web pages is usually the slowest part, and often limited per hour, with the limit shared by everyone working at the same time. A finished report cites 25 to 35 pages, so plan for about 40 opens and keep 8 of them for the final recheck. With helpers, divide the 40 between them.

- **Take what doesn't count first:** connected data tools, and files the shell can download. A price history is one data call or one file, never a page per date. Some sites refuse downloads, among them IDX and Bank Indonesia. Don't try to get around that: open the page with the web tool, or ask the user to attach the PDF.
- **Choose from the search results** before opening. Go to the filing or the data table, not to three articles about it.
- **Open once and ask for everything:** every row you may need from that document, copied exactly, with its period, unit and basis. Save the rows with the address and date in `notes.md`, and work from there.
- **When refused, don't wait and don't retry in a loop.** Go on with searches, arithmetic, charts and prose, and try again once at the end. If it is still refused, finish the report and name on the page the figures that were read only once.

## The page

Merge or rename freely. Each section title states what you found ("Volume did the work and price undid most of it"), so no two reports share headings.

1. **Hero:** the most surprising true thing in one sentence, three to five sentences of lead, one chart that shows the tension, six to ten key figures, and the dates and basis used.
2. **What it is and how it makes or loses money.** Short, with a picture of the parts and three to six dated turning points.
3. **The questions behind the numbers.** This is the core: five to nine questions a sharp reader would ask, each with a one or two sentence answer, the reasoning and a chart. At least one has a bridge.
4. **The outside forces:** rates, currency, policy, competition or flows, but only those that move this instrument. Show each beside the thing it moves, on the same dates.
5. **Sections for the kind of instrument** (below).
6. **What the price already assumes:** valuation against its own history, its peers and the safe local alternative, such as a government bond. Say what has to be true for today's price to be fair.
7. **How it could go:** a heatmap or scenario table with its assumptions printed.
8. **Risks, dates to watch, and how sure we are.**
9. **Year-by-year tables and a glossary.** The source list and the table of every number are automatic.

Aim for 18 to 30 charts of at least six types and 2,500 to 4,500 words. Fewer good ones beat padding. A chart earns its place by answering a question, and the sentence next to it says what to look at.

## Explaining a number

- **Split it with arithmetic that sums.** Growth into volume, price, currency and one-offs. Margin into yield and cost. Share price into earnings and multiple. Total return into income, price and currency. Keep "everything else" visible, and choose another split if it is bigger than the piece you talk about. When the named causes are smaller than the move, print the unexplained part and call it that. Holding a price down can't explain a rise in cost. If one cost line jumps while another drops, check whether costs were moved between them.
- **Tie the largest pieces to events, with dates**, from the body that published them: the policy move, the price index, the tariff, the competitor's cut. For example, a bank's margin thins because the central bank cut and loans reprice before deposits do.
- **Test the obvious story.** Did the cause come first, by a plausible lag? Did peers with the same exposure move too? The usual explanation often starts after the move it is meant to explain. When it fails, say so, because that is often the best paragraph on the page.
- **Say how sure you are**, and what evidence would prove you wrong. Management's explanation is a claim, so attribute it. Never state a cause the company didn't give as if it had.

## Risks

Look forward. Each risk has a path (event, what changes, which line or price moves), a size (what one point or a tenth does to profit or price) and a sign the reader could see for themselves, dated if possible. Give four to seven, ranked by damage times odds, and none that could be pasted into another report. Include one risk to your own main conclusion.

## Getting it right

These come from errors found when twelve finished reports were checked. Every one had at least one.

**Before collecting**
- Compare like with like: group or parent, reported or adjusted, average or period end, calendar or fiscal year, running total or single quarter, before or after minorities, restated or original, adjusted for splits. Record the basis in the fact's `note`.
- Prices, yields and rates are the last close before the report date. Name the kind of price: list, cash, negotiated and realised prices differ. Keep one basis per page, or say where it changes.
- Take exchange rates from the filing. If units are unclear, use shares of a total instead of growth rates. Use auction or market prices over proxies.
- A figure quoted in a newsletter usually exists in a filing. Go and get it.

**Before claiming**
- **Newest quarter:** check it alone against a year earlier before writing "recovering" or "growing". A nine-month gain can hide a third quarter that has already turned.
- **More than two dates:** compare at least five before saying two things moved together. For a statistical link use 24 points or more, and test whether it leads or only coincides.
- **Income:** for anything that pays dividends, distributions or coupons, collect every payment in the period with its ex date. Show the price change and the total return together, and take payments out before splitting a fall into the market's part and its own.
- **Strong words:** "stopped", "gone", "all" and "only" need a quantity, not only a price. If a source says "record", so must you.
- **Both sides:** if a sold business or a one-off comes out of this year, take it out of last year too. The same goes for any adjusted figure.
- **Order of a split:** price times volume gives different pieces depending on the order. Average both orders, as the sample does.
- **Soft inputs:** print the result for a low and a high value of the softest input. If a tenth more or less breaks the headline, soften the headline.
- **One-offs:** look for releases, write-downs and index weighting before praising a multiple or a growth rate.
- **News of the day:** search the date of a sudden move before blaming mood or positioning.
- **Leftovers:** categories such as "other" or over-the-counter demand are guesses. Don't rest the argument on them.
- **The page against itself:** a chart, table or risk box further down must not contradict the prose.

## Writing

Use plain sentences, mostly under 25 words, in paragraphs under 80. Explain a term once, in passing. Causes and consequences belong inside the sentences, so write no "Why:", "What happened", "What it means next" or "Key takeaway" labels and no bold lead-ins. Write "probably" or "our estimate" where you interpret. Chart titles say what the chart shows. Leave out drama, sales words and any advice to buy or sell.

> Weak: Net profit rose 4.9%. **Why:** higher interest income. **What it means:** watch margins.
>
> Better: Profit grew only 4.9% because the bank lent more and earned less on each loan. The central bank cut five times in a year, and loans tied to that rate reprice within weeks, while deposit costs were already close to zero and had nowhere to fall.

## By kind of instrument

**Company.** Revenue as volume × price × currency, segments and customers, margin bridge, cash flow after investment against profit, return on capital, debt maturities, owners. Find the two or three physical numbers that lead profit in its sector (same-store sales, load factor, subscribers, backlog, patent expiry, reserves, allowed return) and chart those first. For a medicine, compare with higher doses of the older drug and check patent suits.

**Bank.** Interest margin split into asset yield and funding cost, low-cost deposit share, bad loans with watch-list loans, coverage and write-offs, capital against its requirement, price to book against return on equity. Policy rate with its lag. **Insurer:** combined ratio split into claims and costs, new business margin, solvency, investment yield, reserve changes.

**REIT.** Distributable income per unit, not net profit. Property income split into occupancy, rent change, purchases and currency. Lease expiries, property value against the capitalisation rate, debt against its legal cap, share fixed, cost of debt, yield gap over the government bond, discount to asset value.

**Bond.** Name the exact issue. Yield as expected policy rate plus term premium, or real yield plus inflation, plus credit and currency parts. Curve now and a year ago, holders, issuance and auction demand, deficit, interest bill against revenue, price loss per point of yield, hedged return for a foreigner. For a corporate bond add spread, interest cover, seniority, covenants and recovery.

**Currency pair.** Say what a rise means. Interest gap, current account and its funding, portfolio flows, reserves and intervention, real exchange rate, terms of trade, positioning. Compare with a basket of peers to separate the dollar's part from the country's.

**Commodity.** Grade, contract and unit. Supply and demand by year, stocks and days of cover, producers and buyers, cost of the dearest producers, futures curve and roll cost, spare capacity, policy, weather. For gold add real rates, the dollar, central banks and funds.

**Crypto asset.** Who needs to hold it, supply schedule and unlocks, concentration, fees and activity apart from paid-for volume, fund flows, futures funding, yield after new issuance, its link with shares and real rates, regulation, custody and code failures. Times in UTC.

**Index or ETF.** Rules and weights, top holdings, return split into earnings, dividends, multiple and currency, contribution by holding, breadth, valuation against history and bonds, flows. For an ETF add fee, tracking gap, tax, liquidity and premium to asset value.

**Country.** Settle the accounting rules, fiscal year end, reporting currency, foreign ownership limits, controlling family or state, dividend tax, and what the central bank targets, with its last moves. Go to the local filing site (IDX and OJK, SEC EDGAR, EDINET and TDnet, DART, CNINFO, HKEXnews, BSE and NSE, SGX, CVM, SEDAR+, ASX, the UK's National Storage Mechanism). Search in the local language, and check decimal marks and units such as lakh, crore, 億 and 조.

## Filling in the template

`assets/template.html`, beside this file, is a complete page with its own chart engine. It draws everything from one object, `R`, with no libraries. Don't read the whole file or edit the engine. Read only the sample `R`, which shows every block and chart in use:

```bash
sed -n '/===== REPORT/,/^<\/script>/p' "<folder of this SKILL.md>/assets/template.html"
```

Write your own `R` in `data.js` as `const R={...};`, with `title` and `search` (two to four plain sentences on what the page covers) at the top, and leave out `sample`. Then build the page and run its checks in one step:

```bash
node "<folder of this SKILL.md>/scripts/build.mjs" data.js report.html
```

Without Node, copy the template and replace the sample `R`, the `<title>` and the search description by hand. The opened page shows the same checks in a red box. If `assets/` is missing, the skill was installed incompletely: say so, and give the report as a plain document instead of rebuilding the engine.

**Every number lives once, in `facts`.** Text, charts and tables refer to it by id, so a figure can't differ between two places.

- Single: `{n:'Net profit',v:43.4,u:'Rp|tn',p:'9M 2026',s:'q3',g:'reported'}`
- Series: `{n:'Net profit',x:['2024','2025'],v:[54.8,57.5],u:'Rp|tn',s:'ar',g:'reported'}`, with `null` for a gap and `e:'2026'` if values from that key on are forecasts.
- Every fact with a value needs `p` (or `x`), `g` and `s`. `s` lists only the sources the values came from, all of them primary if the fact is `reported`. A cross-check goes in `note`.
- Assumption of yours: `{n:'Assumed return',v:9,u:'|%',p:'2027',g:'estimate'}`, with no source.
- Calculated: `{n:'Growth',f:F=>pct(F.new,F.old),u:'|%'}`. Never type a figure you worked out by hand, or data inside a formula: both are refused, apart from unit constants such as 100 or 1000. Helpers are `pct(new,old)`, `share(part,whole)` and `ser(a,b,(x,y)=>x/y)` for two series. One point of a series is `F.rev['2025']`.
- `u` is the unit, as `before|after`: `'$|m'`, `'|%'`, `'| kt'`. Write 5.2 for 5.2%. `g` is `reported` (read in a primary source), `press` (anyone else's account of it), `market` (a closing price, yield or exchange rate from a data service) or `estimate` (yours or a named forecaster's). `d` fixes the decimals (give rates and yields `d:2`, so 6.25% isn't printed as 6.3%), and `note` shows in the tooltip.
- Keys such as `2025`, `2025-09`, `2025-09-17` and `Q3 2025` follow a true time scale. Anything else is spaced evenly.

**In text**, `{{id}}`, `{{id[2025]}}`, `{{id[last]}}` and `{{id[first]}}` print a fact. Add `|+` for a plus sign, `|abs` to drop the minus, `|bare` to drop the unit after it, or `|0` for the decimals. `[[q3]]` cites a source. Digits typed by hand are refused, except dates, quarters and phrases listed in `R.allow`. A source is `[title, publisher, https address, date, true if primary]`. Primary means the body that produced the figure: the filing, the exchange, the central bank, the statistics office. A site that republishes it is not, however reliable. Link the dated document or archive page itself, not a home page, a download page or a "latest" page that is overwritten. For an estimate, name who made it. If a page has no date, use the day you read it and add "undated" to its title.

**Returns.** `hero.returns` is `{price:'px_g',total:'tr_g',paid:['div']}`: the price change, the return over the same dates with every payment added, and the payments themselves. For something that pays nothing, or a page not about a price, write a sentence saying so instead.

**Tests.** `R.tests` is `{basis, rest, second, omitted}`, one or two sentences each on what you tested and found, with the figures. The page prints them.

**Blocks** (`t`): `q` for a question (`sure` is firm, likely or open, and `against` is one or two sentences with the strongest evidence against the answer, shown beside the grade; a firm answer needs a figure or a source there), `text`, `chart` for words beside a chart, `figs` for charts side by side, `table`, `risks` (risk, path, size, sign, odds, damage), `dates`, `sure`, `gloss`. A table row is a label with one series, or a label with one reference per column, where `text:…` holds words. `cols` leaves out the label column. Use `dates` for the turning points too.

**Charts** (`type`), all with `title`, `sub` (unit, period, basis) and optional `note`:

| type | shows | fields |
|---|---|---|
| `line` | change over time | `series:[[id,name]]`, `events:[[key,label]]` |
| `col` | amounts by period | `series`, `stack:true` |
| `bar` | ranking or comparison | `rows:[[label,ref,…]]`, `names` when a row has several |
| `bridge` | why a total changed | `start` (`0` for none), `steps`, `end`, which must sum, or `tol` |
| `dots` | before and after | `rows:[[label,refA,refB]]`, `names` |
| `scatter` | peers on two measures, ours first | `points:[[label,x,y]]`, `xn`, `yn` |
| `heat` | two assumptions at once | `rows`, `cols`, `f:(r,c,F)=>…`, `u`, `mid`, `base`, `hu`, `lowgood`, `abs:true` if the axes are levels, not changes |
| `split` | parts of a whole | `parts:[[label,ref]]` |

One unit per chart and six series at most. To compare a cause with its effect, put two line charts with the same dates in one block's `charts`, one above the other.

## Before handing over

1. Run the build until it prints PASS. It names every problem, such as an unknown fact, a bridge that doesn't sum, a typed number or a broken source entry. It also refuses a page where under 65% of the sourced facts are primary (`market` prices aren't counted), or where the hero rests on a press figure (closing prices graded `market` are fine there). The cure is to find the original. Only when it can't be had, set `R.weak` to a sentence saying which figures lack one and why. The page prints it. Never relabel a source to get past the check. PASS can't tell whether a link opens, a fact is true or an explanation is sound.
2. Compare the ten figures the argument rests on with the rows in `notes.md`. Reopen the source for the headline figures, for any you didn't save as an exact row, and for any that look odd.
3. Try to break your own headline, using the list under "Getting it right".
4. Look at the page if you can take a picture of it, wide and at phone width.
5. Read only the headline, section titles and short answers. They should tell the whole story.

Deliver it as an interactive page in whatever way this session offers, such as a private artifact, or otherwise as the HTML file. In the chat give the main finding in two or three sentences, the link, and what is still uncertain or was checked only lightly. Leave sharing to the user.

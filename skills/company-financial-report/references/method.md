# Method: explaining, checking and writing

Read this before collecting facts.

## Opening pages

Opening web pages is usually the slowest part. A finished report cites 25 to 45 pages, so plan for about 45 opens, or 80 for a full company report, and keep 8 of them for the final recheck. With helpers, divide the rest between them. Sometimes there is an hourly limit that everyone shares: it was met at about 100 on one evening in December 2026, and not at all on another, with 180 in 45 minutes. So keep to the plan, but don't leave a question open out of fear of a limit that hasn't shown itself.

- **Take what doesn't count first:** connected data tools, and files the shell can download. A price history is one data call or one file, never a page per date. Some sites refuse downloads, among them IDX and Bank Indonesia. Don't try to get around that: open the page with the web tool, or ask the user to attach the PDF.
- **Link the dated edition.** An address that shows the newest issue (the monthly outlook of the US energy agency, a weekly positions report, a press room) holds other figures a month later, and a reader can't check yours. Use the archive copy or the PDF with the date in its address.
- **Choose from the search results** before opening. Go to the filing or the data table, not to three articles about it.
- **Note what you read only in part.** Give such a source `'part'` as its sixth value. The page may then say that the part with the notes couldn't be opened, and never that the document doesn't say something.
- **Long documents may be cut.** A page reader can stop at a fixed length (120,000 characters when tested in December 2026), which in a bilingual filing is before the notes on segments, costs and debt. Its offset doesn't get past that. Look for a presentation, a separate notes file, a prospectus or a shorter filing that has the rows, or ask the user to attach the PDF.
- **Filings at the US SEC** can be read note by note. In the folder of the filing (`…/Archives/edgar/data/<company>/<number>/`), `FilingSummary.xml` lists short pages `R2.htm`, `R3.htm` and so on, one for each statement and note: debt, commitments and lawsuits, tax, segments. Open those instead of the long document, and never write that a note couldn't be read before trying. Management's discussion and the auditor's report aren't among them: for the reasons, open the results letter and a PDF copy of the filing.
- **When a price tool refuses** (TradingView has a daily quota), try the next connected one, such as Wolfram, which has share prices and exchange rates. Then the exchange's or central bank's own table, then a dated news report of the close. Data sites often serve a copy that is months old, so look at its date.
- **Open once and ask for everything:** every row you may need from that document, with its period, unit and basis. Ask for `label | value | value`, digits as printed. The page tool often refuses to copy a table word for word, but it does this. Save the rows with the full address and date in `notes.md`, and work from there.
- **When refused, don't wait and don't retry in a loop.** Go on with searches, arithmetic, charts and prose, and try again once at the end. If it is still refused, finish the report and name on the page the figures that were read only once.

## Explaining a number

- **Split it with arithmetic that sums.** Growth into volume, price, currency and one-offs. Margin into yield and cost. Share price into earnings and multiple. Total return into income, price and currency. Keep "everything else" visible, and choose another split if it is bigger than the piece you talk about. When the named causes are smaller than the move, print the unexplained part and call it that. Holding a price down can't explain a rise in cost. If one cost line jumps while another drops, check whether costs were moved between them.
- **Start with the largest moves**, by day, week or quarter (`facts.mjs moves`), and find what was reported on those days. Each gets its cause on the page, or the words that the cause isn't known.
- **Start with the largest piece of your own split**, and name it in the section title if the title names causes. The build refuses a bridge whose largest step the section never mentions.
- **Tie the largest pieces to events, with dates**, from the body that published them: the policy move, the price index, the tariff, the competitor's cut. For example, a bank's margin thins because the central bank cut and loans reprice before deposits do.
- **Test the obvious story.** Did the cause come first, by a plausible lag? Did peers with the same exposure move too? The usual explanation often starts after the move it is meant to explain. When it fails, say so, because that is often the best paragraph on the page.
- **List the reasons the subject itself gives**, for each large piece, including the mistakes it admits. Test them, but don't write that the cause isn't stated while the filing names one. Keep the source's strength: "may have" stays "may have".
- **Split a yearly change by quarter and segment before you name its cause.** The cause belongs to the quarter that holds most of the change. If the quarter a year ago was itself far above its neighbours, part of the fall is that high base, and an average over unequal quarters hides it.
- **Say how sure you are**, and what evidence would prove you wrong. Management's explanation is a claim, so attribute it. Never state a cause the company didn't give as if it had.

## Before you write

The argument is settled in `references/case.md`: written down, attacked by somebody else, repaired. While you write it, run the tests that the page prints later as `R.tests`:

- `basis`: do the figures you compare share a period, a tax treatment and annualising? A sale price after tax over nine months of profit can't be set beside a full-year multiple.
- `rest`: where a part-year figure meets a full-year forecast, what must the remaining months bring, and is that believable?
- `second`: does the headline survive another measure, contract, peer or start date? If it fails on one of them, it is the wrong headline.
- `oneoff` (companies): which one-time gains and costs sit in each period and in the forecast? Take out both kinds or neither, and say which.
- `omitted`: what is the strongest figure in your own sources that disagrees with the page and isn't on it?

Before the page is done, open your newest price source once more. Each reason it gives for the last move is on the page, or in the case with the reason why not.

Before you write "we found no reason", "none stated" or "no sign of", search your files and the cited documents for it, with the words it would use: provision, impairment, overdue, range, mistake, delay.

## Risks

Look forward. Each risk has a path (event, what changes, which line or price moves), a size (what one point or a tenth does to profit or price) and a sign the reader could see for themselves, dated if possible. Give two to six, ranked by damage times odds, and none that could be pasted into another report. Include one risk to your own main conclusion. Say for each risk where it stands today, from a source of the last month: not begun, under way or over. A reader must not take an event that is already happening for a possible one. The odds are those of the damage, and need a reason. A low case is worse than your own forecast, or it is no low case. For a supply risk name the largest producer first. If the odds of the cause and of the damage differ, say both.

## Getting it right

These come from errors found when twelve finished reports were checked. Every one had at least one.

**Before collecting**
- Compare like with like: group or parent, reported or adjusted, average or period end, calendar or fiscal year, running total or single quarter, before or after minorities, restated or original, adjusted for splits. Record the basis in the fact's `note`.
- A change states its two dates and what it is measured against, in the sentence itself. One sentence doesn't mix two starts, or an average with a close.
- All inputs of one calculation have the same date. Look for the missing day before you settle for the day before, and never print the wrong day in a label.
- Prices, yields and rates are the last close before the report date, and so is the change in the headline. If the headline compares monthly averages, it names the month. Name the kind of price: list, cash, negotiated and realised prices differ. Keep one basis per page, or say where it changes.
- Take exchange rates from the filing. If units are unclear, use shares of a total instead of growth rates. Use auction or market prices over proxies.
- A figure quoted in a newsletter usually exists in a filing. Go and get it.

**Before claiming**
- **Newest quarter:** check it alone against a year earlier before writing "recovering" or "growing". A nine-month gain can hide a third quarter that has already turned.
- **Season:** compare with the same quarter a year earlier first. A fall from the strongest quarter to the weakest is no news, and may not carry a headline.
- **Guidance:** turn every target and forecast into the same full-year figure as your own estimate and set them side by side, with each one-off announced since the last guidance. If one is lower than yours, your lowest case covers it. "Unchanged" guidance with a new cost in it has gone up.
- **What would have happened without it:** build that estimate from the record, such as last year's growth or the market's, not from a round plus and minus. Say in which direction it is more likely wrong. The worst case can't be milder than something the page itself calls possible.
- **More than two dates:** compare at least five before saying two things moved together. For a statistical link use 24 points or more, and test whether it leads or only coincides.
- **Income:** for anything that pays dividends, distributions or coupons, collect every payment in the period with its ex date. Show the price change and the total return together, and take payments out before splitting a fall into the market's part and its own.
- **Caveats:** what changes how a figure is read stands beside it in sight, not in a note.
- **Strong words:** "stopped", "gone", "all", "mostly", "at most" and "only" need a quantity, not only a price. If a source says "record", so must you.
- **Both sides:** if a sold business or a one-off comes out of this year, take it out of last year too. The same goes for any adjusted figure.
- **Order of a split:** price times volume gives different pieces depending on the order. Average both orders, as the template's sample does.
- **One weak source:** a target or figure that comes from one local site or a spoken remark doesn't carry a heading or a scenario by itself. Find a second source, or name it in `R.weak` with what rests on it, and say "hopes for" if that is what was said.
- **Soft inputs:** print the result for a low and a high value of the softest input. If a tenth more or less breaks the headline, soften the headline.
- **One-offs:** look for releases, write-downs and index weighting before praising a multiple or a growth rate.
- **News of the day:** search the date of a sudden move before blaming mood or positioning.
- **Sources that disagree:** print both and say who says what. First compare the date, coverage and definition of each. Stocks counted in December and at season end can differ by half a year's trade, so give no ratio between them.
- **Where it holds:** a finding from one country's data names the country in its title. Never build a range from the low end of one and the high end of another.
- **"Unusual" or "easy":** look at the same quarter and the last eight before calling a needed growth rate either.
- **Derived against printed:** if the source prints the average, the volume or the yield, use it, or show both. Say beside the chart when a split mixes bases.
- **Leftovers:** categories such as "other" or over-the-counter demand are guesses. Don't rest the argument on them.
- **The page against itself:** a chart, table or risk box further down must not contradict the prose.

## The country

Settle the accounting rules, fiscal year end, reporting currency, foreign ownership limits, controlling family or state, dividend tax, and what the central bank targets, with its last moves. Go to the local filing site (IDX and OJK, SEC EDGAR, EDINET and TDnet, DART, CNINFO, HKEXnews, BSE and NSE, SGX, CVM, SEDAR+, ASX, the UK's National Storage Mechanism). Search in the local language, and check decimal marks and units such as lakh, crore, 億 and 조.

## Writing

Use plain sentences, mostly under 25 words, in paragraphs under 80. Explain a term once, in passing. Causes and consequences belong inside the sentences, so write no "Why:", "What happened", "What it means next" or "Key takeaway" labels and no bold lead-ins. Write "probably" or "our estimate" where you interpret. Chart titles say what the chart shows. Leave out drama, sales words and any advice to buy or sell. Say each thing once: a finding in a heading isn't repeated in the first sentence below it. Round estimates to what they are worth ("about £80m", not "£81.8m"), and keep the digits a source prints.

> Weak: Net profit rose 4.9%. **Why:** higher interest income. **What it means:** watch margins.
>
> Better: Profit grew only 4.9% because the bank lent more and earned less on each loan. The central bank cut five times in a year, and loans tied to that rate reprice within weeks, while deposit costs were already close to zero and had nowhere to fall.

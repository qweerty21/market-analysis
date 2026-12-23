# Method: explaining, checking and writing

Read this before collecting facts, and again before writing.

## Opening pages

Opening web pages is usually the slowest part, and often limited per hour, with the limit shared by everyone working at the same time. A finished report cites 25 to 35 pages, so plan for about 40 opens, or 60 for a full company report, and keep 8 of them for the final recheck. With helpers, divide the rest between them.

- **Take what doesn't count first:** connected data tools, and files the shell can download. A price history is one data call or one file, never a page per date. Some sites refuse downloads, among them IDX and Bank Indonesia. Don't try to get around that: open the page with the web tool, or ask the user to attach the PDF.
- **Choose from the search results** before opening. Go to the filing or the data table, not to three articles about it.
- **Long documents may be cut.** A page reader can stop at a fixed length (120,000 characters when tested in December 2026), which in a bilingual filing is before the notes on segments, costs and debt. Its offset doesn't get past that. Look for a presentation or a shorter filing that has the rows, or ask the user to attach the PDF.
- **Open once and ask for everything:** every row you may need from that document, copied exactly, with its period, unit and basis. Save the rows with the address and date in `notes.md`, and work from there.
- **When refused, don't wait and don't retry in a loop.** Go on with searches, arithmetic, charts and prose, and try again once at the end. If it is still refused, finish the report and name on the page the figures that were read only once.

## Explaining a number

- **Split it with arithmetic that sums.** Growth into volume, price, currency and one-offs. Margin into yield and cost. Share price into earnings and multiple. Total return into income, price and currency. Keep "everything else" visible, and choose another split if it is bigger than the piece you talk about. When the named causes are smaller than the move, print the unexplained part and call it that. Holding a price down can't explain a rise in cost. If one cost line jumps while another drops, check whether costs were moved between them.
- **Start with the largest piece of your own split**, and name it in the section title if the title names causes. The build refuses a bridge whose largest step the section never mentions.
- **Tie the largest pieces to events, with dates**, from the body that published them: the policy move, the price index, the tariff, the competitor's cut. For example, a bank's margin thins because the central bank cut and loans reprice before deposits do.
- **Test the obvious story.** Did the cause come first, by a plausible lag? Did peers with the same exposure move too? The usual explanation often starts after the move it is meant to explain. When it fails, say so, because that is often the best paragraph on the page.
- **Say how sure you are**, and what evidence would prove you wrong. Management's explanation is a claim, so attribute it. Never state a cause the company didn't give as if it had.

## Attack your own answers before writing

List the headline and each answer you plan to give. For each, look for the best evidence against it: in its own sources, in the newest data, and in one search for the opposite claim ("copper shortage" if you say surplus). Work out how much of the move your causes explain. Then change the answer, lower its grade, or keep it and print the objection in `against`. Run the four tests in `R.tests` now, while the answers can still change:

- `basis`: do the figures you compare share a period, a tax treatment and annualising? A sale price after tax over nine months of profit can't be set beside a full-year multiple.
- `rest`: where a part-year figure meets a full-year forecast, what must the remaining months bring, and is that believable?
- `second`: does the headline survive another measure, contract, peer or start date? A fall from a peak often shrinks on a second contract.
- `omitted`: what is the strongest figure in your own sources that disagrees with the page and isn't on it?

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
- **Order of a split:** price times volume gives different pieces depending on the order. Average both orders, as the template's sample does.
- **Soft inputs:** print the result for a low and a high value of the softest input. If a tenth more or less breaks the headline, soften the headline.
- **One-offs:** look for releases, write-downs and index weighting before praising a multiple or a growth rate.
- **News of the day:** search the date of a sudden move before blaming mood or positioning.
- **Sources that disagree:** print both and say who says what. Never build a range from the low end of one and the high end of another.
- **"Unusual" or "easy":** look at the same quarter and the last eight before calling a needed growth rate either.
- **"Not read" or "not disclosed":** first look for the line in the documents you already cite.
- **Derived against printed:** if the source prints the average, the volume or the yield, use it, or show both. Say beside the chart when a split mixes bases.
- **Leftovers:** categories such as "other" or over-the-counter demand are guesses. Don't rest the argument on them.
- **The page against itself:** a chart, table or risk box further down must not contradict the prose.

## The country

Settle the accounting rules, fiscal year end, reporting currency, foreign ownership limits, controlling family or state, dividend tax, and what the central bank targets, with its last moves. Go to the local filing site (IDX and OJK, SEC EDGAR, EDINET and TDnet, DART, CNINFO, HKEXnews, BSE and NSE, SGX, CVM, SEDAR+, ASX, the UK's National Storage Mechanism). Search in the local language, and check decimal marks and units such as lakh, crore, 億 and 조.

## Writing

Use plain sentences, mostly under 25 words, in paragraphs under 80. Explain a term once, in passing. Causes and consequences belong inside the sentences, so write no "Why:", "What happened", "What it means next" or "Key takeaway" labels and no bold lead-ins. Write "probably" or "our estimate" where you interpret. Chart titles say what the chart shows. Leave out drama, sales words and any advice to buy or sell.

> Weak: Net profit rose 4.9%. **Why:** higher interest income. **What it means:** watch margins.
>
> Better: Profit grew only 4.9% because the bank lent more and earned less on each loan. The central bank cut five times in a year, and loans tied to that rate reprice within weeks, while deposit costs were already close to zero and had nowhere to fall.

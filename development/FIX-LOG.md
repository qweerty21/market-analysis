> Kept as it was used on 23 December 2026. Paths such as `/home/user/work` and `/mnt/project-files` belong to the workspace of that day and do not exist here. The folder names are the old ones: `final` is novo-nordisk, `tlkm` is telkom, `cict-reit` is capitaland-reit.

# Review log, 23 December 2026

## 1. indonesia-10y-bond (full)
Worst error: "US until September, Indonesia after" held only on the two end dates; monthly pairs show the gap peaked in June, closed by early October, reopened.
Also: a missing 10 November auction had produced a false "bids down 46%"; default fear is now an open question; hedging cost now from Bank Indonesia's swap auction, not from bill yields.
Left open: ministry's own late-2026 notices, share of delayed US effect.

## 2. nvidia (full)
Worst error: "the largest five customers spend more than they bring in" was a 3% gap in five companies' total spending, for customers Nvidia never names. Now "all the cash".
Also: headline tested without paper gains (operating profit +83%, free cash flow +54%, new chart); the filing's warning not to rely on last year's control reports was missing.
Left open: Microsoft and Oracle figures from a compiler, one source for the forward multiple.

## 3. bitcoin (full)
Worst error: a 0.87 link on twelve points carried the main argument. On 24 months it is 0.83, with one exception, and flows say almost nothing about the next month (0.12).
Also: Strategy's weekly share sales rose from 1.2m to 10.9m shares as their price fell from $139 to $58, now a chart.
Left open: order of cause inside a month; preferred shares outstanding since October.

## 4. nikkei-225 (full on the argument, partial on yen and banks)
Worst error: the headline set a 52% profit rise (index weights) against a 21.2% index rise; on ordinary counts profit growth is 22 to 30%. New headline rests on the published multiple, down a fifth on both ratios.
Also: "more than half" of the gain lost to the multiple depended on the order of the split; now an average, about half.
Left open: Kioxia's true share of index earnings.

## 5. gold (full on the argument, partial on mine costs)
Worst error: January's crash was blamed on crowded bets "not interest rates"; the page never mentioned that a new Fed chair was named that day.
Also: "two thirds unexplained" came from a regression that cannot tell its own effect from zero; the industry's rule of thumb explains all of it. Now an open question with both shown.
Left open: who holds the over-the-counter tonnes.

## 6. usd-idr (full on the argument)
Worst error: the export-rule evidence used two growth rates with doubtful units. Shares of the total are free of that and show conversions fell from 76% to 50%, exactly the cap.
Also: headline tested at October (8.3% against 7.1%) because the November trade-weighted value could not be reopened; hedge price backed by a central bank auction.
Left open: November trade-weighted value, central bank forward commitments.

## 7. hdfc-bank (full on the headline and margin, light on peers and governance)
Worst error: the opening said dollar deposits "did most of the damage" to the margin. The bank never says so; our own sums give 4 to 8 of the 10 basis points. Now "probably around half, possibly most".
Also: a margin of 1.6% on added assets is now shown with its rounding range (1.55 to 1.71); two weak charts removed.
Left open: September presentation and Pillar 3 not found.

## 8. tlkm (full on profit, prices and dividend, light on the rest)
Worst error: the page said mobile prices were recovering, on a nine-month gain of 6.6%. In the latest quarter the gain was −0.7% and Telkomsel's sales fell 1.0%. The evidence sat in the page's own chart and in a risk box.
Also: 69.9% stake now from Telkomsel's annual report; bond yield moved to the price date; three duplicate charts removed.
Left open: whether the tax appeal was filed, and the note behind the first-half restatement.

## 9. cict-reit (full on income and deals, light on peers)
Worst error: "8.4% growth without the sold tower" took the tower out of one year only. Done on both sides, purchases and sales explain the entire 13.8% rise and the rest did not grow.
Also: the 0.8% test group fell in one quarter and rose in the next; the two-thirds estimate now carries its range (62% to 70%).
Left open: Paragon's own income, which the trust has not published.

## 10. final, Novo Nordisk (full on medicine, patents and valuation logic, light on accounts)
Worst error: "Each added hormone has bought more weight loss" ignored Novo's own high-dose Wegovy, which reached 18.7% without one.
Also: the fair-price claim depended on an assumed 8% return (7% or 9% moves the answer from 53% to 86% of profit kept); American patent risk researched and added.
Left open: confidential Ozempic settlements could let copies in before 2032.

## Format
No fault found in the code, so nothing was changed in the renderer, the checker or the style sheet.
STRUCTURE.md gained seven lessons, because the same reasoning faults came up in several reports: running totals hiding the latest quarter (tlkm, cict-reit), two end dates standing in for a pattern (indonesia-10y-bond, bitcoin), and splits that depend on their order (nikkei-225, final, hdfc-bank). `report-structure.md` is the same file and was updated with it.
`gold/build.py` in the work folder now produces the whole report; before, it only did so through text.py.

## General lessons for the next report
1. Check the newest quarter on a year earlier before writing that something is recovering or growing. Running totals hide a turn.
2. Compare at least five dates, not two, before saying what drove a move. Look for a missing observation.
3. Build the headline a second way (another index basis, without one-offs, another month). If the two disagree, change the headline.
4. Adjust both years or neither when taking out a sale, a purchase or a one-off.
5. Give the softest input a low and a high value, and print both results next to the claim.
6. When a split multiplies (earnings times multiple, price times volume), average the two orders or print both.
7. Search the news of the day before blaming mood, crowding or positioning.
8. If two reasonable methods disagree, the answer is "open". Show both.
9. Prefer shares of a total to growth rates when units or definitions are unclear.
10. Use a price from an auction or a market over one built from proxies (hedging cost, bond yields).
11. A strong link on few points needs more points, and a test of whether one leads the other.
12. Do not state a cause the company never gave as fact. Say it is our estimate and give the range.
13. Read the page against itself. A chart, table or risk box often contradicts the opening.
14. For medicines, look for a higher dose of the old drug as well as the new one, and for patent suits and settlements.
15. A figure from a newsletter usually exists in a filing. Try the subsidiary's or the partner's annual report.

## Lessons from the judges of version 3.0.0
16. Set the outcome beside what was forecast when the period began, not only beside the year before.
17. A cause that ended before the first day explains the start, not the change.
18. A fall in sales may be the currency. Give the growth without it in the same sentence.
19. If a cited source says the opposite, print its view and its reason.
20. For an offer, say how much of the gain is already in the price and who has it.
21. Say whether something that was closed or suspended still is.
22. A claim about the reader's own country needs a second source.
23. Look at every chart at phone width.

## Lessons from the judges of version 3.1.0
24. Before writing that a move has no known cause, search the news of its worst day, twice.
25. If a source names three causes in one sentence, the page names three, or says why not.
26. A bad case never stands without its base case.
27. On futures, check a long comparison on one fixed contract.
28. Link the dated edition, not the address that always shows the newest one.

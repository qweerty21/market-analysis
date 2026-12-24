# Judgement: "What the cyberattack did to Marks & Spencer"

Report date 23 Dec 2026. Read at 1280 and 390 px, folds opened (screenshots in `shots/`). 12 page opens used, all of them, plus web searches. I read the sources through a page tool that relays text; three long M&S filings were read to character 100,000 of 120,000.

## Scores

| Part | Score | Why |
|---|---|---|
| Accuracy | **7.5** | Every headline figure and every sum I recomputed is right. Points off: the cash paragraph leaves out £121m of cash paid because of the attack (−1); "at most about £570m" is not a maximum (−1); taxes are doubled for the year without saying so in the visible text (−0.5). |
| Reasoning | **6** | The headline is labelled an estimate and has a range. Points off: £80m of later Food growth is netted against the damage without a visible warning (−1.5); the group "recovery" of 2.4% is flattered by Ocado Retail while the page claims "same basis" (−1); M&S's own blame on the attack for lower clothing *profit* is toned down to a "brake on clothing sales" (−1); a coincidence is offered as a second test (−0.5). |
| Sourcing | **7.5** | Mostly company filings, Parliament and the regulator; estimates are marked as "our calculation". Points off: the share-price paragraph has no source mark, and its link is a query page, not the price series (−1); footnotes lead to long filings with no page or section (−1); three timeline or status statements have no mark (−0.5). |
| Page | **7.5** | Answers the question in the first screen, clean on a phone, few jargon words. Points off: scenario table for the 2027 result is investor material the user did not ask for (−1); two statements pull against each other on whether £340m is too high or too low (−1); 60-row number list with raw labels such as "FY25 to FY24" and "PSP 2023" (−0.5). |

## What I checked

Sources: **FY26** = https://www.rns-pdf.londonstockexchange.com/rns/9971E_1-2026-5-19.pdf · **H1 27** = https://www.rns-pdf.londonstockexchange.com/rns/6885B_1-2026-11-3.pdf · **H1 26** = https://corporate.marksandspencer.com/sites/marksandspencer/files/2025-11/marks-and-spencer-hy-2526-rns.pdf · **FY25** = https://corporate.marksandspencer.com/media/press-releases/full-year-results-52-weeks-ended-29-march-2025

### Numbers

| # | Claim | Page | Source | Where | Verdict |
|---|---|---|---|---|---|
| 1 | Cost of the attack | roughly £340m | Recomputed: (478.0−213.4)+(491.8−444.5)+(35.9−39.1)+131.3−100.0 = 340.0 | FY26 | Sum right; meaning disputed, see fault 1 |
| 2 | Clothing profit lost | £265m | 478.0 → 213.4 = 264.6 | FY26 | Right |
| 3 | Food profit lost | £47.3m | 491.8 → 444.5 = 47.3 (H1 −127.3, H2 +80.0) | FY26, H1 26 | Right, but net of growth |
| 4 | Direct costs / insurance | £131m / £100m | 131.3 / 100.0, "recorded centrally in adjusted profit" | FY26 | Right |
| 5 | Company forecast | about £300m before insurance and cost savings | "impact on Group operating profit of around £300m for 2025/26" before mitigation | FY25 | Right; compared on a different basis, see fault 6 |
| 6 | Low and high estimates | £240m / £470m | 340 − 2×50 = 240; 340 + 132 = 472 | H1 26, FY25 | Sums right; the doubling is the writer's assumption |
| 7 | Clothing profit, latest half | £151m against £243m, −38% | 150.5 against 243.4, −38.2% | H1 27 | Right |
| 8 | Group profit, latest half | £403m against £413m, −2.4% | 403.2 against 413.1, −2.4% | H1 27 | Right as reported; not like for like, see fault 2 |
| 9 | Fall in online clothing sales | 42.9% | 42.9%, to £382.3m | H1 26 | Right |
| 10 | Clothing margin steps | 12.0% to 7.5%; −1.6, −0.9, −0.8, −0.8, −0.4 | Same figures | H1 27 | Right |
| 11 | Free cash flow and tax | £443m → £131m; tax £201m lower | 443.3 → 131.3; tax 208.3 → 7.1 | FY26 | Right; explanation incomplete, see fault 4 |
| 12 | Scenarios | £960m / £941m (+10%) / £790m | Recomputed 958 / +10.4% / 788; £941m is in the article | H1 27, FY26, https://www.esmmagazine.com/retail/ms-profit-rebounds-from-cyberattack-but-clothing-drags-on-recovery-325291 | Right |
| + | Gross margin hit, Oct 2025 to Mar 2026 | 3.5 points | Recomputed 3.54 from two company figures. M&S does say it was "weighted towards H2" | FY26, H1 26 | Right |
| + | Capita fine | £14m, 6.6m people, £45m proposed | Same. It was a settlement in which Capita admitted liability | https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/10/capita-fined-14m-for-data-breach-affecting-over-6m-people | Right |
| + | Legal ceiling of a fine | "at most about £570m" | 4% × 14,178 = 567, but that turnover leaves out Ocado Retail, which M&S now consolidates | FY26; ICO's rule on "undertakings" seen only as a search result | Wrong as a maximum, see fault 5 |
| + | Share-price moves | −16%, +2%, +29%, +18%, +25%, −11% | Sums agree with the page's own prices | Prices not opened | Not checkable by me |

### Statements

| # | Claim | Source says | Where | Verdict |
|---|---|---|---|---|
| 1 | Entry on 17 April by impersonation, through a third party; ransom not disclosed | "sophisticated impersonation"; "also involved a third party"; "we are not discussing any of the details" | https://committees.parliament.uk/oralevidence/16268/html/ | Right |
| 2 | Clothing suffered from clearance, mainly in the second half | "markdown and clearance of excess seasonal stock related to the incident, principally in H2" | FY26 | Right |
| 3 | Missing clothing margin is mostly running costs "which M&S mainly explains in other ways" | Central costs: marketing and Sparks. But M&S puts lower clothing sales and profit down to "availability disruption reflecting the long-tail impact of the incident", plus a hot summer | H1 27; https://www.ajbell.co.uk/news/articles/ms-rebounds-cyber-attack-food-offsets-clothing-profit-miss | Imprecise |
| 4 | No executive bonus because of the attack; long-term award 78.8%, no cut | "In light of the cyber incident … no bonus scheme would operate"; "No discretion was applied" | https://corporate.marksandspencer.com/sites/marksandspencer/files/marksandspencer/annual-report/m-and-s-remuneration-overview-2026.pdf | Right |
| 5 | Chairman extended three years, partly to see through the aftermath | Three years, subject to annual review; the review looked at the business "in the aftermath of the cyber incident". Main reason given is continuity of the transformation | https://corporate.marksandspencer.com/sites/marksandspencer/files/06-2026/Corporate%20Governance%20Statement%202026.pdf | Slightly imprecise |
| + | "We found no charge over M&S" | One search showed arrests, and charges only over Transport for London | Web search | Consistent, not proven |

Not opened, for lack of page opens: the half-year presentation, STV, MoneyWeek, the NCA page, the ICO statement and fine-ceiling page, the copy of the 13 May notice, the company's cyber page, Wolfram.

## Faults, worst first

**1. Food's later growth is quietly set against the damage.**
Words: "The attack cost M&S roughly £340m before tax" and "assumes that profit wouldn't have grown".
Why: Food lost £127m in the attack half and gained £80m in the next. The £340m subtracts that gain, so ordinary Food growth pays for part of the attack. With Food counted only in the half that was hit, the same sum gives about £420m. The only warning, "Net of growth in the second half", sits in the folded number list, not beside the chart. A reader sees "Food profit lost £47.3m" in the chart and "lost £127m" two screens later with no bridge.
*Rule:* when a component of a headline sum changes sign between sub-periods, show both parts, or give the alternative total next to the headline. Automatic check: flag any yearly component whose halves have opposite signs.

**2. "Nearly recovered" is not measured on the same basis.**
Words: "Group profit is nearly back", "2.4% below two years ago", and under tests "Same basis: Halves are compared with the same half before the attack, such as £403m with £413m."
Why: the 2024 half carried a £16.0m share of Ocado Retail's loss. The 2026 half consolidates Ocado Retail at a £25.6m operating profit, with £3.6m taken out for minorities. Leaving Ocado out of both, I get roughly £400m against £429m, about 7% lower (my inference from those lines). The three businesses the page itself uses add up to 3.4% lower. The page excludes Ocado from the £340m "because it joined the accounts" but not here, and says nothing.
*Rule:* if a change of perimeter is excluded from one comparison, every other comparison over the same dates must exclude it or say so. Automatic check: a perimeter-change flag on the period that blocks the words "same basis".

**3. The company's own blame on the attack is toned down.**
Words: "Only in part: most of the missing margin is now running costs, which M&S mainly explains in other ways" and "M&S names stock shortages after the attack as a brake on clothing sales".
Why: AJ Bell's report has M&S attributing lower clothing sales *and profit* to the "long-tail impact of the incident". The writer's own notes say M&S "still names stock availability first"; the page doesn't tell the reader. The margin split also can't carry the conclusion: costs are shown as a share of sales, so sales lost to empty shelves raise every cost line. The page treats gross margin as the only place where damage is "visible". It also leaves out a strong rival explanation it had collected: the clothing market was 5.5% smaller than two years earlier while M&S gained share.
*Rule:* quote the company's first-named cause in the answer itself, with its object (sales, profit, or both) unchanged. Any split by share of sales needs a line on fixed costs. Automatic check: list collected reasons that contradict the short answer and require each on the visible page.

**4. The cash answer leaves out the cash the attack itself cost.**
Words: "Cash generated fell from £443m to £131m, mainly because profit fell. Higher investment and Food's growth also used cash, while a tax bill £201m lower cushioned the fall."
Why: M&S also lists higher cash spent on separately reported items, up £77.7m, driven by £121.0m of incident-related costs. For a question about the attack's impact this is the most direct cash effect, and it is missing. The writer had the line (−£130.7m against −£53m).
*Rule:* when explaining a change, reconcile the named drivers to the total and name any driver above, say, 20% of it. Automatic check: compare drivers in the text with the rows of the cash-flow table held in the data.

**5. "At most" is not a maximum.**
Words: "The legal ceiling is far higher, at most about £570m for M&S" and "a fine of up to £570m in law".
Why: the sum uses sales "without Ocado Retail". The rule is 4% of the worldwide turnover of the undertaking, and the regulator has separate guidance on which group companies count. M&S consolidates Ocado Retail, so the true ceiling may be higher. The exclusion appears only in the folded list. Repeating the figure in the scenario table also gives weight to an outcome the page then says has no sign of happening.
*Rule:* words such as "at most", "up to" or "ceiling" need the widest legal base. Automatic check: flag "at most/up to" beside a figure whose name contains "without" or "excluding".

**6. The £340m and the £300m are not comparable, and the page doesn't say so.**
Words: "only a forecast in May 2025 of about £300m before insurance and cost savings. Taking out new taxes, ours would be £240m".
Why: £300m is lost operating profit before insurance; £340m is lost profit plus direct costs minus insurance. The matching figure is the page's own £309m, a close and useful confirmation that the reader never gets. The £240m rests on doubling one half's "over £50m", which the visible text hides. That may overstate the tax effect, since £24.5m of the half was a packaging charge recognised for the first time in that half.
*Rule:* put two estimates side by side only on one basis, or give the converted figure. Any assumption that moves the range by more than 10% belongs in the visible sentence.

**7. The page disagrees with itself on the direction of the error.**
Words: "Our estimate is more likely too low than too high" against "Taking out new taxes, ours would be £240m, and higher pay could lower it further".
Why: the known downward corrections (about £100m plus pay) are as large as the hypothetical upward one (£132m, one strong year repeated). "More likely too low" isn't shown.
*Rule:* a claim about the direction of an error must cite the sizes on both sides.

**8. The insurance claim is not listed as open.**
Words: "What is still undecided? Whether the stolen data leads to a fine or to payouts".
Why: the chairman told MPs in July 2025 that M&S would make "a significant claim" and that the process was "likely to take 18 months", which runs to about January 2027. The writer's notes record that it was not established whether the claim is closed. More insurance would lower the headline. The page is silent.
*Rule:* every "not found" in the notes that touches the headline sum goes on the page as an open point.

**9. A coincidence is presented as a second test.**
Words: "the same sum gives £324m, close to the full-year estimate."
Why: it uses the same method and data. The totals are close only because the second half's £67m clothing loss and £30m of costs were offset by £80m of Food growth, which is fault 1 again.
*Rule:* a second measure must use a different method or source.

**10. Share prices have no source mark and no usable link.**
Words: "The shares fell 16% between 17 April and 13 May 2025 …" (whole paragraph).
Why: no footnote, and the listed link is a general query page, not the daily prices. It also gives the fall of the last five weeks but not the strong rise during 2026 (one source says 31% by 4 November).
*Rule:* no paragraph with figures without a mark; links must open on the figure.

**11. Investor scenarios in a question about impact.**
Words: "How this financial year could end (53 weeks to 3 April 2027)".
Why: the user asked what the attack did to the company. The table forecasts group profit, its "best" case is only 2% above the analysts' average, and best and worst ignore the extra week. Meanwhile customers, market share and rivals, which are part of the impact, get no line, nor does the departure of the digital chief in September 2025, which the writer had collected.
*Rule:* each block must answer the user's question; test by asking which word of the question it serves.

**12. Small things.** Sentences without a mark: "They return on 10 June, click and collect on 11 August" (the mark stands before it), "M&S hasn't said how many customers were affected". Digital and technology costs, 0.8 points of the margin loss, get no explanation in the text. Raw labels in "Every number on this page": "FY25 to FY24", "PSP 2023 award vesting", and lists of 16 prices without their dates. The column chart runs to −£300m with no bar beyond −£197m.
*Rule:* check that each sentence with a date or a figure ends with a mark; run a jargon list over the folded parts too.

## The two best things

1. **The figures hold.** Every company number I traced matched the filing, and every sum recomputed to the pound shown. The headline is openly called an estimate, with a range and the case against it in the first screen.
2. **It separates the group from clothing.** The half-by-half chart shows at a glance that Food came back after one half and clothing did not, and the page resists the easy story that all of today's clothing weakness comes from the attack.

# Test of the company skills, 24 December 2026

The three company skills split the work: Sonnet 5.6 helpers at medium effort collect facts into files, and Opus 5.6 at high effort checks them, analyses and writes. This is what was tried and what was not.

| Step | Tried on | Result |
|---|---|---|
| Choosing the right skill | 30 sample requests, one Sonnet agent that saw only the descriptions | All 30 as intended, 4 of them marked close |
| Helpers collecting facts | Mayora (full report), BBCA (results), Unilever Indonesia's food sale (event), 8 helpers side by side | 324 facts, all passing the fact check. About 30 minutes and 85 page opens, held back by the hourly page limit |
| Opus taking over the facts and writing | BBCA only | 7 minutes, 8 page opens, 18 charts, build check passed |
| An independent judge | The BBCA report | 8 accuracy, 7 reasoning, 8 sourcing honesty, 8 page |

The market skill, written by Sonnet alone on other subjects, scored 6 for reasoning in both earlier rounds. Different subject, writer and judge, so one point more is a hint and not proof.

**Not tried:** the full company report and the event report beyond collecting facts, the second round of helpers for competitors, and the smaller page budgets. The helpers were started by hand, because an agent started by another agent could not start its own.

## What the judge found in BBCA

1. The main "why" title named volume and cheap credit, while the page's own bridge showed fees, trading and insurance as the largest gain.
2. The page said the repo line in the September filing "wasn't read". It was in a filing the page cites, and shows the borrowing was repaid. The page also didn't say that repaying it lifts the margin and not the income.
3. It called the loan growth needed for the top of the guidance unusual, although loans had grown faster in the last quarter of 2025.
4. It gave guidance of 10% to 12%, hiding that other reports said 10% to 11%.
5. It worked out growth in earning assets at 8.5% when BCA prints 7.0% for average loans.
6. "A thinner cushion" was wrong: coverage of bad loans and of loans at risk had both risen.
7. It left out the cut in the reserve requirement, which was among the collected facts.

These were corrected in `examples/bbca-results-9m-2026.html`. The corrected report was not judged again.

## What the writer found

- One helper read a table of bad-loan ratios one column off. The quote held the same mistake, so the fact check passed it.
- The page demanded a cash-flow test and a sentence on dividends that make no sense for a bank's results.

## What changed in the skills afterwards

- The build refuses a page if the largest step of a bridge is never mentioned in its section.
- The guide asks the lead to recompute ratios from their amounts, to print both sides when sources disagree, to check past quarters before calling a growth rate unusual, and to look in the cited documents before writing "not read". These are guide text, which earlier rounds showed is followed less reliably than build checks.
- Banks can answer "is the profit real?" with provisions and recoveries, and helpers get a list of extra rows for banks.
- Charts sit side by side when a question has more than one, which removes most of the empty space.

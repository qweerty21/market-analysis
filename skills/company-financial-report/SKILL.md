---
name: company-financial-report
description: Explains one company's financial results in depth, as an interactive page, for a user who already knows the company, covering the change against last year and last quarter, what drove it, margins, cash flow, debt, quality of earnings and red flags, with no company profile. Use when the user asks only about the numbers of a company, bank, insurer or REIT, such as "laporan keuangan BBCA kuartal ini", "review Q3 results of NVIDIA", "why did Telkom's profit fall", "bedah lapkeu", "just the financials, I know the company" or "cek utang dan arus kas". Not for a company they want to get to know or its owners (company-full-report), a deal, lawsuit, default or other single event (company-event-report), bookkeeping or preparing accounts, a single figure, or markets that aren't companies (market-deep-dive).
---

# Financial report

The reader knows the business and wants to know what the newest results really say: what changed, why, whether the profit is real and whether the debt is safe. Skip the profile, history, board and owners. One line may recall what a segment is.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

Keep this folder whole. `scripts/` and `assets/` make the page, and `references/` holds the parts of this guide. If they are missing, say that the skill is installed incompletely and give the report as a plain document.

## Work in this order

1. **Read** `references/method.md`, `references/helpers.md` and `references/company-types.md`.
2. **Fix the basis.** Use the newest period filed unless they name one, and say if it is unaudited. Compare with the same period last year and with the quarter before. For a running total, take the newest quarter out and look at it alone.
3. **Brief the helpers**, and read the notes to the accounts yourself.
4. **Take over the facts and read the whole pool**, flagged ones first. No headline before that, not even as an idea: a story chosen early hides the facts that don't fit it.
5. **List the largest moves** by quarter, segment and line (`facts.mjs moves pool.json`), split them into pieces that add up, and test the reasons given. Write down what speaks against the easy story. Two numbers that don't fit together are often the best question of the page.
6. **Choose the headline and settle the argument** by `references/case.md`: at least three headlines, each against its worst fact. Write `case.md`, have a new subagent attack it with the documents open, and repair it. This step decides how good the report is, so don't shorten it.
7. **Write the page** from the case by `references/page.md` with `kind:'results'`, the prose last. Then check, have it read by others, look and fix, until the build with `--final` prints READY.

## Helpers

Data collection is split among two helpers, and the main chat does the thinking. `references/helpers.md` says how to brief them, take over their facts and carry on without them. The lead works best on Opus at high effort (Opus 5.6 when this was written). A skill can't switch the main chat's model, so if it runs on a smaller one, mention that in one line and go on.

| Helper | Collects |
|---|---|
| `fin` Statements | Three years and the last eight quarters of the income statement, balance sheet (also the one a year ago) and cash flow; segments, volumes and prices; the notes on debt, receivables, inventory, related parties, one-offs, tax, commitments and later events; the auditor's opinion |
| `ctx` Context | What management said caused the results (presentation, call, discussion), guidance and forecasts with their dates and authors, dated outside causes such as rates, currency, input prices and tariffs, the same key measures at two or three peers for the same period, dividends with ex dates, share price and its reaction |

## The page

Merge or rename freely. Titles state what you found.

1. **Hero:** the answer to their question in one sentence of at most 105 characters, a lead of two or three sentences, how sure that is and the best argument against it (`sure`, `but`), one chart that shows it, four to six key figures, and one line on dates and basis.
2. **What changed**, against last year and last quarter, in one table: sales, operating profit, net profit, cash from operations, free cash flow, net debt. Mark the one-offs (`is:'change'`), costs as well as gains.
3. **Why it changed.** Two to four questions, each with the answer, the reasoning and a chart. A bridge for the line that carries the story. Each large step has the reason the company gives, or says that it gives none. State the leftover that nobody explains.
4. **Is the profit real, and can it pay its debts?** (`is:['cash','debt']`) Profit against operating cash over several periods, receivables and inventory against sales, one-offs, tax rate; net debt, interest cover and maturities against cash. For a bank or insurer test provisions against bad loans, recoveries, trading gains and reserve releases, then coverage, funding and capital.
5. **Red flags and good signs** (`is:'flags'`): only what you found, each with its number and how serious it is, and one line that names the checks which came out clean.
6. **What to watch in the next report:** two to four risks with a size, what the rest of the year must bring to meet guidance, and what changed inside the guidance since last time.
7. **Tables** for the periods, behind `fold`.

The build refuses more than 1,000 words, 7 charts and 4 questions in sight. A reader has about seven minutes, and each extra claim is one more that can be wrong. The words above 850 are there for context, not for another claim: the dates of a change, what it is measured against, and the caveat that changes how a figure is read stand in sight beside it, never only behind `fold`. Don't fill the page up to the limit. What only backs things up goes behind `fold` or away. Every block answers part of the question. One that ends in "no link found" goes.

Add valuation only if they ask, or as one line in the lead.

Checks for red flags: sales growing faster than cash collected; receivables or inventory growing faster than sales; profit carried by gains on sales, revaluation or tax; capitalised interest or development costs rising; provisions falling while risk rises; short-term debt above cash; new or larger dealings with related parties; auditor changed, opinion qualified or an emphasis on going concern; late filing or restated figures; dividends paid from borrowing. A flag is a reason to look, so give the harmless explanation too and don't call it fraud.

## Before handing over

Follow the end of `references/page.md`. Also check that the statements tie: the profit bridge ends at the filed figure, the parts of cash flow add up to the change in cash, and assets equal liabilities plus equity in the facts you used.

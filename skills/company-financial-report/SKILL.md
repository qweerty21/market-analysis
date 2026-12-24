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
4. **Find the puzzle:** the two numbers that don't fit together. It becomes the headline.
5. **Take over the facts, split the changes** into pieces that add up, and test the reasons given.
6. **Attack your own answers** with the four tests in `references/method.md`, while they can still change.
7. **Write the page** by `references/page.md` with `kind:'results'`, the prose last. Then check, have it read with fresh eyes, look and fix.

## Helpers

Data collection is split among two helpers, and the main chat does the thinking. `references/helpers.md` says how to brief them, take over their facts and carry on without them. The lead works best on Opus at high effort (Opus 5.6 when this was written). A skill can't switch the main chat's model, so if it runs on a smaller one, mention that in one line and go on.

| Helper | Collects |
|---|---|
| `fin` Statements | Three years and the last eight quarters of the income statement, balance sheet (also the one a year ago) and cash flow; segments, volumes and prices; the notes on debt, receivables, inventory, related parties, one-offs, tax, commitments and later events; the auditor's opinion |
| `ctx` Context | What management said caused the results (presentation, call, discussion), guidance and forecasts with their dates and authors, dated outside causes such as rates, currency, input prices and tariffs, the same key measures at two or three peers for the same period, dividends with ex dates, share price and its reaction |

## The page

Merge or rename freely. Each section title states what you found.

1. **Hero:** the finding in one sentence, a short lead, one chart that shows the tension, six to ten key figures with their change, and the basis.
2. **What changed**, against last year and last quarter, in one table: sales, gross profit, operating profit, net profit, cash from operations, capital spending, net debt. Mark the one-offs (`is:'change'`), costs as well as gains.
3. **Why it changed.** Three to six questions, each with a short answer, the reasoning and a chart. A bridge for sales and one for profit. State the leftover that nobody explains.
4. **Is the profit real?** (`is:'cash'`) Profit against operating cash over several years, receivables and inventory days against sales, one-offs, capitalised costs, changes in accounting policy, tax rate, dealings with related parties. For a bank or insurer, cash flow says little: test provisions against bad loans, recoveries, trading gains and reserve releases instead.
5. **Can it pay its debts?** (`is:'debt'`) Net debt, interest cover, maturities by year against cash and free cash flow, currency and floating share, covenants if disclosed. For a bank or insurer use bad loans, coverage, funding and capital or solvency instead.
6. **Red flags and good signs** (`is:'flags'`), each with the number, where it stands in the accounts and how serious it is. If a usual check came out clean, say so: "none found" is useful when the reader sees what was checked.
7. **What to watch in the next report:** two to four risks with a size, the dates, what the rest of the year must bring to meet guidance, what changed inside the guidance since last time, and how sure we are.
8. **Tables** for the periods, closed with `fold`, and a short glossary.

Aim for 10 to 16 charts and 1,000 to 1,600 words of prose, as the build counts them. Add valuation only if they ask, or as one line in the lead.

Checks for red flags: sales growing faster than cash collected; receivables or inventory growing faster than sales; profit carried by gains on sales, revaluation or tax; capitalised interest or development costs rising; provisions falling while risk rises; short-term debt above cash; new or larger dealings with related parties; auditor changed, opinion qualified or an emphasis on going concern; late filing or restated figures; dividends paid from borrowing. A flag is a reason to look, so give the harmless explanation too and don't call it fraud.

## Before handing over

Follow the end of `references/page.md`. Also check that the statements tie: the profit bridge ends at the filed figure, the parts of cash flow add up to the change in cash, and assets equal liabilities plus equity in the facts you used.

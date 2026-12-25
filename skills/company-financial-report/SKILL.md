---
name: company-financial-report
description: Explains one company's financial results in depth, as an interactive page, for a user who already knows the company, covering the change against last year and last quarter, what drove it, margins, cash flow, debt, quality of earnings and red flags, with no company profile. Use when the user asks only about the numbers of a company, bank, insurer or REIT, such as "laporan keuangan BBCA kuartal ini", "review Q3 results of NVIDIA", "why did Telkom's profit fall", "bedah lapkeu", "just the financials, I know the company" or "cek utang dan arus kas". Not for a company they want to get to know or its owners (company-full-report), a deal, lawsuit, default or other single event (company-event-report), bookkeeping or preparing accounts, a single figure, or markets that aren't companies (market-deep-dive).
---

# Financial report

The reader knows the business and wants to know what the newest results really say: what changed, why, whether the profit is real, whether the debt is safe, and what comes next. Skip the profile, history, board and owners.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

1. Read `references/guide.md` and `references/company-types.md`.
2. Use the newest period filed unless they name one. Compare with a year earlier and the quarter before; for a running total, look at the newest quarter alone as well.
3. Research, write `report.html` around their question, then the one fact-check in the guide.

A reader of results expects, whatever the layout:

- one table of the key lines against last year, last quarter, the company's own guidance and the analysts' consensus (say so where there is none);
- what the share price did when the results came out, and what people put that down to;
- the line that moved split into its drivers, such as volume, price, mix and currency, with the reasons the company gives;
- cash against profit, debt, one-offs and anything that looks wrong;
- the outlook and what would change it.

The lead does the analysis, writing and design, best on Opus at high effort. A skill can't switch the main chat's model, so go on with what you have. Keep this folder whole.

## Helpers

| Helper | Collects |
|---|---|
| `fin` Statements | Three years and the last eight quarters of the statements, segments, volumes and prices, the notes on debt, receivables, inventory, one-offs, tax and commitments |
| `ctx` Context | What management says caused the results, guidance, analyst consensus, outside causes with dates, peers, the share price and its reaction |

---
name: company-full-report
description: Builds a full top-down report, as an interactive page, on one company the user wants to get to know, covering economy, industry, competitors, business, directors and commissioners, shareholders to 1%, insiders, ultimate owner (UBO), financials, valuation and risks. Use for a deep dive, full analysis, company profile or ownership research on any listed or private company, bank, insurer or REIT in any country, including open requests such as "analyze BBCA", "bedah saham TLKM", "profil lengkap perusahaan ini", "siapa pemilik MYOR" or "is this a healthy company". This is the default when a company is named without saying which report. Not for its latest results alone (company-financial-report), one event and its impact (company-event-report), gold, currencies, bonds, crypto or indexes (market-deep-dive), a single figure, trade entries or an IPO prospectus.
---

# Full company report

For a reader who doesn't know the company yet and has little finance background. Afterwards they know what it lives from, who controls it, how it compares, why its numbers are what they are, what the price assumes and what could go wrong. Explain; a list of facts is not a report.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

1. Read `references/guide.md`, `references/company-types.md` and `references/ownership.md`.
2. Research from the outside in: the economy and industry where they touch this company, the competitors, the business, the people, the owners, five years of accounts, the price.
3. Write `report.html` around the conclusion, then the one fact-check in the guide. This report may be longer than the guide's figure: put the depth behind folds.

It must hold:

- how it earns money, and what drove the numbers;
- five to eight competitors on the same measures, period and currency, direct ones first;
- the full board of directors and board of commissioners, all shareholders down to 1% or below, insiders' holdings and trades, and the chain to the ultimate beneficial owner, or "not disclosed" where it ends;
- whether the share looks cheap, fair or dear, against what, and what must be true for that price;
- the risks with their size, and what to watch.

The lead does the analysis, writing and design, best on Opus at high effort. A skill can't switch the main chat's model, so go on with what you have. Keep this folder whole.

## Helpers

| Helper | Collects |
|---|---|
| `fin` Financials | Five years and eight quarters of statements, segments, debt, cash flow, dividends, share price; later the same measures for the chosen competitors |
| `own` Ownership | Everything in `references/ownership.md` |
| `mac` Economy and industry | Rates, currency, demand, market size and shares, regulation, input prices, candidate competitors |
| `news` Events | Dated events of the last two years, lawsuits, deals, guidance, management's explanations, the strongest criticism |

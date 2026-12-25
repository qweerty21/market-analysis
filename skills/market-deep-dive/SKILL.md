---
name: market-deep-dive
description: Researches one market instrument that is not a company and builds an interactive, chart-heavy report page that explains why its numbers moved, ties them to real market conditions and sizes the risks ahead. Use this whenever the user asks for a deep dive, in-depth report, full analysis or breakdown of a bond, interest rate, currency pair, commodity, crypto asset, index, fund or ETF in any country, including casual asks such as "deep dive on gold", "kenapa rupiah melemah", "what is going on with the yen", "analisa IHSG" or "is bitcoin still healthy", even if they don't mention a report or charts. Not for a company, bank, insurer or REIT (company-full-report for getting to know it, company-financial-report for its results, company-event-report for one event), a single price or figure, trade entries and chart setups, or an IPO prospectus.
---

# Market deep dive

For a curious reader with little finance background, who wants to know why the numbers are what they are and where they could go. A page that only reports numbers has failed.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

1. Read `references/guide.md`.
2. Research what the thing is, who makes and who needs it, the long history as well as this year, the move everyone is asking about and its causes, and what is expected.
3. Write `report.html` around the questions a sharp reader would ask, then the one fact-check in the guide.

The subject is the whole instrument, not one exchange's price of one grade: say which price you show and what it leaves out. By kind, cover what bears on the answer:

- **Commodity:** supply and demand, who grows or mines it and who uses it, stocks against use, ten years or more of price, costs, policy, weather, futures curve.
- **Currency pair:** what a rise means, interest gap, current account and flows, reserves and intervention, real exchange rate, the dollar's part against the country's.
- **Bond:** the exact issue, yield split into policy path and premium, curve, holders, issuance, fiscal picture, price loss per point of yield.
- **Crypto asset:** who needs it, supply and unlocks, concentration, fees and use, fund flows, funding rates, regulation, custody.
- **Index or ETF:** rules and weights, top holdings, return split into earnings, dividends, multiple and currency, breadth, valuation; fees and tracking for an ETF.

Then: what today's price already assumes, scenarios with their assumptions shown, the risks and dates ahead.

The lead does the analysis, writing and design, best on Opus at high effort. A skill can't switch the main chat's model, so go on with what you have. Keep this folder whole.

## Helpers

| Helper | Collects |
|---|---|
| `data` Figures | Prices by day or week for a year and by year further back, supply, demand, stocks, holdings or flows, what the market and named houses expect |
| `why` Causes | The reasons and events behind each large move, policy, weather or regulation, the strongest case against the usual story, dates ahead |

# Audit: gold

Sources reopened on 23 December 2026 after the report was drafted. Pages were read through WebFetch, which quotes or tabulates the page.

| # | Figure in report | Source wording or row | URL | Result |
|---|---|---|---|---|
| 1 | Spot 3,607.56 USD/oz, 22 Dec | "Gold spot price is trading at $3,607.56 per ounce, down $17.91 (-0.49%) on the day." | usagold.com/daily-precious-metals-market-report-december-22-2026/ | matched (press; an intraday quote, not an official close) |
| 2 | Record 5,595; low 3,427; 2026 so far -16.93%; DXY +8.11% | Gold: close 3,628.5, YTD -16.93%, YTD high $5,595, low $3,427. DXY 106.3, YTD +8.11% | gold.org/download/file/21490/WMM_21_Dec_2026_Twice_the_fun.pdf | matched. Dates of high (29 Jan) and low (25 Nov) come from press |
| 3 | 10-year real yield 1.89 on 29 Jan, 1.72 on 27 Feb | "2026-01-29 1.89"; "2026-02-27 1.72", lowest value in the file for 2026 | fred.stlouisfed.org/data/DFII10 | matched. File copy ends 30 March |
| 4 | Real yield 2.87, 10-year 5.02, 2-year 4.86, 21 Dec | H.15 of 22 Dec, column Dec 21: 2.87, 5.02, 4.86 | federalreserve.gov/releases/h15/ | matched |
| 5 | Funds hold 4,254t; +225t in 2026; COMEX net long 471t | "collective holdings were down 21t to 4,254t"; "US$40bn, equivalent to a 225t rise in holdings"; "471t by the end of November" | gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/12 | matched |
| 6 | Quarterly balance, e.g. OTC 247.4 / 305.0 / 143.5; ETFs 62.4 / -47.3 / 211.2; central banks 57.7 / 296.3 / 321.2 | Table 1, same rows | gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026 | matched; parts sum to total supply |
| 7 | 2025: ETFs 801.2, OTC 2.9, jewellery 1,638.0, supply 5,002.3, price 3,431.5; 2024: investment 1,185.4, OTC 331.3, price 2,386.2 | Table 1 annual columns | gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025 | matched |
| 8 | Q1 2026 central banks 244t cut to 57t | "Metals Focus has revised its estimate for Q1 2026 central bank gold demand from 244t to 57t." "The 187t difference has been reclassified as over-the-counter (OTC) and other demand." | gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q1-2026 | corrected: draft said "most of" the difference moved, it was all of it |
| 9 | Average mine cost 1,930; margin 2,582 | "AISC rose by 8% q/q and 22% y/y to a record US$1,930/oz"; "contracted by 16% q/q to US$2,582/oz" | gold.org/goldhub/gold-focus/2026/11/gold-miners-remain-resilient-despite-tighter-margins-q226 | matched |
| 10 | Rules: 50t = 3%, 50bp = 10%, 2% dollar = 3%; model shares 26/16/15/9/4/30 | "Each additional 50t of demand would lift the gold price by approximately 3%"; "Each sustained 50bp increase ... would push gold prices down by 10%"; "Each 2% appreciation ... down by 3%"; Table 1 | gold.org/goldhub/research/gold-outlook-2027 | matched |

## What I doubt

- **Our regression.** Monthly averages, 48 or 59 observations. Script: /home/user/work/gold/reg.py. The real-yield coefficient with the dollar included (-3.96) has a t-value of -1.6, so it is not distinguishable from zero. Monthly averaging, lags and momentum could all hide a rate effect. The report says so.
- **Over-the-counter tonnes.** Partly a statistical residual, and already revised once by 187t this year. The central argument leans on it.
- **Mixed vintages.** The average-quarter bridge uses 2025 as published in January 2026 and 2026 as published in November. Later 2025 revisions seen are small (total supply up by about 13t in each of Q3 and Q4 between the July and November reports). The 2026 average also has no fourth quarter.
- **Monthly price series.** Read from DataHub's copy of the World Bank series. July to September 2026 matched the Pink Sheet of October 2026 (4,073; 4,411; 4,319). October and November rest on the copy alone.
- **Fund holdings for December 2025 and March 2026** are worked back from changes (4,029t and 4,092t). The January report implies 4,025t for December. May's flow of -16t is the gap between two month-ends.
- **Futures curve** comes from a retail site showing COMEX settlements for 18 December, not from CME.
- **Investors' bill** multiplies tonnes by the average London price. It is an order of magnitude, not a measured cash flow.
- **Not used:** a 2022 to 2026 Treasury 10-year nominal comparison (end-2025 level not opened), forecasts from J.P. Morgan and UBS (sources disagree), and cost-curve percentiles (no free current figure).
- Barrick and AngloGold releases were read on a site that republishes them word for word, not on the companies' own pages.

# Audit: Indonesia 10-year bond, 23 December 2026

"Reopened" means the page was fetched a second time after the draft was built. The shared fetch budget ran out several times, so some figures were read once only.

| # | Figure in report | Source wording or row | URL | Result |
|---|---|---|---|---|
| 1 | 10-year yield 8.13%, 22 Dec; 8.15% highest since April 2020 | "held steady at 8.13% on December 22, 2026"; "its highest since April 2020" | https://tradingeconomics.com/indonesia/government-bond-yield | Reopened, matched |
| 2 | 10-year 6.05%, US 10-year 4.167%, CDS 67.78, rupiah 16,670 at end 2025 | Rows for 31 Dec 2025 (CDS 1 Jan 2026) | https://www.bi.go.id/id/publikasi/ruang-media/news-release/Pages/sp_280126.aspx | Read once. Vendors show 6.09% and 6.12%; the BI figure is used |
| 3 | 7.22% and US 5.24% on 29 Sept; rupiah 17,981 | "10Y yield rising +8bps to 7.22%"; "UST 10Y yield unchanged at 5.24%"; "close at IDR17,981/USD" | https://cdn.miraeasset.co.id/prd-strapi-v2/FIDU_300926_11f66c97ff.pdf | Reopened, matched |
| 4 | US 10-year 5.02%, 22 Dec | "5-year, 10-year and 30-year yields were unchanged at 4.86%, 5.02% and 5.41%" | https://ceoeconomy.com/article/markets-wrap-2026-12-22 | Reopened, matched |
| 5 | Gap 1.85 pts in October, 2.50 in November; 2.8 bp sensitivity | "from around 185bps in October to 250bps in November"; "every 10bps decline in the US 10Y real yield is associated with a 2.8bps decline" | https://link.brights.id/brids/storage/48214/BRIDS-Weekly-Economic-&-Fixed-Income-Update_2027-Finding-the-Turning-Points_20261207.pdf | Reopened, matched. The 2-year rose faster than the 10-year in the week to 4 Dec; this was added as evidence against our reading |
| 6 | Auction yields: 6.08% (6 Jan), 7.40% (9 Jun), 7.25% (29 Sep), 7.55% (27 Oct), and bids | FR0108 and FR0111 rows, weighted average yield | https://api-djppr.kemenkeu.go.id/web/api/v1/media/9251CF79-F508-426F-BD18-A0EFF1E0FC43 | Reopened, matched. The first read labelled one auction 18 May; that is the settlement date, 12 May is used |
| 7 | 8 Dec auction: FR0111 at 7.97%, bids 9.21, sold 5.9; total 43.77 and 32.3 | Table of nine series | https://www.cnbcindonesia.com/market/20261209043004-17-792213/yield-capai-797-pemerintah-serap-rp32-t-hasil-lelang-surat-utang/amp | Read once; yield and totals agree with Kontan |
| 8 | Owners, 1 Sept 2026: BI net 1,952.59, gross 1,718.24, repo (234.35), insurers and pensions 1,440.03, foreign 908.39, total 6,995.67 | TOTAL column | https://api-djppr.kemenkeu.go.id/web/api/v1/media/3354A80D-E1D7-4792-92FC-DA5D267B4677 | Reopened, matched. Date headers extract out of order; the first column is taken as 1 Sept |
| 9 | 2026 deficit forecast 734.3 (2.85% of GDP); revenue 2,919.0; net securities 713.7 of 799.5 | "akan mencapai Rp 734,3 triliun atau 2,85% PDB" | https://investortrust.id/macro/125583/defisit-apbn-per-november-2026-capai-1-8-pdb-pendapatan-negara-masih-kurang-rp-289-1-triliun | Reopened, matched; press report of a ministry briefing |
| 10 | 2027 budget: deficit 671.16, primary deficit 20.85, yield assumption 6.9%; interest 650.3 | CNBC budget lines; Kontan for interest | https://www.cnbcindonesia.com/news/20260929102853-4-771681/sah-paripurna-dpr-tetapkan-apbn-2027-rp-4106-triliun | Read once; second read refused by the fetch limit. 650.3 + 20.85 = 671.15, which agrees |

## Doubts
- **December ownership** is a broker's copy with garbled headings. "Individuals and others" is a remainder. The bridge of buyers uses only the ministry's two September tables.
- **June rate rises** (5.50% on 9 June, 5.75% on 18 June): dates come from headlines and addresses of pages we did not open. Levels follow from BI's published 5.25% (May), 6.00% (November) and the total for the year.
- **FR0111 as benchmark** is inferred from auctions and press use. No ministry notice was found. The bond is assumed to trade at the quoted 10-year yield.
- **Our own estimates:** bond prices, duration, 2026 return, hedging cost (one-year bills, not the forward market) and all scenarios.
- **The US and Indonesia split** is accounting on a few dates, not a daily model. October and November gaps are round broker figures.
- **Foreign share of 38% to 40% before the pandemic** is one trader's recollection.
- **Primary sources:** about two-thirds of single figures are press or broker. Checker warning left open: ministry web pages did not render, and the fetch limit stopped a search for the original budget slides. The long auction and owner series are primary.
- **Missing:** S&P and Fitch reports, the 2027 issuance calendar, the ministry's own November and December auction notices, any December owner table after the 3rd.

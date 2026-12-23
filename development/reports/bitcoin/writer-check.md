# Audit: ten figures the argument rests on

| # | Figure | Source wording or row | URL | Result |
|---|---|---|---|---|
| 1 | Price 47,984 USD at 22 Dec 2026 close; 87,509 at 31 Dec 2025 | CoinMarketCap snapshot closes 47,983.52 and 87,508.83; Crypto.com daily candle for 22 Dec closes 47,978.72 | https://coinmarketcap.com/currencies/bitcoin/ (read through its data connector) | matched, two venues agree within 5 USD |
| 2 | Strategy 855,000 BTC, average 75,340 USD, cost 64.42bn | 8-K table: "1,500 / $68.3 / $45,551 / 855,000 / $64.42 / $75,340" as of 20 Dec 2026 | https://www.sec.gov/Archives/edgar/data/1050446/000119312526504333/mstr-20261221.htm | matched |
| 3 | Strategy 672,500 BTC at end 2025 (so 182,500 added) | 8-K 5 Jan 2026: "672,500 $ 50.44 $ 74,997"; 10-Q Q1: 762,099 and 672,500 | https://assets.contentstack.io/v3/assets/bltf8d808d9b8cebd37/bltd1697ee0df7f31c7/695bb32419f3d4640d94619b/form-8-k_01-05-2026.pdf | matched in two filings |
| 4 | About 157,000 BTC mined in 2026 | Our calculation: market value / price at both dates (19.970m to 20.127m). Protocol cross-check, 3.125 x 144 x 356 days = 160,000 | CoinMarketCap as above | consistent |
| 5 | Fund flows, -7.67bn in 2026, -6.20bn in November | Yearly total "-$7.67B"; "November 2026 ... -$6.20B"; TFTC monthly table agrees after rounding | https://cryptodataapi.com/etf-flows/btc and https://www.tftc.io/bitcoin-etf-flows | matched (reopened) |
| 6 | iShares fund 770,792 / 801,033 BTC | "Bitcoin - Crypto Asset Number Of Units - as of 2026-09-30: 801,033 ... 2025-12-31: 770,792" | https://www.sec.gov/Archives/edgar/data/0001980994/000143774926035539/ibit20260930_10q.htm | matched (reopened) |
| 7 | Real yield 2.35 (Jul), 2.64 (Sep), 2.77 (Nov) % | FII10 monthly rows 2026-07, 2026-09, 2026-11 | https://fred.stlouisfed.org/data/FII10 | matched |
| 8 | Old coins: 401k moved, 345k same owner, 56k changed owner; 16.4bn loss | "Only 56K of the old coins changed owner."; "reached $16.4B in the seven days to 6 December, the largest ever" | https://research.glassnode.com/the-week-onchain-week-49-2026/ | matched (reopened) |
| 9 | Average cost 51,000 USD; last two bear markets 30% and 24% below | "now near $51K"; "The last two bear markets went to 30% and 24% below it." | https://research.glassnode.com/the-week-onchain-week-50-2026/ | corrected: text had said "earlier bear markets", now "last two" |
| 10 | Convertible notes 6,714m, first put 15 Sep 2027 | "Convert 2028 / 1,010 / 9/15/27"; total notional $6,714M | https://assets.contentstack.io/v3/assets/bltf8d808d9b8cebd37/blt1fc85397a74a9d80/6ae3a94a885eb1131635ecd2/q3-2026-strategy-earnings-presentation.pdf | matched |

Also corrected while checking: a chart title said the price "followed the fund" in every quarter. It did in three of four; the first quarter is the exception and the text now says so.

## Doubts

- The 0.87 link between flows and price is our correlation of twelve monthly points, December partial. It cannot show direction of cause.
- "December fall that flows alone would suggest" (10%) comes from that same small fit. It includes December itself.
- Strategy's break-even price (about 15,500 USD) uses preferred shares at 25 October less eight weeks of STRC repurchases at 100 USD face. No later balance sheet was available.
- Weekly STRC and bitcoin spending: two weeks were checked against filing pages (6 and 20 December). The other six come from StockTitan's list of the 8-Ks. The week to 8 November is coins times average price.
- The iShares fund's 22 December holding (698,461) is from a tracker; another tracker shows 700,340. The next filing is due in 2027.
- Total fund assets differ widely: CoinMarketCap shows 66.5bn, CryptoETF.today 53.0bn, TFTC 51.2bn. We use coin counts instead.
- Price against average cost: Glassnode implies 0.94. A press report quotes 0.83 from another analyst, probably on a different method. We use Glassnode.
- Hashprice, difficulty, user fees and exposed-key counts reached us through news sites. We did not see the original tables (Luxor, mempool.space, Coin Metrics, Glassnode).
- CoinMarketCap and Glassnode are marked primary because they publish their own calculations. Neither is an official body.
- We could not open Investing.com, and the shared fetch limit stopped several other pages. No figure on exchange balances or foreign holders was found.

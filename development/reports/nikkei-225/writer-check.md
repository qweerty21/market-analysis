# Audit, Nikkei 225 report (read 2026-12-23, prices at 2026-12-22 close)

| # | Figure in the report | Source wording or row | URL | Result |
|---|---|---|---|---|
| 1 | Close 61,013.60; multiple 18.79 and 15.50; divisor 29.6643584; dollar index 377.50 | "Tue, Dec 22, 2026 … 61,013.60 … Index Weight Basis 18.79 … Market Cap Basis 15.50 … Divisor 29.66435840 … US Dollar 377.50" | https://indexes.nikkei.co.jp/en/nkave/archives/summary?dt=12222026 | matched, reopened |
| 2 | Weights 22 Dec: 10.24, 10.21, 6.85, 5.87; Technology 38.40, Financials 3.14 | "9983 … 10.24", "6857 … 10.21", "8035 … 6.85", "9984 … 5.87", "Technology 38.40%", "Financials 3.14%" | same page | matched, reopened |
| 3 | End 2025: 50,339.48; 23.53 and 18.99; 322.00; weights 10.43, 9.07, 6.84, 7.01 | "Tue, Dec 30, 2025 … 50,339.48 … Index Weight Basis 23.53 … Market Cap Basis 18.99 … US Dollar 322.00" and the four rows | https://indexes.nikkei.co.jp/en/nkave/archives/summary?dt=12302025 | matched, reopened |
| 4 | Record close 72,366.34; 26.09 and 18.45; weights 11.97, 9.37, 10.47, 7.91 | "Thu, Jun 25, 2026 … 72,366.34 … Index Weight Basis 26.09 …" and "ADVANTEST … 11.97", "TOKYO ELECTRON … 10.47", "FAST RETAILING … 9.37", "SOFTBANK … 7.91" | https://indexes.nikkei.co.jp/en/nkave/archives/summary?dt=06252026 | matched, reopened |
| 5 | 29 Sep weights 12.50, 8.44, 8.83, 7.41, divisor 29.83110217 (joins the October factor change) | "6857 … 12.50", "9983 … 8.44", "8035 … 8.83", "9984 … 7.41", "Divisor 29.83110217" | https://indexes.nikkei.co.jp/en/nkave/archives/summary?dt=09292026 | matched, reopened |
| 6 | Advantest capping ratio 0.9 to 0.8 from 1 October; cap 10% | "will change the capping ratio of ADVANTEST CORPORATION (6857)" from 0.9 to 0.8; guidebook: "has been 10% for periodic reviews since October 2024" | https://indexes.nikkei.co.jp/nkave/archives/news/20260731E_1.pdf ; https://indexes.nikkei.co.jp/en/nkave/archives/file/nikkei_stock_average_guidebook_en.pdf | matched, read once |
| 7 | TOPIX 3,921.51 (22 Dec), 4,016.47 (25 Jun), 3,408.97 (end 2025) | "12/22/2026 3,921.51 0.30%", "06/25/2026 4,016.47 1.33%"; "Dec 2025 (year-end) 3,408.97" | https://countryeconomy.com/stock-exchange/japan ; ...?dr=2026-06 ; https://mofmof-investor.com/chart/topix/ | matched; secondary sites. 22 Dec also agrees with tbladvisory.com |
| 8 | Foreign net buying Jan to Oct, monthly (Apr 5.14, Jun -0.69, Jul 0.34, Oct 1.79 trillion yen) | 差引き, million yen: 2,357,124; 2,848,447; -1,577,350; 5,144,825; 1,859,974; -693,164; 342,136; -471,310; -598,211; 1,788,986 | https://www.jpx.co.jp/markets/statistics-equities/monthly/t13vrt000002q5d1-att/11_kaigai2610.pdf | matched, reopened |
| 9 | Toyota: 3,766.2 to 3,900.0 billion yen, currency +735.0 | Slide numbers "3,766.2", "3,900.0", "+735.0"; label confirmed by OANDA: 「為替変動の影響を+7,350億円と見込んでいます」 | https://global.toyota/pages/global_toyota/ir/financial-results/2027_2q_presentation_en.pdf ; https://www.oanda.jp/lab-education/market_news/20261111_yen_weak_earnings/ | corrected: a first reading gave +700, which is a sub-item on a reference slide. The six slide numbers sum with +735 |
| 10 | Kioxia 7,307 yen and 2.0 times on 20 November | 「11月20日の終値は7,307円」, 「QUICKコンセンサス…にもとづく予想PERが一時2.0倍まで下がった」 | https://tmt-blog.jp/articles/kioxia-stock-price-timeline | corrected: text first said "traded near"; it is an intraday low on analysts' forecasts |

## Calculations to know about
- Forecast earnings per index unit = level / published P/E. End 2025: 50,339.48/23.53 = 2,139. 22 Dec: 61,013.60/18.79 = 3,247. Change +52%.
- The earnings and multiple bridge is sequential (earnings valued at the old multiple first). Another order would move points between the two bars, not their signs.
- Contributions of the four shares = weight x level, joined where the divisor and Advantest's ratio changed. Weights are rounded to 0.01%, about 6 points of index each time. The 1 October change is applied at 29 September because the 30 September page would not load.

## Doubts
- Kioxia's 8% of index earnings mixes analysts' forecasts with Nikkei's own basis. Treat it as an order of magnitude. The "1.3 points of multiple" follows from it.
- "About 3.0 trillion yen sold since November" subtracts a JPX series from a KabuGraph total with slightly different coverage.
- Bank share moves, daily falls and their stated reasons come from blogs and broker notes. The 6 November reasons are press explanations, as the source itself says.
- 10-year yields at quarter ends come from countryeconomy.com, which differs from the finance ministry by up to 0.06 points on some days (2.53 against 2.586 on 11 December). The Ministry's full file was too long to read to 2026.
- December Tankan planning rate is from OANDA's summary, not opened at the Bank of Japan.
- April and May intervention amounts are from OANDA's table of ministry data; July and August were read at the ministry.
- Company net buying being mostly buybacks is our inference ("probably" in the text).
- FOMC range and US closing yields were taken from the shared fact sheet, not reopened.

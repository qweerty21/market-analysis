# Audit: Novo Nordisk report, 2026-12-23

Sources were read through a fetch tool that returns extracted tables and short quotes, not page images. "Matched" means a second, separate read of the source, or a second filing, gave the same figure. "One read" means it was seen once only.

| # | Figure in the report | Source wording or row | URL | Result |
|---|---|---|---|---|
| 1 | US Wegovy sales Q3 2025, DKK 12,532m | Appendix 6, Wegovy row: total 20,354; US Operations 12,532; International 7,822 (US +6% CER) | https://filings.xbrl.org/549300DAQ1CVT6CXN342/2025-09-30/ESEF/DK/0/NOVO-2025-09-30-en/reports/NOVO-2025-09-30-en.xhtml | Matched (two reads) |
| 2 | US prescriptions Q3 2025, about 270,000 a week | "In the US, Wegovy still has around 270,000 weekly prescriptions" | same | Matched (two reads). The quarterly 3.5m is ours: 270,000 x 13 |
| 3 | US Wegovy Q3 2026: injection 11,066m, pill 4,178m | US Operations table, adjusted; injection -13% CER, combined +21% CER | https://ml-eu.globenewswire.com/Resource/Download/8d56aec0-b469-4180-81ee-3c3c000beca2 | Matched (table and commentary) |
| 4 | Q3 2026 prescriptions 4.1m and 3.6m | "total prescriptions for Wegovy injectable in the US amounted to approximately 4.1 million"; "Total Wegovy pill prescriptions reached around 3.6 million in Q3 2026" | same, and https://www.sec.gov/Archives/edgar/data/0000353278/000162828026069805/caq32026.htm | Matched (PDF and SEC copy) |
| 5 | Operating profit Q3: reported 23,011 (23,682 a year before), adjusted 31,720 (+27% CER) | Appendix 1 and the reconciliation; major impairments 8,709 | same PDF | Matched (three reads) |
| 6 | One-time costs: about 9bn in Q3 2025, about 3.5bn in Q3 2026 | "approximately DKK 9 billion of company-wide transformation costs recognised in Q3 2025"; "around DKK 3.5 billion of one-time costs recognised within other operating expenses and R&D in Q3 2026" | same PDF | Matched. The company rounds both |
| 7 | Rebate provision released, DKK 26,760m; 2,649m a year earlier | Reported 254,506 less 26,760 = adjusted 227,746; "DKK 2.6 billion ... recognised in Q2 2025"; "no cash impact" | same PDF; SEC Q1 and Q3 copies | Matched; the bridge sums, and gives +0.2% / +2.4% against the company's 0% / +2% |
| 8 | US prescription share: Lilly 63.0%, Novo 36.6% | Slide "U.S. incretin analogs market", market +32% | https://investor.lilly.com/static-files/4580c401-611c-406b-8964-88cb8d887bd4 | Matched (two reads). IQVIA rolling four weeks to 25 September 2026; injectable and oral GLP-1s plus GLP-1/GIP |
| 9 | REDEFINE 4: CagriSema 20.2% v tirzepatide 23.6% (all counted); 23.0% v 25.5% (on treatment); n=809, 84 weeks | "did not achieve its primary endpoint of demonstrating non-inferiority on weight loss" | https://www.sec.gov/Archives/edgar/data/353278/000117184326000996/f6k_022326.htm | Matched (two reads) |
| 10 | Semaglutide patents: US 2032, Germany and Japan 2031, China 2026 | Patent table, footnote "The figures in the table are based on Germany" | https://filings.xbrl.org/549300DAQ1CVT6CXN342/2025-12-31/ESEF/DK/0/NOVO-2025-12-31-1-en/reports/NOVO-2025-12-31-1-en.xhtml | Matched (two reads, filing and web version) |

## Corrected while checking
- An early draft called cash "healthier than the headlines". The 2026 free cash flow guidance (60 to 70bn) is below the nine-month figure (83.8bn), so it implies a fourth-quarter outflow. The text and the valuation caveat now say so.
- "Novo lost" share became "Lilly gained": the 5.1-point figure is the change in Lilly's share, with no year-earlier Novo figure from the same slide.

## Doubts
- The injection price step (-24%) is less severe than management's "30% to 35%" net price erosion on the call. Rounded prescription counts, multi-month prescriptions and stocking can all move it. If last year's count were a tenth higher (297,000 a week), prescriptions would have almost exactly doubled (1.99x) instead of rising 2.2x.
- Dollars kept per prescription use 6.65 kroner per dollar, implied by Fierce Pharma's conversion, not an official average rate.
- Q2 2026 US injection sales are nine months less Q1 and Q3, not read from a table. Q4 2025 values are the full year less nine months.
- Implied Q4 2026 growth (-15% to +1%) assumes no 340B release in Q4 2025.
- Lilly share for Q3 2025 and Q2 2026 comes from Investing.com's reading of Lilly slides.
- Digrin's monthly prices match Yahoo month-end closes for October 2025 to August 2026; earlier months were not cross-checked, except year ends, which agree with the annual report (698, 624, 325).
- P/E 11.8x is MarketScreener's consensus multiple. Its earnings definition is not stated.
- The list-price filing was read on StockTitan, which reproduces the 6-K; its exact date was not captured.
- Pill new-patient shares from Novo (about 80%) and Lilly (about 40%) conflict. The report says so.
- The rebate and cash-flow mechanism is our reading. Novo says only that the change will affect 2027 cash flow.
- US generic risk before 2032 through litigation or settlements was not researched.
- The July 2025 share fall is marked on the chart from the price series only; the outlook cut behind it was not opened, so no cause is given.
- Row 10 was re-read on the web version of the annual report (commercial-execution page).


# Second check by the judge, 23 December 2026

Reopened and matched: operating profit 23,011 and adjusted 31,720; one-time costs of about 9bn and 3.5bn; prescriptions of 4.1m and 3.6m; rebate release 26,760 and adjusted sales 227,746; free cash flow 83.8bn and the 60 to 70bn guidance; borrowings and net debt; Lilly US sales +34%, volume +41%, price -7%, Zepbound +48%, Mounjaro +41%; Lilly 63.0% and Novo 36.6% of prescriptions; ZEUS hazard ratio 0.99 (0.88 to 1.11); TRIUMPH-1 25.0% against 3.9%; share price 273.45; list price 675 from 1 January 2027; first 2026 guidance -5% to -13%, dated 3 February.

Changed from the sample report:
1. Headline: "more than doubled" is now "roughly doubled". The 2.2x rests on "around 270,000" a week; a tenth more would give 1.99x.
2. Dollars kept per prescription: now $416 and $179 (were $406 and $174). The old rate of 6.65 came from a press conversion. The new 6.49 is worked back from the company's average rates (6.43 for nine months, 6.40 for the half year).
3. Glemway's $299: BioPharma Dive and Yahoo call it the list price, Fierce calls it the cash price. The report no longer says it is the self-pay price.
4. Pill market share: "new-to-brand prescriptions" for Novo and "patients starting" for Lilly, which are different measures.
5. White House deal: two company agreements announced the same day, not one agreement.
6. Added: a second weekly count (310,000 in mid-July 2026), a test that the rebate release does not explain higher earnings, and the 2027 profit forecast (100bn after 103bn).

Still uncertain: last year's prescription count, the split between volume and price, Canada's size, what MarketScreener counts as earnings, Novo's monthly Medicare rate (built from a weekly figure in an automatic transcript).

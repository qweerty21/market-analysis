# Audit: Telkom Indonesia (TLKM), 23 December 2026

IDR billion unless stated. "Row" = the row as returned when the source was reopened on 23 December. Figures were read through a web reader that converts the PDF to text; the PDF pages themselves were not viewed.

T = https://www.telkom.co.id/minio/show/data/lampiran/

| # | Figure in report | Source row or wording | URL | Result |
|---|---|---|---|---|
| 1 | Revenue 113.502tn against 109.617tn | "REVENUES 113,502 / 109,617" | T1793379510627_original_Financial-Statements-Unaudited-3Q-2026.pdf | matched |
| 2 | Profit for shareholders 14.446tn against 15.031tn | "Owners of the parent company 14,446 / 15,031" | same | matched |
| 3 | Paper loss on investments 1.663tn against 0.360tn | "Unrealized loss on changes in fair value of investments (1,663) / (360)" | same | matched |
| 4 | Adjusted profit 16.533tn against 15.906tn, up 3.9% | "Normalized Net Income* 16,533 15,906 3.9" | T1794908459970_original_9M26-Corpres-Infomemo-261117.pdf | matched |
| 5 | Extra depreciation 1.171tn in 9M26 and 0.771tn in 9M25, before tax | "Revised asset useful lives generated Rp 1.2tn of additional depreciation before tax"; "The restated comparative included Rp 771bn of accelerated depreciation" | same | matched to rounding; see doubts |
| 6 | First-half profit after review 9.956tn against 10.783tn; investment loss 1.236tn | "Owners of the parent company 9,956" / "10,783"; "(1,236)" / "(276)" | T1795574328532_original_Financial-Statements-Unaudited-2Q-2026-Limited-Review.pdf | matched |
| 7 | First-half profit in the first filing 10.623tn against 10.473tn; investment loss 0.335tn | Owners 10,623 / 10,473; unrealized loss (335) / (276). Bisnis.com, 25 Nov, gives the same 10.62 to 9.96 change | T1785496444169_original_Telkom-FS-English-TW-II-2026.pdf | matched, also in press |
| 8 | Price per megabyte 3.08 against 2.89; data 17,331 against 17,063 PB; 151.1m customers | "data yield increasing in the same period by 6.5% to Rp 3.08/MB"; payload "+1.6% YoY"; "153,545 151,068" | info memo as #4 | matched |
| 9 | Dividend 223.17 a share, 123.5% payout, 22.0tn | "2025 AGMS 8 June 2026 10-July-26 123.5 21,999,902 223.17 5.0% 2,480 9.00" | info memo as #4 | matched |
| 10 | Twelve-month cash: operations 62.2tn, left for shareholders 23.4tn | 9M26 / 9M25: operating 48,008 / 49,605; equipment (14,643) / (16,178); intangibles (2,212) / (2,167); leases (6,608) / (5,923); minorities (6,559) / (7,359); dividend (21,999) / (21,047). FY25: 63,842; (22,871); (2,897); (7,356); (7,359) | #1 and T1778544447359_original_LK-Konsolidasian-Telkom-Tahun-2025-Audited-Eng.pdf | matched |
| + | Tax claim 14.5tn | "Objections to the FY2023 assessments totaling Rp 14.5tn, including penalties, were rejected on 15 September 2026." | info memo as #4 | matched |

## Corrected while checking
- Interconnection costs in the table showed Indosat's customer numbers because two facts shared an id. Fixed; the script now refuses duplicate ids. Bridge totals were tested by check.py.
- The first draft said the dividend outruns cash at the low end of the spending guidance. It is just covered there and falls short only higher up. Text and chart title changed.
- The info memo prints a finance cost of 4,615 beside 9M26. It is annualised. The report uses 3,461 from the accounts.

## Doubts
- **Middle version of profit (+2%)** is our own. It removes tax at 22% and ignores minorities. The 771 is treated as pre-tax: 771 + 380 - 19, less about 23% for tax and minorities, equals the 875 gap between reported and adjusted 9M25 profit.
- **First-half restatement.** Notes 2z and 40 lie past the text limit of the reader. "The loss moved from the third quarter to the second" is inferred from 901 (added to the half) against 904 (losses other than GoTo at nine months). Bloomberg Technoz says long-term investments and pension obligations were affected.
- **Third-quarter profit of 4.49tn** assumes the nine-month total, published before the review, still stands. The 9M25 comparatives also predate the revised 1H25 figure.
- **Quarterly 2025 profits** mix restated comparatives from filings made before the November review.
- **Data revenue implied** is payload times data yield. Yields before Q3 2024 are printed to one decimal, so the 2023 to 2025 change of -3.7% could be a couple of points either way. Annual report direction agrees (mobile data -1.9% in 2025).
- **Share price at the end of 2025 (3,480)** is worked back from 2,430 and -30.17% on 8 June (detikFinance); that price was midday, not a close.
- **Jakarta index** closes for 30 Dec 2025 (8,646.94) and 19 Oct 2026 (4,996.61) were opened and matched; the second was first typed as 4,996 and corrected.
- **Telkomsel stake 69.9%** is from a newsletter, not a filing. It drives the tax and sensitivity figures.
- **Merger date, 16 April 2025**, is from an article headline.
- **Rival figures** are press reports. Indosat revenue per customer is rounded to thousands and is a nine-month average, set beside third-quarter figures for the other two.
- **Investment losses after tax, 1.2tn** in the second bridge is rounded, so the "Tax and other" step carries up to 0.05tn of rounding.
- Filing dates for the 1Q accounts, FY25 info memo, circular and first 1H filing are taken from upload stamps in the file names.
- Not found: what Telkomsel has set aside for the tax claim, whether its appeal was filed by 14 December, December multiples for Indosat and XLSMART.

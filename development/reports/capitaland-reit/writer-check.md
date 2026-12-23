# Audit: CICT (SGX: C38U)

Checked 2026-12-23 by reopening the source, except where marked. PDFs were read through a page-reading tool that returns extracted text, so "wording" is the row as extracted, not a photograph of the page.

SGX = https://links.sgx.com/1.0.0/corporate-announcements/

| # | Figure in report | Source row or wording | URL | Result |
|---|---|---|---|---|
| 1 | Payout 6.02 cents against 5.62, up 7.1% | "Distribution Per Unit ("DPU") (cents) 6.02¢ 5.62¢"; Distributable Income 466,669 / 411,889; weighted units ('000) 7,733,933 / 7,308,954 | SGX LIXLFILX9R2NT3Y5/900415_2%20CICT%201H%202026%20Financial%20Results.pdf | matched |
| 2 | Net property income S$630.5m against S$579.9m | "Net property income 630,488 579,865" | same | matched |
| 3 | Income by building type, first half: offices 241.0 / 183.6, integrated 178.9 / 177.5, malls 210.6 / 218.8; second quarter 122.2, 90.6, 103.3 | Slides 10 and 11, same values; total 316.1 for 2Q 2026 | SGX LIXLFILX9R2NT3Y5/900416_3%20CICT%201H%202026%20Presentation%20Slides.pdf | matched |
| 4 | Finance costs 149.8 / 155.0; interest expense 123.7 / 146.1; hedges 21.3 / 4.0 | "Finance costs (149,811) (154,999)"; "Interest expense 123,712 146,075"; "Cash flow hedges, reclassified from hedging reserve 21,333 3,997" | as 1 | matched |
| 5 | Fair value gain S$222.3m, tower 2,476.0 against 2,252.0 | "reflected a gain of S$222.3 million from the valuation uplift of AST2"; carrying values 2,476,000 / 2,252,000 | as 1 | matched |
| 6 | Third quarter: income 334.9, +13.8%; offices 111.8, integrated 123.5, malls 99.6 | Slide 9, same values | https://links.sgx.com/FileOpen/CICT_3Q%202026%20Business%20Updates.ashx?App=Announcement&FileID=909664 | matched |
| 7 | Debt ratio 39.7%, cost of debt 2.8%, fixed 76%, one point costs 0.33 cents | Slide 11: 39.7%, 2.8%, 76%. Slide 12: "+S$26.38 million p.a.", "-0.33 cents" | as 6 | matched |
| 8 | Pro forma payout 11.83, or 11.90 without the tower sale; debt ratio 39.2%, or 44.2% | Section 5.1.1 table 11.58 / 11.83, footnote 6 "the DPU will be 11.90 cents"; section 5.1.3 table 38.6% / 39.2%, footnote 1 "the aggregate leverage will be 44.2%" | SGX L2CX06861R1E3EDT/884702_CICT_Acquisition%20Announcement_Final.pdf | matched |
| 9 | Paragon yield 3.9%, tower exit yield 3.0% | "acquired at a net yield of approximately 3.9%" (reopened). Tower: "Exit yield 3.0%, post-tax, FY2025 net property income" (read once, repeated on 3Q slide 6) | as 8; https://www.capitaland.com/en/about-capitaland/newsroom/news-releases/international/2026/april/cict-ast2-paragon.html | matched |
| 10 | Green notes due 2031: 2.18% in March, 2.646% in September | List of announcements, 10 Mar 2026 (S$300m, 2.18%) and 8 Sep 2026 (S$400m, 2.646%); the second also on 3Q slide 12. Read once each | https://investor.cict.com.sg/newsroom.html/year/-1/print/1 | matched |

## Corrected while checking
- First draft said old buildings contributed almost nothing. CapitaSpring's quoted yield ("low 4%") puts its half-year income near S$40m, which leaves about S$17.5m for other offices, including reopened Gallileo. The text now says about two thirds came from trades.
- A name clash in the build script had overwritten office revenue with a risk figure and spoiled the margin chart. Fixed; the script now refuses duplicate names.
- Integrated developments are four Singapore sites plus half of one in Sydney, not three. Their 2025 growth (+2.4%) was added beside the first-half 0.8%.

## Doubts
- **CapitaSpring 4.2% and Bukit Panjang 4.5% are our readings of "low 4%" and "mid 4%".** The bridge that uses them is an estimate. The S$1.8m fall in the malls it kept is smaller than the error in those yields.
- **The integrated group as a like-for-like test is our inference.** No like-for-like figure was published for 2026. The FY 2025 footnote was extracted as saying the 2.5% "includes" CapitaSpring from 26 August; the arithmetic fits better if it is excluded. We quote 2.5% only as the manager's figure.
- **Where Paragon is counted.** The 3Q update does not say. The S$32.9m jump places it in integrated developments. If its medical and office floors were in Office, the unexplained office fall would be larger.
- **Bond yields and SORA** come from Numbers.sg, which republishes MAS data; graded press. CICT's 22 December price is a quote page at 17:06 Singapore time. Year-end 2025 and month-end prices are from Yahoo Finance.
- **Tower income inside the third quarter (S$16m)** assumes level income at the after-tax exit yield. Pre-tax income was probably somewhat higher, which would lower the 8.4% clean growth figure.
- Debt maturity and lease expiry percentages were matched to years by printed order. The 2028 to 2031 maturities agree with the S$ amounts on the same slide, and the leases add to 100%.
- The office capitalisation range is 3.15% to 3.85% on one slide and 3.15% to 3.75% on another in the same deck. We use the first.
- Tenant sales for the first half appear as +2.4% on one slide and +1.6% on another. We use only the nine-month figure, +2.1%.
- The Fed page was cited from the shared fact sheet and not reopened here. The peers' figures are from Beansprout, Phillip Securities and Quartr, not their filings.

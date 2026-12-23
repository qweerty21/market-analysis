# Audit: Nvidia report, 2026-12-23

Files were read through WebFetch, which returns extracts of the page. "Quoted" means the wording came back as a quotation; "table" means the row value was returned.

Base for Nvidia PDFs: https://s201.q4cdn.com/141608511/files/

| # | Figure in report | Source wording or row | URL | Result |
|---|---|---|---|---|
| 1 | Revenue 115.8bn, net income 65.3bn; 9M net income 183.3bn, free cash flow 113.7bn | Table: Revenue 115,844 / 57,006; Net income 65,287 / 31,910; 9M 183,297; Free cash flow 113,672 / 61,675 | nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027 ; segment and total revenue also in the 10-Q | matched, release and 10-Q |
| 2 | Hyperscale 60.1 / 35.1; ACIE 47.5 / 16.1 | "Hyperscale 60.1 48.7 35.1 23 % 71 %"; "47.5 40.3 16.1 18 % 195 %" | doc_financials/2027/Q327/Q3FY27-CFO-Commentary.pdf | matched, reopened |
| 3 | Supply commitments 390bn, of which 203bn in FY28 | "Supply and capacity $ 69 $ 203 $ 92 $ 10 $ 8 $ 8 $ 390"; "increased from $279 billion last quarter to $390 billion" | same CFO commentary; 10-Q Note 10 also 390bn | matched, reopened |
| 4 | Guarantees 118bn, 105bn for SB Energy / OpenAI campus | "SB Energy Corp. credit support guarantees 105.0"; "Total $ 118.0"; "we have not made any payments related to our guarantees" | same; 10-Q content_files/5ee35d28-005e-4c9f-81b8-f84d23cec374.pdf | matched, reopened. A third-party blog showed 10.5bn; primary sources say 105bn |
| 5 | Q4 guidance 130bn, 71 to 72% margin, extra week | "$130.0 billion, plus or minus 3%"; "between 71.0% and 72.0%"; "includes an additional week"; release: 14-week quarter | CFO commentary; release | matched, reopened |
| 6 | FY28 growth about 75%, margin 72 to 73% | "We expect revenue to grow approximately 75% year-over-year, up from 70%"; "Q4 to mark the bottom of gross margins before improving to the 72% to 73% range" | content_files/NVDA-3Q27-Earnings-Transcript.pdf | matched, reopened. Added that older-priced orders were honoured |
| 7 | A quarter of next year's business leaning on Nvidia's balance sheet | "we expect to leverage our balance sheet to contribute toward roughly a quarter of our business next year" (August). November: "there will be a portion that we will do" | Q2 call: content_files/TRANSCRIPT_-NVIDIA-Corp-NVDA-US-Q2-2027-Earnings-Call-26-August-2026-5_00-PM-ET.pdf ; Q3 call | matched; text now says November gave no share |
| 8 | Chinese-headquartered customers 11.05bn, licensed sales into China 2.4bn | Table: China (including Hong Kong) $11,050 / $2,973; "Data Center Hopper" 2.4bn | 10-Q | matched; first draft used a repost, replaced by the 10-Q |
| 9 | Five builders: 543bn cash in, 560bn capital spending | Amazon 113,841 and (175,670); Alphabet $127,149 and $(131,953); others from AM Compute table | ir.aboutamazon.com Q3 release; s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf ; amcompute.com/insights/hyperscaler-free-cash-flow-and-ai-capex | Amazon and Alphabet matched to primary; Meta, Microsoft, Oracle press only |
| 10 | Price 134.93, EPS 9.31 for four quarters, forward P/E 9.36 | Close "$134.93, down $6.51 (-4.60%) at close on Dec 22, 2026"; EPS = 7.55 (9M) + 1.76 (Q4 FY26), both from Nvidia | stockanalysis.com/stocks/nvda/ ; Nvidia releases | EPS matched to primary; price and forward P/E press only |

## Corrected while checking
- Hyperscale and ACIE for Q1 FY27 were regrouped between the Q1 and Q2 documents (37.9 became 43.1). The report uses the later grouping and leaves out Q4 FY26.
- A draft said the big companies kept borrowing through the Fed's rises. The data end in September, two weeks after the first rise, so the claim was removed.
- A draft called Megaspeed a customer. The 10-Q wording read does not, so it was removed.

## Doubts
- The FY28 surplus-order test compares commitments with modelled cost of sales. Commitments may include capacity or stock for later years, and exclude some costs.
- Networking of 21bn is a floor ("exceeding"), so compute is overstated by a little.
- Price history, forward P/E and peers come from StockAnalysis. Quarter-end prices there are adjusted for dividends. Peers are at 18 December, Nvidia at 22 December.
- Quarterly capital spending mixes definitions (Microsoft and Meta include finance leases).
- Running costs of 50bn in FY28 are our assumption.
- The material-weakness and no-misstatement wording was read in a secondary summary of the 10-Q (IKM), not in the filing extract.
- The third-quarter guidance of 108bn comes from sec-api.io, not the original outlook page.
- The Fed's 9 December range is taken from the shared MACRO notes, not reopened. The 16 September decision was opened.
- The shared fetch budget ran out several times. Pages meant for a second check of the 22 December close could not be opened.

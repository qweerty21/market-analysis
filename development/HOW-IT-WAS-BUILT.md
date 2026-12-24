# How the skill was built

Built on 23 December 2026. The starting point was one deep dive report on BBCA, an Indonesian bank, whose style was worth repeating for any instrument, sector and country.

## The steps

1. **Plan the structure.** One planner turned the BBCA report into a shared outline plus sections for eight kinds of instrument (`format/STRUCTURE.md`), a data format (`format/SCHEMA.md`), a page renderer and a checker.
2. **Write ten test reports.** Ten agents worked in parallel, one subject each, from the same brief (`briefs/writer-brief.md`) and the same shared market facts (`briefs/shared-market-facts.md`). The subjects were picked to be as different as possible.
3. **Judge them.** Novo Nordisk came first, because 92% of its sourced figures came from original filings and trials. Six things in it were corrected or added.
4. **Review all ten.** One independent reviewer, who had written none of them, rechecked every report against its sources (`briefs/reviewer-brief.md`). Every report had at least one claim that needed changing.
5. **Fix and redraw.** The errors were fixed and weak explanations and charts were replaced.
6. **Fold it into one skill.** The outline, the lessons from the errors and a compact version of the chart page went into one `SKILL.md`, so the skill needed no other files. The page has since moved to its own file. The compact page was tested with the data of all ten reports, on wide and phone screens.
7. **Split it into four.** Company reports asked for more than one guide could hold, such as owners, results only, or one event. They became three skills with shared files, and `market-deep-dive` kept the rest.

## The ten reports and their worst error

| Report | What was wrong | What it says now |
|---|---|---|
| telkom | Mobile prices were called recovering, on a nine-month gain | The gain had vanished by the third quarter |
| nvidia | Its five largest customers "spend more than they bring in" | The five biggest data center builders spend all their cash |
| novo-nordisk | Each added hormone "has bought more weight loss" | A bigger dose does it too: high-dose Wegovy reached 18.7% with one hormone |
| hdfc-bank | Dollar deposits "did most of the damage" to the margin | Probably around half, possibly most. The bank never said so |
| capitaland-reit | 8.4% growth without the tower it sold | Purchases and sales explain the whole 13.8% rise |
| indonesia-10y-bond | Yields rose in step with America's | The gap over US yields widened from 1.88 to 3.11 points |
| usd-idr | Export figures rested on growth rates with doubtful units | The share of export dollars converted fell from 76% to 50% |
| gold | January's crash was blamed on crowded bets | It also names the new Fed chair announced that day |
| bitcoin | The link between fund flows and price rested on 12 months | Over 24 months it holds within a month, but says almost nothing about the next one |
| nikkei-225 | Profits "up 52%" | That depends on how the index is weighted. Other counts give 22 to 30% |

The full list for each report, with old text, new text and source addresses, is in `reports/<name>/review.md`.

## What is still weak

- **Reasoning.** It is the lowest score in nearly every test, 6 to 7 out of 10 with version 3.0.0 and 6 with 3.1.0. Rules and checks catch the faults they were written for, and a new judge finds a different one. See `test-runs/2026-12-24-version-3.1.md`.
- **No financial report has been made from zero since version 3.0.0, and 3.1.0 was tried on one market report only.** All four skills share the guides and the template.
- **Sourcing:** the bond report (62% of its sourced figures have no original source) and the Nikkei report (47%) are the weakest.
- **Only lightly checked:** Telkom's US inquiry and share price, peer comparisons for HDFC and CapitaLand, HDFC's governance, Novo's accounts, gold mining costs, and the Nikkei's yen and bank sections.
- **Never found:** HDFC's September presentation and Pillar 3 report, whether Telkom's tax appeal was filed, and Paragon mall's own income at CapitaLand.

## Not included

The small scripts that wrote each `report.json` are left out. They only worked in that day's workspace, and `report.json` holds everything they produced.

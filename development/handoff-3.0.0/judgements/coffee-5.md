# Judgement: coffee, one-year price move and outlook (page dated 23 December 2026)

How this was checked: no browser was available, so the page was judged from the pictures in `shots/` (1280 and 390 px, folded and part of the open set) and from its full text. All 12 allowed page opens were used. WebFetch returns a small model's reading of the page, not the raw page. Where only a search-result title was seen, the table says so. All calculations were redone from the figures in `pool.json`.

## Scores

| | Score | Why points came off |
|---|---|---|
| Accuracy | **8** | Every core figure I could trace matches its source, and every calculation I redid matches. Off: "World Bank little change" is measured from a different starting point than the Citi figure beside it (−1); "supply up 16.7%" is an export figure, and Brazil's crop forecast is stated as fact in the opening (−1 together). |
| Reasoning | **5.5** | Off: the measured year starts after much of the "jump" had gone and after the US tariff ended, yet both are used to explain the year's fall (−1.5); "bigger crops in sight" is not shown for robusta, the bean that fell most (−1.5); the outlook leaves out that a record El Niño is already here, and the Strait of Hormuz disruption appears nowhere (−1.5). Credit for stating several counter-arguments openly. |
| Sourcing | **8** | Mostly originals (coffee organization, US Department of Agriculture, World Bank, StoneX), links lead to the right documents, weak spots are declared. Off: a citation that can't support its sentence, an incomplete second-hand list, and Citi's forecast reduced to its most extreme point (−2 together). |
| Page | **7.5** | Quick answer, plain words, good phone layout. Off: the headline says "Coffee", not beans, although US shop coffee is dearer (−1); the opening repeats the same falls three times and mixes bases for the forecasts (−1); odds and damage labels have no reasoning, large empty area in the opening at 1280 px (−0.5). |

## What was checked

"Opened" = I opened the source. "Search" = seen only in search-result titles.

### Numbers

| # | Claim | Page says | Source says | Address | Verdict |
|---|---|---|---|---|---|
| 1 | Arabica over one year | −19.3%, 347.35 to 280.40 c/lb | 347.35 (22 Dec 2025), 280.40 (22 Dec 2026); recomputed −19.27% | comunicaffe.com/?p=204671 and comunicaffe.com/robusta-coffee-futures-rise-for-sixth-straight-session… (opened) | Right, second hand, declared |
| 2 | Robusta over one year | −24.6%, $3,768 to $2,840 | Same two closes; recomputed −24.63% | same two pages (opened) | Right, second hand, declared |
| 3 | In rupiah | −17.1% robusta, −11.2% arabica, dollar +9.9% | Recomputed −17.13%, −11.24%, +9.95%. Rp18,446 and Rp16,777 appear in Bisnis.com titles; CNBC Indonesia has Rp18,426, no material difference | market.bisnis.com (search) | Right on the figures seen |
| 4 | Rupiah split | −Rp16.3k and +Rp5.5k | Recomputed −16.34 and +5.51; adds up to the total | own calculation | Right |
| 5 | Brazil's arabica crop | "29% bigger this season" | 38.0m to 49.2m = +29.5%, a 2026/27 forecast | apps.fas.usda.gov …/2026/12/coffee.pdf (opened) | Right number (rounds to 29), imprecise: the opening doesn't say forecast |
| 6 | World stocks | 22.3m to 25.4m | 22,326 and 25,401 thousand bags. The July forecast was 26,283, so it was cut | same (opened) | Right; the cut isn't mentioned |
| 7 | Robusta exports, Brazilian-type arabica exports | +12.3%, −11% | 50.12m (+12.3%), 36.52m (−11.0%) | ico.org …/cmr-1126-e.pdf (opened) | Right |
| 8 | Surplus and world use, coffee organization | 3.0m; use 182.2m to 180.6m, "about a sixth" of the swing | 3.0 after −6.2; 182.2 and 180.6; 1.6 of 9.2 = 17% | same (opened) | Right |
| 9 | Arabica exchange stocks | 186,414 on 16 Nov, back to 450,707 | "a 27-year low"; 450,707 | cmr-1126-e.pdf and Comunicaffe (opened) | Right |
| 10 | Citi | −27%, $6.04 to $4.41 | $2.74 to $2.00/lb in Q4 2027. Citi's stated 12-month target is $2.25, −17.9% | bloomberglinea.com/mercados/que-pasara-con-el-precio-del-cafe-en-2027… (opened) | Right number, selective |
| 11 | World Bank | 7.35 to 7.20; 3.85 to 3.80 | Same. Data cut-off 14 October 2026 | documents1.worldbank.org …/099741210282619392 (opened) | Right; "little change" is misleading beside Citi, see fault 3 |
| 12 | US ground coffee | $20.57 a kilo, +0.8% | $9.33 a pound in a search title; 9.329/9.258 = +0.77% | fred.stlouisfed.org/data/APU0000717311 (search) | Level supported, yearly change recomputed from the page's own data only |

Also right: StoneX's 13.9m, 5.8m, 52.2m, −13.7%, +4.7%, −18.4% and +82.2% (StoneX release, opened); March 2027 at 272.50 and the 27.25 gap to March 2028 (StoneX daily, opened); Conab's 17.1% (search titles). The price ranks since 2010 recompute to 83%, 55% and 74%, on the page's own saved series.

### Statements

| # | Statement | What the source says | Address | Verdict |
|---|---|---|---|---|
| A | "bigger crops in sight undid last autumn's jump" | The coffee organization names better supply outlook in Dec 2025, Apr and Nov 2026. But 31% of arabica's jump and about 64% of robusta's was gone by 22 Dec 2025, when the measured year starts. The US count has robusta output falling 1.2% in 2026/27 | cmr-1225-e, cmr-0426-f, cmr-1126-e, USDA (opened) | Fair for arabica, weak for robusta; two time windows mixed |
| B | "Both turned in mid-November, when crop estimates rose and trade rules eased" | Decline since mid-November; daily peak 11 November is of the composite price, not of each kind. The crop estimates cited are of 4 and 18 December | cmr-1225-e.pdf (opened) | Imprecise |
| C | April robusta fall tied "to supply up 16.7% over half a season" | The figure is exports of unroasted robusta, October to March: 21.11m to 24.65m bags. The report also weighs higher costs from the Hormuz blockade against supply | cmr-0426-f.pdf (opened) | Imprecise; a named counter-force is dropped |
| D | Autumn 2025 jump: tariff, farmers holding back, minor frost | All three named, with others | cmr-0825-e.pdf (opened) | Right |
| E | July: rain slowed the harvest, El Niño, scarce arabica, funds buying | All four supported. The report writes of "systematic and momentum-driven buying", not of funds | cmr-0726-e.pdf (opened) | Right |

Not checked: the 81% El Niño odds (search titles only confirm strong to very strong is likely through January to March), farm prices in Kepahiang and Lahat, EU rule dates, the reais rates, the long price series at their source, and the May, September and October reports.

## Faults, worst first

### 1. The measured year and the explained move are different periods
> "Coffee costs 19% to 25% less in dollars than a year ago: bigger crops in sight undid last autumn's jump"

> "Weaker demand, funds selling and the end of a US tariff on Brazil helped too."

The 19% to 25% runs from 22 December 2025. The tariff was lifted on 20 November 2025, so it cannot explain that fall. By 22 December robusta had already lost about 64% of its July to November jump and arabica 31% (closing price against monthly averages, so approximate). The first row of the cause table, December 2025, also mostly falls before the window opens. The mismatch is only touched on inside a folded note, and not for the causes.

**Prevention:** give every cause a date and reject, or label "before the measured year", any cause older than the start date of the headline number. Automatically compute how much of a named earlier move was already gone on the start date.

### 2. The headline cause is not shown for robusta, the bean that fell most
> "bigger crops in sight"

> "robusta grew a season earlier"

The US count has robusta output going from 84.9m to 83.8m bags in 2026/27, so no bigger robusta crop is in sight there. The 2025/26 rise was largely known at the start: the page itself says forecasters already expected +10.9% in December 2025, and the final count is only about 1.5m bags higher. What pushed robusta down another 25% is therefore open. The candidates on the page (record export flow, Vietnam's harvest, cheap Brazilian arabica in blends, the largest bet against robusta in six years) are never weighed. Both beans share one "likely" grade. "Much was also foreseen" is the best argument against the main conclusion, but the page doesn't say what follows from it.

**Prevention:** when a headline covers two instruments, test the cause for each one separately and grade each one. For any supply cause, compare the outcome with the forecast at the start date, not with the previous year.

### 3. The two forecasts in the opening are measured from different starting points
> "Citi expects arabica to fall 27% from November's price by late 2027, the World Bank little change for either kind."

Citi is measured from the November price, the World Bank from its own 2026 average. Against November's world price the World Bank's robusta figure means about +14% ($3.32 to $3.80) and arabica about +2%. So for robusta the Bank implies a clear rise. The body says robusta "would have to recover" but gives no size, and the table shows −1%. Neither forecast is set against today's price: Citi's $2.00 is −29% from the 22 December close.

**Prevention:** convert every forecast to one common base, the latest price of the same grade, before it may appear in one sentence or table.

### 4. El Niño is presented as odds for 2027 when a record one is already under way
> "US forecasters see an 81% chance of a strong or very strong one early in 2027"

> "Drought from El Niño or too little rain in Brazil could turn prices up."

The World Meteorological Organization's December headline is "Record-breaking El Niño set to continue until at least March 2027" (search title, wmo.int). A reader of this page would think the event may or may not come. The open question is crop damage, not whether it happens. Citi's own weighting, a "medium-term risk and not an imminent threat", is also missing.

**Prevention:** for every risk, require one line on its current state (not started, under way, over) with a source from the last 30 days.

### 5. The Strait of Hormuz disruption is missing altogether
The page never mentions it. The coffee organization's April report, which the page cites, names it as the cost force pulling against better supply, and many market reports of 2026 tie coffee rallies to it (search titles, Barchart via Nasdaq). It was in the writer's own collected facts (item i21) and was dropped without a trace, unlike four other items that carry a written reason. It belongs among the counter-forces, and possibly among the risks.

**Prevention:** any cause named in a cited source but left off the page must carry a written reason, and events hitting energy or freight must be checked for every commodity.

### 6. Only the most extreme point of Citi's forecast is shown
> "Arabica, Citi, last quarter of 2027 against 17 November … −27%"

Citi's headline target is $2.25 in 12 months, −17.9%, with a path of $2.75, $2.50, $2.25 and then $2.00. Rabobank's current view, a large 2026/27 surplus pressing on prices, is in the same article and unused.

**Prevention:** when a forecaster gives a path, show the 12-month target and the end point, never the end point alone.

### 7. "Coffee costs less" is untrue for most readers' coffee
> "Coffee costs 19% to 25% less in dollars than a year ago"

The same screen shows US ground coffee up 0.8%. "Unroasted beans" comes only in the small print below.

**Prevention:** the headline must name the thing measured (coffee beans, futures) whenever another price on the page moves the other way.

### 8. An export figure is called supply
> "supply up 16.7% over half a season"

It is robusta exports, October to March, and the report notes that shipment timing around the Vietnamese New Year affected them. The table below says "larger shipments", which is correct, so the page is inconsistent.

**Prevention:** store the measured quantity (exports, output, stocks) with each number and print that word.

### 9. "Weaker demand" is one-sided
> "World use fell too, from 182.2m to 180.6m bags"

The US count in the page's own folded table has use rising from 171.1m to 179.3m in 2026/27, a record. The page uses that count for crops but not for demand, and doesn't say so.

**Prevention:** when two counts are used, show both for every cause taken from one of them.

### 10. Smaller points
- "by June arabica was at its lowest [11]": source 11 is the February 2026 report, which can't show a June low. **Prevention:** reject a citation older than the event in its sentence.
- "Brazil's arabica crop is 29% bigger this season" is a forecast, stated as fact in the opening. **Prevention:** carry the forecast flag into running text.
- "Our view: odds medium, damage high" has no reasoning or scale, and no risk is turned into a price. **Prevention:** require one sentence and one figure behind each label.
- The second-hand list omits the bet against robusta (Barchart's count via Comunicaffe) and the reais rates (O Povo, IstoÉ). **Prevention:** build the list from the source tags.
- The falls of 19.3% and 24.6% appear in the headline, the small print and the tiles of the same screen. At 1280 px about 300 px beside the text stay empty. **Prevention:** a duplicate-number check per screen and a column-height check.
- "The next crop is less helpful" doesn't say to whom. **Prevention:** ban value words without a named party.
- Work notes such as "our own lag test was too weak to print" remain in the page's source code, though not on screen. **Prevention:** strip notes at build.

## The two best things
1. **The numbers hold.** Every core figure I could trace to a source matched, and the rupiah split, the shares and the price ranks all recompute exactly. That is rare for a page with this many figures.
2. **It argues against itself in plain sight.** Each answer carries a grade and a real counter-argument, for example that no source measures how much each cause took off the price and that arabica bottomed before the harvest was in. The month-by-month table of moves and stated reasons lets a lay reader check the story.

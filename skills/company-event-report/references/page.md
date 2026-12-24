# Building the page

`<skill>` below is the folder that holds SKILL.md.

## Filling in the template

`<skill>/assets/template.html` is a complete page with its own chart engine. It draws everything from one object, `R`, with no libraries. Don't read the whole file or edit the engine. Read only the sample `R`, which shows every block and chart in use:

```bash
sed -n '/===== REPORT/,/^<\/script>/p' "<skill>/assets/template.html"
```

Write your own `R` in `data.js` as `const R={...};`, with `title` and `search` (two to four plain sentences on what the page covers) at the top, and leave out `sample`. Then build the page and run its checks in one step:

```bash
node "<skill>/scripts/build.mjs" data.js report.html
```

If the facts were collected into a `pool.json`, add it as a third argument. Every fact and source the page uses is then taken from it by id, so don't copy those into `data.js`; its `facts` holds only calculated facts and your own assumptions, and its `sources` only what the pool lacks.

The folder of `data.js` also holds `case.md` and `challenge.md`, with each finding settled (`references/case.md`). The build stops without them.

Without Node, copy the template and replace the sample `R`, the `<title>` and the search description by hand. The opened page shows the same checks in a red box. If `assets/` is missing, the skill was installed incompletely: say so, and give the report as a plain document instead of rebuilding the engine.

**Every number lives once, in `facts`.** Text, charts and tables refer to it by id, so a figure can't differ between two places.

- Single: `{n:'Net profit',v:43.4,u:'Rp|tn',p:'9M 2026',s:'q3',g:'reported'}`
- Series: `{n:'Net profit',x:['2024','2025'],v:[54.8,57.5],u:'Rp|tn',s:'ar',g:'reported'}`, with `null` for a gap and `e:'2026'` if values from that key on are forecasts.
- Every fact with a value needs `p` (or `x`), `g` and `s`. `s` lists only the sources the values came from, all of them primary if the fact is `reported`. A cross-check goes in `note`.
- Assumption of yours: `{n:'Assumed return',v:9,u:'|%',p:'2027',g:'estimate',note:'The average of the last five years'}`, with no source. `note` says why this value, and the build asks for it.
- Calculated: `{n:'Growth',f:F=>pct(F.new,F.old),u:'|%'}`. Never type a figure you worked out by hand, or data inside a formula: both are refused, apart from unit constants such as 100 or 1000. Helpers are `pct(new,old)`, `share(part,whole)` and `ser(a,b,(x,y)=>x/y)` for two series. One point of a series is `F.rev['2025']`.
- `u` is the unit, as `before|after`: `'$|m'`, `'|%'`, `'| kt'`. Write 5.2 for 5.2%. `g` is `reported` (read in a primary source), `press` (anyone else's account of it), `market` (a closing price, yield or exchange rate from a data service) or `estimate` (yours or a named forecaster's). `d` fixes the decimals, and is worth setting on calculated rates and yields (`d:2`). A single percentage you enter keeps the decimals you gave it. If a calculated series turns into a forecast, give it `e` too, so that only the later points count as estimates. `note` shows in the tooltip, so write it for the reader: basis and definition. Anything about how you worked goes in `memo`, which is never printed.
- Keys such as `2025`, `2025-09`, `2025-09-17` and `Q3 2025` follow a true time scale. Anything else is spaced evenly.

**In text**, `{{id}}`, `{{id[2025]}}`, `{{id[last]}}` and `{{id[first]}}` print a fact. Add `|+` for a plus sign, `|abs` to drop the minus, `|bare` to drop the unit after it, or `|0` for the decimals. `[[q3]]` cites a source. Digits typed by hand are refused, except dates, quarters and phrases listed in `R.allow`. A source is `[title, publisher, https address, date, true if primary]`, with `'part'` as a sixth value if you couldn't read it to its end. Primary means the body that produced the figure: the filing, the exchange, the central bank, the statistics office. A site that republishes it is not, however reliable. Link the dated document or archive page itself, not a home page, a download page or a "latest" page that is overwritten. For an estimate, name who made it. If a page has no date, use the day you read it and end its title with "(undated)"; it is then printed as having no date. A source dated before the figure it holds is refused.

**Kind.** `R.kind` is `market`, or for the company reports `full`, `results` or `event`. The build then asks for the parts such a report can't do without. Mark the block that holds one with `is:'board'` (or a list of them); the build names what is lacking. If a part can't be had, say in `R.missing`, such as `{holders:'…'}`, where you looked and why, and the page prints it.

**Marks.** For a point of a series the build cites the earliest of its sources that can hold that date. It adds the source marks of the figures to a paragraph that lacks them. Cite by hand what is said without a figure: a cause, an event, a quote. A source's title names the document as its publisher does, with its period, and its date is the day it was published. For a price from a data tool, link a public page that shows it, not the tool's manual. The list of numbers on the page prints the quote you saved for each.

**Claims.** Words that claim an order, an extreme, a bound or a whole must be true by the page's own figures: "more than made up for", "most of", "largest", "record", "stayed", "every year", "in a row", "since the low", "no cheaper", "gives back", "at most", "floor", "same basis", "mainly because", "cheap", "fair price". So must words that say something isn't there: "gives no", "hasn't said", "we found no". Those need the document that was read to its end. The build looks for them and wants an entry in `R.claims` for each, with the words as they stand in `data.js`:

```js
claims:[['food made up for most of the drop',(F)=>F.food_ch>-F.cloth_ch/2],
 ['since the low of 12 May 2026',(F,low)=>F.px['2026-05-12']===low(F.px)],
 ['a record crop','Conab calls it the largest since its series began [[conab]]']]
```

A word such as "mostly", "mainly", "entirely", "always" or "never" needs one as well. The function gets the facts and the helpers `low(series)` and `high(series)`. When it comes out false, the sentence is wrong, so change the sentence. Don't look for a synonym that gets past the check.

**Dates and bases.** Every sentence, tile, chart label and table row that prints a change names, in sight, from when or against what: "in a year", "since 30 September", "on a year earlier", "above November's average". The build reads the start out of `pct(new, old)` and refuses a sentence that doesn't name it. The sentence just before it in the same paragraph may do so for both. For a change that a source prints, the start stands in the fact as `from:'9M 2025'` or in its words, `from:'before the war'`; if the pool lacks it, write `from:{id:'9M 2025'}` in `R`. One sentence has one start. Two changes from different starts take two sentences, each with its own date. A futures price that switches to a later contract along the way is a change of basis too: for a change over more than a month, work out the same dates on one fixed contract. If the two differ by more than three points, give both in sight. A source's superlative ("largest gain on record") stands beside the source's own figure, not beside yours from another contract. "Today", "now" and "latest" are for figures of the last ten days: a forecast measured from November's average isn't measured from today, and a column called "Latest price" holds no forecast.

**Caveats.** What changes how a figure is read stands in sight beside it: net of what, before or after tax, doubled for a full year, without which part, against which group. It doesn't stand only in a note, a tooltip, `R.tests` or a fold. For the figures in the headline, the tiles, `next`, `but` and the answers, the build shows you each note that sounds like a caveat. Either say it in sight and copy those words into `R.seen={id:'net of growth in the second half'}`, or say in `R.aside={id:'why it doesn’t change how the figure is read'}`.

**Moves.** `R.moves={of:'px_w',why:{'2026-11-20':'On 18 November copper had its worst day of the year [[n18]]'}}` ties the largest moves of the main series to the page. `of` is the daily or weekly price, or for a company the quarterly series of the line the headline is about. The build works out the largest moves, names any that lacks an entry, and checks that the words are in sight, say when, and cite a source or say that the cause isn't known. If only monthly prices can be had, say why in `R.moves.coarse`. A company page without a useful series gives a sentence instead.

**Hero.** `sure` (firm, likely or open) grades the headline, and `but` gives the best argument against it in one or two sentences with its figure, so that nobody has to dig for it. It holds the first fact under Against in `case.md`; the build looks. The headline has at most 105 characters and one finding. `next` is one sentence on what comes next and what could change it. `figs` has four to six entries `[label, fact, note]`: the label names the subject and the note the period, so that `+2.0%` never stands alone. `basis` is one line.

**One year.** `hero.year` is the id of the change over the last twelve months in the price, rate or index, with `hero.span:['2025-12-22','2026-12-22']` for its two dates, or a sentence on why there is none. A change since the end of last year isn't one over a year. Kinds `market` and `full` need it. A key figure measured from the lowest or highest point of the year says so in its label.

**Returns.** `hero.returns` is `{price:'px_g',total:'tr_g',paid:['div']}`: the price change, the return over the same dates with every payment added, and the payments themselves. For something that pays nothing, or a page not about a price, write a sentence saying so instead; it isn't printed. Pages of kind `results` and `event` may leave it out, unless they discuss how the share did.

**The path.** For `market`, the block marked `is:'path'` shows how the price got here: one row for every month (or stretch) with a large move, the change of each kind, and the reasons a source gives for those very months. The same numbers don't need a chart as well.

**Where others see the price.** For `market`, the block marked `is:'views'` answers "what is ahead" with a price: what the market itself pays for later delivery (the futures curve, forward rate or implied yield) and at least two dated forecasts by named houses, each set against the same thing: the latest price of the same grade and delivery, so that the changes can be compared. If a house gives a path, show its middle and its end, not the most striking point. A house's bad or good case never stands without its base case, here or in the risks. The table holds the highest and the lowest of the forecasts you collected, and one row or sentence says what is expected for the next quarter. Say how each was made out of date by later moves. A price for later delivery is not a forecast, so it stands in a note. End with one sentence of your own view, marked as such, and what would undo it. Say which way they point in the title of that section and in `hero.next`.

**Tests.** `R.tests` is `{basis, rest, second, omitted}`, and for a company also `oneoff`: one or two sentences each on what you tested and found, with the figures. The page prints them. `second` is `['sentence', F=>…]`, where the function is the headline's own claim on another start date, measure or contract. If it is false, the headline depends on the date you picked, and the build refuses it: write a headline that holds on both.

**Beginners.** `R.gloss` is `[['exchange stocks','Coffee stored in warehouses that the exchange has checked.']]`: a plain sentence for each trade term on the page. The reader sees it on pointing at the word. The build knows the common terms and asks for those that lack one. What the thing itself is (what arabica and robusta are, what the company sells) belongs in the lead or the first answer.

**Normal year.** For `full`, `R.normal` is the id of your estimate of the profit in a normal year, with the reason in its `note`. At least one case is built on it.

**Second hand.** If a figure in the headline, a title or an answer comes from somebody's account of the original, `R.weak` names whose and what rests on it.

**Left out.** Helpers flag facts that cut against the obvious story. Each flagged one is used on the page or answered in `R.left`, as `{own_f3:'why it is not on the page, or where it is dealt with'}`. This is for you and isn't printed.

**Length.** Long enough for the context, and no longer. The build counts what a reader meets without opening a fold, and refuses more than the kind allows. The limit has room for dates, bases and caveats. It isn't a target: a page that has said everything at 800 words ends there. When it is too long, drop the weakest question or chart whole. Never cut a date, a basis or a caveat to fit. The order of a page is the order of importance.

**Blocks** (`t`): `q` for a question (the page shows `q` small above and `short`, the answer, as the heading, so write `short` as one full sentence that can stand alone, with its figure; `text` then adds the reasoning and doesn't repeat it; at most two charts; `sure` is firm, likely or open, and `against` is one or two sentences with the strongest evidence against the answer, shown beside the grade; a firm answer needs a figure or a source there), `text`, `chart` for words beside a chart, `figs` for charts side by side, `table`, `risks` (risk, path, size, sign, odds, damage), `dates`, `sure`, `gloss`, `owners`. A section that opens with a question can go without `title`, because the answer is its heading. Use a title when it joins several questions. Any block takes `fold:'All holders above 1%'`, which closes it behind that line until the reader opens it; use it for long lists. A table row is a label with one series, or a label with one reference per column, where `text:…` holds words. A table in sight has at most four columns after the label, newest figure and change first. `cols` leaves out the label column, and for a row with one series it lists that series' keys. `'nim|1'` in a cell sets its decimals. Use `dates` for the turning points too. `sure` is seldom needed, since every answer carries its grade. `owners` draws who holds whom: `{t:'owners',title:'…',of:'The company',items:[[name,share ref or null,note,[the owners above it, same shape]]]}`. The last owner in each chain needs a source mark in its note, or is named `Not disclosed`.

A column chart labels the last, highest and lowest bar first and the others where they fit. `mark:['2025-12']` puts the bars that its title or text talks about before them. A number looks the same wherever it is printed, so set its decimals in the fact (`d`) and not in the text.

**Charts** (`type`), all with `title`, `sub` (unit, period, basis) and optional `note`:

| type | shows | fields |
|---|---|---|
| `line` | change over time | `series:[[id,name]]`, `events:[[key,label]]` |
| `col` | amounts by period | `series`, `stack:true` |
| `bar` | ranking or comparison | `rows:[[label,ref,…]]`, `names` when a row has several |
| `bridge` | why a total changed, or what adds up to it | `start` (`0` when the first bar is itself a part), `steps`, `end`, which must sum, or `tol`; `names:['Adds to the cost','Lowers it']` when more is worse |
| `dots` | before and after | `rows:[[label,refA,refB]]`, `names` |
| `scatter` | peers on two measures, ours first | `points:[[label,x,y]]`, `xn`, `yn` |
| `heat` | two assumptions at once | `rows`, `cols`, `f:(r,c,F)=>…`, `u`, `mid`, `base`, `hu`, `lowgood`, `abs:true` if the axes are levels, not changes |
| `split` | parts of a whole | `parts:[[label,ref]]` |

One unit per chart, and six series or parts at most. Label in the title or sub the thing the chart is about, so that its point can be read off without the text. A chart that repeats a table beside it goes. To compare a cause with its effect, put two line charts with the same dates in one block's `charts`, one above the other.

## Before handing over

1. **Build until it prints PASS.** It names every problem, such as an unknown fact, a bridge that doesn't sum, a typed number, a claim your figures don't support, a remark about how you worked, or a broken source entry. It also refuses a page where under 65% of the sourced facts are primary (`market` prices aren't counted), or where the hero rests on a press figure (closing prices graded `market` are fine there). The cure is to find the original. Only when it can't be had, set `R.weak` to a sentence saying which figures lack one and why. The page prints it. Never relabel a source or reword a sentence just to get past a check. PASS can't tell whether a link opens, a fact is true or an explanation is sound.
2. **Compare the ten figures the argument rests on** with the rows in `notes.md` or the quotes in `pool.json`. Reopen the source for the headline figures, for any you didn't save as an exact row, and for any that look odd. Do the same for each sentence that names a cause and cites a source: does the source say that, and that firmly?
3. **Have it read by two new subagents at once**, on the strongest model you may choose (Opus at high effort when this was written). The build has written `report.txt`: its version, the page as text with every chart's numbers, then what was collected and left out.

   > Read `<skill>/references/review.md` and follow it. The reader asked: "[their words]". Folder: `<folder>`, the page is `report.txt`. Write the findings to `<folder>/review-1.md` and reply with them.

   > Read `<skill>/references/sweep.md` and follow it. Folder: `<folder>`, the page is `report.txt`, the collected facts are `pool.json`. Write `<folder>/sweep.md`.

   Without subagents, do both readings yourself, one after the other, from the files and not from memory.
4. **Settle every finding** against the figures, with a line `Settled: …` below it (in `sweep.md` at the end of its line): what you changed, or the figure that shows it is wrong. **A repair cuts the faulty sentence or says less. It doesn't write another claim in its place.** In the tests about one replacement in three brought a new fault, and one page went from 7 to 8 and back to 7 in four rounds that way.
   - Cut it, if the page answers its question without it. Before you do, look at what else it carried: the date, basis, source or caveat that a neighbouring sentence needs moves there. Then read the paragraph once more.
   - Otherwise weaken it with words that are already on the page or in the finding: "partly", "by one count", "in November". No new figure.
   - Add only when the finding is that a fact or caveat is missing. Take it from the pool with its own words, and quote the start of your line in the answer: `Settled: added "Shanghai’s stocks were …"`. The build refuses any other line with a figure that wasn't there at the first reading.
   - If the headline or an answer is hit, change that sentence and not the small print, and then its counter-argument and section too, so that they still say the same. If nothing true is left of an answer, the question goes.

   The last part of `sweep.md`, the main thing against the headline, gets its `Settled:` line too: where on the first screen the reader meets it, or how you weakened the headline.
   Build again and have the new version refereed once more by another new subagent (`review-2.md`), who isn't told about the first round. Settle that one too. The second reading isn't optional: in the tests it was skipped twice, and both pages went out with a misleading sentence.
5. **Have the last repairs read.** A sentence written after the last reading has been read by nobody, and in a test the worst fault of the page was one of those. So give a new subagent `report.txt`, `pool.json` and the list of sentences, titles and labels you wrote or changed since the version in `review-2.md`, with one task: is each true as it stands, by the page's own figures and the quotes, and does anything else on the page contradict it? It writes `review-3.md`, first line `Version read: …`, findings as before. Cut or restore what it finds wrong instead of rewriting it. If a new wording can't be avoided, one more reader checks it the same way (`review-4.md`). Then

   ```bash
   node "<skill>/scripts/build.mjs" data.js report.html pool.json --final
   ```

   has to print READY. It checks that the readings took place, that everything collected has a line in `sweep.md`, that every finding is settled, and that each line on the page was in a version that a reader named. The build keeps those versions in `versions/`.
6. **Look at the page** if you can take a picture of it, wide and at phone width, every chart at both. Look for text that is cut, labels that collide, a chart whose point isn't visible, and a figure without its subject. Then read only the headline, the answers and the titles. They should tell the whole story, in order, and answer what the user asked.

Deliver it as an interactive page in whatever way this session offers, such as a private artifact, or otherwise as the HTML file. In the chat give the main finding in two or three sentences, the link, and what is still uncertain or was checked only lightly. Leave sharing to the user.

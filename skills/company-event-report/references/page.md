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

Without Node, copy the template and replace the sample `R`, the `<title>` and the search description by hand. The opened page shows the same checks in a red box. If `assets/` is missing, the skill was installed incompletely: say so, and give the report as a plain document instead of rebuilding the engine.

**Every number lives once, in `facts`.** Text, charts and tables refer to it by id, so a figure can't differ between two places.

- Single: `{n:'Net profit',v:43.4,u:'Rp|tn',p:'9M 2026',s:'q3',g:'reported'}`
- Series: `{n:'Net profit',x:['2024','2025'],v:[54.8,57.5],u:'Rp|tn',s:'ar',g:'reported'}`, with `null` for a gap and `e:'2026'` if values from that key on are forecasts.
- Every fact with a value needs `p` (or `x`), `g` and `s`. `s` lists only the sources the values came from, all of them primary if the fact is `reported`. A cross-check goes in `note`.
- Assumption of yours: `{n:'Assumed return',v:9,u:'|%',p:'2027',g:'estimate'}`, with no source.
- Calculated: `{n:'Growth',f:F=>pct(F.new,F.old),u:'|%'}`. Never type a figure you worked out by hand, or data inside a formula: both are refused, apart from unit constants such as 100 or 1000. Helpers are `pct(new,old)`, `share(part,whole)` and `ser(a,b,(x,y)=>x/y)` for two series. One point of a series is `F.rev['2025']`.
- `u` is the unit, as `before|after`: `'$|m'`, `'|%'`, `'| kt'`. Write 5.2 for 5.2%. `g` is `reported` (read in a primary source), `press` (anyone else's account of it), `market` (a closing price, yield or exchange rate from a data service) or `estimate` (yours or a named forecaster's). `d` fixes the decimals (give rates and yields `d:2`, so 6.25% isn't printed as 6.3%), and `note` shows in the tooltip.
- Keys such as `2025`, `2025-09`, `2025-09-17` and `Q3 2025` follow a true time scale. Anything else is spaced evenly.

**In text**, `{{id}}`, `{{id[2025]}}`, `{{id[last]}}` and `{{id[first]}}` print a fact. Add `|+` for a plus sign, `|abs` to drop the minus, `|bare` to drop the unit after it, or `|0` for the decimals. `[[q3]]` cites a source. Digits typed by hand are refused, except dates, quarters and phrases listed in `R.allow`. A source is `[title, publisher, https address, date, true if primary]`. Primary means the body that produced the figure: the filing, the exchange, the central bank, the statistics office. A site that republishes it is not, however reliable. Link the dated document or archive page itself, not a home page, a download page or a "latest" page that is overwritten. For an estimate, name who made it. If a page has no date, use the day you read it and add "undated" to its title.

**Kind.** `R.kind` is `market`, or for the company reports `full`, `results` or `event`. The build then asks for the parts such a report can't do without. Mark the block that holds one with `is:'board'` (or a list of them); the build names what is lacking. If a part can't be had, say in `R.missing`, such as `{holders:'…'}`, where you looked and why, and the page prints it.

**Returns.** `hero.returns` is `{price:'px_g',total:'tr_g',paid:['div']}`: the price change, the return over the same dates with every payment added, and the payments themselves. For something that pays nothing, or a page not about a price, write a sentence saying so instead. Pages of kind `results` and `event` may leave it out, unless they discuss how the share did.

**Tests.** `R.tests` is `{basis, rest, second, omitted}`, one or two sentences each on what you tested and found, with the figures. The page prints them.

**Blocks** (`t`): `q` for a question (`sure` is firm, likely or open, and `against` is one or two sentences with the strongest evidence against the answer, shown beside the grade; a firm answer needs a figure or a source there), `text`, `chart` for words beside a chart, `figs` for charts side by side, `table`, `risks` (risk, path, size, sign, odds, damage), `dates`, `sure`, `gloss`, `owners`. Any block takes `fold:'All holders above 1%'`, which closes it behind that line until the reader opens it; use it for long lists. A table row is a label with one series, or a label with one reference per column, where `text:…` holds words. `cols` leaves out the label column. `'nim|1'` in a cell sets its decimals. Use `dates` for the turning points too. `owners` draws who holds whom: `{t:'owners',title:'…',of:'The company',items:[[name,share ref or null,note,[the owners above it, same shape]]]}`. The last owner in each chain needs a source mark in its note, or is named `Not disclosed`.

**Charts** (`type`), all with `title`, `sub` (unit, period, basis) and optional `note`:

| type | shows | fields |
|---|---|---|
| `line` | change over time | `series:[[id,name]]`, `events:[[key,label]]` |
| `col` | amounts by period | `series`, `stack:true` |
| `bar` | ranking or comparison | `rows:[[label,ref,…]]`, `names` when a row has several |
| `bridge` | why a total changed | `start` (`0` for none), `steps`, `end`, which must sum, or `tol` |
| `dots` | before and after | `rows:[[label,refA,refB]]`, `names` |
| `scatter` | peers on two measures, ours first | `points:[[label,x,y]]`, `xn`, `yn` |
| `heat` | two assumptions at once | `rows`, `cols`, `f:(r,c,F)=>…`, `u`, `mid`, `base`, `hu`, `lowgood`, `abs:true` if the axes are levels, not changes |
| `split` | parts of a whole | `parts:[[label,ref]]` |

One unit per chart and six series at most. To compare a cause with its effect, put two line charts with the same dates in one block's `charts`, one above the other.

## Before handing over

1. Run the build until it prints PASS. It names every problem, such as an unknown fact, a bridge that doesn't sum, a typed number or a broken source entry. It also refuses a page where under 65% of the sourced facts are primary (`market` prices aren't counted), or where the hero rests on a press figure (closing prices graded `market` are fine there). The cure is to find the original. Only when it can't be had, set `R.weak` to a sentence saying which figures lack one and why. The page prints it. Never relabel a source to get past the check. PASS can't tell whether a link opens, a fact is true or an explanation is sound.
2. Compare the ten figures the argument rests on with the rows in `notes.md` or the quotes in `pool.json`. Reopen the source for the headline figures, for any you didn't save as an exact row, and for any that look odd.
3. Try to break your own headline, using the list under "Getting it right".
4. Look at the page if you can take a picture of it, wide and at phone width.
5. Read only the headline, section titles and short answers. They should tell the whole story.

Deliver it as an interactive page in whatever way this session offers, such as a private artifact, or otherwise as the HTML file. In the chat give the main finding in two or three sentences, the link, and what is still uncertain or was checked only lightly. Leave sharing to the user.

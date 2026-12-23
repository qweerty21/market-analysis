# report.json

`python3 check.py report.json` (exit 1 until every FAIL is fixed), then `python3 render.py report.json out.html`. example.json uses every block and chart; copy shapes from it. Unknown fields are errors, so typos are caught. Keep the five files render.py, check.py, report_core.py, page.css and charts.js together.

```
{ "meta": {title, instrument, ticker, module, sector, country, currency, as_of: "2026-12-23",
           search: "two to four plain sentences", allow: ["phrases with digits that are names"]},
  "sources": {...}, "facts": {...},
  "hero": {kicker, headline, lead: [paragraphs], basis, chart: {...}, figures: [stat items, 4 to 10]},
  "sections": [ {id, nav: "Short name", title: "The finding", lead: [..], blocks: [..]} ] }
```

**Sources:** `"q3": {"title", "publisher", "url", "date", "primary": true|false}`; optional `short` (name for chart source lines), `lang`, `note`. Date is when it was published, as 2026-10-28, 2026-10 or 2026.

## Facts

| Kind | Shape |
|---|---|
| Number | `{"name":"Net profit","v":43.4,"unit":"IDR tn","period":"9M 2026","src":"q3","grade":"reported"}` |
| Series | `{"name":"Net profit","x":["2023","2024"],"v":[48.6,54.8],"unit":"IDR tn","src":"ar","grade":"reported"}` |
| Calculated | `{"name":"Profit growth","f":"pct(np26, np25)","unit":"%"}` |

- `grade`: reported, press, estimate. Calculated facts leave it out; one built on an estimate becomes an estimate by itself. Period and sources are inherited, and `period` can be set to say something clearer.
- `src` may be a list. `dec` sets decimals (default: 1 for %, pp and x; otherwise by size). `note` holds basis or assumption and shows in the tooltip. `est_from: "2026"` marks a series' forecasts from that key on. `null` in `v` is a gap.
- **Period keys** in `x`: `2025`, `2025-09`, `2025-09-17`, `Q3 2025` plot to a true time scale. Anything else (`9M 2025`, `10Y`, `Dec-26`) is plotted evenly in the order given. Point-in-time facts write `period` as `2026-12-22`.
- **Percentages are written as 5.2, not 0.052.**
- **Units:** `%`, `pp` (points), `bp`, `x`, `""` for counts and indices, a currency code with optional scale (`USD`, `IDR tn`, `USD bn`, `EUR m`), per something with a space first (`USD /bbl`, `USD /t`), or any word (`Mt`, `GW`). Change of a percentage is `pp`.
- **Ids must be unique.** If a script builds the JSON, make it stop on an id used twice; the second value silently replaces the first.
- **Point references:** `rev` for a number, `rev[2025]` for a point in a series, also `[last] [first] [prev] [max] [min]`.
- **Formulas:** `+ - * / **`, brackets, plain constants, and `pct(new,old)` `share(part,whole)` `yoy(s,lag)` `diff(s,lag)` `index(s,base)` `cum(s)` `roll(s,n)` `cagr(old,new,years)` `sum avg min max abs sqrt exp log round`. They work point by point on series with matching keys. For quarterly growth on a year earlier use lag 4. In `pct` and `cagr` note the order. `index(s,100)` sets the first point to 100; it does not take a year.

## Text

Any text field takes `{{fact}}`, `{{rev[2025]}}`, and styles `{{x|+}}` (show plus sign), `{{x|abs}}` (drop minus), `{{x|bare}}` (no unit), `{{x|0}}` (decimals), combined as `{{x|+0}}`. `[[q3]]` or `[[q3,bi]]` cites a source; use it for facts in words. `**bold**`, `*italic*`. Years, dates, quarters, "10-year", ordinals and index names may be typed; every other digit must be a token. Small counts can be words.

## Blocks

| type | fields |
|---|---|
| prose, note | text: [..] (note is a tinted panel) |
| stats | title, items: [{label, ref, sub, spark: series, sign}] |
| chart | chart: {..}, text: [..] puts words beside it, flip |
| charts | items: [chart, chart] side by side |
| bridge | a bridge chart's fields directly, plus text, flip |
| question | q, short, text: [..], sure: firm, likely or open, chart or charts |
| scenario | title, sub, cols, base (column to tint), rows, assumptions: [..], note |
| compare | title, sub, entities, focus, rows, note |
| table | title, sub, cols, rows, note, corner, collapsed (default true) |
| timeline | title, items: [{date, title, text, big}] |
| ownership | title, text, chain: [{role, name, stake: ref, text}] from controller to company |
| people | title, text, groups: [{title, note, people: [{name, role, since, text}]}] |
| channels | title, items: [{effect: helps, hurts, mixed or later, title, text}] |
| columns | title, cols: [{title, text, items}] for two sides of an argument |
| risks | title, items: [{title, path, size, trigger, date, odds, impact}] (odds and impact low, medium, high), heads: [three column heads] |
| watch | title, items: [{date or when, title, text}] |
| sure | title, text, groups: [{level: firm, likely or open, items}] |
| glossary | title, items: [{term, text}] |

Table rows: `{label, v: [refs, one per column], basis, bold, best: "high"|"low"}` or `{label, ref: series}`, which fills columns by key. A cell is a fact reference, `null`, or `"text: words"`. A row with no values is a subheading.

## Charts

All take `type, title, sub, note, alt, h` (height). The source line, "our calculation", "includes estimates" and the numbers table are written for you. `S` is `[{ref: series, name, muted, step, slot: 1-6}]`; use `slot` to keep one thing the same colour across charts, `muted` for context, `step` for policy rates. One unit per axis, six series at most.

| type | fields |
|---|---|
| line | series: S, events: [{x, label}], bands: [{from, to, label}], refs: [{ref, label}], zero, panel2: {title, series: S, kind: line or column, zero} |
| area | series: S, share: true for 100%, events |
| column | series: [one] or rows, highlight: [keys], under: {ref, name} prints a second series below, refs, events |
| grouped | series: S, or keys + rows; refs |
| stacked | same, plus share, total: series (or list) that the parts must sum to |
| bar | rows (horizontal), or keys + rows for grouped bars; sort, refs |
| bridge | start: {label, ref}, steps: [{label, ref, note}], end: {label, ref}; must sum; full_axis, tol |
| dumbbell | rows: [{label, a, b}], a_name, b_name |
| range | rows: [{label, lo, hi, mid, now}], names: {lo, hi, mid, now} |
| scatter | points: [{label, x, y, highlight, group}], x_name, y_name, zero |
| heatmap | rows: {labels}, cols: {labels}, cells: [[refs]]; or a computed grid: rows and cols as {name, values, unit, sign} with f using `row`, `col` and facts, unit, dec. diverging, mid, base: [row, col] outlined, given as the row and column values (computed grid) or as positions from 0, low_is_good |
| multiples | panels: [{title, ref or series, highlight}], kind: line or column, own_scale |
| waffle | whole, parts: [{label, ref}], rest: "name of remainder", unit_name |
| split | parts, optional whole and rest: one bar divided into shares |

`rows` for column, bar, grouped and stacked: `{label, v: ref or [one ref per key], highlight, note}`. Values in a computed heatmap's `rows` and `cols` are the only numbers typed outside facts, because they are assumptions; say so in `note`. In a bridge whose totals are percentages, steps may be in `pp`. An unexplained step can be the formula `end - start - step1 - step2`; it always sums, so check that it is small.

## What check.py insists on

At least 14 charts of 6 types, one bridge, 5 questions, a scenario or heatmap, risks, watch, sure, one table and a glossary; no generic headings, label phrases or paragraphs over 120 words. It cannot tell whether a figure is true or an explanation sound.

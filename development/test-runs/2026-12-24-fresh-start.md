# Fresh test of all four skills, 24 December 2026

Four subjects drawn at random from lists of names that appear nowhere in this repository. Every run started from nothing, with a new agent that saw only the skill and an ordinary request. Opus 5.6 at high effort led and wrote, and Sonnet 5.6 at medium effort collected facts. Each report was judged by another Opus 5.6 agent that saw the page, its sources and the scale, and nothing about earlier tests.

An agent started by another agent couldn't start its own here, so the lead wrote its briefs to files and stopped, the main chat started the helpers with exactly those briefs, and the lead went on from its own notes.

## Version 2.0.0

| Skill | Subject | Accuracy | Reasoning | Sourcing | Page |
|---|---|---|---|---|---|
| Financial report | Netflix, Q3 2026 | 8.5 | 6 | 6.5 | 6.5 |
| Event report | Marks & Spencer cyberattack | 7 | 6 | 7.5 | 5.5 |
| Market deep dive | Coffee | 7 | 5.5 | 7.5 | 6 |
| Full company report | Sido Muncul (SIDO) | 7 | 6 | 6.5 | 6 |

The key figures that the judges traced matched the filings, and almost every calculation they redid was right. The faults were in what the words made of the numbers:

- **Facts already in hand were left out.** Sido Muncul's page found "no reason" for higher staff costs that the company's slides explain, and read a lower profit target as a higher one. Coffee said the fall hadn't reached the shops, while a source it cites reports Brazilian shop prices down 18% to 19%. Netflix had the size of a new job-cut charge on file and blamed something else.
- **Comparisons in words were false.** "Food more than made up for clothing" (£72m against £93m). "Since the low of 13 May" (the low was in July).
- **The headline depended on the start date.** Coffee was "no cheaper than when picking began" from May, and 5.5% cheaper from April. Sido Muncul's fall of 53% was partly the season.
- **Estimates were tidier than the evidence:** a round plus and minus 5% after a year of 16% growth, and a worst case milder than something the page called possible.
- **Work notes were printed,** such as "not exact: page tool rendering" beside correct figures.
- **Notes to US accounts were called unreadable,** though the SEC has a short page for each.
- **All four pages were in English for requests in Indonesian,** as the skills say. Every judge counted that as a fault. The user has since chosen English unless asked otherwise, so later judges should not mark it down.

## What changed (2.1.0)

Checks that the build enforces:
- `R.claims`: words such as "most of", "stayed", "largest" and "since the low" must be proved by a comparison of the page's own facts, or carry a source.
- `R.tests.second` now holds the headline's claim on another start date or measure, and the build refuses a headline that fails there.
- `R.tests.oneoff` for companies, `hero.year` for the change over twelve months, and a reason for every assumption.
- Remarks about how the work was done are refused. Helpers put them in `memo`, which is never printed.
- Helpers flag facts that cut against the story, and the lead must use or answer each one.

A new step: the build writes the page as text, with the unused facts below it, and a new Sonnet agent reads it by `references/review.md`. Tried on three of the four old reports, it took 40 to 90 seconds and found most of the reasoning faults that the judges had found, and some that they hadn't. Sonnet did about as well as Opus on the same report.

Also: SEC notes through `FilingSummary.xml`, a second choice when a price tool refuses, shorter pages, sources named by document, tables that keep their column names on a phone, and repairs to the bridge, scatter, heatmap and two-id source faults that the writers reported.

## The same facts, written again with the new version

| Subject | Accuracy | Reasoning | Sourcing | Page |
|---|---|---|---|---|
| Marks & Spencer | 7 to 9 | 6 to 6.5 | 7.5 to 8 | 5.5 to 6.5 |
| Coffee | 7 to 7 | 5.5 to 6 | 7.5 to 7.5 | 6 to 6 |

The judges were new and didn't know about a first version. With one judge per report, half a point is noise. The gain in accuracy at Marks & Spencer is probably real, because the false sentences are gone. Coffee's headline no longer depends on the month, but it compares November averages under a December date. **Reasoning is still the weakest part.** What the second judges found (causes the company itself names, an effect that was getting worse, a source's "may have" turned into a fact) went into the guides afterwards and has not been judged.

## Cost and time

| | Time at work |
|---|---|
| Netflix | about 22 min |
| Marks & Spencer | about 20 min |
| Coffee | 18 min |
| Sido Muncul | about 35 min |
| Fresh reading and settling its findings | 3 to 7 min more |

At least 200 pages were opened within an hour and the page limit never showed. TradingView refused every call because of its daily quota. Wolfram had the share prices.

## Not tried

- Netflix and Sido Muncul with the new version, and any whole run from zero with it. One helper was tried on a new subject (Starbucks): it used the SEC note pages, flagged seven of 32 facts and kept its work notes out of `note`.
- The main chat starting the helpers and the fresh reader by itself, as it would in ordinary use.

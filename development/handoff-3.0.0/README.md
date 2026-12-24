# Handoff: raising the four skills to 9 out of 10

**Finished on 24 December 2026.** This is the note as it stood at 14:00 WIB, kept for the record. The later scores, below the aim of 9, are in [`../test-runs/2026-12-24-version-3.md`](../test-runs/2026-12-24-version-3.md). The new judgements are in `judgements/`: `coffee-3.md` to `coffee-6.md`, `sido-muncul-2.md`, `brent.md` and `lvmh.md`.

## Goal and rules
- Each of the four skills should score 9 out of 10 on accuracy, reasoning, sourcing and page.
- The scores must be earned. Judges are new agents, get `judge-brief.md` unchanged, and aren't told the target or earlier scores. Don't soften the brief or pick the kindest judge. Tell them that English is the user's choice, so the language is no fault.
- The final check is a full run from zero on new random subjects, with no saved facts, one run at a time (page opens can hit an hourly limit). Already used: Netflix, M&S, coffee, Sido Muncul, Unilever Indonesia, copper, BBCA, Mayora and the examples in the repo.
- Sonnet 5.6 at medium effort collects, Opus 5.6 at high effort leads, attacks, referees and judges. If scores level off below 9, report the real ones and what holds them back.
- Never merge. Open one new pull request at the end with the real scores.

## Blind scores (accuracy / reasoning / sourcing / page)
| Subject, skill | Before | 3.0.0 draft |
|---|---|---|
| Netflix, financial report | 8.5 / 6 / 6.5 / 6.5 (2.0.0) | 8.5 / 7 / 8 / 7.5 |
| M&S cyberattack, event report | 9 / 6.5 / 8 / 6.5 (2.1.0) | 7.5 / 6 / 7.5 / 7.5 |
| Coffee, market deep dive | 7 / 6 / 7.5 / 6 (2.1.0) | 8.5 / 6 / 7.5 / 7.5 |
| Sido Muncul, full report | 7 / 6 / 6.5 / 6 (2.0.0) | 8 / 6 / 6.5 / 7 |

Earlier pages were partly in Indonesian and lost 1 to 2 page points for that, so the gain on the page is smaller than it looks. All four 3.0.0 pages were written from saved facts. Netflix and M&S were written before the Opus referee, automatic source marks and bound checks existed. Judgements: `judgements/`.

## What 3.0.0 does
`case.md` (the argument) is attacked by a second agent (`challenge.md`) before the page is written. The build refuses a page without both. The page is shorter, and a referee (`review.md`) reads it afterwards. Masters are in `shared/`; run `node shared/sync.mjs` after an edit.

## Why reasoning stays near 6
In these four judgements nearly every company figure is right. The points go on one misleading sentence per page, and most of those were contradicted by a fact already collected.

## Next steps
1. Turn the newest findings into rules or build checks:
   - Two things that get different causes: run the same test on the same dates for both and print both results.
   - Quoting a source against a view: give its full position.
   - Name the quarter and segment that hold most of a yearly change.
   - A cited cause must cover the period of the move it explains.
   - Reject a source dated before the figure it is cited for.
   - "Not found" only if the document was read to its end, otherwise "not read".
   - Give the company's own direct answer to each question heading, then test it.
   - Scenarios need one case with the writer's own normal profit; refuse a case that only returns today's price.
   - No home-made ratio where the source publishes the net result.
   - A figure from one weak source that feeds a heading must be named in the weak-sourcing note.
   - "Over one year" only for about twelve months; no figure twice in the hero.
   - Label the bars that a chart title mentions, at both widths; the unit "Rp bn" sits too close to the top axis number.
   - The hero's counter-argument must agree with the section below it.
2. Always run the second referee round. It was skipped for coffee and Sido Muncul. Let the referee check the page against every collected fact that contradicts it.
3. Repair the two pages, judge again with new judges, then do the full runs from zero.
4. Update the README and development notes for 3.0.0, build the plugin zip, open the pull request.

One report from saved facts costs roughly 1.0 to 1.3 million agent tokens before judging, and a judge about 0.2 to 0.25 million.

Not in the repo: the collected facts, cases and pages of the four test runs. They are in the project files under `market-skills-raise-to-9/3.0.0-round/`.

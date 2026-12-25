# Writing the report and checking it

Write the way you would for a sharp friend who asked you this question: decide what they most need to know, say it first, and build the page around it. This guide holds what tests showed you might otherwise miss. It is not a form to fill in.

## Research with helpers

Sonnet helpers search and extract; you lead, analyse, write and design. Your skill names the helpers.

1. Settle the basis first by opening the newest filing or release yourself: period, group or parent, currency, unit, contract or grade.
2. Start the helpers together, as new subagents on Sonnet at medium effort (Sonnet 5.6 when this was written), each with:

   > Read `<skill>/references/collector.md` and follow it. Basis: [..]. Your part: [name]. Answer these questions: [..]. Start with: [links]. Leave to others: [..]. Already read: [links]. Open at most [12] pages. Write `<folder>/[part].md`.

   Ask questions, not topics. Send a second round only for a gap the argument needs.
3. While they run, read the main document yourself. Then read their files whole, flagged lines first, and reopen the source for the headline figures and for anything that looks odd.

A report takes about 45 page opens, 80 for a full company report, shared among you and the helpers. Some sessions allow about 100 an hour; if refused, carry on and say what you couldn't read. Use connected market data tools for prices. Where a site refuses downloads (IDX and Bank Indonesia do), use the web tool or ask the user for the PDF.

Keep `notes.md`: each figure you use, with period, basis, source key and its words or row. The checker works from it. Without subagents, do the helpers' parts yourself.

Before you settle on a headline, look for the strongest fact against it. And ask what this reader would ask next: what did the price do, was this expected, what is normal, who is on the other side.

## The page

One self-contained HTML file that you write yourself, any layout that serves the question. No template.

- **Answer first.** The headline and a few lines say what happened, why, and what comes next. A reader who stops there is not misled.
- **A reader takes about five minutes.** Cut a section before you shrink the text. Around 1,500 words in sight is plenty; long tables go in a fold.
- **Plain words.** Explain a term where it first appears. Say doubt in the sentence ("probably", "the company's explanation, which we couldn't test"), not in boxes of hedges.
- **Numbered sources.** A small number beside the claim, figure, chart or table it supports, linking to a numbered list at the foot (title, publisher, date, address). Number in the order first used. One number is usual, two at most, never a string such as 1, 2, 3, and don't repeat the same number on every sentence of a paragraph. The number must lead to the page that really says it.
- **Controls that answer a question.** Add the ones a reader would want to use: switch what a result is compared against, change one assumption and see the price or profit move, turn a doubtful item on and off. Each shows something the still page can't. A button that only highlights or hides is not worth having. What the text says must stay true in every position, so let the text beside a control change with it.
- **Each number once.** Put the data in one object in the script and compute charts, tables, totals and differences from it, never by hand.
- **Phone first.** Readable at 390 px with no sideways scroll, tap targets large enough, and nothing that needs hover.

Draw charts with inline SVG or canvas, without outside libraries.

## Accuracy

- Compare like with like: period, basis (GAAP or adjusted, group or parent), unit, contract or grade, number of weeks.
- Every change says from when, or against what.
- A cause is somebody's: the company's, an analyst's or yours, and the sentence says whose. If nobody knows, say so.
- A volume, price or share that you derive yourself: check that the pieces multiply or add back to the reported total.
- "Record", "most", "lowest", "offset" must hold against the figures you have. Test an extreme against the other obvious ways of counting it.

## One fact-check

When the page is finished, have it checked once by someone who didn't write it, on Opus at high effort (Opus 5.6 when this was written). If this session has the agent `market-analysis:fact-checker`, use it: it is set that way. Otherwise start one new subagent and choose Opus and high effort, as far as the tool lets you; if it can't, say in chat what the check ran on. Give it:

> Read `<skill>/references/checker.md` and follow it. The reader asked: "[their words]". Folder: `<folder>`, the page is `report.html`, my notes are `notes.md`. Report date: [date].

It fixes the page and lists what it changed. Read the list, and undo only what you can show is wrong. Don't start a second round. Without subagents, do the check yourself following `checker.md`, working from the sources and not from memory.

## Handing over

Publish as a private artifact if this session can, otherwise give the HTML file. In chat: the main finding in two or three sentences, the link, and what is still uncertain or wasn't checked. It is not investment advice; say so once, in small print on the page.

# Writing the report and checking it

Write the way you would for a sharp friend who asked you this question: decide what they most need to know, say it first, and build the page around it. This guide holds what tests showed you might otherwise miss. It is not a form to fill in.

## Research

Find the primary documents (filing, results release, exchange, central bank, statistics office, issuer) and open them. A search snippet is not a source. Use connected market data tools for prices. Keep short notes as you go, `notes.md`: each figure you may use, with its period, unit, basis, address and the words or row it came from. The checker works from those notes.

Plan for about 45 page opens, 80 for a full company report. Some sessions have an hourly limit, about 100 pages; if refused, carry on with what you have and say what you couldn't read. Where a site refuses downloads (IDX and Bank Indonesia do), open the page with the web tool or ask the user for the PDF. US filings are easiest note by note: `FilingSummary.xml` in the filing's folder lists short pages `R2.htm`, `R3.htm` and so on.

Before you settle on a headline, look for the strongest fact against it. And ask what this reader would ask next: what did the price do, was this expected, what is normal, who is on the other side.

## The page

One self-contained HTML file that you write yourself, any layout that serves the question. No template.

- **Answer first.** The headline and a few lines say what happened, why, and what comes next. A reader who stops there is not misled.
- **A reader takes about five minutes.** Cut a section before you shrink the text. Around 1,500 words in sight is plenty; long tables go in a fold.
- **Plain words.** Explain a term where it first appears. Say doubt in the sentence ("probably", "the company's explanation, which we couldn't test"), not in boxes of hedges.
- **Quiet sources.** A small link at the end of a paragraph, chart or table, and a list at the foot. No strings of numbers after every sentence.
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

When the page is finished, have it checked once by someone who didn't write it. Start one new subagent (Sonnet is enough) with:

> Read `<skill>/references/checker.md` and follow it. The reader asked: "[their words]". Folder: `<folder>`, the page is `report.html`, my notes are `notes.md`. Report date: [date].

It fixes the page and lists what it changed. Read the list, and undo only what you can show is wrong. Don't start a second round. Without subagents, do the check yourself following `checker.md`, working from the sources and not from memory.

## Handing over

Publish as a private artifact if this session can, otherwise give the HTML file. In chat: the main finding in two or three sentences, the link, and what is still uncertain or wasn't checked. It is not investment advice; say so once, in small print on the page.

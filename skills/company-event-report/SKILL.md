---
name: company-event-report
description: Reports on one extraordinary event at a company, as an interactive page, covering what happened, the dated timeline, the financial impact, the structural impact on owners, management and business, and best to worst case. Use when the question is about a specific event such as a merger, acquisition, spin-off or asset sale, rights issue, tender offer, change of control, delisting or trading halt, default or debt restructuring, fraud, investigation, lawsuit, sanction, accident, cyberattack or sudden exit of a chief executive, including "dampak akuisisi ini ke perusahaannya apa", "what does the rights issue mean for holders of X" or "why was this stock suspended". Not for ordinary quarterly results (company-financial-report), a general look at a company (company-full-report), a central bank decision or other market-wide move (market-deep-dive), or legal advice.
---

# Extraordinary event report

The reader heard that something happened and wants to know what it is, what it does to the company, and how bad or good it can get. Separate three things all the way through: what is established, what somebody claims, and what we estimate.

Write in English unless asked otherwise. If they want something short, answer in the chat with the same care and skip the page.

Keep this folder whole. `scripts/` and `assets/` make the page, and `references/` holds the parts of this guide. If they are missing, say that the skill is installed incompletely and give the report as a plain document.

## Work in this order

1. **Read** `references/method.md`, `references/helpers.md` and `references/ownership.md`. Use `references/company-types.md` for a bank, insurer or REIT.
2. **Pin down the event:** what exactly, who is involved, the stage it has reached (rumour, announced, signed, approved, completed, or alleged, charged, ruled, under appeal), and the last filing before it. If several events fit, take the largest recent one and say so.
3. **Brief the helpers**, and read the main document yourself from start to end: the disclosure, circular, prospectus, court paper or ruling.
4. **Build the before and after.** Start from the last accounts before the event and change only what the event changes.
5. **Take over the facts and read the whole pool**, flagged ones first, before any headline: a story chosen early hides the facts that don't fit it. List the largest moves of the lines that the event hit (`facts.mjs moves pool.json`), and test the official reason. Look for what the announcement leaves out: price against value, conditions, side agreements, who votes, who gains.
6. **Choose the headline and settle the argument** by `references/case.md`: at least three headlines, each against its worst fact. Write `case.md`, have a new subagent attack it with the documents open, and repair it. This step decides how good the report is, so don't shorten it.
7. **Write the page** from the case by `references/page.md` with `kind:'event'`, the prose last. Then check, have it read by others, look and fix, until the build with `--final` prints READY. Search once more for news from the last days before handing over, because events move.

## Helpers

Data collection is split among two helpers, and the main chat does the thinking. `references/helpers.md` says how to brief them, take over their facts and carry on without them. The lead works best on Opus at high effort (Opus 5.6 when this was written). A skill can't switch the main chat's model, so if it runs on a smaller one, mention that in one line and go on.

| Helper | Collects |
|---|---|
| `evt` Event | The documents of the event and every dated step, terms and conditions, approvals still needed, statements of each side, regulator and court records, press reports of what isn't in the documents, share price and index around the key dates, two to four comparable past cases with how they ended |
| `base` Before the event | Last accounts before it: sales, profit, cash, debt with covenants, equity, share count, the share of the business concerned, insurance or provisions; owners and controllers, board and management before and after, by `references/ownership.md` |

## The page

Merge or rename freely. Titles state what you found.

1. **Hero:** the answer to their question in one sentence of at most 105 characters, a lead of two or three sentences, how sure that is and the best argument against it (`sure`, `but`), one chart that shows it, four to six key figures, and one line on dates and basis.
2. **What happened:** a `dates` block with the five to nine steps that matter, each with its source, and the terms in plain words. For stolen data, an accident or a product fault, say what exactly was hit and what wasn't.
3. **What it does to the company** (`is:'impact'`): one sentence each on sales, profit, cash including what the event itself cost in cash, and customers or market share, each with its reported size or "not published". A chart of the period that was hit against the same period before, and a short table for the rest. Split one-time effects from lasting ones and cash from book entries. If a part fell and recovered inside the period, show the halves. A total cost is your own estimate, so it comes after the reported figures, with its method, a low and a high value, and what is left out. If the event leaves the accounts untouched, say so in one sentence and show what it does change.
4. **Is it over, and what else is to blame?** Whether the gap to the old level is closing or growing, period by period, the reason the company names first, and the other causes it names for the same lines.
5. **What it does to the structure** (`is:'control'`): owners, control, board and business before and after, as far as the event changed them. If it left them as they were, two sentences do, without charts or lists.
6. **What the market did**, if there is a share: against its index around the key dates, with the reason for the end date you chose. A small move can mean that it was expected.
7. **What is still open** (`is:'cases'`): each open matter of the event itself, such as a fine, claims, insurance, an approval or the rest of the recovery, with what it could cost or bring at best and at worst, and the first sign of it. Use the bounds your sources give. A forecast of the whole company's profit belongs here only if the event decides it.
8. **What to watch:** the dates still ahead.

The build refuses more than 950 words, 6 charts and 4 questions in sight. A reader has about six minutes, and each extra claim is one more that can be wrong. The words above 800 are there for context, not for another claim: the dates of a change, what it is measured against, and the caveat that changes how a figure is read stand in sight beside it, never only behind `fold`. Don't fill the page up to the limit. What only backs things up goes behind `fold` or away. Every block answers part of the question. One that ends in "no link found" goes.

## By kind of event

- **Merger, acquisition, sale:** price against earnings, book value and comparable deals; how it is paid; goodwill; what is left after a sale and which shared costs stay behind; taxes; related-party votes; what happens if it fails.
- **Rights issue, private placement, buyback:** dilution for a holder who takes part and one who doesn't, price after rights, who the standby buyer is, and what the money is for.
- **Change of control, tender offer, delisting:** who ends up in control, offer price against the market and the legal minimum, what holders who don't sell are left with.
- **Default, restructuring:** who is owed what and in which order, cash against the next payments, cross-default, haircut and extension, what is left for shareholders.
- **Fraud, investigation, lawsuit, sanction:** what is alleged, by whom, and at which stage; the largest amount claimed against equity and cash; provisions; accounts that may need restating. **Nobody is guilty before a ruling.** Name a person only when an official document or several solid reports do, state the stage each time, and print their answer.
- **Accident, cyberattack, halt of operations:** capacity lost and for how long, insurance, repair, customers and permits.
- **Sudden change of management:** stated reason, timing against results or audits, successor, contracts tied to the person.

## Before handing over

Follow the end of `references/page.md`. Also check that every claim about a person or a wrongdoing has its stage and source, that before and after use the same basis and share count, and that the newest step in the timeline is still the newest.

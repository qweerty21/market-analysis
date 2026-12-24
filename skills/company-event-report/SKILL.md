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
5. **Take over the facts** and test the official reason. Look for what the announcement leaves out: price against value, conditions, side agreements, who votes, who gains.
6. **Attack your own answers** with the four tests in `references/method.md`, while they can still change.
7. **Write the page** by `references/page.md` with `kind:'event'`, the prose last. Then check, have it read with fresh eyes, look and fix. Search once more for news from the last days before handing over, because events move.

## Helpers

Data collection is split among two helpers, and the main chat does the thinking. `references/helpers.md` says how to brief them, take over their facts and carry on without them. The lead works best on Opus at high effort (Opus 5.6 when this was written). A skill can't switch the main chat's model, so if it runs on a smaller one, mention that in one line and go on.

| Helper | Collects |
|---|---|
| `evt` Event | The documents of the event and every dated step, terms and conditions, approvals still needed, statements of each side, regulator and court records, press reports of what isn't in the documents, share price and index around the key dates, two to four comparable past cases with how they ended |
| `base` Before the event | Last accounts before it: sales, profit, cash, debt with covenants, equity, share count, the share of the business concerned, insurance or provisions; owners and controllers, board and management before and after, by `references/ownership.md` |

## The page

Merge or rename freely. Each section title states what you found.

1. **Hero:** what happened and what it does to the company, in one sentence. A short lead with the stage it has reached, one chart, five to eight key figures, dates and basis.
2. **What happened:** a timeline with `dates`, each step with its source, and the terms in plain words.
3. **What it does to the finances** (`is:'impact'`): before and after for sales, profit, cash, debt, equity and profit per share, with a bridge. Split one-time effects from lasting ones and cash from book entries. Print the assumptions and a low and a high value for the softest, both taken from the record. If a part of the business fell and recovered inside the period, show the two halves, or the recovery hides the damage. Say whether the total is more likely too low or too high.
4. **What it does to the structure** (`is:'control'`): owners and control before and after (an `owners` block), board and management as far as they changed, what the company still consists of, rights of small holders, dependence on a buyer, lender or parent. If the event left owners and board as they were, two sentences marked `is:'control'` do, without charts or lists.
5. **The questions people ask:** three to six, each with a short answer, the reasoning and how sure we are. One of them tests the official reason.
6. **What the market did:** the share against its index around the key dates, after taking out dividends or adjusting for new shares, and what the move implies. A small move can mean that it was expected.
7. **How it could go** (`is:'cases'`): best, middle and worst case in one table with what must happen, the effect on the main lines, and the first sign of it. Give odds only as words, and say what they rest on. If a number is missing, such as how many people are affected, use the bounds your sources give. Past cases belong here.
8. **What to watch:** dates, approvals and deadlines still ahead, and how sure we are.

Aim for 8 to 12 charts and 900 to 1,400 words of prose, as the build counts them. An event with few numbers needs fewer. Every block answers part of the user's question. One that ends in "no link found" becomes a line or goes.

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

# Settle the argument before writing

A report goes wrong in the thinking, not in the typing. In the tests of December 2026 nearly every figure was right, and yet pages said that food "more than made up for" a loss it didn't cover, blamed an attack for costs the company had explained otherwise, and called a target higher that was lower. Once a page exists, such faults get a footnote instead of a cure. So the argument is written, attacked and repaired first, in two files, and the page is made from what is left. The build asks for both.

## 1. Read everything, then choose the headline

Reports lost most points for reasoning because the story was chosen early and the facts that didn't fit were left out, although they lay in the folder. All three judges of one copper report named the same week, half of the whole fall, that the page didn't explain. So no headline is written down, not even as an idea, before the pool is complete and you have read it to its end: `facts.mjs list pool.json`, flagged facts first. Then start `case.md` with the reader's question in their words and these three parts, in this order. The build asks for them.

```markdown
## Moves
- 13 to 20 Nov 2026, 13,545 to 12,237, -9.7%: cause and the id of the report of those days
- 24 to 31 Jul 2026, 96.78 to 87.93, -9.1%: cause not known. Searched: "oil settles 27 July 2026", "Brent falls 31 July 2026"

## Against
- id_of_fact: what it says, and which easy story it spoils

## Headlines tried
1. A headline. Hurt most by id_of_fact, because … Dropped.
2. Another. Hurt most by … Chosen, because it survives it with this wording.
```

- **Moves** come from `node "<skill>/scripts/facts.mjs" moves pool.json <id> <first day> <last day>`: the largest moves of the price by day or week, or of profit or sales by quarter. Explain each before you explain the total. Look for the report of those very days in the pool. If there is none, search the web for the thing and the date of the worst day in it, twice in different words: a large move nearly always has a headline of that day. (On one Brent page three moves stood as "no reason found", and three judges each found all of them with one search.) Only after that write "cause not known" with the queries, as above; the page says so too, which is better than a cause borrowed from another month. A cause that wasn't there in the week of the largest move isn't the main cause. For a company also name the segment and the line that hold most of the change.
- **Against** holds the three to six strongest facts in the pool against the story everybody would tell first, strongest first, whatever headline you will choose. Look at the flags, at the sources' own conclusions, at figures a source calls a record, and at places: "no shortage" in the world may be a shortage in Shanghai. If a source gives a figure for something you want to call unmeasured, it goes here.
- **Headlines tried** has at least three that differ in what they say and not only in words. Take the one that survives its worst fact. If none does, weaken the best one until it does, or say what isn't known.
- **The first fact under Against stands beside the headline**, in `hero.but` or the lead, with its figure. Once the headline is chosen, put the fact that hurts this one most at the top of the list. The build checks that. If the headline sounds wrong next to it, the headline is too strong.

## 2. Write the claims

Below that comes the answer in one sentence. Then give the three to six claims that the answer needs, the headline as `C1`. Parts that a kind of report must have but the answer doesn't turn on, such as owners or cases, get two or three lines under **Also on the page** instead of a claim. Fewer claims, each settled, beat many half-settled ones: every extra claim is one more place to be wrong. For each claim:

```markdown
## C1 Clothing, not food, still carries the damage
Answer: one sentence with its figures (fact ids in brackets).
Covers: the move is X; the causes named here explain Y; Z is unexplained.
Where in time: the move split by quarter (or month) and by segment. Name the one that holds most of it, and say if the period before was itself unusual.
Reasons given: every reason the company, agency or court gives for this line, including mistakes it admits and reasons that don't suit the claim. Document and place, and which dates that document covers. Used, or why not.
Its own answer: what the company, or for a market the agency whose figures the claim uses, itself answers to this question, in a sentence, and what tests that answer.
Rivals: at least two other explanations. For each, what the figures would look like if it were true, and what they do look like.
Twins: whatever else moved over the same dates and gets another cause on the page (the other grade, segment, rival, currency). The same test on the same dates for both, with both results.
Holds from: the claim on two other start dates, a second measure and the full year, each with its result.
Direction: is the gap or effect growing or shrinking since the last period? Is our estimate more likely too low or too high?
Against: the strongest single fact against it.
Grade: firm, likely or open.
```

The build refuses a claim that lacks one of these lines. If one really doesn't apply, say why in a few words ("Twins: none, the page explains only one move").

End with two lists. **Reader's next questions** holds what somebody would ask after the answer, each answered in a line or marked unknown. **Unused** holds every collected fact that weakens a claim and isn't in one, with the reason.

How to choose:

- **The headline is the strongest claim that survives, not the most surprising one that might.** If a claim holds only from one start date, on one measure or without a season, it isn't the headline. State it at the strength of its weakest link.
- **Lead with what was reported.** A headline made of reported figures can only be wrong about its meaning. Your own estimate goes into a headline or an answer only if it has one obvious method. If another fair method moves it by more than a tenth, give the range, or say it with reported figures and keep the estimate for the text.
- **Make few figures of your own.** Each adjusted total, implied value, floor or share that you construct has to say what is in it and what isn't, needs a check against a different method or source (the same sum over another period isn't one), and will be the first thing an expert attacks. Drop those that the answer can do without.
- **A cause needs a rival that lost.** If you can't say what would look different under the rival, the grade is `open` and the page says that the cause isn't known.
- **Give the main cause its size.** The first "why" section says how much the crop, the rate or the order book changed, for the very country and product the sentence names. A world figure after a sentence on Brazil reads as Brazil's.
- **Ask what was already expected when the period began,** for every kind in the headline: a forecast made then belongs beside the outcome.
- **"Once", "after" and "when" beside a price move are claims of cause.** Check them against the report for that same month. A cause named for some months can't be dismissed by comparing the first day with the last.
- **Causes must fall inside the period you measure.** Work out how much of an earlier rise or fall was already over on the first day, and say so before you explain the rest. A cause that ended before that day explains the start, not the change.
- **Two kinds in one headline are two claims.** Test the cause for each by itself, and say in `but` for which one the case is weaker.
- **For a crop, a launch or an order book, compare what came with what was forecast at the start,** not only with the year before. What everybody knew is no reason for a later move.
- **"The year before was unusual" needs the period before that.** Set the half-years and the full years side by side, not the one quarter that fits.
- **A figure offered as evidence needs the same figure a year earlier.** Bills swell at every year-end; a calm September proves nothing if they always swell in December.
- **Tell a price as a path.** List every month with a large move, for each kind, and collect the monthly report for each of them before you write. For each give the change, for every kind or rival at once, and the reasons that a source gives for those very months, or "no report read". That path is the answer. It can't mislead, because it claims nothing that the sources don't. A split of the fall into "undone" and "new", or "by June" and "after", claims more, and in the tests it was wrong three times out of three.
- **Every change has a start and an end, and one sentence has one start.** Write both dates and the thing it is measured against beside each change in the claim. A forecast is measured from the latest price of the same thing. If the forecaster started from an older price, the claim says so.
- **A contrast has to hold on a grid.** Before "A did this while B did that" goes into a title, compute it for three starts and three ends around yours. If it flips once, or "most" stops being most, the two did the same, and the page says so.
- **Name what a share is a share of.** "87% of the fall undid the jump" isn't "87% of the jump is undone". Compute the sentence as it stands: gave back means peak less now, over peak less start.
- **The answer explains the headline's own move,** from the same first day to the same last day.
- **Two things with two causes pass the same test.** In a test of December 2026 arabica was measured from its November peak and robusta from December. So arabica "gave back a jump" and robusta "met a bigger crop". From one date, both had given back about the same jump, and the contrast on which the page stood was gone. If the test gives both the same result, they get the same cause.
- **The cause has to be as old as the move.** A report from August can't explain a rise that came mostly in September to November. Find the document that covers those months, or say for which part the cause is known.
- **A source counts with its whole position.** If a broker's figure speaks against weak demand while the broker itself blames weak demand, both go in one sentence. "Growth of A is 20 points above growth of B" says nothing about the sign of either.
- **"Mostly" needs a measure of that cause.** Showing that herbal sales explain the lost profit doesn't show that full warehouses explain the lost sales. If nobody has measured the cause, the headline says what fell and the text says what the company blames.
- **Take the published result over your own ratio.** If the source prints the surplus after a smaller crop, use that. Never divide one year's flow by another year's balance, or last year's forecast by this year's revised base.
- **The scenarios rest on a normal year.** Decide what this company or crop earns or yields in an ordinary year, and why. One case is built on it. A case that puts today's multiple on this year's profit returns today's price and says nothing.
- **A list of where isn't a why.** "Central costs rose most" says where the money went. The why is what the company bought with it.
- **Compare with what would have happened anyway,** built from the record: last year's growth, the market, peers. If a unit fell and recovered inside the period, take the halves apart.
- **Same thing on both sides:** period, season, date, coverage, tax, one-offs, definition of profit. If you can't show that, give no ratio.
- **Every cause in the headline is defined and shown in a section,** and nothing on the page speaks against it. Attribute it if a source gave it and you couldn't test it: "the coffee organization names bigger crops first" is firm, "because of bigger crops" is not.
- **Keep the source's weight.** A frost it calls minor doesn't stand beside the tariff it puts first.
- **Fair, cheap and dear need a yardstick** in the same sentence: against its own past, its rivals, a bond, with the figure.
- **A change in sales needs its organic part.** If the source gives growth without currency and purchases, the sentence carries it. LVMH's sales "fell" 3% and grew 2% without currency, and only the first was on the page.
- **Show the opposing view that your own sources hold.** If a cited headline or expert contradicts an answer, `against` states that view and its reason. Quote nobody without the "because".
- **For an offer or a deal, say what is left:** offer over the last price, who has the gain, and since which day.
- **What was closed, halted or suspended needs its state today,** with the day it ended if it did. A legal clause keeps its "until" and "unless".
- **"Only", "never" and "always" are tested over the whole series,** and "latest" means observed, not expected.
- **A claim about the reader's own country needs a second source.** They will spot a wrong one at once.
- **Futures: the same delivery month on both dates,** and either month-ends or averages all the way through.
- **Every number that answers the question itself,** such as the sales lost, the fall over a year or the people affected, stands in the answer and not in a table.

## 3. Have it attacked

Give it to a new subagent, on the strongest model you may choose (Opus at high effort when this was written), because this step decides how good the report is. It may open web pages:

> Read `<skill>/references/challenge.md` and follow it. The reader asked: "[their words]". Folder: `<folder>`, with `case.md` and the collected facts. Report date: [date]. Open at most 10 pages. Write `<folder>/challenge.md` and reply with its first lines.

Don't defend the case in the prompt. Without subagents, put the case aside, read `challenge.md` and do it yourself: reopen the two documents the case rests on most and read them only for what speaks against you.

## 4. Repair it

Answer each finding in `challenge.md`, on a line of its own below it that starts with `Settled:`. Say what you changed in the case, or give the figure that shows the finding is wrong. "Noted" and "mentioned on the page" aren't answers. If a finding is right:

- It shows a sentence to be false: cut it, or say less. Only a missing cause, figure or caveat is a reason to add one.
- It hits the headline or an answer: change that sentence. A caveat below a wrong sentence leaves it wrong, and so does printing the opponent's figure beside yours. If you can't show why your method beats theirs, neither number leads.
- It shows a missing cause or figure: put it into the claim, collect it if you must, and work out the shares again.
- It can't be decided from public sources: lower the grade and say what would decide it.

If the headline or half of the answers now say something else (softer wording or a corrected figure doesn't count), have the new case attacked once more. Then write the page from `case.md` alone. A sentence that isn't backed by a claim there doesn't go on the page. If you find something new while writing, put it into the case first.

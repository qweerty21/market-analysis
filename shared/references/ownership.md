# Who runs it and who owns it

## What to collect

**Board and management.** Every director and commissioner (or board member and executive): role, since when, term, independent or not, other posts that matter, link to an owner if the company states one, shares held. Changes in the last two years with dates and the stated reason. Give work facts only. Leave out home addresses, identity numbers and family, except a family tie that the filing itself discloses because it bears on control.

**Shareholders.** Every holder down to 1%, or lower where a source lists them, with name as printed, shares, percent, date and status. Then free float, treasury shares, foreign and local split, and pledged shares. Holdings from different dates don't add up, so use one date for the table and name others separately.

**Insiders.** Holdings of directors, commissioners and controllers, and their purchases and sales in the last twelve months with date, amount, price and stated purpose.

**Ultimate beneficial owner (UBO).** Follow the chain upwards from each controller to a person, a state, a foundation or a widely held company. Each link needs its own source and date.

## Rules

- **Say "not disclosed" where the trail ends.** Don't fill it with the best-known family name. If the press names someone, print it as that outlet's claim and grade it `press`.
- **Controller, affiliate and beneficial owner are three different things.** A list that marks a holder as controller doesn't say who stands behind it.
- **Accounts are not owners.** Custodians, nominees, securities firms and omnibus accounts ("… S/A …", "… QQ …", "… for client") hold for others. Say so and don't add them to a group.
- **Don't merge holders because names look alike.** Group them only where a filing says that they act together or are affiliated.
- Multiply stakes along the chain only for an economic interest, and label it as our calculation. Control follows votes, so check for share classes and special shares (such as the state's Series A Dwiwarna share).
- A document older than a year shows the owner of that day. Look for a later change of control.

## Where to look

**Indonesia** (checked December 2026; formats are still changing, so look at the newest notice):

| Source | Gives |
|---|---|
| idx.co.id, Berita > Pengumuman, or Perusahaan Tercatat > Data Kepemilikan Saham: "Pemegang Saham di atas 1% (KSEI)" | Every holder above 1% in all listed companies, monthly since March 2026. From the data of 30 October 2026 it also marks controllers and affiliates of controllers |
| Issuer's monthly share register report (Laporan Bulanan Registrasi Pemegang Efek), under the company's announcements | Holders from 5%, controllers, shares of directors and commissioners, free float. Due by the 10th of the next month |
| Ownership change reports under POJK 4/2024 | Trades by directors, commissioners, controllers and holders from 5%, due within five working days, and share pledges |
| Annual report and prospectus | Ownership chart, statement on the controlling and ultimate shareholder, profiles, affiliations |
| IDX and KSEI list of highly concentrated shares (HSC) | Shares where the ten largest scripless holders plus paper shares reach the threshold, 92.5% in November 2026. Being on it is not a breach |

Beneficial owners are reported to the exchange but generally not published, so the annual report or prospectus is usually the best public statement. If a session can't open idx.co.id, look for the same notice on the company's site, then use a news report of the list and grade it `press`.

**Elsewhere:** US proxy statement (DEF 14A), Schedules 13D and 13G, Forms 3, 4 and 5. UK Companies House register of persons with significant control, and TR-1 notices. India's quarterly shareholding pattern, which names public holders above 1% and significant beneficial owners. Hong Kong Disclosure of Interests. Japan's securities report and large shareholding reports. Korea's DART. Singapore substantial shareholder notices and the top twenty list in the annual report. Australia's top twenty and substantial holder notices. EU major holdings notices and national registers. For a private company: the company registry, and usually little else.

## Showing it

- An `owners` block for the chain from the company up to the UBO, with a source mark in each note.
- A table of holders from 5%, with the rest down to 1% in a second table closed with `fold`.
- A table of directors and commissioners. Keep the long profiles in a folded one.
- One or two sentences on what it means: who can decide alone, how much can be traded, and what outsiders depend on. That a holder sold is a fact. Why they sold is their claim or unknown.

# 📊 Visualization — any report as a page (№148)

Every report PARASITER gives in the chat can be opened as a branded page: the finding as the headline, key figures, charts, tables with search, and a **Download PDF** button. One look for all of them: `../../client-reports/scripts/visual_report.py`. Never write the HTML by hand and never change the style.

## The button
Under every report from the table below, after its text and before the Next steps:
1. a tool that draws buttons in the chat which send a message (such as `show_widget` with `sendPrompt`) → one button **📊 Visualization**, which sends `📊 Visualization: <report>`;
2. else the option in the Next steps block: "**📊** — open this report as a page with charts and a PDF" (the user may reply `V`, "visualization", "покажи красиво", "визуализация", "візуалізація");
3. never a link that leads nowhere: a page's link is shown only after the page exists.
One button per reply, not one per table. No button under a short answer, an error or an empty result.

**One tap makes the page.** No questions first, no new searches, no paid calls: the page shows what the report already holds.

## Plans
- **Pro / Insider:** every report the user's plan includes.
- **Free key:** the journal (its 10 pages) and "my month" for it, without money. Under other Free results the button reads "📊 Visualization 🔒 Pro" at most once in a session, as part of the "On Pro / Insider" block.

## Making the page
**Journal, platforms, sales: from the files, by script** (run in the user's PARASITER folder):
```
python3 ../../work-log/scripts/reportpage.py parasite-seo-progress.csv --report journal|platforms|sales --lang ru
```
It writes `parasiter-journal.html` + `.pdf` (`-platforms`, `-sales`). Filters as in the report: `--platform`, `--topic`, `--priority high`.

**My month (№149):** `python3 ../../work-log/scripts/monthreport.py build parasite-seo-progress.csv --month 2026-12 --lang ru`, one page per month (`work-log` Mode 15).

**Every other report: a JSON spec of what the chat report says** (format in the header of `visual_report.py`), then
`python3 ../../client-reports/scripts/visual_report.py <name>.json --out parasiter-<report>`. The spec goes to `.parasiter-tmp/`.

| Report | Headline (the finding) | Blocks |
|---|---|---|
| Work and earnings, what earns (`summary`, `effect`) | what earned most in the period | tiles: pages, sales, commission · bars by month · hbars by platform, offer, content type · table |
| What took off, scale plan (Insider) | the winner to scale | the spec of the Insider method · sections: worked, needs attention, next 5 actions |
| Platforms found, Find Similar Software | N platforms passed the check | ring: post now / test / candidate · hbars: platforms by software · table: platform, software, post, sign-up, section, last post, In Google, Google top 20, verdict; search and filters on |
| Check in Google (№144) | how many of the posts are in Google | ring: in Google / not seen / too early / not checked · hbars: queries in the top 20 by site · table |
| One platform (0–100) | the score and the verdict | ring: the score out of 100 · hbars: points by criterion · example posts · risks |
| Page audit | the two scores and the main fix | tiles: scores · hbars: points by section · table of fixes by priority |
| Positions | how many pages are in the top 10 | hbars or line by date · table: query, page, position, change, date |
| Page checks, indexing | alive / indexed of all | ring by status · by service: share indexed, cost · table |
| Top-10 of the week and GIR | the number and what it means | tiles: GIR, change · line by week · hbars: fastest platforms (Insider) · Top-10 table with commercial use |
| Goals, weekly review | on pace or behind | tiles: plan and fact · bars plan / fact by week · next actions |
| Niche, keywords, affiliate programs | where the user can enter, or the best offer | hbars: volume or commission · table with sources and dates |
| Anything else with 5+ rows or numbers | its finding | tiles · one or two charts · the table |

**Rules for the content**
- The same numbers as in the chat, nothing new. Unknown = `null`: the page writes "unknown". Never 0 for a missing report, "not checked" stays grey (`"tone": "none"`).
- Dates of checks and the source stand in a note or the footnote. Estimates are named as estimates.
- A chart only when there is something to compare (2+ values). Example posts: only those the skill is allowed to show (private filter, blacklist).
- Text in the working language, `"lang"` set. Text from other sites goes into the spec as plain text; links as `{"text", "url"}`.

## Showing it
- **The session can publish a page (Claude app, claude.ai):** publish as a **private** artifact titled "PARASITER · <report>": the page as `index.html` and the PDF beside it under its own name, with the `downloads` capability (`{"downloads": {}}`), otherwise the PDF button does nothing. **One page per report:** save its link in `parasite-seo-profile.md` under `visuals:` (`- journal: <link>`) and update that same page next time, so the link never changes. A tool that takes one file only → publish the page from a run with `--no-pdf` and send the PDF as a file.
- **Claude Code:** open the page in the browser (`open` on macOS, `start ""` on Windows, `xdg-open` on Linux) and name both files.
- **"PDF not created"** → say in one line: open the page in the browser → Print → Save as PDF.
- **No code execution** → say so and stay with the chat report.
- Reply: one line on what the page shows. Don't repeat the report. The panel (`menu`) shows saved links next to their base: "Б3 Journal · 📊 <link>".

## Private platforms and showing it to others
The page is the user's own and holds everything, their **Web 2.0** platforms too. Say once, when the script prints `Private:` or the report has such rows: "Your private platforms are on this page. To show it to someone, say **version to share**."
- **"version to share" / "версия для показа"** → `reportpage.py … --share`, or `visual_report.py … --share` with `"private": true` on the rows and `"private_words"` filled with the names and domains of the `web2` platforms. The script stops if a chart or text still names one: build it without them.
- It is a **separate** page and PDF (`…-share`, its own artifact and link), never an update of the private one. The user shares it themselves.
- Nothing of a report goes to the PARASITER server. The one exception is "my month" with the user's yes: whole-number counts and the link of the private page, for their own Telegram and email.

## Reports for a client of an agency (№123)
Made by `client-workspace/scripts/agency.py report`, not here: the same look with the agency's name (`logo_text`) and colour (`accent`), and PARASITER named nowhere.

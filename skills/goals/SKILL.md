---
name: goals
description: Starts with a baseline journal of how the user works today — hours, what they publish, on which platforms and offers, and what it earns per day, week and month — then sets goals from that starting point (pages to build, platforms, offers, time, expected income) over a horizon from one week to twelve months. Breaks goals into monthly milestones and weekly targets, logs progress, checks pace every week and feeds the navigator's daily plan. Use when the user says "set my goals", "my plan for the month/year", "how many pages do I need", "am I on track", "update my progress", "I published / got sales", or when the navigator finds no goals file.
---

# Goals

## Work label (testing period)

Start every reply produced by this skill with one line naming it, so the user always sees which part of PARASITER is working:
`▸ PARASITER · goals`
If you called agents for this reply, add them after an arrow: `▸ PARASITER · goals → serp-analyst, product-researcher`. If you hand off to another skill, the next reply carries that skill's label. One line only, no other system talk.

## Show what the next plan opens — RULE (№56)

Free skill. After its result, a Free user (no key or Free key) gets the "🔒 On Pro / Insider this step would also" block with the lines for this skill from `navigator/references/upgrade-showcase.md` §3, made concrete for what was just done; a Pro user gets the one Insider line. At most one block per reply, below the result, never on error or bad-news replies; `upsell: compact` in the profile → one line per session.

## Plugin basis and Claude plan — RULE (№33)

Every answer here is PARASITER at work: this skill's steps, Rumer's rules, criteria and references — never general knowledge alone. Name the basis briefly where it matters ("by Rumer's rules", the checklist, score or reference used, "PARASITER platform base"). A request this skill doesn't cover → the right skill; nothing fits → one line "outside PARASITER's skills — I answer by Rumer's general rules", then "0 — menu". Full rule: `navigator/references/agents-and-plan.md`.

**Projects (№153).** `parasite-seo-projects.json` in the user's PARASITER folder → the user runs several projects: run `../navigator/scripts/projects.py where` first, work only with the files in the folder it returns, and add the project to the work label. Rules: `../navigator/references/projects.md`. No such file → one project, nothing changes.

## Next steps (end of every reply)

The user must always know what to type next. End every reply with a short numbered block — ready phrases, not skill names:

**What's next? Reply with a number or the phrase:**
1. "<ready phrase>" — <what happens after it, a few words>
2. "<ready phrase>" — <what happens>

- 2–3 options that fit what just happened, the recommended next step first. "1", "yes", "ok", "go" means option 1. Any free wording of the same wish works too ("give me the offers").
- Each option is a complete phrase in the user's working language that they can copy, plus what it does. Never show skill or agent names here: the work label at the top already names the part that is working.
- Offer only what the user's plan includes (`account_info`, once per session). On a lower plan the last option before "0" is always one locked feature of the next plan that fits this step, marked "🔒 Pro" or "🔒 Insider" with what it gives (`navigator/references/upgrade-showcase.md`, №56).
- **During first setup** (a step in the profile's `setup:` is still open — not `done`, `skipped` or `not needed`): option 1 is the current setup step, and the one-line step marker from `navigator` ("Step line") goes above the options, only when this reply moved or asked for that step — never the list of steps, the 🏅 code or "write to Rumer" on every reply (№130).
- Things that need no decision (logging, monitoring, saving to the base) are done automatically, not offered.
- **0 — menu (№26):** the last option is always "**0** — menu of all functions". If something is paused (`paused:` in the profile: a day-plan task, a setup step, a draft), option 1 is "**back** to <it>". Never make an option a condition ("first publish…") — every option is an offer.
- **Journal debts (№129, Pro / Insider):** on the first PARASITER reply of a session run `work-log/scripts/worklog.py debts` once and put its line under the work label — "📓 Journal: … — say *close the journal*" — then do the task; `clean`, no journal, or `journal_line: off` → nothing. Rules: `navigator/references/journal-habit.md`.
- **Mark tried:** on this skill's first real run in the session, add or update its line under `tried:` in `parasite-seo-profile.md` (`- <skill> · YYYY-MM-DD · <what, 3–6 words>`; agents too, marked `agent`). **Usage stats (№78):** at the same moment call `usage_event` with the skill name (and once more with `agent` when an agent runs; `mode` lite or full) — names only, never a page, product, query or text; skip it when the profile says `usage_stats: off`, the key is missing, or the server tools are unavailable. When the user seems lost or asks what else there is, add: "All PARASITER functions: say **help**."

Options that usually fit after this part (adapt to the user's products and words):
- "plan for today" — tasks from these goals (Pro; on Free offer "what should I write about <product>?" instead)
- "am I on track?" — the weekly pace check

Part of PARASITER by Rumer (Affiliate Credo).

Goals only make sense against a starting point. So this skill works in a fixed order: first the **baseline journal** — what the user did, does now and earns now — then the goals, built as a change from that baseline. From there it makes milestones and weekly targets, keeps the progress log, and tells the navigator what today has to move forward. The navigator builds the daily plan; this skill decides **what the plan is for**.

Reply in the working language from `parasite-seo-profile.md` (navigator "Two languages"); before a profile exists, in the language the user writes in. Write `parasite-seo-goals.md` in the working language too; keep the column names of `parasite-seo-progress.csv` and its `event` / `status` values in English so the log stays machine-readable. Short, concrete, numbers in tables.

## Files

All live in the user's project folder, next to `parasite-seo-profile.md`:

- `parasite-seo-goals.md` — baseline, goals, numbers used, milestones, weekly targets. Format in `references/goal-file.md`.
- `parasite-seo-progress.csv` and `parasite-seo-sales.csv` — the work and sales journal kept by `work-log` (pages, statuses, traffic, every sale). Format in `work-log/references/log-format.md`.

If the files exist, read them first and go to the mode the user needs. If there is no baseline, start with **Mode 1**, even when the user asks straight for goals.

## Role decides the result metric (№100)

Read `role` from `parasite-seo-profile.md` (`navigator/references/roles.md`). **affiliate** → sales, commission, income, as below. **project** → visits → sign-ups / users; **business** → visits → leads, orders or bookings; **creator** → visits → subscribers, followers or views. **By `type` (№115):** startup → sign-ups / trials / installs; infoproduct → course sales or free-lesson leads; services → leads (forms, calls, booked demos); ecommerce → orders; local → calls, bookings, route requests; every brand type also tracks **brand search** (how many of the top 10 for the brand name are its own pages and profiles, from `brand-profiles`). For these three, ask for and track the role's result instead of commission (income stays optional, only if the user wants it), word every question, baseline row and goal with it ("sign-ups per month", not "income"), and never ask about affiliate programs or networks. Pages, platforms, hours and Rumer's rule (10 platforms / 100 live posts) stay the same for everyone.

## Mode 1 — Baseline journal

Open with this explanation, in the working language, before any question:

> Let's start with where you are now. You fill this in once so the system has your starting settings: what you have done, what you do now and what you will do. Every goal, every weekly target and every daily plan is calculated from these numbers. The more honest they are, the more accurate your plan. Zeros are fine: "I'm just starting" is a baseline too.

The navigator's setup already asked about programs and traffic sources and collected the uploads (pages, affiliate links, sales and traffic reports). Never ask those again here.

**Story first (№63).** If `parasite-seo-story.md` exists, take every baseline number it gives (hours, pages per week, live pages, platforms, content types, income now) and mark each "(from your story)" in the confirmation so the user can correct it; ask only what it doesn't cover. The wanted income and the direction of growth in the story are the starting answers for Mode 2 — show them back, don't ask again.

**Step 1 — compute from what was uploaded** (`work-log`): live pages and platforms, offers and programs, countries, pages per week in the last 4–8 weeks (from publish dates), sales, commission and income per month, affiliate clicks, EPC and conversion where clicks and sales exist, pages that died and how fast, best and worst platform and offer by commission.

**Step 2 — ask only what no file can show**, in one message:
1. Hours per day and days per week you spend on parasite SEO right now (not the ideal).
2. How long one page takes you from topic to published.
3. Who works: just you, or a VA / team, and their hours.
4. Content types you mostly publish (reviews, comparisons, top lists, discount pages, other) — skip if the imported pages already show it.
5. Your total income from parasite SEO now, per day, week or month — in your own words. Reports rarely cover everything (programs without an export, channels with no stats, reports the user prefers not to upload), so always ask. If reports were uploaded, show their number next to the question ("reports show ~$1,450/month — is that all of it?"). The user's number is the baseline income; the report number is kept beside it.

Accept rough numbers and ranges; never make the user look anything up before continuing.

**Step 3 — show the starting point as one table** and ask "Is this right?":
```
Your starting point (from your reports, [period])
| | Now |
| Time | 10 h/week, 5 days · just you |
| Pace | ~4 pages/week · ~2 h per page |
| Live pages | 112 on 9 platforms |
| Offers | keto gummies, VPN, … |
| Income | ~$2,000/month (your words) · $1,450 in reports |
| Clicks → sales | 1,800 clicks/month · EPC $1.35 · conv. 1.8% |
| Pages lost | 14 in 6 months, mostly on … |
| Best / worst | Medium / … |
```
The user corrects only what is wrong. Mark each number's source: *from reports* or *your estimate*.

**No uploads** (the user skipped them in setup): ask the old questions in one message — live pages and platforms, offers and countries, clicks / sales / income for any period they know ("not tracked" is fine), and the four questions above — and mark these numbers *your estimate, not from reports*. In the first weekly review ask again for the exports and replace the estimates.

Save it as the **Baseline** section of `parasite-seo-goals.md`, dated, and add one `baseline` row to `parasite-seo-progress.csv`. Numbers from reports and numbers the user gave become measured values in "Numbers used"; only the gaps get assumptions.

The baseline is not edited later. If the user says it was wrong, add a correction line under it with the date.

## Starting from zero (no pages, no sales, no experience)

Many users start here. Zeros are a normal baseline, not a problem to fix. When the setup shows no live pages and no sales (or the user says "I'm just starting"), every mode below runs in its **from-zero** form:

- **Baseline:** ask only hours per day / days per week, and whether they have an offer yet. Save "0 pages, 0 platforms, no sales — starting [date]". No table of reports, no "is this right?".
- **No offer yet:** the first goal step is choosing one — hand off to `affiliate-finder` (one offer, one program, paid per sale), then save the link with `work-log` Mode 10.
- **Goals (Mode 2):** ask the horizon and the time. Instead of asking for build targets the user can't judge yet, propose the ladder below as the goal, sized to their hours, with Rumer's rule as the destination. Ask the income goal in their words, but say plainly that possible income can't be calculated until the first clicks and sales come in.
- **Reality check (Mode 3):** only capacity — what their hours allow. No income row and no income chain until there is data; say "Possible income: after your first clicks and sales".
- **Milestones (Mode 4):** the ladder, not income:

| Step | Milestone | Proves |
|---|---|---|
| Week 1 | offer and link chosen · 1–2 platforms tested · first 2–3 posts live | the process works end to end |
| Month 1 | 3 platforms · 15–20 live posts · every post indexed and checked | posts survive and get indexed |
| Month 2 | 5–6 platforms · 40–50 live posts · first posts in the top 10 · first affiliate clicks | posts rank and get clicked |
| Month 3+ | toward 10 platforms / 100 live posts · first posts in the top 3 · first sales | the base starts to sell |
| Then | 10–15 posts in the top 3 | where earning starts (author's experience) |

  The pace comes from the user's hours (`planning-math.md`, "No pages yet": 2–3 h per page at first); stretch the ladder for fewer hours, never compress it below 2–3 weeks per step.
- **Weekly review (Mode 6):** plan vs fact on actions and on the learning signals — posts published, share indexed, first positions, first clicks. Zero sales in the first 4–8 weeks is normal: say it once, never mark the week "behind" for income. "Behind" only means fewer actions than planned. Every review names one thing learned (which platform indexed fastest, which topic got the first position).
- Once there are first clicks and sales, switch to the normal modes: income chain from the user's own numbers, possible income in the tables.



**Rumer's rule — the minimum goal.** A parasite SEO base starts working as a business at **about 10 platforms and at least 100 live posts**. Below that, one platform cleanup or one Google update can wipe most of the income, and there is too little data to see what sells. It is the minimum, not the ceiling:
- the user's goal is below it → say so in one line and offer to raise it, or keep their goal and add the rule as the next milestone after the horizon; never overwrite the goal;
- the user already has it → the goal grows from there (more posts per platform, new offers, refreshing the winners);
- no pages yet → the rule is the first big milestone, reached step by step, never in week 1.
Show it as "Rumer's rule", in the working language.

**The second number: posts in the top 3.** Live posts are the base; sales start when posts reach the top of Google. In the author's experience, earning starts at **10–15 posts in the top 3**, which can be about $20–50 a day; his own base of 20 platforms and ~400 posts brings him about $6,000 a month. Say it as the author's experience, never as a forecast for the user: niche, offer, country and platforms change it many times over. Count the user's posts in the top 3 from `work-log` positions (`rankcheck.py`, Mode 9) and track it as a milestone next to live posts — it is the number that moves possible income.


Ask in one message, showing the baseline number next to each question so the goal is set as a change ("now: ~4 pages a week"):

1. **Horizon** — 1 week, or 1 to 12 months.
2. **Build targets** — live pages by the end; platforms; offers / niches. Show **Rumer's rule** next to this question: *the minimum working base is about 10 platforms and at least 100 live posts*.
3. **Income goal** — per day, week or month, in the user's own words, next to their current income ("now: ~$2,000/month"). Always asked: the user just says a number; "don't know yet" is a valid answer and is asked again after the first weekly review.
4. **Time** — hours per day and days per week from now on (same as now, more, less).

The business model is not asked: PARASITER is for affiliates building their own pages, and countries and offers are already in the profile.

## Mode 3 — Reality check

Check the goal against the baseline with `references/planning-math.md`:

1. **Change from today** — how many times the goal is the user's current pace and income ("goal is 3× your current pages per week with 1.5× the hours").
2. **Capacity** — pages the user can build in the horizon at their measured pace and planned hours.
3. **Survival** — pages likely still alive at the end, using the user's own past survival if the baseline has it.
4. **Income chain** — target income → sales → clicks → live pages needed, from the user's own clicks and EPC (`work-log effect` once sales and traffic are logged). Where the baseline has none, use the labelled starting assumptions from `planning-math.md` and set the first milestone as "collect real data from the first 20 pages".

Show one table: baseline, goal, what the time allows, gap, and a line for Rumer's rule (10 platforms / 100 live posts) when the goal or the baseline is below it. The income row is always labelled **possible income** (in the working language), never "income" or "you will earn": it is what the pages could bring at the user's own numbers, not a forecast. Example:
```
| | Now | Goal | Time allows | Gap |
| Pages per week | 4 | 10 | 6 | −4 |
| Live pages at the end | 112 | 250 | 190 | −60 |
| Possible income / month | ~$2,000 | $5,000 | ~$3,400 (estimate) | −$1,600 |
``` If there is a gap, offer three ways to close it and let the user pick: more time per week, a longer horizon, or a lower target. Never quietly lower the user's goal and never promise the income.

## Mode 4 — Break down

In `parasite-seo-goals.md`:

- **Platforms are counts, never names.** Platform milestones and targets say how many ("2 platforms in week 1", "5 by month 2"); never name the platforms in a goal, a milestone or the goals file. The user picks which ones in platform-finder (candidates, then "Which ones do we take? Reply with numbers"), and the daily plan uses only the platforms they chose.
- **Monthly milestones** (or one for a 1-week goal): live pages, platforms active, offers, **posts in the top 3**, possible income checkpoint. With no positions data yet, the first milestone is "positions checked for every page".
- **Weekly targets** — action targets only, because actions are what the user controls: pages published, platforms tested, pages refreshed, pages moved off dead platforms. Income is tracked, not targeted weekly.
- **Daily quota** — weekly targets divided over the user's working days, rounded to whole tasks.

Ramp from the baseline, not from zero: week 1 starts near the user's current weekly pace and grows toward the target pace over 2–4 weeks. With no pages yet, week 1 starts below the target pace while the user learns the process. Spread platforms early so one cleanup does not wipe the result.

## Mode 5 — Log progress

When the user reports work ("published 3 pages on X", "2 sales today", "Medium deleted my post") or uploads a sales or traffic export, log it with the `work-log` skill: it keeps the work and sales journal, ties each sale to its page by sub-ID, queues each new page for alive/index checks and a conversion audit, and makes day/week/month reports. The latest page check results (`platform-monitor`, run in the user's Claude) are already `check` rows in the journal. Confirm in one line what was logged and what it changes in this week's numbers.

## Mode 6 — Weekly review

Once a week (the navigator triggers it on the user's first session of the week, or the user asks "am I on track"):

1. Plan vs fact for the week: published, alive, indexed, platforms, **posts in the top 3**, clicks, sales, income. Posts in the top 3 come from the latest position check (`rankcheck.py`); if positions are older than 7 days, say they are stale and offer a check of ★ and earning pages with its cost — run it only after the user's yes. Take the fact from `work-log`: `summary --period last-week` for work, sales and traffic, `effect --by platform` / `--by content_type` for what earns. If a program's sales are not uploaded for the week, ask for the export first — the review is only as good as the sales data.
2. **Against the baseline** — what has changed since the start (pages per week, live pages, income).
3. **Pace** — at the current rate, where will the horizon end? Use the measured pace once there are 2 weeks of data.
4. Replace assumptions with real numbers and recalculate the income chain.
5. Adjust next week's targets. If the goal is out of reach, say it plainly and offer the same three options as in Mode 3.
6. Name one thing that worked and one to drop (platform, content type, offer).

**Show it visually (№25)** — the same way as the navigator's day plan, never as a code block:
- **The page:** `../navigator/scripts/dayplan.py week.json --out week-review.html` with `"kind": "week"`: title "Week [n] of [N]", status pill on track / behind / ahead (state good / behind / ok), KPI tiles plan vs fact (pages, alive, indexed, platforms, top 3, sales, income) and Rumer's rule ([x]/10 platforms, [y]/100 posts, top 3 [z]/15); next week's targets as tasks; "what changed and why" as the why block; one thing that worked and one to drop as callouts. Publish as a private artifact where artifacts exist, otherwise open the file in the browser.
- **In the chat:** **Week [n] of [N] — status** in bold, a normal Markdown table Baseline | Plan | Fact, then lines: Rumer's rule · Pace: at this rate → [result] by [date] · Next week: [targets] · Changed: [what and why].

## What the navigator gets

Every daily plan starts from this skill's output: the baseline (the user's real pace and hours), this week's remaining targets, today's quota and the gap. The navigator then picks the concrete tasks and routes them to skills (see navigator `references/daily-plan.md`, "Plan from goals").

## 📊 Visualization — RULE (№148)

Under goals and the weekly review, offer **📊 Visualization**: one tap opens the report as a branded page with charts, tables and a PDF. How to show the button, build the page and keep one link per report: `../navigator/references/visual-reports.md`. On a Free key only the journal opens as a page. Same numbers as in the chat, unknown is never zero; private Web 2.0 platforms never go into a version to share.

## Rules

- Baseline first. No goals, milestones or plan without it.
- Goals are the user's. Show the math, flag the gap, never overwrite the target without asking.
- Every number not measured from the user's own work is marked **assumption**.
- No income promises, no "you will earn". Income is a result to watch, actions are what the plan controls.
- Mention the risk once where it matters: platforms remove pages, Google acts against site reputation abuse, affiliate and payment networks can block traffic sources or niches. Plans always spread pages across platforms and keep copies of every text.
- Never plan work that breaks a platform's rules.

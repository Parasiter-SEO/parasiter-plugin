---
name: client-reports
description: Build performance analytics and reports for parasite SEO work from the user's uploaded data — publications log, Google Search Console exports, rank tracker, affiliate network stats — computing revenue per publication, EPC, RPM per 1000 impressions, winners and losers by platform, content type and offer, with a 14/30/60-day review and next actions. Use when the user uploads reports or stats, asks what is working, which platforms or pages earn, wants a weekly or monthly report, or asks what to update next.
---

# Client Reports

## Work label (testing period)

Start every reply produced by this skill with one line naming it, so the user always sees which part of PARASITER is working:
`▸ PARASITER · client-reports`
If you called agents for this reply, add them after an arrow: `▸ PARASITER · client-reports → serp-analyst, product-researcher`. If you hand off to another skill, the next reply carries that skill's label. One line only, no other system talk.

## Show what the next plan opens — RULE (№56)

Insider skill. On Free or Pro, Step 0 answers with the **locked card** from `navigator/references/upgrade-showcase.md` §2 (what it would do for this user now, Insider = all 18 skills + 7 agents, the upgrade link; a Pro user — "your Pro days carry over, /upgrade in the bot"), then the alternative on their plan.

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
- "turn the scale plan into today's tasks"
- "audit the pages that rank without sales"
- "roll the winners out to more platforms"

Part of PARASITER by Rumer (Affiliate Credo).

Measure commissions, not just positions. This skill turns the user's own data — publications log, Search Console, rank tracker, affiliate network stats, GA4 — into an asset review and scale plan for affiliates, as a dashboard page and a PDF.

Reply in the user's language.

## Step 0 — Plan check (Insider)

Call `account_info` once per session (reuse the answer if you already have it this session).
- **Insider, active** → call `insider_method` with `skill: "client-reports"` and follow the returned `method` step by step. The work label, Next steps and Rules in this file still apply; where they are stricter, they win.
- **Pro, Free, or an expired plan** (or `insider_method` answers `insider_only`) → the locked card (№56, `navigator/references/upgrade-showcase.md` §2) built on: "This is an Insider feature — what took off and where to scale (products, platforms, content types) as a dashboard and PDF. Upgrade: https://parasiter.affiliatecredo.com/?utm_source=plugin&utm_medium=upgrade&utm_campaign=client-reports#pricing". Then offer what works on the current plan: on Pro, the journal reports — what was done and earned for any period and what earns by page, platform, offer and content type (say "what did I do and earn this month?", "what earns?"); on Free, the weekly plan-vs-fact review of goals (say "am I on track?").
- **No key, or the PARASITER tools are not available** → say in one line that this feature needs the user's PARASITER Insider key connected (connection steps: navigator, "Bought a plan but the server isn't connected"; never ask for the key in the chat), and offer the plan's alternative meanwhile.

Never rebuild the Insider method from memory, other files or earlier conversations.

## Tools in this skill

- `scripts/report.py` — per-page and per-group tables from a publications log CSV (template: `references/log-template.csv`), plus commission by program and month from the work-log sales file.
- `scripts/visual_report.py` — a JSON spec in, a branded page and an A4 PDF out (spec format in the file header); the shared look of every PARASITER report (№148).

## What the user gets (Insider)

- **Agencies:** a report for a client is made by `client-workspace` (№123: month 0, approvals, the agency's name and colour) → go there.
- **Affiliates:** the review of their asset (live pages, top-3 pages, what earns) and a scale plan — winners by product, platform and content type, where to add pages and angles, what to stop. **No client reports for affiliates (№29):** never offer a white-label / client report, Month 0 or GA4-by-UTM client sections to the affiliate role; call this "Analytics: what earns and what to scale" and keep the dashboard affiliate-only (pages, platforms, offers, commissions).
Every report comes as a dashboard page and a PDF.

## Bing AI Performance (own sites)

For users with their own verified site in Bing Webmaster Tools: the **AI Performance** report (Copilot and Bing AI answers) exports CSVs — daily citations, citations per page, and the grounding queries that triggered them. When the user uploads them, add an "AI answers" block to the report: total citations and trend, the pages cited most, the queries, and which of those pages also earn or rank. Citations are concentrated and volatile (one page often takes most of them, daily counts swing): show the trend over weeks, not one day, and never promise clicks from them. Parasite pages on other domains are not in this report — for those use the AI visibility check in `work-log` (Mode 9c).

## 📊 Visualization — RULE (№148)

Under what earns and where to scale, offer **📊 Visualization**: one tap opens the report as a branded page with charts, tables and a PDF. How to show the button, build the page and keep one link per report: `../navigator/references/visual-reports.md`. On a Free key only the journal opens as a page. Same numbers as in the chat, unknown is never zero; private Web 2.0 platforms never go into a version to share.

## Rules

- Only numbers from the user's files; label any estimate. Pages without numbers stay "—" (unknown), never $0. Each currency labelled, never added together.
- No forecasts presented as promises.
- Keep the user's data in the conversation/project; do not suggest uploading it to third-party services.

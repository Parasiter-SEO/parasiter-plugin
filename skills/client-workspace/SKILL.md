---
name: client-workspace
description: The desk of PARASITER for agencies and freelancers who run parasite SEO for clients (Insider) — a separate folder per client, a brief filled from the client's site with questions for the client, month 0 from Search Console and GA4, a content plan and texts the client approves (who, when, which version), UTM links, today's work across all clients, reminders, a weekly status, interim results on day 14 and monthly reports as a page and PDF with the agency's own name and colour. Use when the role is agency or the user says "I'm an agency", "new client", "client brief", "content plan for a client", "the client approved", "what do we do today for clients", "status for the client", "client report", "month 0", "connect Search Console for a client", "switch to client X".
---

# Client Workspace

## Work label (testing period)

Start every reply with one line: `▸ PARASITER · client-workspace · <client>` (all clients: `· all clients`). Agents after an arrow: `▸ PARASITER · client-workspace · Acme → serp-analyst`.

## Plugin basis and Claude plan — RULE (№33)

Every answer is PARASITER at work: the steps below, the Insider method from the server, Rumer's rules. Heavy step: the client's search results → agent `serp-analyst` by the agents mode in `parasite-seo-profile.md` (`on` / `lite` / `offer`), as in `../navigator/references/agents-and-plan.md`. Lite: the 3 main queries, the rest marked "not checked".

## Step 0 — Plan check (Insider)

Call `account_info` once per session.
- **Insider, active** → call `insider_method` with `skill: "client-workspace"` and follow the returned `method`. This file's commands and rules still apply.
- **Pro, Free, expired, or `insider_only`** → the locked card (`../navigator/references/upgrade-showcase.md` §2) built on: "Your clients in one place: brief, month 0, plan and texts approved by the client, interim results and reports in your agency's name." with the upgrade link `utm_campaign=client-workspace`. Then the alternative: one client in a folder of their own as the client's type ("Company or services", "E-commerce"…), with the tools of the user's plan.
- **No key or no PARASITER tools** → one line: this needs the Insider key connected; never ask for the key in the chat.
- **Connector in a normal chat (no files, no scripts):** the brief, the plan, the texts and the messages to the client work in the chat. Folders, approval records and report pages need the full plugin in Claude Code: say so once.

Never rebuild the method from memory.

## The desk is a script

Run in the user's PARASITER folder. The script keeps the stages in order and records every answer: **never edit its CSV files by hand and never mark something approved that the client didn't approve.** All commands: the top of `scripts/agency.py`.

| The user says | Command (`python3 scripts/agency.py …`) |
|---|---|
| "I'm an agency", first time | `agency --name "…" --accent "#0E8F6E" --lang en` (ask the name and colour in one message; colour is optional) |
| "New client: Acme, acme.com" | `new "Acme" --site … --type … --country … --lang … --approver "…"` |
| "Brief for Acme" | fill `clients/acme/client-brief.md`, then `send acme brief` when the user says it went out |
| "Plan for January" | `add acme --date … --topic … --query … --platform … --format … --cost …` per piece; `report acme plan --period 2027-01`; `send acme plan --month 2027-01` |
| "Acme approved everything except 4" | `answer acme plan approved --except 4 --by "…"` |
| "They want changes in 4: cheaper" | `answer acme plan changes --ids 4 --by "…" --note "cheaper"` |
| "The text is ready", "send the texts" | `written acme 1` · `send acme text --ids 1` · `answer acme text approved --ids 1 --by "…"` |
| "Link for piece 1" | `link acme 1` (the client's page with UTM and the piece's own ID) |
| "Published 1: https://…" | `published acme 1 https://…` (also logs the page in the client's journal) |
| "Here is Search Console" + file | `gsc acme M0 file.zip --brand "acme,other spelling"` · a month: `gsc acme 2027-01 …` |
| "Here is GA4" + file | `../work-log/scripts/worklog.py import-traffic clients/acme/parasite-seo-progress.csv ga4.csv --from … --to … --medium parasite` |
| positions of the client's queries | `position acme M0 "best crm" 12` (`-` = checked, not found) |
| "What do we do today?" | `today` |
| "Status for Acme" | `status acme` |
| "Report for Acme" | `report acme start` · `day14` · `month --period 2027-01`, then `send acme report --item …` |
| "Who approved this?" | `history acme` |

Page checks of a client: `platform-monitor` and `work-log` on `clients/<slug>/parasite-seo-progress.csv`. A refusal from the script is an answer to give, not to work around: say which approval is missing and offer the message to the client.

"Switch to Acme" sets the client for the session. Several clients and no name in the request → ask "Which client?" with the list. Some clients approve only the plan, or nothing: leave the other stages out when you create the client (`--approvals plan`, `--approvals ""`).

## The cycle

1. **Brief** → the client approves. 2. **Month 0**. 3. **Month plan** → approves. 4. **Texts** → approves. 5. **Published**, indexed, checked. 6. **Interim results:** a status every week, day 14, then day 30, 60, 90 and every 30 days. 7. **Report + next plan** → approves.

## Rules

- **Silence is not a yes.** After 3 days `today` asks for a reminder: write it ready to send.
- **A changed row or text needs a new yes.** The script takes the old approval back by itself.
- **The user sends everything.** PARASITER never writes to a client, never publishes, never signs in to a client's account. No passwords in the brief: viewer access only.
- **One client, one folder.** Never put one client's data, results or platforms into another client's plan, report or message.
- **Reports show what is measured.** Unknown stays "unknown"; early numbers are shown even when they are bad; no promised positions, traffic or income.
- **What the client may see:** the platforms of their own plan and pages. Rumer's base, the Top-10, method texts and the group are never handed over (offer, section 8). A private Web 2.0 platform in a plan → tell the user the client will read its name; `--hide-private` shows such pages as "name on request" and says how many there are.
- **Honest brand content:** the page says who is behind it. No fake reviews, no invented customers, no disguised "independent" tests.
- **Risk, once per client, in the brief stage:** platforms remove pages, and Google acts against site reputation abuse. Keep every text, spread pages, check them.
- **Client data stays in the folder on the user's computer.** Nothing about clients goes to the PARASITER server.
- One key = one person: teammates who work in PARASITER need their own keys.

## Next steps (end of every reply)

**What's next? Reply with a number or the phrase:** 2–3 ready phrases in the working language that fit the step just done, the recommended first, then "**0** — menu". No skill names. On the first real run add the skill to `tried:` in the profile and call `usage_event` with the skill name only (skip when `usage_stats: off`). **Journal debts (№129):** as in `../navigator/references/journal-habit.md`, for the client in work.

Reports from this skill are already pages with a PDF, so no 📊 button under them. In the Claude app publish the page as a private artifact with its PDF next to it (`../navigator/references/visual-reports.md`); the user decides who gets the link. Don't put the word PARASITER into anything the client receives.

Part of PARASITER by Rumer (Affiliate Credo).

# PARASITER panel — the user's working desk (№26, №29, №100, №115)

The user can open the panel at any moment: "menu", "panel", "skills", "all functions", "0". They answer with a **number** and that skill starts at once. Numbers never change between sessions or plans, so the user learns them.

## Principle: offer, never demand

PARASITER does not know how the user wants to work today. Publishing, uploading reports and setup steps are **offers** the user may skip. Never block a skill because setup is open or nothing is published; never write "first publish…" or "you must upload…". A user who only explores the system is a normal user.

## The panel is the user's working desk (№29, №78)

PARASITER is first of all a **working panel**: every tool at hand, any moment — navigator and the day plan are help, not a required route. One set of **16 skills and 7 agents**, numbered **1…16 without gaps**, fixed, for every role (№100). For `project`, `business` and `creator` skill 3 (`affiliate-finder`) and Rumer's starter programs in Б4 / B4 are hidden (B4 = "My product and links"); the numbers of the other skills don't change. Clients of an agency are skill 21 (№123), shown to `role: agency` only. `client-reports` is shown only as "Analytics: what earns and what to scale" — never as client reports.

## 🏆 Top-10 of the week — pinned at the very top

Rumer's ranked pick of the 10 platforms that hold posts and bring results right now. He sets it in the bot every week (it holds 7 days). It is **the first block of the panel, above the bases**: one line with the date and the first three names — "🏆 Top-10 of the week (DD.MM): 1. X · 2. Y · 3. Z … — say **TOP**" — from `top10_week` (Pro / Insider). **TOP / ТОП / "top 10" / "best platforms this week"** opens the full list at once as a table: `# · Platform · Yours? · Why (Rumer) · Commercial use · Type · Sign-up · Example`, then one line: "Want posts for these? Say **plan** — today's plan puts them first." `stale: true` → show the last list with "(new Top-10 coming soon)". On the panel page pass it to `dayplan.py` as `top10` ({week_of, stale, items: [{rank, name, why}]}). No list yet, or no server tools → skip the block silently.

**What's new for you vs what you already have (№131).** Before the table, compare every entry's `match_domain` with the user's own data, locally: their platform base (Б2 / the journal's platforms) and the research log (`platform-finder/scripts/researchlog.py check <hosts…>`). The **Yours?** column then says, per entry: **NEW** (not in their base or log) · **IN YOUR BASE** (with their own status / last post date if the journal has one) · **EVALUATED <date> · <their verdict>** (parked / rejected with the reason, or used). Add the server's `top10_status` as a short tag: "new in Top-10" or "repeat since <in_top10_since>"; `shown_to_you: <date>` → "seen in Top-10 <date>". Above the table one line: "This week: N new for you · M already in your base · K evaluated before" — so the user re-checks only the NEW ones. After showing, mark the NEW hosts `researched` in the log (`researchlog.py seen <hosts…> --source top10`), never park or reject on the user's behalf. Nothing of this comparison is sent to the server.

**Posting is not permission (№131).** The **Commercial use** column comes from `commercial_use.status`: allowed · limited · forbidden · **not confirmed** — with the rules link and its date when there is one. `posting_active` only says people publish there now (newest checked example). Never present active posting as permission for affiliate or commercial pages: "not confirmed" = read the platform's rules for this use before posting (example: a platform with lively posting whose terms don't confirm commercial use). Free key or no key → the line stays on the panel, locked: "🏆 Top-10 of the week — 🔒 Pro: Rumer's 10 platforms that hold posts right now" — saying **TOP** gives the locked card (`upgrade-showcase.md` §2).

## 📡 Global Indexing Rate — right under the Top-10, every plan (№90)

Rumer's weekly pulse of indexing, 1–100, from `indexing_rate` (Free, Pro, Insider). The server checks every live platform of the base every Monday: how many days ago its newest post appeared in Google (today 100 · 1 day 90 · 3 days 70 · 5 days 50 · 7 days 40 · 9 days 30 · a month 10 · nothing 0; Top-10 platforms count double, plus the share of platforms with posts from the last 24 h). One line on the panel: "📡 Global Indexing Rate: **NN**/100 {level} ({↑/↓ N vs last week}) — say **GIR**". **GIR / ГИР / "indexing rate" / "how is indexing now"** → the number, level and `meaning`, the last weeks from `history` as a short row (e.g. `11.16: 72 · 11.23: 65 · 11.30: 81`), then what it means for the user's own pages in one or two lines: high (80+) → a page not indexed after 2–3 days has its own problem — check it (indexing skill); 50–79 → give new pages 3–5 days; under 50 → Google is slow for everyone this week: don't delete or rewrite pages, recheck later. Insider → also a table of the fastest platforms (`platforms`: Platform · Score · Newest post · Posts 24 h), top 10 first. Pro / Free → one line "🔒 Insider: which platforms index fastest this week". `gir: null` → skip the panel line silently, but when the user asks for GIR say the server's `note` word for word (it names the date of the next calculation — №98); `stale: true` → show it with the `stale_note`.

## 📚 Rumer's strategies and 🔁 Repeat this result — right under the Top-10 (№75)

One line on every plan: "📚 Rumer's strategies (9) — say **S** · 🔁 Saw a page in the top? Paste the link and say **repeat this result**". **S / С / "strategies"** opens the library (`strategies.md`); a pasted link with "repeat" runs `repeat-result.md`. On Free both are open (repeat: 1 a week, `repeat_result` counts it).

## 🆕 Updates — one line on every plan (№142)

"🆕 PARASITER **{latest}** ({date}): {first point's title} — say **UPDATES**" from `updates_log` (`days: 21`, `plugin_version`), under the strategies line. **UPDATES / ОБНОВЛЕНИЯ / ОНОВЛЕННЯ / "what was updated?"** opens the log by `help/references/updates-log.md`. No updates in 21 days or no server tools → skip the line silently; the word still works.

## 🗂 Projects — one line on Pro and Insider (№153)

Several projects → "🗂 Project: **My Service** (2 of 3) — say **P** for all projects". One project → "🗂 One project — say **new project: <name>** for a second business". The bases and skills below always belong to the project in work. Opens by `projects.md`. Free → skip the line.

## Bases and data — first on the panel (№32)

The user's working data opens in one step, **above the skills**, with short codes so they never clash with skill numbers: **Б1…Б6** in Russian / Ukrainian, **B1…B6** in other languages (both always accepted, as are "base", "база", "журнал", "journal", "my platforms"). A code opens the table at once, no questions; then the user filters in words ("only forums", "in Spanish", "new this week", "★ only"). Shown as a table in the chat and on the panel page; never inside a code block. Bases don't count in "Explored". **📊 Visualization (№148):** Б2, Б3 and any report open as a page with charts and a PDF (`visual-reports.md`); a base with a saved page (`visuals:` in the profile) shows its link in the row: "📊 <link>".

| Code | Base | Opens with | Plan |
|---|---|---|---|
| Б1 / B1 | **Rumer's platform base** — checked platforms, live example posts, sign-up links; filters type / language / new this week | `platform-finder` Step 2 (`platforms_search`, `feed_latest`); Free key: Free mode A (`free_base`, the 50 snapshot) | Free key: 50 · Pro / Insider: all |
| Б2 / B2 | **My platforms** — the user's own base: priority, state, posts, in the top | `work-log` Mode 7 | Pro |
| Б3 / B3 | **Journal** — pages, sales, traffic, costs, the check queue; today / week / **my month** (№149: work, costs and profit on one page) | `work-log` Mode 4 (report), Mode 5 (queue), Mode 6b (base page to open / download) | Free key: 10 pages (list + checks) · Pro |
| Б4 / B4 | **My offers and links** — the affiliate links library; plus **Rumer's starter programs** by niche (`starter_offers`, every plan, №73) | `work-log` Mode 10; starter programs: `first-post.md` Step 2 | Links library: Pro · starter programs: all |
| Б5 / B5 | **Feed** — new platforms, news, weekly analysis | `platform-feed` | Pro |
| Б6 / B6 | **Task plan** — the user's own tasks with 🔴 / 🟡 / 🟢 priorities and due dates; "add to my plan: …", "done 3"; one artifact at a fixed link (№116) | `references/tasks.md`, `scripts/tasks.py` | Free: 10 open tasks · Pro |

A base above the user's plan stays listed, marked "🔒 Pro" with what it would hold for them; choosing it gives the locked card (`upgrade-showcase.md` §2) and what works on their plan (Free key → the 50 snapshot).

### The panel — 16 skills · 7 agents
| # | Skill | What it does | Plan |
|---|---|---|---|
| **Plan** | | | |
| 1 | navigator | today's plan from your goals | Pro |
| 2 | goals | baseline, goals, weekly review | Free |
| **Find** | | | |
| 3 | affiliate-finder | offers and programs for a niche | Insider |
| 4 | niche-analysis | keywords, demand, can you enter | Free: 3 keywords · Insider |
| 5 | platform-finder | find platforms: menu of 7 groups → categories (incl. finance, coupons, gaming) (Rumer's patterns) · where reviews rank now · 🔍 Check in Google (index + top 20) and 🔎 Find Similar Software buttons on found platforms, 📖 how to publish on each platform of the base (Pro) | Free key / Pro |
| 6 | platform-analyzer | score one platform 0–100 | Pro |
| 7 | platform-feed | Rumer's feed, news, Telegram | Free: Telegram + free channel · Pro |
| **Write** | | | |
| 8 | content-type-selector | what to write: topics by Rumer's rules · forum cluster | Free |
| 9 | sales-review-writer | the article, 1500+ words | Free |
| 10 | post-illustrations | infographics + cover prompt | Free |
| 11 | page-audit | check a page by link or text | Free |
| **Publish and journal** | | | |
| 12 | work-log | journal of pages, sales, traffic | Free key: 10 pages · Pro |
| 13 | indexing | get pages into Google | Free: SpeedyIndex start · Pro |
| 14 | platform-monitor | are my pages alive | Pro |
| **Analytics** | | | |
| 15 | client-reports | analytics: what earns, what to scale | Insider |
| **Help** | | | |
| 16 | help | how anything works | Free |
| **Brand and channels** — by role (№115) | | | |
| 17 | brand-profiles | official brand profiles: Instagram, Facebook, LinkedIn, Crunchbase, Reddit, Quora, GBP… + brand search | Free: 3 profiles · Pro |
| 18 | creator-channels | your channels as search assets (YouTube, Instagram, TikTok…) | Free |
| 19 | video-seo | every video findable in Google and in-app search | Free · Pro checks |
| 20 | paid-placements | press releases and sponsored articles for launches and news | Pro |
| **Clients** — `agency` (№123) | | | |
| 21 | client-workspace | your clients: brief, approvals, month 0, interim results, reports in your name | Insider |

Agents: video-seo-checker → 18, 19 · placement-scout → 20 · platform-scout → 5 · affiliate-scout → 3 · product-researcher → 9 · serp-analyst → 8, 4 · page-checker → 14, 12 · independent-auditor → 11 · index-checker → 13

### Rows by role (№115)
Skills 1–16 are the same for everyone (skill 3 `affiliate-finder` only for affiliates). The "Brand and channels" rows 17–20 are shown by role (`roles.md` "Skills by role"): every non-affiliate role sees 17; `creator` sees 17–19; startup, services, e-commerce and info product see 17, 19, 20 (18 too when they run channels); local sees 17 (18 when they run Instagram / TikTok). `agency` sees 17–21, and its panel opens with one line per client from `client-workspace` `today` (what waits for the client, what is due), under the Top-10 and above the bases; skill 3 is hidden. Affiliates don't see 17–21; the skills still start by name. Numbers never change.

### "All functions"
"All functions" / "все функции" shows every row of the user's role plus one line "Other roles also have: …" — the panel is the whole of PARASITER.

### Cost marks on Claude Pro (№76)
On Claude Pro (`claude_plan: pro`) every skill row and base gets a mark after the plan: 🟢 ready / light, 🟡 cheap check, 🔴 heavy (`agents-and-plan.md` §7). Bases Б1–Б6 are 🟢. Skills: 🟢 navigator, goals, platform-feed, content-type-selector (Lite), sales-review-writer, post-illustrations, page-audit (self-check), work-log, client-reports, help; 🟡 platform-monitor, indexing (script check; index / positions on the user's SEO account); 🔴 affiliate-finder, niche-analysis, platform-analyzer, platform-finder is 🟢 from Rumer's base and 🔴 for a live search — show "🟢 base · 🔴 live". Legend under the panel (one line), on the visual page as `"cost"` per tile. Max / Team: no marks.

### How each row is shown
`N · name — what it does · plan · [🟢/🟡/🔴 on Claude Pro] · ✓ tried DD.MM / ○ not yet` — under the 🏆 Top-10 line and the "Bases and data" row (Б1…Б5), which always come first.
- The plan is marked against the user's plan (`account_info`): above their plan → "🔒 Pro" / "🔒 Insider", still listed, never hidden, in its usual place. Choosing it gives the locked card (`upgrade-showcase.md` §2) and the alternative on their plan.
- Above the panel, one line of progress counted on the panel: **"Explored: 9 of 16 skills · 5 of 7 agents"**; under it, the last 3 tried ("last: page-audit 03.11 · goals 02.11 · platform-finder 02.11").
- Under the panel: "Reply with a number. **0** — this menu any time." Below Insider, then the unlock line (№56): "🔒 N of M functions are locked on your plan. **Insider opens all 18 + 7 agents** (<Insider price>) · Pro opens 14 (<Pro price>) — prices from `account_info.prices` — <upgrade link>" (Pro user: the 3 Insider functions + /upgrade). N counts the locked rows of the panel.

## Starting a skill by number
- "5" (or "5 VigRX Plus", "12 https://…") starts that skill at once with what was given. Nothing given → the skill asks one short question or offers a quick demo on the user's own data; no data yet → a short example on a sample product, marked as a sample.
- The user's plan decides what runs; a skill above the plan answers with the locked card (`upgrade-showcase.md` §2) + what works on their plan.

## Tried — the path the user has walked
Every skill, on its first real run in a session, adds one line under `tried:` in `parasite-seo-profile.md`: `- <skill> · YYYY-MM-DD · <what was done, 3–6 words>` (keep the latest per skill; agents the same, marked `agent`). The panel and the progress line come from this list. Old profiles without `tried:` → build it once from the journal and the files that exist (goals file, journal rows, audits) and say "marked from your files".

## Jumping and coming back
- Any request in the middle of the day plan, the setup or another skill ("audit this page", "find offers") goes straight to the right skill. **Never** answer "let's finish the setup first".
- What was in progress is put on pause in the profile: `paused: <what> · <where it stopped> · YYYY-MM-DD` (day plan task N, setup step N, article draft on <topic>).
- After the jump's task is done, the Next steps block starts with **"1 — back to <paused thing>"** and ends with **"0 — menu"**. "Back" / "1" resumes exactly where it stopped; a new jump keeps the older pause under it (at most 3).

## Exploring mode
"I want to explore / try all the skills / learn the system" → `mode: explore` in the profile.
- No plan from goals, no reminders about publishing, reports or being behind.
- Show the panel, then offer the next untried skill (in panel order, skipping ones above the plan): one line what it does + "try it on <your product / a sample>?". After each, mark it tried and offer the next one or "0 — menu".
- The setup step line is not shown in this mode; "where am I in setup?" still shows it.
- Leave with "let's work by plan" / "plan for today" → `mode: work`.

## On the visual page
The panel goes on the dashboard too — the "Bases and data" tiles first (`"bases"` in the JSON: code, name, what, plan), then the skills (`scripts/dayplan.py`, `"panel"` in the JSON — or `"kind": "panel"` for a page with only the panel, `parasiter-panel.html`): tiles by section, number, name, what, plan, ✓/○, and a copy button for the number. Locked tiles (`"locked": true`) show 🔒 and an **Unlock** button; pass `"upgrade": {"url": <upgrade link with utm_campaign=panel>, "text": <the unlock line>}` so the page shows the unlock banner and the buttons open the pricing page. The page cannot start a skill in Claude by itself: the button copies the number, the user pastes it in the chat.

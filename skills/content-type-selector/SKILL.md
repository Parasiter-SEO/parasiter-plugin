---
name: content-type-selector
description: Choose WHAT to write before writing — the content type and topic that sells for a given product (A vs B comparison, personal experience, complaints/doubts, packages and pricing, discounts, real discussions, selection tools, original research, decision-tool "best of"); plus Rumer's forum cluster — analyze which competitor forum threads reached the top and Google's "Discussions and forums" block, then plan several fresh personal-experience threads per query to push the old ones out. Use whenever the user wants to write, plan or pick a topic for a parasite SEO or affiliate post, asks "what should I write about", wants to rank on forums or beat competitors' forum threads ("forum cluster", "forum posts", "Discussions and forums"), or before any conversion content is drafted.
---

# Content Type Selector

## Work label (testing period)

Start every reply produced by this skill with one line naming it, so the user always sees which part of PARASITER is working:
`▸ PARASITER · content-type-selector`
If you called agents for this reply, add them after an arrow: `▸ PARASITER · content-type-selector → serp-analyst, product-researcher`. If you hand off to another skill, the next reply carries that skill's label. One line only, no other system talk.

## Show what the next plan opens — RULE (№56)

Free skill. After its result, a Free user (no key or Free key) gets the "🔒 On Pro / Insider this step would also" block with the lines for this skill from `navigator/references/upgrade-showcase.md` §3, made concrete for what was just done; a Pro user gets the one Insider line. At most one block per reply, below the result, never on error or bad-news replies; `upsell: compact` in the profile → one line per session.

## Plugin basis and Claude plan — RULE (№33)

Every answer here is PARASITER at work: this skill's steps, Rumer's rules, criteria and references — never general knowledge alone. Name the basis briefly where it matters ("by Rumer's rules", the checklist, score or reference used, "PARASITER platform base"). A request this skill doesn't cover → the right skill; nothing fits → one line "outside PARASITER's skills — I answer by Rumer's general rules", then "0 — menu". Full rule: `navigator/references/agents-and-plan.md`.

**Projects (№153).** `parasite-seo-projects.json` in the user's PARASITER folder → the user runs several projects: run `../navigator/scripts/projects.py where` first, work only with the files in the folder it returns, and add the project to the work label. Rules: `../navigator/references/projects.md`. No such file → one project, nothing changes.

**Agents and Claude plan.** Heavy step: the SERP breakdown of the candidate queries → agent `serp-analyst`. Mode: `agents:` in `parasite-seo-profile.md`, else `agents_default` from `account_info`.
- `on` (Claude Max, Team) → run the agent; label `▸ PARASITER · <skill> → serp-analyst`.
- `lite` (Claude Pro) → the **Lite version** below, label `▸ PARASITER · <skill> · Lite`. When the full version would clearly give a better result here, add one line of advice — why, and the phrase **full** ("For 20 products the full version is better: serp-analyst checks every one, about 3–5× more of your Claude limits. Say **full** — or I keep Lite").
- `offer` (plan not known) → ask once before the first run: "This step of the skill is done by PARASITER's serp-analyst agent: separate context, deeper, uses more of your Claude limits (best on Max). Run it? Or Lite with the same skill."
- "full" / "audit by agent" → run it this time; "turn on agents" → `agents: on`; "save limits" or a usage limit hit → `agents: lite` (save in the profile, advice from `agents-and-plan.md` §3).

**Lite version:** the 3 main buyer queries looked at directly; the content types are still scored by Rumer's rules (`references/`) from what they show. Lite is the same method in a smaller scope: say what was left out.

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
- "write #1 now" — the article for the first test-first topic (name it and its score)
- "why 9?" — the score broken down by Rumer's 6 criteria and how to raise it
- "check the platform first" — is it worth posting there (Pro)
- "make the images" — cover and infographic
- "forum cluster for <query>" — Rumer's forum method: competitor threads in the top → several fresh experience threads

Part of PARASITER by Rumer (Affiliate Credo).

Core principle: **do not publish one more retelling of the product. Publish the best answer to a specific doubt the buyer has right before purchase.**

AI answers now cover the basics ("what is it", "how it works", "pros and cons"). People still click when they need what AI cannot give in two sentences: proof, real experience, fresh buying conditions, a detailed comparison, or a recommendation for their specific situation. This skill finds that gap and turns it into a topic.

Reply in the user's language. Keep questions short; ask only what you cannot infer.

## Forum cluster mode — Rumer's method (№68)

When the user wants to rank on forums, beat competitors' forum threads, get into Google's "Discussions and forums" block, or says "forum cluster", "forum posts for <query>", "форумы", "обойти конкурентов на форумах" — run `references/forum-cluster.md` instead of Steps 1–5 below: queries → `forumscan` (the block and forum threads in the top with their ages, verdict OPEN / WINDOW / CROWDED / NO FORUMS; SerpApi free searches first, DataForSEO cost shown first; Lite = web search) → the competitor threads that won, taken apart (pattern, never copy) → 3–5 threads per query, each its own angle, on different forums that passed the gate (№115: thread live and indexable, site safe, sign-up open to new users, real post date — opened for real, never judged from search results), staggered → each thread written by `sales-review-writer` in forum experience mode → saved under `forum_clusters:` → recheck in 5–10 days with `--mine`. The honesty rules below hold: real experience or the research angle, the user's own accounts, no fake replies.

Also offer it on its own when a SERP check (Step 3) shows the "Discussions and forums" block for an approved topic, or the user's base has strong forums: one line — "Google shows 'Discussions and forums' here: Rumer's forum cluster can take several places. Say **forum cluster**."

## Own product, business or profile (roles `project`, `business`, `creator`; №100)

When the profile's `role` is not `affiliate`, the topic is for the user's own product, service, shop or profile (`navigator/references/roles.md`):
- **Queries:** problem and category queries ("best [category] for [audience]", "how to [job] without [pain]"), "[competitor] alternative", "[competitor] vs [the user's product]", local and service queries ("[service] in [city]"), and the user's own brand + "review / pricing / legit" (people check new products too). Creators: the questions their audience types about the topic they teach or show.
- **Types that fit:** comparison written from the maker's side (labelled), alternatives page, use case / how-to with the product, problem → solution, founder or maker story, customer case, buyer guide; creators: guide, list, "my experience", resource page linking the profile.
- **Honesty:** never an "independent review" of the user's own product, never fake customer voices; the page says who is behind it in the first lines.
- **By type (№115):** startup / SaaS → "[competitor] alternative", "best [category] tool for [audience]", integrations and use cases; services / IT → "[service] company for [industry]", "how much does [service] cost", case study, process explained; e-commerce → buyer guide, "best [product] for [use]", gift guides, how-to with the product, Pinterest / Instagram posts; local → "[service] in [city]", "near me" pages on profiles, local guides; info product → free-lesson style how-to, "how to learn [skill]", student result (real, with consent); influencer → topic guides and lists linking the channel.
- **Brand profile** is a content type of its own (`brand-profiles`): the official profile of the brand on a trusted platform — offer it first when the brand has no profiles yet.
The 12-point filter still applies; "commercial intent" means the query leads to the role's result (sign-up, order, lead, booking, subscriber).

## Step 1 — Get the inputs

If the user doesn't know what or where to write, start from their own base: `work-log` `coverage` lists proven topics (top 10, earning, priority) missing on their strong platforms. Offer the top 3 gaps ("glp1 patch review → Medium: #7 and earning on the forum, Medium is your priority platform"); the chosen gap gives the product, the platform and the page to learn from. The new page takes a different angle or content type from the existing one.

Ask for (skip what the user already gave):

1. **Product** they promote (and the affiliate offer / network if known).
2. **Competing or alternative products** they know of.
3. **What they have that is unique**: real use of the product, photos, notes, own data, a discount/coupon, knowledge of packages and prices. Be explicit: "Have you personally used it? Do you have any discount or bonus?"
4. **Target country and language.**
5. **Platform** where it will be published, if already chosen (forum, publishing platform, PDF/document, own site, Reddit/Quora, etc.).

If the user does not know alternatives or modifiers, suggest them from the product category and confirm.

## Step 2 — Generate topic candidates

**Commercial intent only.** Every topic must target a query people type when they are about to buy or choosing what to buy: "best …", "[product] review", "[product] vs …", "[product] results", "is [product] legit / worth it", "[product] complaints", "[product] price / discount / coupon", "where to buy [product]", "[product] alternatives". Drop informational queries — "how to take / how to use [brand]", "what is …", "dosage", "ingredients list", "login", "customer service", "cancel subscription": they bring readers, not buyers.

Find the topics through the buyer's needs, not only the product name: what problem they want solved ("best … for men over 50", "best … for joint pain", "… that actually works") and what they search on the way to buying. Use web search: Google autocomplete for "best [category]" and "[product] r…/v…", People also ask, related searches, Reddit and forum questions — keep only the commercial ones.

Use the 8 content types in `references/content-types.md` and the 7 query modifier clusters in `references/modifiers-and-serp.md`. The author's core formats, in this order:
1. **Best-of lists** ("10 / 14 / 15 best … for …") — always offered, first in the list. At least 2 best-of topics in every set, each for a different need or audience.
2. **Personal experience / my results** — when the user really used the product.
3. **A vs B** — the product against its closest competitor or alternative.
4. **Expert review** — the author's expertise and research, when there is no personal use.
Then doubts ("legit", "complaints", "worth it") and purchase topics (packages, price, discount, shipping/warranty).

Produce 8–12 concrete topic candidates. Default mix:
- at least 2 best-of lists (first),
- at least 2 comparisons (A vs B, alternatives, standard vs deluxe),
- at least 2 doubts/complaints,
- at least 1 purchase topic,
- personal experience / my results **only if the user actually has the experience** — otherwise the expert-review angle,
- research topics only if the user has (or will collect) real data.

Each candidate = a working title + the content type + the commercial query + the buyer doubt it answers.

**Creative SEO angle (Rumer's principle, №67).** When the SERP is saturated (the same best-of and review pages from every platform), or the user asks for "something nobody does", add up to 2 candidates marked **Creative SEO**: a commercial topic or format the ranking pages don't use yet (an angle, a buyer group, a comparison or a tool nobody built), with why it may work and the cheapest test (one page, check indexing and top 20 in 7–14 days). Still commercial intent and the honesty rules below; label it a hypothesis, never a proven format. Definition: `../help/references/rumer-concepts.md`.

**Keywords first (№80):** if `parasite-seo-profile.md` has `keywords:` for this product (from `niche-analysis` Free mode or the Insider analysis), build the candidates on those keywords first and keep their chance in the Decision. No keywords yet and the user is choosing a product → offer one line: "First find 3 keywords with a chance: say **3 keywords for <product>**" — never block.

## Step 3 — SERP gap check

For **every** candidate (web search is free), run the SERP check in `references/modifiers-and-serp.md`: AI Overview, Reddit/forums, videos, shopping blocks, manufacturer pages — on mobile and desktop in the target country.

If web search is available, send the queries of all candidates to the **`serp-analyst` agent** in one batch (queries, country, language). It returns the top 10 per query, the SERP features, People also ask and the open gaps. If web search is not available, guide the user through the check step by step.

The question to answer for each topic: **which buyer question is still not answered well on this results page?** That gap is the topic. Also check the intent: if the results page is mostly how-to guides, manufacturer FAQs or news, the query is not commercial — drop or reword it. If there is no gap and no clear commercial action, drop it.

## Step 4 — Score and pick

Score each surviving topic with Rumer's 12-point filter in `references/scoring.md` (6 criteria × 0/1/2). The user must see that every topic passed a method, not that an AI listed ideas. Show it exactly in this layout (translated to the working language):

1. **Header and one line above the table:** "**Topics picked by Rumer's rules**" — then one line: commercial queries only; best-of lists and comparisons first, then doubts and purchase topics; every topic passed Rumer's 12-point filter.
2. **The table:** # · Topic · Content type · Platform · **Rumer filter score (of 12)** · Decision. Sorted by score, best-of and comparisons first on equal scores.
3. **Decisions cite a rule, not an opinion.** The Decision cell is the scale band plus, where something shaped it, the rule behind it: "test first", "when there is time — no own data yet (criterion 3)", "reword: no 'discount' / 'coupon' in the title — the platform's keyword filter", "dropped: informational query (commercial intent rule)". Rules come from `references/scoring.md`, the platform's rules in the user's base or the platform analysis, and the honesty rules below.
4. **Under the table — the legend, short:** the 6 criteria (buying intent · unresolved doubt in the SERP · own data / experience · one clear CTA · platform fit · can be updated and rolled out), each 0/1/2; and the decision scale: **10–12 test first · 7–9 when there is time · 4–6 reword the topic · 0–3 do not publish**. One line: the score is a filter for ideas, not a ranking prediction.
5. **Per-topic breakdown on request.** When the user asks "why 9?", "break down #3" or "how do I raise it", show that topic's 6 criteria with their 0/1/2 and a few words each, where it loses points, and the concrete change that would raise it (format in `references/scoring.md`). Keep the breakdowns ready but do not print them for every topic unless asked.

Recommend the top 1–2 topics and explain in one sentence each why they are closest to the money.

### Save the approved list

When the user approves topics ("ok", "take 1, 2, 4", "all test-first ones"), save them in the user's profile `parasite-seo-profile.md` under `topics:` — the same file and convention as `setup:` and `indexing:`, so a new chat or another skill continues from it. One entry per topic:

```
topics:
  - n: 1
    title: "A vs B: Which One to Buy in 2026"
    type: ab-comparison
    query: "a vs b"
    platform: hackmd
    score: 11
    decision: test-first
    approved: 2026-11-02
    status: todo            # todo → written YYYY-MM-DD → published <URL> (or dropped YYYY-MM-DD)
```

The writer marks a topic `written` when it hands the article over and the work log marks it `published` with the URL when the user sends the link. Add new approved topics at the end with the next number; never renumber. Without file access, give the block back ready to save, once.

## Step 5 — Hand off a content brief

For the chosen topic, output a brief in exactly this format, so the writing skill can use it:

```
CONTENT BRIEF
Title: …
Content type: …
Buyer doubt / intent: …
Target query + modifiers: …
Country / language: …
Platform: …
SERP gap to fill: …
Unique assets the author has: (experience, photos, data, discount…)
Products to recommend + when each is the right choice: …
Main CTA: … (one)
Must include: (table, scenarios, FAQ, disclosure, last-checked date…)
Must NOT include: invented tests, reviews, results, prices, warranty terms or clinical claims
Rumer filter score: …/12 (intent · doubt · own data · CTA · platform · reuse = …)
Topic list: #N of the approved list (profile `topics:`)
```

Then ask: "Write it now?" — and pass the brief to the content writing skill. When the user approved several topics, the writer takes them in order of the list, test-first ones first.

## Honesty rules (always)

- Personal-experience and journal content only when the user really has that experience. If not, offer a comparison, doubts or purchase-guide angle instead — never fake a "My 90-day trial".
- Discounts, prices, packages, shipping, warranty: only real, current terms the user can verify; add a last-checked date.
- Complaints content separates confirmed facts, individual complaints and opinion, and says when the product is NOT the right choice.
- Health, results and safety topics: no guaranteed outcomes, no personal experience presented as clinical evidence.
- Publish only where the platform allows the format and the links.

These rules are also why the content converts: buyers trust specific, honest pages.

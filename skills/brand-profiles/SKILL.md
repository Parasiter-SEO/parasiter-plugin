---
name: brand-profiles
description: Parasite SEO for brands — a company, startup, SaaS, shop, local business, service provider, info product or creator gets found in Google and AI answers through its own OFFICIAL profiles on trusted platforms (Instagram, Facebook Page, LinkedIn Company Page, Crunchbase, Reddit and its own subreddit, Quora Space, Medium, YouTube, Google Business Profile, Trustpilot, Product Hunt, G2, Clutch, Pinterest and others by type). Picks the profiles for the business type, writes what to fill in each one (name, description, categories, links, first posts) with consistent brand data, links them with the user's site (sameAs), sets a weekly posting rhythm, logs every profile in the journal and checks the brand search (what Google shows for the brand name). Use when the role is not affiliate and the user says "brand profiles", "make my company visible in Google", "what shows when people search my brand", "official profiles", "Crunchbase / LinkedIn / Reddit for my company", "my startup has zero visibility", or an affiliate builds their own author brand.
---

# Brand Profiles

## Work label (testing period)

Start every reply produced by this skill with one line naming it:
`▸ PARASITER · brand-profiles`
If you called agents, add them after an arrow (`▸ PARASITER · brand-profiles → serp-analyst`). One line only.

## Plugin basis and Claude plan — RULE (№33)

Every answer here is PARASITER at work: Rumer's Brand Profile method (course «Brand Profile», strategy #15 for affiliates' own author brand), the profile table in `navigator/references/roles.md` and the PARASITER platform base — never general knowledge alone. Heavy steps (brand SERP check for many queries) → agent `serp-analyst` by the agents mode in `parasite-seo-profile.md` (`on` → agent, `lite` → one query by web search, `offer` → ask once), as in `navigator/references/agents-and-plan.md`.

**Projects (№153).** `parasite-seo-projects.json` in the user's PARASITER folder → the user runs several projects: run `../navigator/scripts/projects.py where` first, work only with the files in the folder it returns, and add the project to the work label. Rules: `../navigator/references/projects.md`. No such file → one project, nothing changes.

## Plan

Free: the profile set for the type and the fill-in sheet for **3 profiles**. Pro / Insider: all profiles, posting rhythm, brand SERP checks, journal and monitoring. A locked step shows "🔒 Pro" with what it gives (`navigator/references/upgrade-showcase.md`), never a wall.

## The idea (say it once, in the working language)

Parasite SEO is not only for affiliates. For a brand, the first and safest parasite SEO is its **own official profiles** on sites Google and AI assistants already trust. When people search the brand name or its category, these pages show up long before a new site ranks — and AI assistants see the same brand described the same way in many trusted places. Free, honest, done once and kept alive.

**Safe for the brand.** Own name, true data, real contacts — this is not site reputation abuse. Never: fake reviews, profiles pretending to be customers or independent testers, several accounts for the same brand on one platform, buying followers or upvotes. Every platform's own rules apply (Reddit and Quora: participate, don't advertise in every answer).

## Steps

### 1. The brand card (one message)
Read `role`, `type` and the product from `parasite-seo-profile.md`; ask only what is missing, in ONE message:
- brand name exactly as written, one-line description (≤ 160 chars), long description (≤ 750 chars), category, founding year, country / city (local: full address and hours), site URL, logo and cover (yes / no), contact email, people behind it (founder name for LinkedIn / Crunchbase), 3–5 main category queries ("best X for Y", "X alternative").
Save as `brand-card.md` in the work folder — every profile uses exactly this text (consistent name, description, address and links = NAP / entity consistency).

### 2. Brand search now (baseline)
Check what Google shows for `"<brand>"`, `<brand> reviews`, `<brand> + category`: own site position, which profiles already exist, what third-party pages say, AI Overview if any. Free / Lite: web search, one query. Pro+: `serp-analyst` or the user's DataForSEO / SerpApi (`niche-analysis` setup). Write the baseline into the journal (`work-log`, page type `brand-serp`).

### 3. The profile set
Take the type's row from `roles.md` ("Brand official profiles first") and mark each profile: **must** (top 5 for the type), **next**, **skip** (with why: e.g. Clutch only for agencies and IT). Rules:
- Start with 3–5, not 30 in a day. Quality and completeness first; one new profile every few days.
- Existing profiles found in step 2 → "claim / complete", not "create".
- Add platforms from the PARASITER base with Rumer's note "business page of your own product" (Trustpilot, ProvenExpert…) via `platform-finder`.
Show as a table: # · platform · why for this type · must / next / skip · sign-up link.

### 4. Fill-in sheet per profile
For each chosen profile, ready to paste: display name, handle, category, short and long description adapted to the field limits, links (site with UTM `utm_source=<platform>&utm_medium=profile`), other fields the platform has (team, funding, products, services, hours), image sizes, and **3 first posts** (Reddit / Quora: 3 genuinely useful answers first, link only where it answers the question; LinkedIn / Facebook / Instagram: intro, a use case, a how-to). The user creates the account and publishes — PARASITER never signs up or posts for them.

### 5. Connect the carousel
- On the user's site: About / footer links to every live profile and `Organization` (or `LocalBusiness`, `Person` for creators) schema with `sameAs` listing them — give the ready JSON-LD.
- Profiles link to the site and to each other where the platform allows.
- Then regular parasite SEO on the base: articles, documents, podcasts, Q&A that answer category queries and link to the site (`content-type-selector` → `sales-review-writer` in its own-product mode, honest "who is behind this page").

### 6. Rhythm and journal
- Log each profile in `work-log` ("published: <profile URL>", content type `brand-profile`, target action of the type).
- Weekly rhythm by type (e.g. 1 LinkedIn post, 1 Reddit / Quora answer, 1 Instagram or Pinterest post, GBP post for local) → into the day plan (`goals`, `navigator`).
- `platform-monitor` checks the profiles are alive; `indexing` for profiles not in Google after 7 days.
- In 30 days: repeat the brand search from step 2 and show the change (how many of the top 10 for the brand name are the brand's own pages). Report the target action from UTM, never promise positions.

## Next steps (end of every reply)

**What's next? Reply with a number or the phrase:**
1. "<ready phrase>" — <what happens>
2. "<ready phrase>" — <what happens>
0. menu

2–3 options that fit the step just done, recommended first, ready phrases in the working language, no skill names.

- **Journal debts (№129, Pro / Insider):** on the first PARASITER reply of a session run `work-log/scripts/worklog.py debts` once and put its line under the work label — "📓 Journal: … — say *close the journal*" — then do the task; `clean`, no journal, or `journal_line: off` → nothing. Rules: `navigator/references/journal-habit.md`.

## 📊 Visualization — RULE (№148)

Under the brand search check, offer **📊 Visualization**: one tap opens the report as a branded page with charts, tables and a PDF. How to show the button, build the page and keep one link per report: `../navigator/references/visual-reports.md`. On a Free key only the journal opens as a page. Same numbers as in the chat, unknown is never zero; private Web 2.0 platforms never go into a version to share.

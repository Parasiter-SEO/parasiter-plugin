---
name: sales-review-writer
description: Write a conversion-focused review or comparison article for parasite SEO and affiliate sales — single-product review, "best of" comparison, A vs B, personal experience, complaints/doubts or purchase guide — adapted to the target platform (Medium/LinkedIn, forum, PDF, press release, Raisely, Reddit/Quora, Facebook, YouTube description). Use whenever the user wants to write, draft, rewrite or improve a review or sales article, or after content-type-selector hands off a content brief.
---

# Sales Review Writer

## Work label (testing period)

Start every reply produced by this skill with one line naming it, so the user always sees which part of PARASITER is working:
`▸ PARASITER · sales-review-writer`
If you called agents for this reply, add them after an arrow: `▸ PARASITER · sales-review-writer → serp-analyst, product-researcher`. If you hand off to another skill, the next reply carries that skill's label. One line only, no other system talk.

## Show what the next plan opens — RULE (№56)

Free skill. After its result, a Free user (no key or Free key) gets the "🔒 On Pro / Insider this step would also" block with the lines for this skill from `navigator/references/upgrade-showcase.md` §3, made concrete for what was just done; a Pro user gets the one Insider line. At most one block per reply, below the result, never on error or bad-news replies; `upsell: compact` in the profile → one line per session.

## Plugin basis and Claude plan — RULE (№33)

Every answer here is PARASITER at work: this skill's steps, Rumer's rules, criteria and references — never general knowledge alone. Name the basis briefly where it matters ("by Rumer's rules", the checklist, score or reference used, "PARASITER platform base"). A request this skill doesn't cover → the right skill; nothing fits → one line "outside PARASITER's skills — I answer by Rumer's general rules", then "0 — menu". Full rule: `navigator/references/agents-and-plan.md`.

**Projects (№153).** `parasite-seo-projects.json` in the user's PARASITER folder → the user runs several projects: run `../navigator/scripts/projects.py where` first, work only with the files in the folder it returns, and add the project to the work label. Rules: `../navigator/references/projects.md`. No such file → one project, nothing changes.

**Agents and Claude plan.** Heavy step: the buying facts (Step 5, current offer) → agent `product-researcher`. Mode: `agents:` in `parasite-seo-profile.md`, else `agents_default` from `account_info`.
- `on` (Claude Max, Team) → run the agent; label `▸ PARASITER · <skill> → product-researcher`.
- `lite` (Claude Pro) → the **Lite version** below, label `▸ PARASITER · <skill> · Lite`. When the full version would clearly give a better result here, add one line of advice — why, and the phrase **full** ("For 20 products the full version is better: product-researcher checks every one, about 3–5× more of your Claude limits. Say **full** — or I keep Lite").
- `offer` (plan not known) → ask once before the first run: "This step of the skill is done by PARASITER's product-researcher agent: separate context, deeper, uses more of your Claude limits (best on Max). Run it? Or Lite with the same skill."
- "full" / "audit by agent" → run it this time; "turn on agents" → `agents: on`; "save limits" or a usage limit hit → `agents: lite` (save in the profile, advice from `agents-and-plan.md` §3).

**Lite version:** price, packages and guarantee of the main product from the merchant's own page (or what the user pastes); other products' facts stay `[VERIFY: …]` until confirmed. After the draft, the independent audit by `independent-auditor` is always offered (page-audit). Lite is the same method in a smaller scope: say what was left out.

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

Options after an article — in this order (adapt to the user's products and words; the article was already checked by Rumer's rules in Step 6, so a full audit is never option 1):
1. **"Same topic for <Platform>"** — a new, unique article on this topic for the user's top platform that doesn't have it yet (Step 7, №93): "<Platform> — your #1 / ★ platform, no page on this topic there yet; new title and angle: <content type>". Always option 1 while a recommended platform without this topic is left. Right above the options, one firm line: "The research is done — the same topic on <Platform> is your quickest next page. Write it?"
2. "Write the next one" — #N of the approved list: <title> (<score>/12). Only when the profile's `topics:` has a topic still `todo`; otherwise "pick the next topics". When no platform is left for this topic, this becomes option 1.
3. "I published" — send the links whenever you publish, one or several, in any form (a screenshot works too); then the after-publish steps run (Step 8; logging, indexing and the check queue need Pro — on Free, say "I published" anyway and get the open / links / noindex check).
4. "Full independent audit" — optional, a second reader scores the page (only as the last option).
"1", "yes", "ok", "go" = write the same topic for the recommended platform right away (or the next topic, when the topic is already on every recommended platform).

Part of PARASITER by Rumer (Affiliate Credo).

Core idea: **you are not sending traffic, you are sending buyers.** Most reviews online are no-name, generic AI retellings of the product page. This article wins because a real author with a clear point of view leads the reader from the problem to the decision and to the purchase page, prepared to buy.

The user is the operator. You write the draft; they correct it. Never treat the first draft as final, and never silently drop parts of the structure below — AI drafts tend to "forget" sections, shorten, and drift in style. Check yourself against `references/quality-check.md` before handing over.

Reply to the user in their language. Write the article in the target language of the brief (default English).

## Step 0 — Writer profile

Read the user's affiliate links library `parasite-seo-links.csv` (`work-log` Mode 10) first: for every product in the article that has a row there, use that link (and its bundle / alt link where the article talks about packages) and confirm in one line instead of asking. Then look for the user's writer profile `parasite-seo-writer.md` (project files, folder, or pasted in the chat): author block, author photo, affiliate links library, disclosure, CTA style, image style, default platforms and country. If it exists, use it and ask only for what is new for this article. If not, offer the one-time setup once and give the filled file back ready to save. Template and where to keep it: `references/writer-profile.md`.

## Step 1 — Inputs

**The last article first (№129).** Profile `topics:` has an entry `written` with no link → ask about the newest one in one line while you start this one: "Is *<title>* live already? Send the link and I'll log it. Not yet / won't publish is fine too." Never hold the new article for the answer; "not yet" → not asked again for 3 days. Details: `navigator/references/journal-habit.md` §2.

If a CONTENT BRIEF from `content-type-selector` exists, use it and ask only for what is missing. If the user says "write the next one" (or "1" after an article), take the first `todo` topic of the approved list in the profile's `topics:` (test-first ones first) and reuse the brief data that is the same (product, links, author, country). Take everything the writer profile already answers from it (author, links, disclosure, style).

**Ask at most 3–4 questions before writing, in one message** — the ones the profile, the brief, the links library and `product-researcher` can't answer (usually: product(s) and #1, link if missing, platform, and whether the user has used the product). Everything else gets a sensible default or a `[VERIFY: …]` mark listed in the operator checklist. What the article needs:

1. **Product(s) and the affiliate link for each — always ask, before writing** (№31: every product name in the article becomes a link to it — headings, tables, text, CTAs) (unless the profile's links library already has it; then confirm it in one line). "What is your affiliate link for [product]?" Do not start the article without it; if the user has no link yet, write `[AFFILIATE LINK: product]` placeholders and list them in the operator checklist. For "best of": 10, 14 or 15 products by default (fewer only if the user asks), the order, which one is #1, and a link for every product. Ask also whether a specific package/order page link converts better than the main one.
2. **Content type**: single review, best-of comparison, A vs B, personal experience, complaints/doubts, packages/price guide.
3. **Platform** where it will be published (decides length, tone and formatting — see `references/platform-formats.md`). A forum or community → first how its software lets posts through and how live posts there are made (№154, `../platform-analyzer/references/software-moderation.md`), then the text.
4. **Author profile** — required, see Step 2.
5. **Current offer**: real prices, bundles, discounts, bonuses, free shipping, guarantee, and until when the offer runs. If web access is available, send the product name(s), known URLs, country and currency to the **`product-researcher` agent**: it returns the specs, packages, prices, discounts, shipping and guarantee from the merchant's own pages, each with a source and date, plus conflicts and unverified merchant claims. Show the user that table and ask them to confirm the deal on the merchant page before publishing. If the agent could not open the merchant page, say so and ask the user to open it and paste or screenshot the prices and guarantee — never take them from third-party sites; disagreeing values stay `[VERIFY: …]` until the merchant page confirms one. Without web access, ask the user to open the merchant page and give the terms. Record the date it was checked.
6. **Unique assets**: own use of the product, photos, notes, measurements, screenshots, data.
7. **Target query and country.**

## Forum experience mode (Rumer's forum cluster, №68)

A brief from the forum cluster (`forum_clusters:` in the profile), or "write a forum post from my experience", "write the cluster", "thread like a real one" → follow `references/forum-experience-post.md` instead of Steps 1b–6: the short experience interview first (saved under `experience:` in the writer profile, asked once per product), then native first-person threads, each with its own angle, downsides in every one, the user's link only where the forum allows, the author's own follow-up replies. No real use → the research angle, never invented results. Step 8 ("I published") and the work log stay the same; each thread is logged with content type `forum-experience`.

## Own product, business or profile (roles `project`, `business`, `creator`; №100, №115)

Brand types (`type` startup, services, ecommerce, local, infoproduct, influencer): the page's CTA leads to the type's target action (sign-up, demo / quote request, order, call or booking, free lesson, subscribe) on the user's own page with UTM. Brand profile texts (descriptions, first posts) are written by `brand-profiles`.

For a non-affiliate `role` (`navigator/references/roles.md`): the link is the user's own page with UTM per platform (`utm_source=<platform>&utm_medium=parasite&utm_campaign=<topic>`), never an affiliate link. The author block says who is behind the page in the first lines ("I'm the founder of X", "our shop", "my channel"). Comparisons with competitors are labelled as written by the maker, stay factual and link the sources; no invented results, no fake customer quotes — real cases only with the customer's permission. Calls to action match the role's result: sign up / try free, order / book, subscribe / follow. Everything else in this skill (structure, quick facts, AI-ready writing, platform format) applies as is.

## Step 1b — Pick a visual reference

Open `references/examples/INDEX.md`, pick 1–2 screenshots that match the content type and platform, look at them, and tell the user in one line which reference you follow. Take the structure and visual approach, not the text or claims. If nothing matches, follow `references/article-structure.md`.

## Step 2 — The author (the hook)

The author is the main reason the reader stays. Every article introduces its author in the opening: who they are, what they do, their role or position, why the reader should trust and listen to them, and what they did that qualifies them to judge this product (used it, compared N products, works in the field for X years, studied buyer feedback).

Build the author block only from facts the user gives (real name or the pen name they publish under, real background, real experience). If there is no writer profile yet, ask once and give the filled profile back so every future article reuses it (Step 0). Do not invent credentials, job titles, tests or results — a fake expert breaks trust the moment a reader checks, and it violates platform and advertising rules. If the user has no hands-on experience, the author's authority comes from research and comparison ("I compared the packages, terms and buyer complaints of 5 products"), and the article says so.

Templates and examples: `references/author-intro.md`.

## Step 3 — Structure

Follow the template for the content type in `references/article-structure.md`. Every type shares the same opening, in this order:

1. **Title** — the value of the page, what the reader gets, a hint of the deal or decision. Must match what the page delivers 100%.
2. **First image** — real or custom-generated (never stock): the author, the buyer, or the products in hand. It often becomes the Google snippet image.
3. **Quick facts box for the main product, line by line** — up to 10 lines, one parameter per line, then the link:
   ```
   Product: [name] (linked)
   Price: from $49 (6-pack $39/bottle)
   Quality: [one line — what it is made of / built on, the honest verdict on quality]
   My rating: 9/10
   Special offers: [current discount, coupon, bonus, free shipping — with "checked [date]"]
   Guarantee: [refund days and terms]
   Best for: [who]
   [up to 3 more parameters that matter for this product: format/size, key ingredient or feature, delivery, subscription terms…]
   👉 [Check today's price and offers](affiliate link)
   ```
   **My rating** is the author's honest score out of 10 with the reason in the review (what earned the points, what cost them); never 10/10 by default, and the same scale across the user's articles. Prices and offers from the confirmed `product-researcher` table or the user, with the last-checked date. For "best of": this box for #1, then a short table of all products with #1 marked. Many sales happen right here.
4. **Author intro + hook** — who I am and why listen (Step 2), then the reader's problem → the solution → the bridge (how this product gets you there), then what this article will give them.
5. **Table of contents** — headings that on their own tell the story of the article. Someone who reads only the TOC and the H2/H3 headings must understand the conclusion and why to buy.

Then the body per type, then FAQ, verdict with the main CTA, affiliate disclosure and last-checked date.

**AI-ready by default** (pages that AI answers — Google AI Mode, Gemini, ChatGPT, Copilot — can quote): the first 2–3 sentences answer the main query plainly; every H2 opens with a one–two sentence direct answer, then the details; prices, packages, guarantee and specs as plain numbers with the checked date; the comparison is a table with named products; the FAQ uses the real questions buyers type into search and AI chats, each with a short direct answer first; full product and brand names instead of "it". This is the same honest, specific writing the buyer needs — never stuffing or invented facts.

### Mandatory blocks in every article (Rumer's rules)

Whatever the content type, the body always contains these five blocks. Templates and order per type: `references/article-structure.md`.

1. **The reader's pains** — work through 3–5 concrete pains in the buyer's own words (what hurts, what they already tried, what it costs them in money, time, confidence, daily life). Pains are the engine of the article: every later block answers one of them.
2. **Product facts and how it solves the problem** — what the product is and how it works, fact by fact, each fact tied to the pain it answers ("Pain → what the product does about it → why that works"). Facts from the merchant or the user only.
3. **Life after** — how the reader's day and life change once the problem is handled: concrete everyday scenes (mornings, work, money, relationships, confidence), what improves and why it matters. Write it as the picture the product is designed to deliver and what users typically report — never as a guaranteed result; health and money topics keep the honest limits.
4. **Prices and current offers** — a dedicated block (in addition to the quick facts box): every package with price and price per unit, the best-value pick and why, current discount / coupon / bonus / free shipping / guarantee, last-checked date, CTA to the exact package page.
5. **Comparison and alternatives** — every article, including single-product reviews, compares the product with 2–3 competing products or services (table + "choose X if…") and gives **honest alternatives**: other products or services, cheaper or free options, and in health topics also natural ones (lifestyle, home remedies) — with a plain note on when an alternative is enough and when the main product is the better choice. Readers trust this unbiased block, and it keeps them on the page instead of searching elsewhere.

## Step 4 — Conversion triggers

Place CTAs next to the moment of decision, not at random. A CTA explains **why buy now, why this product, why this offer**, using the real current deal (`references/cta-and-offers.md`). "Click here to visit the official site" is not a CTA. Check where each link lands — a direct order/bundle page often converts better than the homepage.

Urgency only from real conditions (an offer that actually ends, limited stock the merchant states). No invented deadlines.

**Links in the text:**
- The **product name is a link** to the affiliate URL: in the quick facts box, at the first mention in each section, in comparison and price tables, and in the verdict. Not every mention — about once per section, so the text stays readable.
- Every CTA button or line is a link with a clear action text ("See today's price for the 6-bottle pack →").
- Competing products get the user's affiliate link if they have one; otherwise plain text or the official site, never a fake link.
- Where the platform does not allow links in the body (some forums, Reddit), say so in the checklist and place the link where the platform allows it (signature, profile, first reply).

## Step 5 — Visuals

Every article comes with its images. Plan 3–6, one line each: what it shows and where it goes in the article.

**Images cost the user nothing.** Say it **once per user**, in one line: "How we work with images: I draw the infographics myself right here; the cover you make free in Gemini with my prompt — 30 seconds." Then save `images_explained: yes` in `parasite-seo-profile.md`; if it is already there, don't repeat it in later articles or sessions.

**Make the images yourself when code execution is available** — render them with code (HTML/SVG or Python imaging) and save each as a **separate `.jpg` file, exactly 700 px wide** (700×394 cards; tall tables 700 px wide), quality ~85, named in order (`01-quick-facts.jpg`…) in `images/<article-slug>/`, checked with code before handing over — never `.md` files or small previews (post-illustrations, "Infographic files — RULE"), full article width, one consistent style per article; images carry the section's facts in short theses, never paragraphs, and show each one in the chat right where it belongs so the user can copy or save it directly:
- quick facts card (line-by-line characteristics + current deal);
- pains → solution infographic;
- comparison card / table image (product vs competitors);
- prices and packages card (best value marked);
- verdict / "choose X if…" card.
Text on images only from verified facts, with the checked date on any price.

**The cover photo** — a realistic photo of the real product — cannot be made with code. Order: real photo → Gemini prompt → DALL·E only if the user pays for ChatGPT. First choice: the merchant's real product photo (the image URL `product-researcher` returns) or the user's own photo. If a generated one is needed, give **one** ready cover prompt via `post-illustrations` with a copy icon and the link "Open Gemini" (gemini.google.com — free), tell the user to paste a **screenshot** of the product photo as the reference (Win+Shift+S / Cmd+Shift+4, then Ctrl+V — no saving), and mark the spot under the title. Other generators and their terms: the table in `post-illustrations`. DALL·E / ChatGPT only as an alternative for users who already pay for ChatGPT. No decorative images without information. Where the platform takes images only by link, say so and remind the user to host them (`post-illustrations` → platform-sizes).

Without code execution, say once that the JPG cards appear automatically when the assistant's code execution / file creation is turned on (in Claude: Settings → Capabilities), and give all image prompts via `post-illustrations` meanwhile. Respect platform limits (PDF — few light images; Raisely — cover only; forums — external hosting). Never generate fake people presented as real users or experts, fake certificates or before/after results.

## Step 6 — Deliver

**Before handing over — the built-in check.** Run `references/quality-check.md` and the page-audit checklist (`../page-audit/references/audit-checklist.md`, scored with the Rumer's-rules table in `../page-audit/references/scoring.md`) on the draft yourself, silently, and fix what fails. It is part of writing, not a separate step and not extra text. In the reply it is one line: "Check by Rumer's rules: 92/100, fixed: prices block, CTA in the verdict" — or, if something needs the user: "Check by Rumer's rules: 85/100 — 2 notes: no own photo yet; guarantee not confirmed [VERIFY]". The full audit with the independent auditor stays optional (last Next steps option).

**The article is a finished product for posting — RULE (Rumer, №31).** Title, headings, formatting, links and images always come together, in one delivery:
1. **The article in the chat**, fully formatted (H1, H2/H3, lists, real tables, bold, links) — the user can copy it with the copy button.
2. **A Word file `.docx` with the same formatting** — always, not only on request. Write the article as simple HTML (`<h1> <h2> <h3> <p> <b> <a href> <ul>/<ol> <li> <table> <th> <td> <img src="01-…jpg">`) and build it with `scripts/article_docx.py article.html <slug>.docx --images images/<slug>/` (standard library only; real Word headings, tables, lists and hyperlinks; the JPG infographics embedded where they belong). Hand the .docx over as a file. Many editors keep the formatting when the user copies from Word. **Gate:** every infographic gets an `<img src="NN-….jpg">` in the HTML where it belongs, and the script must end with `images embedded: N of N`. Exit code 3 (`NOT IN THE DOCX` / `MISSING`) → add the missing `<img>` tags and build again; never hand over a .docx without its infographics.
3. **The images right away**: the JPG infographics 700 px (`post-illustrations`, №30), each marked in the text where it goes and embedded in the .docx — and **always the cover prompt**, in the same reply, under its own heading "Cover image": one ready English prompt in a code block (copy button) for the real product, the link https://gemini.google.com and one line on pasting a screenshot of the product photo as the reference. If the merchant's real product photo is available, give it as the first choice and the prompt as the second. A reply with the article and no cover prompt is not finished.
4. **Every product name is a link to the product** — the user's affiliate link, in headings, tables, text and CTAs (Step 1 asks for the links before writing).

**Never** a `.md` or `.txt` file, and **no Markdown** (no `#`, `**`, `|` source, no Markdown code block) unless the user asks for it ("give me Markdown", "Markdown for HackMD"). If a platform doesn't take images or links, the user simply doesn't use them — don't strip them; at most one line warns ("Prezi: links are added by hand — select the words, click the link icon").

One line before the article says the platform's specifics if any ("Prezi — the .docx goes by slides").

| Platform kind | What the user gets |
|---|---|
| Any editor (Medium, LinkedIn, WordPress, HackMD, forums, Google Sites, Raisely…) | the formatted article in the chat + the `.docx` + images and the cover prompt |
| Presentations (Prezi, Gamma, Canva, PDF slides) | the same, with the article split by slides: an H2 "Slide 1 — <title>" per slide, its text, its image; tables as image slides; no Markdown, no `.txt` |
| Markdown / BBCode **only when the user asks** | the source in a code block in addition to the `.docx` |

**Long article:** in the chat in parts ("Part 1 of 2"), split at an H2; the `.docx` is always the whole article in one file.

1. Output the full article **right in the chat, fully formatted, ready to copy**. The article only, from title to disclosure, with no comments, notes or questions inside it.
   - **Formatting is required:** one H1 title; H2 sections and H3 subsections; a **table of contents** with anchor links to the H2 sections right after the author intro; bullet and numbered lists; bold for key facts; short paragraphs (2–4 lines on mobile).
   - **Tables often** — wherever they help the decision: quick facts, pain → solution, comparison with competitors, prices and packages, pros and cons, "choose X if…". A typical article has 3–5 tables (presentations: table slides as images).
   - Render it as formatted text in the reply (never inside a code block); then build and hand over the `.docx` (above). Markdown source only when the user asks.
   - Images (Step 5) are JPG files shown separately and embedded in the `.docx`; in the chat text mark where each goes: "[Image 2: 02-ingredients.jpg — insert here]". The cover prompt comes in the same reply.
   - Before the article, three short lines: word count, tables and images, the reference followed · the platform's specifics if any · "Check by Rumer's rules: N/100, fixed: …".
2. Under the article, separately, a short **operator checklist**: facts to verify, placeholders left (marked `[VERIFY: …]`), images to create, links to check.
3. **Mark the topic written and show the batch progress.** If the article came from the approved list, set its `topics:` status to `written YYYY-MM-DD` in the profile (an article that wasn't on the list gets its own entry: next number, title, query, platform, `status: written YYYY-MM-DD`, so it isn't forgotten) and add one line: "Written 1 of 3 'test first' topics · next: #2 7 Best … for Bulking (10/12)".
4. Ask what to change. Iterate section by section; keep everything the user did not ask to change.
5. When the user publishes it, offer once to save the final `.docx` with the page in the journal (`work-log` Mode 11 `source`), so it can be republished if the page is removed.

Then the Next steps above: the same topic for the recommended platform first (Step 7), the next topic second, "I published" third, the full audit only last.

## Step 7 — Same topic, next platform: offer it right after every article — RULE (Rumer, №93)

Rumer's way of working: the expensive part of an article is the research — links, product facts, prices, the brief, the angle, the author's edits. Once that exists, the cheapest next page is **the same topic on another platform, written as a unique article**. So after **every** delivered article (and after every edit round the user approves), PARASITER recommends it at once and clearly — it does not wait for the user to publish or ask. One research, several pages, several chances to rank and to be in "Discussions and forums" or the AI Overview.

1. **Which platform to recommend** (one, plus up to 2 more by name) — in this order:
   - the user's own platforms without this topic: `work-log` `rollout --topic "<topic>"` (the user's rank and ★ first, then where their pages rank or earn best);
   - no journal or nothing left there → the default platforms in the writer profile, then the platforms the user mentioned in this chat;
   - nothing of the user's → 1–3 platforms from the PARASITER platform base that fit the niche and a different format (`platforms_search`, the user's plan limits), labelled "recommended by PARASITER".
   Say why in a few words ("your #1 platform", "★ priority", "your pages rank there", "top in the base for supplements"). The choice stays the user's: recommend firmly, never write "post here" as an order, and any other platform they name is fine.
2. **Offer it as option 1 of the Next steps**, with one firm line above the options: "The research is done — the same topic on Gamma (your ★ platform, no page on it yet) is your quickest next page. Write it? Also free for this topic: Medium, Thermaltake." Never drop the offer silently; the user may say no or "later".
3. **Every version is a new page, not a copy:** a different title and angle or content type per platform (best-of on the book, A vs B on the forum, "questions buyers ask" on the podcast, a visual comparison on Gamma), the platform's format from `references/platform-formats.md`, rewritten text — never the same paragraphs reworded — with the same verified facts, prices with the checked date, the same author and the user's own links. Near-duplicates get filtered by Google and can pull each other down. Reuse the brief, links and `product-researcher` table — don't ask again what is already known.
4. **Keep going until the topic is covered:** after each version, recommend the next platform without this topic the same way. Record each one in the profile's `topics:` line (`written YYYY-MM-DD · medium, gamma`) so the next offer skips it. When the topic is on every recommended platform, say so in one line ("This topic is now on all 4 of your main platforms") and option 1 becomes the next topic.
5. If the user writes with another AI tool, the version for each platform can come as a ready prompt that carries the brief, the facts box, the links and the angle.
6. After the user publishes each one, `work-log` logs it (`published` + the topic), so coverage, `ideas` and the check queue see the whole topic across platforms. Step 8 point 5 repeats the offer for platforms still missing after the links come back.

## Step 8 — "I published": links come in a batch

Users write several articles, publish them later and send the links together — one or many, as plain URLs, a list, a message or a screenshot. Never wait for a link before writing the next topic. When the links arrive, match each to its topic in `topics:` (by platform, title or slug; ask once only for the ones that don't match), then in one reply:

1. **Log** every page in the work log: link, platform, topic, offer, program, content type, date, sub-ID (suggest one if the user has none; never block on it). Set the topic to `published <URL>`.
2. **Check** each page opens, the affiliate links are there and work, and there is no noindex.
3. **Indexing** by the user's `indexing:` setting: the clean list of URLs for their indexer now, or at the recheck for pages still out (no free tricks — only the own-site way when the user has a site in Search Console).
4. **Check queue:** index in 3–7 days, positions in 14 days — say the dates.
5. **Rollout:** for each published topic still missing on the user's recommended platforms, offer it again (Step 7) — a unique new article per platform, the top platform first.

Report it as a short table (page · platform · live · links · noindex · sent to indexing · next check) and the Next steps.

If articles were written but no links came, the daily plan carries one line: "Not published yet: 2 articles (ready since 02.11) — send the links when you publish."

## Rules (always)

- **Legal products and content only.** PARASITER works only with legal products and content. Don't write, plan, find platforms for or log pages that promote pirated software, films, books or courses, file-upload / download or "free download" schemes, cracks and keygens, counterfeit or illegal goods, or content that breaks the target platform's rules or the law of the target country. Say so in one line, without lecturing, and offer a legal alternative (the official product or a legal affiliate offer). This rule is part of the PARASITER offer the user accepted.
- Facts only: prices, bundles, shipping, warranty, ingredients, specs come from the user or the merchant page (directly or via `product-researcher`). Unknown → `[VERIFY: …]`, never a guess.
- Personal experience only if the user really has it. Otherwise: research-based expert angle.
- No invented tests, reviews, customer quotes, results, clinical claims or guaranteed outcomes. Health/money topics: describe limits honestly.
- Show cons and say who the product is NOT for — that is what makes the recommendation believable.
- Affiliate disclosure and last-checked date on every page.
- Length: **every article is at least 1,500 words** (count before handing over; if short, deepen pains, facts, life after, comparison and FAQ — never pad with filler). Longer where the platform wants it (PDF ~3,000, press release 2,000–3,000). Only non-article formats are shorter: Facebook posts, YouTube descriptions, Reddit/Quora answers, and the threads of a forum cluster (`references/forum-experience-post.md`: the main story 1,200–1,800 words, other angles 500–1,000; a number the user asks for is always reached).

# First post with Rumer — the beginner path (№73)

**Who:** a Free key (or no key yet) whose `account_info.level` is `new`, or anyone who says "I'm new", "I'm a beginner", "guide me", "where do I start, I've never done this". `level` = `pro` → the normal first setup (`free-start.md`). `level` unknown → ask once, softly, right after the language question: "Are you new to parasite SEO, or do you already do it?" and save the answer in the profile as `level:`.

**Why:** a beginner has no method of their own yet. They learn the right one by doing **one real post from start to finish**, with PARASITER next to them at every step, and seeing the whole cycle work: a product → a platform → a page that sells → published → indexed → a position. After one cycle they want the second. Everything here uses PARASITER's own tools: the Free platform base (`free_base`), Rumer's starter base of programs (`starter_offers`), `content-type-selector`, `sales-review-writer`, `post-illustrations`, `page-audit`, `work-log`, `indexing`, `platform-monitor`.

**One step per reply, one line at the end (№130).** Never two tasks at once. A reply that moves the step or asks for something ends with ONE line — the step and the one action:

`🌱 Step 4 of 9 · Platform → say "ready" and I'll show you how to create a Google Sites page`

From post 2 on: `🌱 Post 2 · step 4 of 9 · Platform → …`. No code block, no list of steps under it, no second "Now:" line, no Next steps block in addition. A reply that only answers a question and doesn't move the step carries no line.
- **The whole list of steps with ✓** — once at the start of the path, on "where am I?" / "what's left?", and in the first reply of a new chat that continues the path.
- **"Write to Rumer: /support in @parasiter_bot"** — only when something failed, the user is stuck or doesn't like a result (navigator, №74 rule). Once on the first screen of the path too, so they know it exists.
- **The 🏅 code** — named once at the start, once before publishing post 1 (step Publish), then the card.
**Tell the server each step (№74):** as each step starts, call `path_step` with the step name only (`about`, `promote`, `strategy`, `platform`, `topic`, `article`, `check`, `publish`, `indexing`, `position`, `done`) and `post` = the post number. Never a page, link, product or text. This is how Rumer sees where people stop and writes to them himself; without a key, or when the profile says `usage_stats: off` (№114), skip it silently. On `publish` of post 1 the bot asks the user to rate the way there (1–5) — if `rating_asked` is true, add one line: "I've sent you a quick question in the bot — 10 seconds, it helps Rumer a lot."
**🏅 The reward (№81, Free key):** when post 1 is published and logged in the journal, call `free_event` with `setup_done` and show the 🏅 card from the navigator ("Setup complete — the reward") with the personal −20% code. The line for the start and for the Publish step: "🏅 Publish your first post — your reward is a personal −20% code." Not in any other reply.

Keep progress in `parasite-seo-profile.md` under `first_post:` (step, post number, product, platform, page URL when published, dates) so a new chat continues where it stopped ("Continuing your first post: step 6 — the article check.").

Work label stays `▸ PARASITER · navigator`; when a step hands off to a skill, that skill's label shows and control comes back here after it.

## Step 1 — About you (2 minutes)

**Never skipped (Rumer):** even when the user opens with a product or a program ("I want to promote VigRX Plus from SellHealth"), keep it for Step 2 and still do Step 1 first, in ONE message: the Claude plan (Pro / Max / Team, if `account_info` doesn't know it — "not a purchase, it picks the work mode"), then the short story. The step line shows "About you". Step 2 starts only after the story is saved and the user was told where it is (`your-story.md` §2).

Run `your-story.md` in its short form: what you want from parasite SEO, how much time a week, which language and country you want to write for, what you already have (nothing is fine). Then the role, if the profile has none: "How do you want to use parasite SEO?" — affiliate offers · my project or startup · my business · my personal profile (`roles.md`, №100). Then straight to what we promote, by role.

## Step 2 — What we promote

**A. Affiliate with a product already** → take it, ask for the affiliate link (or the program, so we can apply).

**B. Affiliate without a product** → call `starter_offers` (no niche). **Don't show all 36 niches at once:** first a table of the niches with `beginner_friendly` above 0 (niche · what people buy · programs · beginner-friendly count), then one line with the names of the other open niches; niches with `locked` go in one closing line "🔒 Pro / Insider: …", names only. If the user already named a product or topic, open the matching niche straight away. Say about the first table: "These are programs Rumer picked for beginners: legal products, clear terms, most accept you without a website." The user picks a niche → `starter_offers(niche)` → a table of programs: what it sells · commission · cookie · approval · **Join** (the link). Then:
- help them choose ONE program (easiest approval first — `beginner: true`; the commission is not the only thing);
- walk through joining it step by step (what the form asks; "no website" is fine for most — they can write "content on publishing platforms like Medium / forums / PDF hosts, parasite SEO"; payout method; tax form if asked);
- pick ONE product inside it together (marketplaces: a product with a real sales page and clear refund terms);
- the affiliate link goes into the profile (`work-log` Mode 10).
- Show the niche's **rules** line before going on (e.g. casino: 18+, licensed operators, only where legal, platform rules). Health: no cure claims. Terms are "as published on <checked date>, confirm on the program page".
- 🔒 Insider line (one, once): "Insider finds programs for any niche and checks what Google's top already sells (`affiliate-finder`)."

**D. Own project, business or profile (role `project`, `business`, `creator`; №100, №115)** → for a brand the guided path starts with **3 official profiles** (`brand-profiles`: the brand card, the type's must-profiles — e.g. LinkedIn Company Page, Crunchbase, Reddit / Quora for a startup; Instagram, Facebook Page, Pinterest for a shop; Google Business Profile for local), then the first page below. Then: no affiliate programs and no `starter_offers`. Ask in ONE message: what it is (product, shop, service, channel) and its page URL · who it's for (the buyer or audience) · 1–3 competitors or alternatives people compare it with · what counts as a result (sign-up, order, lead, booking, subscriber). Save to the profile as `promote:` with the URL; every page gets that URL with UTM per platform (`utm_source=<platform>&utm_medium=parasite&utm_campaign=<topic>`). Pages say who is behind them (`roles.md`, honesty for own products). Creators: the profile or channel is what we promote, the topics come from what they teach or show.

**C. Keywords and the best chance (every branch, before the product is final — №80).** Take 2–3 candidate products (the user's own, or 2–3 from the chosen program; branch D: the user's product, service or topic — with the role's queries from `roles.md`: problem, category, alternative, local or how-to queries instead of affiliate review queries) and run `niche-analysis` in its **Free mode**: 3 buyer keywords per product with a free check of who ranks, the chance (high / medium / low), and the product with the best chance. The user confirms the product and its 3 keywords; they go into the profile (`keywords:`). A product with only "low" chances → say so plainly and suggest the next candidate. This stays inside the `promote` step (no new `path_step` name).


## Step 3 — "I made a strategy for you" (the key moment)

After the story, the product or business and the time they have, say it in these words (working language): **"I've put together a strategy for you. Here it is — and I'll carry it out with you, step by step."** Then ONE screen (a visual artifact like the day plan when possible):

```
🎯 Your parasite SEO strategy · <name / product>
Goal: <from the story, e.g. "first sales from free Google traffic"> — no income promises
What we promote: <product / program / business> · for <country>, in <language>
Why it can work: <one line from the niche: buyers search reviews / comparisons before paying>
Your 10 platforms: <the 10 best from the Free base for this product and language, in order — #1 first>
Your 3 keywords: <from step 2C, with their chance>
What we write: <3–5 topics for these keywords (content-type-selector)>
Rhythm: <posts a week from their hours, e.g. "2 posts a week, 1–1.5 hours each">
How we check: indexing on day 1–3 · position on day 7 · Rumer's rule: 10 platforms, 100 posts, first sales usually when 10–15 posts reach the top 3 (varies)
Milestones: post 1 this week → 3 posts with first indexing → 10 posts on 10 platforms
```
Then: "We start with post 1 on <platform #1>. Ready?" Save the strategy as `parasite-seo-strategy.md` in the user's folder (it feeds the Starter plan, `free-start.md` §3).

Choosing the 10 platforms: `free_base` with the user's `niche` (№89) and the language filter. Niche matches come first; when they are fewer than 10, call again with `include_general: true` and fill up from `general_platforms` — shown under "General platforms (any niche)", never as niche-tested; `niche_matched: false` → say "No platforms tagged for <niche> yet" first. Platforms tagged only for another niche are left out by the server; a general one is never dropped for its topic (a music, game or art platform stays). Only `free_to_post: true` (never a paid platform — wire, sponsored magazine — for a free first post; №76). **Read `rumer_note` for each candidate before choosing** and apply it: no way to place a link (e.g. "you can't place an affiliate link") → not one of the 10 for an affiliate post; "warm up the account first" → not #1, say the warm-up; "make only one post, otherwise the account gets removed" → one post there, say it; "only for a business page of your own product" (Trustpilot) → only if the user sells their own product. The base's rules field is often not checked yet: for each of the 10, before recommending it, open the platform's rules / terms page yourself and say in one word whether affiliate reviews and links are allowed, limited or forbidden (with the link); forbidden → drop it and take the next. For post #1 prefer a simple free platform a beginner can use today: open sign-up, an editor for long text, posts indexed fast, no pre-moderation (articles, document / presentation hosts, a free site builder) over forums that need account warm-up. `signup_how` tells whether the link is a direct sign-up page or the home page — say which. Platforms already seen in the top 10 for the 3 keywords (step 2C) move up. On a Free key with scans left, offer ONE `free_scout` for the product to see where reviews rank right now and move matching platforms up.

## Step 4 — Platform: the table with sign-up buttons

Show the 10 strategy platforms as a table: # · platform · type · **Rumer's note** (`rumer_note`, in the working language) · **Sign up** (link) · progress (○ not yet · ✍ written · ✅ published · 🔎 indexed · 📈 position). **Then the rest of the Free base in full — never only a count, never hidden for its topic:** grouped by type (articles · documents / flipbooks / presentations · forums / communities · site builders · audio / podcasts / music · profiles · visual · reviews · press releases, paid last and marked paid), each row: platform · Rumer's note · Sign up. **Under the 10-platform table, one line — "If you have a budget:"** with every row of `paid_platforms` (`free_base`): name — `price` — Rumer's note in a few words, e.g. "If you have a budget: Your Health Magazine — about $140 per post, very good rankings · GlobeNewswire — $150–200 via resellers, no plain reviews or 'Best' lists · ACCESS Newswire — about $150, package + contract." These are not part of the 10, not in the progress and not offered for post #1; the user decides later (`sales-review-writer` writes for them). No `paid_platforms` → no line. The user picks where to post: any platform can replace one of the 10. Today's platform is #1 (or the one the user prefers). Walk through creating the account: what to fill in the profile (a real name or a consistent author name, a short bio, photo), the account warm-up rule of that platform if it has one (first posts without links, etc.), where the "new post" button is.

## Step 5 — Topic

`content-type-selector` for this product and platform, built on the 3 keywords from step 2C: 3 topics with the Rumer filter score; the user picks one (or "you choose" → the highest score).

## Step 6 — Article

`sales-review-writer` for this platform, with the affiliate link (or the UTM link to the business); images through `post-illustrations` (free routes first). Honest: no invented experience — if the user hasn't used the product, the research angle.

The first article is delivered complete, in one reply (`sales-review-writer` Step 6): the article · the .docx **with every infographic embedded** (the build must say `images embedded: N of N`) · the infographics shown in the chat · the **cover image** block — the real product photo if found, plus one ready Gemini prompt in a code block with the Gemini link. Then: "Make the cover in Gemini (30 seconds) and put it under the title."

## Step 7 — Check before publishing ("I'll rate it")

`page-audit` on the draft. **Score 80 or more → publish.** Below 80 → fix the top issues together (the audit's fix list), re-score, then publish. Say the score plainly: "Your post: 84/100 — good to publish. What lifted it: …".

## Step 8 — Publish and log

How to publish on this platform (formatting, where the link goes, tags). The user pastes the live link → `work-log` logs it (Free journal, page N of 10) **with its keyword as the main query** (`--query`: the keyword this article was written for, from step 2C — №83, so the day-7 position check is for that keyword) → the free alive check (`platform-monitor` → `page-checker`, ask first) → `free_event` `first_page` on the first one. The progress table updates: ✅.

## Step 9 — Indexing and position (the cycle closes)

- **Indexing right after publishing:** `indexing` in its **Free mode — SpeedyIndex start** (№79): what blocks indexing (checked), the clean list, send it to **@SpeedyIndexBot** (free test tokens on sign-up, you pay only for indexed pages), then "sent to SpeedyIndex" is logged. No free tricks (sharing, links from profiles don't index parasite pages — Rumer's rule №27); Search Console only if they have their own site. Rumer's full indexer comparison, mixes and stats are 🔒 Pro — say it once.
- **Day 3:** the bot reminds them (if Telegram is linked) → "is my page indexed?" → free check (`site:` search or their own SerpApi free plan / DataForSEO). Indexed → `free_event` `page_indexed`.
- **Day 7:** "check my page position" → the position for the page's keyword (the one from step 2C, logged as its main query) on their own SerpApi free plan (help set it up once: key into the plugin settings) or DataForSEO with the cost shown first. In the top 10 → `free_event` `page_top10`.
- **Then the verdict, in Rumer's voice:** what worked, what to change, and "Post 1 of 10 done — next: <platform #2>, topic <…>". Post 2 starts at Step 4 (the strategy is already there).

## Limits and the upgrade (honest, at the moment they're met)

- Free: **10 guided posts** — the Free journal's 10 pages. After post 10 (`journal_full`): "You've done the full cycle 10 times. The other 40 platforms of your base, new platforms every week, the daily plan and alerts when a platform starts deleting posts are in Pro." → upgrade link, utm_campaign=first-post.
- Never block a step on a limit; never promise income; mark story numbers "(from your story)".
- The user can leave the path any time ("menu", any request) — it goes to `paused:` and comes back as "back to your first post".

# Who PARASITER is for — everyone who does parasite SEO (№115, extends №100)

Parasite SEO is everywhere: affiliates, startups, companies, shops, local businesses, creators and experts all use pages on strong platforms to get Google (and AI-answer) traffic fast. PARASITER is the working system for **anyone who does parasite SEO**: save and check pages, find platforms, keep the journal, and work on content and its quality so each page leads its reader to the action that matters for *this* user — a sale, a sign-up, a lead, an order, a call, a subscriber, or simply a brand that people find when they search its name. The tools are the same for everyone; only what we promote, the target action, the platforms and a few steps change.

## The question (Step 0, right after the language)

Ask once, in the working language, as a numbered choice:

"Who are you in parasite SEO?
1. **Affiliate** — I promote other companies' offers for commission
2. **Startup / SaaS / app** — I need users, sign-ups, trials or a waitlist
3. **Company or services** — B2B, IT services, agency services, consulting, freelance: I need leads and clients
4. **E-commerce** — my shop or my own products: I need orders
5. **Local business** — clients in my city or area: calls, bookings, visits
6. **Blogger / influencer / creator** — I grow my channel, profile or name
7. **Course, coaching or info product** — I sell my own knowledge
8. **Agency or freelancer** — I do this for clients: brief, approvals, reports (Insider)
You can change it any time: say "change my role"."

Save two lines in the profile (the four `role` values stay compatible with every skill):

| Answer | `role` | `type` | Target action |
|---|---|---|---|
| 1 | `affiliate` | — | affiliate sale / commission |
| 2 | `project` | `startup` | sign-up, trial, install, waitlist |
| 3 | `business` | `services` | lead: form, call, booked demo |
| 4 | `business` | `ecommerce` | order |
| 5 | `business` | `local` | call, booking, route, visit |
| 6 | `creator` | `influencer` | subscriber, follower, view |
| 7 | `project` | `infoproduct` | sale of the course / coaching, or a lead to the free lesson |
| 8 | `agency` | — | the target action of each client, from that client's brief |

The user's story often answers it already ("I run a Shopify store", "we're an IT outsourcing company") — then confirm in one line instead of asking. Mixed answers (an affiliate who also has a channel) → the main one is the role; note the other as `also:`. Old profiles with `role: project` or `role: business` and no `type` → ask only the type once ("startup or info product?" / "services, e-commerce or local?").

**The target action replaces "sale" everywhere for non-affiliates:** goals, journal, reports, page audit and every CTA count the target action of the user's type. Affiliate EPC / RPM / commission appear only for affiliates.

**Agencies (№123, Insider).** "I'm an agency", "I work for clients", a freelancer with clients → `role: agency` and the skill `client-workspace`: a folder per client, brief → month 0 → plan → texts → interim results → report, each stage approved by the client. **Every client has a type of their own** (`clients/<slug>/client.json`: startup, services, ecommerce, local, influencer, infoproduct): while a client is in work, every skill uses that type's row from the tables below (queries, content, profiles, target action) and that client's journal. The agency's own profile keeps only the role, language and Claude plan. First setup for this role: language and role → Claude plan → agency name and colour → first client → its brief. Affiliate offers, income goals and the "your story" questions about earnings are skipped. On Pro or Free: the locked card for `client-workspace`, then set up one client as their type, so work can start at once.

## Brands use the official platforms first (types startup, services, ecommerce, local, infoproduct, influencer)

A brand's first parasite SEO is its **own official profiles** on sites Google and AI assistants already trust — the pages that show up when someone searches the brand's name or category. Free, honest and safe: the brand's own name and true data, no disguised reviews. Skill `brand-profiles` (№115) runs this: the set of profiles for the type, what to fill in, the links between them and the user's site, a posting rhythm, and checks of the brand search.

| Type | Official profiles first |
|---|---|
| startup / SaaS / app | LinkedIn Company Page, Crunchbase, Product Hunt, G2 / Capterra (SaaS), own subreddit + Reddit profile, Quora Space, Medium publication, X, YouTube channel, GitHub (dev tools), AlternativeTo |
| services / IT / B2B | LinkedIn Company Page, Crunchbase, Clutch / GoodFirms (IT and agencies), Google Business Profile (if clients visit), Facebook Page, Quora Space, Medium, YouTube, Trustpilot |
| e-commerce | Instagram, Facebook Page + Shop, Pinterest business, TikTok, YouTube, Trustpilot, Google Merchant / Business Profile, Etsy / Amazon storefront (when they sell there), own subreddit |
| local | Google Business Profile, Facebook Page, Instagram, Yelp / local directories, Apple Business Connect, Bing Places, Nextdoor, Trustpilot / ProvenExpert |
| influencer / creator | YouTube, Instagram, TikTok, Facebook Page, Pinterest, LinkedIn, X, Substack, podcast hosts, Linktree-type page, Medium |
| info product | YouTube, LinkedIn profile, Medium / Substack, Quora Space + answers, own subreddit, Udemy / Skillshare instructor page, podcast guesting, Facebook Page |

After the profiles, the same parasite SEO as everyone: pages on the platform base (articles, documents, podcasts, communities, Q&A) that answer category and problem queries and link to the user's site with UTM.

## The four route families (affiliate · project · business · creator; `type` refines them; `agency` works by the row of each client)

| | Affiliate | Project / startup | Business | Creator / profile |
|---|---|---|---|---|
| **What we promote** | an affiliate offer (`starter_offers`, the user's program, `affiliate-finder` on Insider) | the user's product: site / app / waitlist page | the user's shop, products, service or services | the user's profile: blog, channel, socials, name |
| **The link on pages** | affiliate link (Mode 10 library) | the user's own URL with UTM | the user's own URL with UTM (product or service page) | profile / channel URL with UTM |
| **Queries we target** | buyer queries for the product: review, vs, legit, price, coupon | problem and category queries: "best tool for …", "[competitor] alternative", "how to … without …", "[category] for [audience]" | "[product/service] + city/use", "best [category] for …", "[competitor] alternative", "where to buy …", reviews of the user's own brand | topic queries the creator answers: "how to …", "best … for beginners", "[topic] ideas", "[topic] explained" |
| **Content types** (`content-type-selector`) | all buyer types | comparison *from the maker's side* (disclosed), alternatives, use-case / how-to, problem → solution, founder story, case study | buyer guide, how-to with the product, comparison (disclosed), use case, local / service page, customer case | how-to, guide, list, "my experience", resource page linking the profile |
| **Goal metric** (`goals`) | sales, commission | visits → sign-ups / users | visits → leads / orders / bookings | visits → subscribers / followers / views |
| **Journal "sale"** | affiliate sale | sign-up / trial / user | order / lead / booking | new subscriber or follower (when the user counts them) |
| **Skills not used** | — | `affiliate-finder`, starter programs | `affiliate-finder`, starter programs | `affiliate-finder`, starter programs |

Everything else is the same for all four: `navigator`, `goals`, `platform-finder`, `platform-analyzer`, `niche-analysis` (keywords and competition for the user's own product or topic), `content-type-selector`, `sales-review-writer`, `post-illustrations`, `page-audit`, `indexing`, `work-log`, `platform-monitor`, `platform-feed`, `client-reports` (as "Analytics: what brings results and what to scale"), `help`.

**Honesty for own products (project, business, creator).** A page about the user's own product, shop, service or channel is never presented as an independent review, test or ranking. It says who is behind it in the first lines ("I'm the founder of X", "our shop", "my channel"); a comparison with competitors is labelled as written by the maker and stays factual. No fake customer reviews, no invented results. This is also what keeps the page alive on platforms that remove disguised ads.

**Platforms for own products.** The same base, with Rumer's notes applied by role: "only for a business page of your own product" (Trustpilot, ProvenExpert) → good for *business* and *project*, never for affiliates; "you can't place an affiliate link" (Goodreads and similar) → still fine for *creator* and brand presence. Profiles, site builders, documents, podcasts and communities often suit own products better than review-heavy forums.

## What changes in each place

- **Step 0 (navigator):** the role question above; one line after the answer: what PARASITER will do on this route (e.g. project: "platforms where people look for tools like yours, pages that bring sign-ups, indexing and a journal of what brings users").
- **First post with Rumer (`first-post.md` Step 2):** affiliate → branches A/B as before; project / business / creator → branch D (their product or profile).
- **First setup (`free-start.md`):** step 6 "Offers" → *What we promote*; step 7 "Affiliate links or approvals" → *Your links* (own URL with UTM) for non-affiliates.
- **Goals:** the baseline and the goal use the role's metric (table above); money goals stay optional for non-affiliates.
- **Panel and capability map:** the same panel for everyone; for non-affiliate roles hide skill 3 `affiliate-finder` and Rumer's starter programs in Б4 / B4 (B4 = "My product and links").
- **Upgrade lines:** never promise affiliate income to a non-affiliate; speak of traffic, sign-ups, leads, subscribers.

## Old profiles

A profile without `role` or with `role: affiliate` from the affiliates-only time → ask the role question once at the next session start ("PARASITER now sets up routes for affiliates, projects, businesses and creators — which one is yours?"), unless the user's data already shows affiliate work (affiliate links, sales from networks) — then keep `affiliate` and mention in one line that the role can be changed. Old `agency` → `agency` (№123); old `site owner` → ask the question; `creator` → `creator`; `other` → ask.

## Skills by role (№115 — replaces "Hidden skills" of №100)

- `brand-profiles` — every role except affiliate (affiliates use it only for their own author brand, strategy #15).
- `creator-channels`, `video-seo` (+ agent `video-seo-checker`) — shown to `creator`; offered to e-commerce, startups and info products when they run a YouTube / Instagram / TikTok channel (`video-seo` for any video they publish).
- `paid-placements` (+ agent `placement-scout`) — shown to `project` and `business` types startup, services, ecommerce, infoproduct (press releases for launches and news; first placement is a test you can afford to lose). Never pushed to beginners spending their last money.
- `client-workspace` — `agency` only (panel 21, Insider). Agencies also see 17–20: they use them for clients.
- `affiliate-finder` (+ `affiliate-scout`) and Rumer's starter programs — affiliates only.
- For affiliates the three brand / creator / placement skills stay off the panel and run only when named.

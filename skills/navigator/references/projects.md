# Projects — several businesses in one PARASITER (№153)

One user often runs more than one thing: affiliate reviews and their own service, two shops, a channel and a course. Each is a **project** with its own role, journal, links, goals and tasks, so numbers, plans and texts never mix. Triggers: "new project", "my projects", "projects", "switch to …", "P" / "П"; "новый проект", "мои проекты", "переключись на …"; "новий проєкт", "мої проєкти", "перемкнись на …".

Pro and Insider: no limit. Free, expired or no key: one project (`new … --plan free` answers `free_limit`) → the locked card (`upgrade-showcase.md` §2): "Your second business in its own project: own plan, journal and goals." Existing projects stay readable on any plan.

**A project is the user's own business.** A client's business, where somebody else approves the work → `client-workspace` (agencies, Insider).

## Files
- The user's PARASITER folder is the first project. Nothing in it moves or changes.
- Every other project: `projects/<slug>/` with the same `parasite-seo-*` files. The list and the project in work: `parasite-seo-projects.json`. Nothing goes to the server.
- Script: `../scripts/projects.py` (all commands at its top). Never edit the JSON by hand. No code execution (a normal chat with the connector) → say once that projects need the full plugin in Claude Code; in the chat, work on the one project the user names.

## RULE for every skill
1. `parasite-seo-projects.json` exists → run `projects.py where` on the first PARASITER step of the session and after every switch. **Run every script and read every `parasite-seo-*` file in the `folder` it returns** (also `.parasiter-tmp/`, `tasks.html`, `plan-today.html`, reports). No such file → one project, work as always and don't mention projects.
2. Name the project in the work label: `▸ PARASITER · work-log · My Service`.
3. **Profile in two layers.** From the first project's profile, for all projects: working language, `claude_plan`, `agents`, `parasiter_plan`, `key_seen`, `usage_stats`, `tried`, `mode`, `indexing`, tools, hours, `top10_seen`, `gir_seen`. From the project's own profile: `role`, `type`, niche, what we promote, country and content language, `topics`, `setup`, `paused`, `visuals`, author. Save each line where it belongs.
4. The request clearly belongs to another project (its product, its site, its page) → say so in one line and ask: "This is **My Service**. Switch?" Never log a page, sale or task into the wrong project. A page logged by mistake: log it in the right one and mark the old row `moved`.
5. **Never mix:** affiliate links in the service's pages, the service's results in the affiliate report, one project's goals in another's plan. Commissions and sign-ups are never added up.
6. Monday check-in, "my month", exports of sales: for the project in work. Several projects → ask which one, or do them one by one. A summary for Telegram is sent for the first project unless the user asks for another.
7. Scheduled page checks: one pass per project, each in its own folder.

## What the user says → what to run
| User says | Do |
|---|---|
| "new project: My Service, https://…" | `new "My Service" --type startup --site …` (type from `roles.md`; not clear → ask it in one question), then "Starting a project" |
| "my projects", "P" | `list`, then the page: `page --lang <language>` |
| "switch to My Service", "switch to 2" | `switch …`, then one line: where this project stopped (`paused`, `setup`) and its first task |
| "what do we do today?" with several projects | `list`: one line per project (new pages in 7 days, to check, urgent tasks), then today's plan for the project in work. Time for today is one for all projects: ask how to split it, once, and save it as `split:` in the first profile |
| "call my first project Supplements" | `set main --name "Supplements" --type affiliate` (offer this once, when the second project is created) |
| "the pixel is on", "blog is ready" | `mark "My Service" pixel done` |
| "where else can I post this project?" | `platforms`: platforms the other projects use and this one doesn't. Candidates only: check the rules for this kind of page, the user picks |
| "close this project" | `archive …` (files stay; `restore` brings it back) |

## How it is shown
The page `projects.html` has a card per project: parasite pages, pages on the own site, new in 7 days, in Google, to check, urgent tasks, and the launch checklist. Artifacts available → ONE private artifact "PARASITER · My projects", its URL saved with `page --artifact <url>`, always updated at the same link. Claude Code → open it in the browser. In the chat: a short numbered list, ★ at the project in work.

Numbers come from the journal. "Not checked" stays "not checked": never write growth, traffic or positions that were not measured.

## Starting a project
Affiliate project: the usual setup without the steps already answered for the first project (language, environment, Telegram).

**Own product (every other type): the launch plan.** Rumer's principle: parasite SEO works as part of one system. **The site** is the official source. **Official profiles** are the channels of the brand. **Parasite pages** are the outside places that talk about it. **Ads** bring back those who came and find new people. Ask in one message: site and its age, what exists already, who the buyer is, the target action, hours a day. Then show the plan below with what is done, and after the user's yes add the open steps to the project's task plan (`tasks.py add`, in the working language, run in the project's folder).

| Step (`mark`) | What to do | Who does it |
|---|---|---|
| `site` | One page that says what it is, for whom, the price and the target action; meta title and description, breadcrumbs, internal links | the user's Claude with their repo or CMS; page-audit checks it |
| `search-console` | Verify the site, send the sitemap. Inspection requests have a daily limit: the important pages first | user |
| `analytics` | GA4 or another counter with the target action as an event; UTM on every outside link | user |
| `pixel` | Meta pixel from day one if ads are planned: the audience collects while parasite pages work. Consent banner where the law asks for it | user |
| `schema` | Organization, Product or SoftwareApplication, Article, Breadcrumb; `sameAs` with the official profiles. Only true data, no invented ratings | user's Claude |
| `blog` | First articles on buyer and problem queries, each useful on its own. Pace by what can be checked, not by a number: mass pages made only for ranking break Google's spam rules | content-type-selector → sales-review-writer → page-audit |
| `profiles` | Official profiles for the type, filled the same way everywhere | brand-profiles |
| `competitors` | Who ranks for the queries and on which platforms they stand | niche-analysis (Insider: with the user's SEO account) |
| `platforms` | The list of places for this product, not only the top ones; the user picks | platform-finder, `platforms` |
| `parasite` | Outside pages: reviews of the topic, answers, documents, cases. Every page says who wrote it | the usual writing cycle |
| `ads` | Retargeting of site visitors first, then a small test on a new audience. Last step: when there are pages and an audience to work with | user; PARASITER prepares texts and UTM |

**Daily rhythm:** blog or site · parasite page · profiles. One idea becomes three formats, never three copies. Log every piece: own site as `own-site`, profiles and outside pages by platform.

**Baseline on day one:** what Google shows for the brand name, positions for the main queries, visits, pages in Google. Without it the growth can't be shown later.

No promises of positions, traffic or income. Outside platforms remove pages and Google acts against site reputation abuse: keep every text, spread the pages.

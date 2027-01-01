# How the software lets a post through (№154)

From Rumer: when a breakdown is about a forum or a community, understand first how the post got there, look at the software and know at once what you are working with and which general rules apply. Two posts with the same text can have different fates, because the software often checks the author as well as the text.

Free. Runs in every breakdown of a forum or community, before any advice to post and before any text is written for that site.

## 1. Read the software
`../../platform-finder/scripts/enginescan.py identify <post URL>` (page code, footer, address). No shell or the site is closed to it → the page's footer, the address shape, or a screenshot from the user. Not recognised → say so and skip to step 3.

## 2. What each software can do
These are abilities from the software's own documentation or support forum (read 2027-01-01). Which of them a site has switched on, and with which limits, is the owner's choice and is not visible from outside.

| Software | What can hold or hide a post | What the author sees |
|---|---|---|
| Telligent (Verint Community) | Text: number of links, forbidden words, number of email addresses, Akismet. Author: posting frequency by account and by IP, similar texts in a short time, an account marked as abusive (every new post is hidden), moderated accounts. Trusted roles and the top of the reputation list can be exempt | The post is hidden, a message with an appeal link. No appeal → the post is deleted later |
| XenForo | Spam phrases (a site can add links to them) and Akismet. Phrase checks cover only the first few messages of a user. Flood limit | Rejected at once, or waits for approval |
| Discourse | New users (trust level 0): a limit on links in one post, on topics on the first day, a check for typing too fast, limits on links to one domain. They ease after some reading time on the site | An error with the reason, or "needs approval" |
| phpBB | Group "Newly Registered Users": the first posts usually wait for a moderator until the post limit is reached | "Waits for approval" |
| Invision Community | Approval for a whole group or for its first posts, Spam Defense score at sign-up, a rule for posts with links, hiding after member reports | Hidden, or "needs approval" |
| Others (vBulletin, MyBB, Khoros, NodeBB, wpForo, Xenforum…) | Not studied yet: say so, go to step 3, look for the software's own documentation on moderation | — |

## 3. How the live post was made
Open the example the user gave, or a fresh live promo post. Write down facts only: age of the post · words · number of links, the same address or different ones, how the link looks (bare address, short anchor, long keyword phrase), where it stands · headings, tables, FAQ, images · rel · is it visible to a guest. The user has a post that did not pass → the same facts for it, side by side.

## 4. Why one passes and another doesn't
- A difference that both posts share is not the reason. The live post has what a text filter looks for (many links, "click here", an affiliate link) and still stands → the text is probably not what decides, look at the author side.
- Ask once what the user saw: an error at once, "waiting for approval", or the topic just did not appear. It tells the kind of check.
- Answer with a level: **seen** (on the page) · **documented** (the software can do it) · **likely** (our conclusion). Never present a conclusion as the site's setting.
- **Rumer's or the user's own experience with this site** (`platform_get` note and guide, the user's journal) goes above the general table, named as experience.

## 5. What to advise
- What the rules allow: follow the format that stands there, warm up the account with real answers, post once, check as a guest, appeal once.
- A post was hidden → do not send it again: similar texts and frequency are checks of their own and hurt the account.
- Never advise a second account, another IP, disguised words or links, or anything else that hides promotion from moderators. Say that this is the limit, and offer another platform.
- The site's rules forbid promotion → say it before the steps.

## In the report
```
How it lets posts through: <software> · checks the text / the author / both · <seen / documented / likely>
Live post: <age> · ~N words · N links, <how they look> · <tables, FAQ>
Before you post: <2–3 things for this site>
```
Found something new about a site → offer to save it: the user's own base (`work-log` `platform-set … --note`), and for Rumer's key the platform's note and how-to-publish card.

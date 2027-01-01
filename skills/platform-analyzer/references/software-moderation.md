# How the software lets a post through (№154)

From Rumer: when a breakdown is about a forum or a community, understand first how the post got there, look at the software and know at once what you are working with and which general rules apply. Two posts with the same text can have different fates, because the software often checks the author as well as the text.

Free. Runs in every breakdown of a forum or community, before any advice to post and before any text is written for that site.

## 1. Read the software
`../../platform-finder/scripts/enginescan.py identify <post URL>` (page code, footer, address). No shell or the site is closed to it → the page's footer, the address shape, or a screenshot from the user. Not recognised → say so and skip to step 3.

## 2. How each software moderates
Read on 2027-01-01. **[code]** = the default in the software's own source code · **[docs]** = the maker's documentation or staff · **[forum]** = the software's support forum. A default is what a new forum starts with; the owner can change it, and that is not visible from outside. Say "by default", never "on this forum".

### The same on almost every forum
1. **Three gates:** sign-up (captcha, lists of known spammers such as StopForumSpam, email) → the post itself (new account, links, words, antispam) → members' reports after it is live. Passing the second gate says nothing about the third.
2. **New accounts are checked hardest.** The first 1–5 posts decide. After that most software looks far less.
3. **Links from a new account** are the most common reason: a limit, a queue, or the link is cut out.
4. **Speed and repeats** are counted apart from the text: the same post twice, or many posts in minutes, is a reason of its own.
5. **A hidden post is often visible to its author.** Always check as a guest, in a private window.
6. **Rules almost always forbid spam** and let staff delete anything without notice. Software letting a post through is not permission.

### XenForo · e.g. Siliconera, eWebDiscussion, PEB Forum, GFC Forum, MotorWorld
- Checks only the **first few messages** of a user against spam phrases set by the owner; a phrase can be any link. Result: refused, or waits for approval. [docs]
- Akismet can send a post to the approval queue. Flood limit between posts. [docs]
- Sign-up: StopForumSpam, lists of bad IPs, a timer for forms filled in too fast, captcha. [docs]
- New members can be set to "always moderated" by the owner. [forum]
- **Site rules:** 7 of 7 XenForo forums we read (eWebDiscussion, GFC Forum, MotorWorld, The Ultimate Jeep, Data Medics, ServeTheHome, Siliconera) use the same standard text: no "spam or spam-like" content, content may be sent to antispam services, staff may remove anything or close access with or without notice. Expect this text on a XenForo forum; the address is usually `/help/terms/`. Check for extra forum rules.
- What the author sees: an error, or "awaiting approval".

### Discourse · e.g. Netlify Forums, Predator: Hunting Grounds
- New user = trust level 0. Defaults: **2 links** in a post, 5 images, 2 mentions, **3 topics** and 10 replies on the first day, 3 replies in one topic, 30 seconds between posts. [code]
- **Links to one outside domain: after 3 such posts** by a new user the software treats them as spam. [code]
- **Typing too fast:** a first post made in under 3 seconds of typing (a pasted text can look like that) silences the account until staff look at it. On by default. [code]
- The same text again within 5 minutes is refused. [code]
- 3 different members flagging a new user's posts as spam silence that user. Flagged posts are hidden automatically. [code, docs]
- Owners can add: approval of first posts, watched words and links, AI spam detection (on by default on most Discourse-hosted plans). [docs]
- Trust level 1 lifts the new-user limits: by default 5 topics opened, 30 posts read, 10 minutes of reading. Links of users get nofollow. [code]
- Site rules: `/guidelines`, `/faq`. Netlify: don't spam, moderators do not preview new posts, enough flags remove a post. Predator: no spam, no repeated posts.

### phpBB
- New members sit in the group "Newly Registered Users" and **their first 3 posts wait for a moderator** (default of version 3.3; older ones differ). [code]
- No limit on links per post by default, 15 seconds between posts. [code]
- What the author sees: "the post will be visible after approval".

### MyBB
- By default new members' posts are not held and links are allowed; **60 seconds between posts**; posts written within 60 minutes of each other in one topic are merged. Links are nofollow where the owner turned it on. [code]
- At most 2 sign-ups from one IP in 24 hours. StopForumSpam exists, switched off by default. [code]
- Owners can hold the first post through a plugin or group promotion. One button deletes everything a spammer wrote and bans the account. [docs]

### NodeBB
- **Approval queue is on by default:** a post waits when the author has no posts yet, has reputation below 1, or is not allowed to post links. One upvote helps. [code]
- New user (reputation below 3): 120 seconds between posts. [code]
- The owner can demand reputation before links are allowed. [code]

### wpForo (WordPress)
- **First 3 posts** = new user under hard scanning, most of them wait for approval. [docs]
- When the owner sets a minimum of approved posts for links, **links in earlier posts are deleted for good** and read "[deleted link]". [docs]
- Flood limit by default: 5 posts a minute, 30 an hour, then the post is refused. [docs]
- Also after the new-user stage: several similar posts and outside links can send a post to approval. [forum]
- A post waiting for approval is visible only to its author and the staff. [forum]

### Invision Community · e.g. Yu-Gi-Oh Card Maker, Africa Twin
- Owner can hold everything from a group, or only its first posts. [forum]
- A rule for links can hide every new post with a link; by staff's answer it can't be set for new members only. [forum]
- Spam Defense scores a person at sign-up. Members' reports can hide a post automatically. [docs]

### vBulletin
- Posts of chosen groups wait for a moderator; the maker's own guide shows "first 10 posts of new users". An antispam service can be connected. [docs, forum]

### Flarum
- The core has no first-post check. Common extensions: approval of the first posts, Akismet, StopForumSpam. [docs]
- The Anti-Spam extension watches new accounts for links outside a list, emails, phone numbers, blocked words, repeats and more than 5 posts in 10 minutes. [docs]
- Outside links are "ugc nofollow". [code]

### WoltLab Suite · e.g. DGLZ Forum
- StopForumSpam check at sign-up is on by default, email confirmation too. Word filter, moderation rights by group. Outside links are "nofollow ugc". [code]

### Telligent (Verint Community) · e.g. Renesas
- Text: number of links, forbidden words, email addresses, Akismet. [docs]
- Author: posting frequency by account and by IP, similar content in a period, an abusive mark (every new post is hidden), moderated accounts. Trusted roles and top reputation can be exempt. [docs]
- A hidden post: message to the author with an appeal link; without an appeal the post is deleted. [docs]

### Khoros · big brand communities
- Every new message is tested for spam in the background; spam goes to a quarantine that staff can review. Staff marking a user's content as spam removes all of it. [docs]

### Xenforum (app for Shopify shops) · e.g. Cutler Club
- Uses Akismet; by the maker's words it can mistake normal posts for spam and **switch an account off for a time**. Owners can restrict unverified users. [docs]
- Accounts are customer accounts of the shop. Cutler Club's rules forbid self-promotion and marketing spam.

### Not known
ActiveBoard, ProBoards / Freeforums, Ning, Kunena and custom-built sites: nothing confirmed. Say so, go by step 3, never fill the gap with a guess.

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

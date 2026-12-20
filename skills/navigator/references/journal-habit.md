# The journal habit — what the journal is missing (№129)

Rumer: people have old habits — publish and forget. In PARASITER everything rests on the journal: a page that isn't in it is never checked, a sale that isn't in it teaches nothing. So PARASITER itself shows what is missing, in every skill, where the person already works. Pro and Insider (on a Free key only point 2, and only while the Free journal has room).

## 1. The debts line — once per session, in any skill

On the first PARASITER reply of a session, whichever skill runs, if the user's folder has `parasite-seo-progress.csv`:

```
python3 <work-log skill folder>/scripts/worklog.py debts parasite-seo-progress.csv [--profile parasite-seo-profile.md] [--today YYYY-MM-DD]
```

It prints one line of facts (or `clean`) and the details under it. Put the line right under the work label, in the working language, then do what the user asked for — the line never delays or replaces the task:

`📓 Journal: 6 days without entries · 2 articles without a link · sales not uploaded since 8 Dec (ClickBank) · 5 pages due for a check — say "close the journal"`

- `clean` → say nothing. No journal file yet → nothing here (setup and the navigator lead to the import). No code execution → skip it.
- Numbers only from the script, never from memory or a guess.
- Once per session. The user says "not now" → silent till the next session; "don't show the journal line" → `journal_line: off` in the profile, "show the journal line" removes it.
- The navigator's session checks (`due`) already show the same facts in detail: there the line replaces nothing and is not repeated.
- Scheduled and headless runs, replies about an error, a refund or bad news → no line.

## 2. The last article — asked before the next one

Before a new article (`sales-review-writer`, Step 1), look in the profile's `topics:` for entries with status `written` and no link. The newest of them gets one question, together with the normal start of the new article, never instead of it:

"Is *<title>* live already? Send the link and I'll log it and put it on the check queue. Not yet / not going to publish is fine too."

- A link (or several) → Step 8 of `sales-review-writer`: log, check, indexing, check queue.
- "not yet" → leave it `written`, add `asked: YYYY-MM-DD`; the same article is asked about again after 3 days at the earliest.
- "won't publish" → status `dropped YYYY-MM-DD`; it leaves the debts.
- More than one waiting → name the newest, then "and N more: send all the links in one message".

## 3. "Close the journal"

"close the journal", "закрой журнал", "закрий журнал", "what's missing in my journal?" → `work-log` Mode 14: everything missing in one message, then logged in one go.

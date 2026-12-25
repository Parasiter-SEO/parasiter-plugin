# Task plan — base Б6 / B6 (№116)

The user's own standing list of everything they have to do, with priorities. It lives on the panel next to Б1–Б5 and opens with **Б6 / B6**, "task plan", "my tasks", "план задач", "мои задачи", "план завдань", "мої завдання". Every plan (Free: up to 10 open tasks; Pro / Insider: no limit).

**Not the same as today's plan.** Today's plan is built fresh every day from goals and the journal. The task plan is the list the user keeps: "register on Reddit", "upload the ClickBank export", "rewrite the VigRX page on Medium". The day plan takes from it (see "Day plan" below); the task plan never replaces it.

**Not the publication queue.** Topics to write come from `work-log` Mode 12 (`pubqueue.py`). When the user picks queue items by number right after the queue list, they go to the queue as before. A queue item can also be put on the task plan if the user says "add it to my task plan".

## Data and script
- File: `parasite-seo-tasks.json` in the user's PARASITER folder — never sent to the server (same as the journal). The server and bot don't see tasks.
- Script: `../scripts/tasks.py` (run in the PARASITER folder; every command prints the list as JSON). Numbers in commands are the numbers shown in the list: open tasks first — 🔴 urgent, 🟡 normal, 🟢 later, inside a priority in the user's order — then done ones.
- No code execution → keep the same list in the profile under `tasks:` (one line per task: `- [ ] 🔴 title · due YYYY-MM-DD · skill N`) and show it as a table.

## What the user says → what to run

| User says (any language) | Run |
|---|---|
| "add to my plan: X", "добавь в план: X", "додай у план: X", "в план задач: X", "запиши задачу X" | `add "X"` (+ `--prio high` when they say urgent / срочно / важно / терміново; `--prio low` for later / потом; `--due` from "by Friday", "до пятницы", "на завтра" → a date; `--skill N` when the task clearly is a skill's job) |
| several tasks in one message | one `add` per task |
| "Б6", "task plan", "my tasks", "план задач", "что в плане задач" | `list`, then the page |
| "done 3", "готово 3", "сделал 3", "3 сделано", "зроблено 3" | `done 3` (several numbers at once are fine) |
| "undo 3", "верни 3", "3 не сделано" | `undo 3` |
| "delete 5", "удали 5", "убери 5", "видали 5" | `delete 5` — no confirmation needed: it is one line of the user's own list; say which task was removed so they can add it back |
| "3 urgent", "3 в срочные", "3 потом", "3 обычный" | `prio 3 high/low/mid` |
| "move 4 up", "подними 4", "4 наверх", "4 первым" | `up 4` / `top 4`; "опусти 4" → `down 4` |
| "move 2 to Friday", "перенеси 2 на пятницу", "срок 2 — 20.12", "убери срок у 2" | `due 2 YYYY-MM-DD` / `due 2 none` |
| "rename 3 …", "переименуй 3 …", "к задаче 3 заметка …" | `edit 3 "…"` / `edit 3 --note "…"` |
| "clear done", "очисти сделанные" | `clear-done` (done before today go to the archive in the file) |

Unclear number ("done the Reddit one") → match the title; two matches → ask which number. A date word without a date ("Friday") → the nearest such day in the user's time zone.

"Add to my plan" / "добавь в план" + a task always means the task plan, unless the user is answering the publication-queue list with numbers.

## How it is shown
After every change: one short chat line about what changed ("Added #4 🔴 Register on Reddit — due 18.12"), then the plan:
1. **The page** — `tasks.py page --lang <working language>` → `tasks.html` (PARASITER style: KPI tiles open / urgent / due now / done this week, cards by priority with a coloured edge, due date red when overdue, linked skill, copy buttons "done N · move up N · delete N", done ones at the bottom).
   - **Artifacts available** (Claude app / claude.ai) → publish `tasks.html` as ONE private artifact titled "PARASITER · Task plan" ("PARASITER · План задач"). Keep its URL in the file: `tasks.py page --artifact <url>` the first time; afterwards read `artifact` from the JSON and republish to the SAME artifact, so the link never changes. Never a new artifact per change.
   - **Claude Code** → open `tasks.html` in the browser (`open` / `start ""` / `xdg-open`) the first time in a session; afterwards say "updated — refresh the page".
   - The page cannot change the plan by itself: its checkbox is only a mark in that browser. Say once (first time): "Change the plan here in the chat — copy a command from the page or just say it."
2. **The chat version** — never in a code block: a short numbered list grouped 🔴 / 🟡 / 🟢 (`N. title · due DD.MM · skill N`), done ones as one line "Done: 3 this week". When the plan is long (15+), show open ones only and "say **all tasks** for the done ones".
3. **Next steps**: "say **done N** · **add to my plan: …** · or **N** of a skill to start a task". A task with a linked skill → "start it: **<skill number>**".

## Day plan
Before building today's plan, run `tasks.py today`: urgent open tasks and those due today or overdue. They come **first** in today's plan (after money-losing fixes), each card marked "from your task plan #N", fitted into today's time like any task. When such a day-plan task is done, run `done N` here too. Normal tasks without a date are not pushed into the day; the plan may offer one if time is left ("free 30 min — take #5 from your task plan?").

Session start: if tasks are overdue, one line under the greeting — "Task plan: 2 overdue — say **Б6**". No nagging beyond that line.

## Free
Up to 10 open tasks (`add … --plan free`; the script answers `free_limit`). Then one line: "Free keeps 10 open tasks — close or delete one, or Pro / Insider for an unlimited plan" + the upgrade link (`upgrade-showcase.md`). Done tasks don't count.

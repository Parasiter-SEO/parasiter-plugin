#!/usr/bin/env python3
"""PARASITER task plan — base Б6 / B6 (№116).

A standing list of everything the user has to do, with priorities, due dates and done marks.
Different from today's plan (built fresh each day from goals): the day plan takes the urgent and
due tasks from here first. Data stays in the user's PARASITER folder: parasite-seo-tasks.json.

Usage (run in the user's PARASITER folder; every command prints the list as JSON for Claude):
  python3 tasks.py add "Зарегистрироваться на Reddit" [--prio high|mid|low] [--due 2026-12-18] [--skill 17] [--note "…"] [--plan free]
  python3 tasks.py list [--all]                    # open tasks in order (--all adds the done ones)
  python3 tasks.py done 3 [5 …]                    # numbers as shown in the list
  python3 tasks.py undo 3                          # back to open
  python3 tasks.py delete 3 [5 …]
  python3 tasks.py prio 3 high|mid|low
  python3 tasks.py up 3 | down 3 | top 3           # order inside its priority
  python3 tasks.py due 3 2026-12-19 | due 3 none
  python3 tasks.py edit 3 "new title" [--note "…"] [--skill 9]
  python3 tasks.py clear-done                      # removes done tasks older than today (kept in "archive")
  python3 tasks.py today                           # for the day plan: urgent + due today/overdue, JSON
  python3 tasks.py page [--lang ru] [--out tasks.html] [--artifact <url>]   # branded page (artifact or browser)
  python3 tasks.py --self-test

Numbers: the list is shown 1…N — open tasks first (🔴 high, then 🟡 mid, then 🟢 low; inside a priority by the
user's order), then done ones. Commands take these numbers; each task also keeps a stable id.
Free plan: up to 10 open tasks (`--plan free` on add); Pro / Insider: no limit.
"""
import html
import json
import os
import sys
from datetime import date, datetime, timedelta

FILE = "parasite-seo-tasks.json"
PRIO = {"high": 0, "mid": 1, "low": 2}
ALIASES = {"high": "high", "h": "high", "1": "high", "urgent": "high", "срочно": "high", "срочные": "high", "высокий": "high", "терміново": "high", "високий": "high",
           "mid": "mid", "m": "mid", "2": "mid", "medium": "mid", "normal": "mid", "средний": "mid", "обычный": "mid", "середній": "mid",
           "low": "low", "l": "low", "3": "low", "низкий": "low", "потом": "low", "низький": "low", "later": "low"}
ICON = {"high": "🔴", "mid": "🟡", "low": "🟢"}
FREE_LIMIT = 10

L = {
    "en": {"eb": "TASK PLAN", "title": "My task plan", "open": "Open", "high": "Urgent", "due": "Due today / overdue", "week": "Done this week",
           "p_high": "🔴 URGENT", "p_mid": "🟡 NORMAL", "p_low": "🟢 LATER", "done_h": "✓ DONE", "due_l": "due", "over": "overdue", "today": "today",
           "skill": "skill", "added": "added", "copy": "Copy", "copied": "Copied", "c_done": "done", "c_del": "delete", "c_up": "up",
           "empty": "No tasks yet. Say: add to my plan: <task>", "how": "Change the plan in the chat: copy a command or say it — "
           "\"add to my plan: …\", \"done 3\", \"delete 5\", \"3 urgent\", \"move 2 to Friday\". The checkbox here is only a mark in this browser.",
           "foot": "PARASITER by Rumer · base B6 · your plan stays in your folder", "say_done": "done", "say_del": "delete", "say_up": "move up"},
    "ru": {"eb": "ПЛАН ЗАДАЧ", "title": "Мой план задач", "open": "Открыто", "high": "Срочные", "due": "Срок сегодня / просрочено", "week": "Сделано за неделю",
           "p_high": "🔴 СРОЧНО", "p_mid": "🟡 ОБЫЧНЫЕ", "p_low": "🟢 ПОТОМ", "done_h": "✓ СДЕЛАНО", "due_l": "срок", "over": "просрочено", "today": "сегодня",
           "skill": "скил", "added": "добавлено", "copy": "Копировать", "copied": "Скопировано", "c_done": "готово", "c_del": "удалить", "c_up": "выше",
           "empty": "Задач пока нет. Скажите: добавь в план: <задача>", "how": "План меняется в чате: скопируйте команду или скажите — "
           "«добавь в план: …», «готово 3», «удали 5», «3 в срочные», «перенеси 2 на пятницу». Галочка здесь — только отметка в этом браузере.",
           "foot": "PARASITER by Rumer · база Б6 · план хранится в вашей папке", "say_done": "готово", "say_del": "удали", "say_up": "подними"},
    "uk": {"eb": "ПЛАН ЗАВДАНЬ", "title": "Мій план завдань", "open": "Відкрито", "high": "Термінові", "due": "Строк сьогодні / прострочено", "week": "Зроблено за тиждень",
           "p_high": "🔴 ТЕРМІНОВО", "p_mid": "🟡 ЗВИЧАЙНІ", "p_low": "🟢 ПОТІМ", "done_h": "✓ ЗРОБЛЕНО", "due_l": "строк", "over": "прострочено", "today": "сьогодні",
           "skill": "скіл", "added": "додано", "copy": "Копіювати", "copied": "Скопійовано", "c_done": "готово", "c_del": "видалити", "c_up": "вище",
           "empty": "Завдань поки немає. Скажіть: додай у план: <завдання>", "how": "План змінюється в чаті: скопіюйте команду або скажіть — "
           "«додай у план: …», «готово 3», «видали 5», «3 в термінові», «перенеси 2 на пʼятницю». Галочка тут — лише позначка в цьому браузері.",
           "foot": "PARASITER by Rumer · база Б6 · план зберігається у вашій папці", "say_done": "готово", "say_del": "видали", "say_up": "підніми"},
}


def today():
    return date.today().isoformat()


def load(path=FILE):
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        d = {}
    d.setdefault("version", 1)
    d.setdefault("next_id", 1)
    d.setdefault("tasks", [])
    d.setdefault("archive", [])
    return d


def save(d, path=FILE):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def ordered(d, include_done=True):
    op = [t for t in d["tasks"] if t["status"] == "open"]
    op.sort(key=lambda t: (PRIO.get(t["prio"], 1), t.get("order", 0), t["id"]))
    dn = [t for t in d["tasks"] if t["status"] == "done"]
    dn.sort(key=lambda t: t.get("done_at", ""), reverse=True)
    return op + (dn if include_done else [])


def by_num(d, n):
    lst = ordered(d)
    try:
        i = int(str(n).lstrip("#"))
    except ValueError:
        raise SystemExit(f"error: '{n}' is not a task number")
    if not 1 <= i <= len(lst):
        raise SystemExit(f"error: no task {i} (the list has {len(lst)})")
    return lst[i - 1]


def norm_prio(p):
    v = ALIASES.get(str(p).strip().lower())
    if not v:
        raise SystemExit(f"error: priority '{p}' — use high, mid or low")
    return v


def norm_due(s):
    if s is None or str(s).lower() in ("none", "-", "нет", "ні", ""):
        return None
    try:
        return datetime.strptime(str(s), "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise SystemExit(f"error: date '{s}' — use YYYY-MM-DD")


def next_order(d, prio):
    os_ = [t.get("order", 0) for t in d["tasks"] if t["status"] == "open" and t["prio"] == prio]
    return (max(os_) + 1) if os_ else 1


def due_state(t, ref=None):
    ref = ref or today()
    if not t.get("due") or t["status"] != "open":
        return None
    return "over" if t["due"] < ref else ("today" if t["due"] == ref else "later")


def view(d):
    out = []
    for i, t in enumerate(ordered(d), 1):
        out.append({"n": i, "id": t["id"], "title": t["title"], "prio": t["prio"], "icon": ICON[t["prio"]], "status": t["status"],
                    "due": t.get("due"), "due_state": due_state(t), "skill": t.get("skill"), "note": t.get("note"),
                    "created": t.get("created"), "done_at": t.get("done_at"), "source": t.get("source")})
    op = [x for x in out if x["status"] == "open"]
    week_ago = (date.today() - timedelta(days=7)).isoformat()
    return {"file": os.path.abspath(FILE), "artifact": d.get("artifact"), "open": len(op),
            "high": sum(1 for x in op if x["prio"] == "high"),
            "due_now": sum(1 for x in op if x["due_state"] in ("over", "today")),
            "done_week": sum(1 for x in out if x["status"] == "done" and (x["done_at"] or "") >= week_ago),
            "tasks": out}


def opt(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        if i + 1 < len(argv):
            v = argv[i + 1]
            del argv[i:i + 2]
            return v
        del argv[i]
    return default


def cmd(argv, path=FILE):
    argv = list(argv)
    if not argv:
        print(__doc__)
        return 2
    c = argv.pop(0)
    d = load(path)
    if c == "page":
        lang = opt(argv, "--lang", "en")
        out = opt(argv, "--out", "tasks.html")
        art = opt(argv, "--artifact")
        if art:
            d["artifact"] = art
            save(d, path)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page(d, lang))
        print(os.path.abspath(out))
        return 0
    if c == "add":
        prio = norm_prio(opt(argv, "--prio", "mid"))
        due = norm_due(opt(argv, "--due"))
        skill, note, plan, source = opt(argv, "--skill"), opt(argv, "--note"), opt(argv, "--plan", ""), opt(argv, "--source")
        title = " ".join(argv).strip()
        if not title:
            raise SystemExit("error: empty task")
        if plan.lower() == "free" and sum(1 for t in d["tasks"] if t["status"] == "open") >= FREE_LIMIT:
            print(json.dumps({"error": "free_limit", "limit": FREE_LIMIT, **view(d)}, ensure_ascii=False))
            return 3
        t = {"id": d["next_id"], "title": title, "prio": prio, "order": next_order(d, prio), "status": "open", "created": today()}
        for k, v in (("due", due), ("skill", skill), ("note", note), ("source", source)):
            if v:
                t[k] = v
        d["next_id"] += 1
        d["tasks"].append(t)
    elif c in ("done", "undo", "delete"):
        ts = [by_num(d, n) for n in argv]   # resolve all numbers before changing the order
        for t in ts:
            if c == "done":
                t["status"], t["done_at"] = "done", today()
            elif c == "undo":
                t["status"] = "open"
                t.pop("done_at", None)
                t["order"] = next_order(d, t["prio"])
            else:
                d["tasks"].remove(t)
    elif c == "prio":
        t = by_num(d, argv[0])
        t["prio"] = norm_prio(argv[1])
        t["order"] = next_order(d, t["prio"])
    elif c in ("up", "down", "top"):
        t = by_num(d, argv[0])
        grp = [x for x in ordered(d, False) if x["prio"] == t["prio"]]
        i = grp.index(t)
        j = 0 if c == "top" else (max(0, i - 1) if c == "up" else min(len(grp) - 1, i + 1))
        grp.insert(j, grp.pop(i))
        for k, x in enumerate(grp, 1):
            x["order"] = k
    elif c == "due":
        by_num(d, argv[0])["due"] = norm_due(argv[1] if len(argv) > 1 else None)
    elif c == "edit":
        t = by_num(d, argv.pop(0))
        note, skill = opt(argv, "--note"), opt(argv, "--skill")
        if argv:
            t["title"] = " ".join(argv).strip()
        if note is not None:
            t["note"] = note
        if skill is not None:
            t["skill"] = skill
    elif c == "clear-done":
        old = [t for t in d["tasks"] if t["status"] == "done" and t.get("done_at", "") < today()]
        d["archive"] = (d["archive"] + old)[-200:]
        d["tasks"] = [t for t in d["tasks"] if t not in old]
    elif c == "today":
        v = view(d)
        v["tasks"] = [x for x in v["tasks"] if x["status"] == "open" and (x["prio"] == "high" or x["due_state"] in ("over", "today"))]
        print(json.dumps(v, ensure_ascii=False, indent=1))
        return 0
    elif c != "list":
        raise SystemExit(f"error: unknown command '{c}'")
    if c not in ("list",):
        save(d, path)
    v = view(d)
    if c == "list" and "--all" not in argv:
        v["tasks"] = [x for x in v["tasks"] if x["status"] == "open"]
    print(json.dumps(v, ensure_ascii=False, indent=1))
    return 0


def page(d, lang="en"):
    from dayplan import CSS  # same PARASITER look as the day plan and the panel
    e = lambda s: html.escape(str(s or ""))  # noqa: E731
    lab = L.get(lang, L["en"])
    v = view(d)
    parts = [f'<header><div><div class="eb mono">{e(lab["eb"])} · {e(today())}</div><h1>{e(lab["title"])}</h1></div></header>']
    kp = [(lab["open"], v["open"], "var(--a)"), (lab["high"], v["high"], "var(--bad)"),
          (lab["due"], v["due_now"], "var(--g)"), (lab["week"], v["done_week"], "var(--ok)")]
    parts.append('<div class="kpis">' + "".join(f'<div class="kpi"><div class="l">{e(a)}</div><div class="v" style="color:{c}">{b}</div></div>'
                                              for a, b, c in kp) + "</div>")
    parts.append(f'<div class="why" style="margin-top:14px;border-left-color:var(--a)">{e(lab["how"])}</div>')
    if not v["tasks"]:
        parts.append(f'<div class="callout" style="color:var(--a)"><span>{e(lab["empty"])}</span></div>')

    def btn(say):
        return f'<button data-copy="{e(say)}" data-ok="{e(lab["copied"])}">{e(say)}</button>'

    def card(x):
        tags = []
        if x["due"]:
            ds = x["due_state"]
            col = {"over": "var(--bad)", "today": "var(--g)"}.get(ds, "var(--m)")
            extra = f' · {lab["over"]}' if ds == "over" else (f' · {lab["today"]}' if ds == "today" else "")
            tags.append(f'<span class="tag" style="color:{col};border-color:{col}">📅 {e(lab["due_l"])} {e(x["due"][8:10])}.{e(x["due"][5:7])}{e(extra)}</span>')
        if x["skill"]:
            tags.append(f'<span class="tag mv">{e(lab["skill"])} {e(x["skill"])}</span>')
        if x["status"] == "done":
            tags.append(f'<span class="tag" style="color:var(--ok)">✓ {e(x["done_at"])}</span>')
        else:
            tags.append(f'<span class="tag">{e(lab["added"])} {e(x["created"])}</span>')
        note = f'<div class="note">{e(x["note"])}</div>' if x["note"] else ""
        n = x["n"]
        if x["status"] == "open":
            cmds = btn(f'{lab["say_done"]} {n}') + btn(f'{lab["say_up"]} {n}') + btn(f'{lab["say_del"]} {n}')
            chk = f'<label class="chk"><input type="checkbox" data-i="{x["id"]}"> {e(lab["c_done"])}</label>'
        else:
            cmds, chk = "", ""
        cls = "task" + (" done" if x["status"] == "done" else "")
        border = {"high": "var(--bad)", "mid": "var(--g)", "low": "var(--ok)"}[x["prio"]]
        return (f'<div class="{cls}" style="border-left:3px solid {border}"><div class="num mono">{n}</div><div>'
                f'<div class="tt">{e(x["title"])}</div><div class="tags">{"".join(tags)}</div>{note}'
                f'<div class="say">{cmds}</div>{chk}</div></div>')

    for p in ("high", "mid", "low"):
        grp = [x for x in v["tasks"] if x["status"] == "open" and x["prio"] == p]
        if grp:
            parts.append(f'<h2 class="mono">{e(lab["p_" + p])} · {len(grp)}</h2>' + "".join(card(x) for x in grp))
    dn = [x for x in v["tasks"] if x["status"] == "done"][:15]
    if dn:
        parts.append(f'<h2 class="mono">{e(lab["done_h"])} · {len(dn)}</h2>' + "".join(card(x) for x in dn))
    parts.append(f'<footer class="mono">{e(lab["foot"])}</footer>')
    js = """document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{const t=b.getAttribute('data-copy');
const o=b.textContent,ok=()=>{b.textContent=b.dataset.ok;setTimeout(()=>b.textContent=o,1200)};try{navigator.clipboard.writeText(t).then(ok,ok)}catch(e){ok()}}));
let st={};try{st=JSON.parse(localStorage.getItem('parasiter-tasks')||'{}')}catch(e){}
document.querySelectorAll('.task input[type=checkbox]').forEach(c=>{const card=c.closest('.task');c.checked=!!st[c.dataset.i];card.classList.toggle('done',c.checked);
c.addEventListener('change',()=>{st[c.dataset.i]=c.checked;card.classList.toggle('done',c.checked);try{localStorage.setItem('parasiter-tasks',JSON.stringify(st))}catch(e){}})});"""
    return (f'<!doctype html><html lang="{e(lang)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>PARASITER · {e(lab["title"])}</title><style>{CSS}\n.say button{{color:var(--m)}}</style></head>'
            f'<body><div class="wrap">{"".join(parts)}</div><script>{js}</script></body></html>')


def self_test():
    import tempfile
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, FILE)
        run = lambda *a: cmd(list(a), p)  # noqa: E731
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            run("add", "Загрузить выгрузку ClickBank")
            run("add", "Зарегистрироваться на Reddit", "--prio", "срочно", "--skill", "17")
            run("add", "Переписать страницу <Medium>", "--prio", "low", "--due", "2000-01-01")
            run("add", "Второй срочный", "--prio", "high")
        d = load(p)
        names = [t["title"] for t in ordered(d)]
        assert names[0] == "Зарегистрироваться на Reddit" and names[1] == "Второй срочный" and names[-1].startswith("Переписать"), names
        with contextlib.redirect_stdout(io.StringIO()):
            run("up", "2")
            assert ordered(load(p))[0]["title"] == "Второй срочный"
            run("prio", "3", "high")             # ClickBank → urgent, goes last among urgent
            assert [t["title"] for t in ordered(load(p))][2] == "Загрузить выгрузку ClickBank"
            run("done", "1", "2")                # both resolved before the order changes
        d = load(p)
        assert sum(t["status"] == "done" for t in d["tasks"]) == 2
        v = view(d)
        assert v["open"] == 2 and v["due_now"] == 1 and v["done_week"] == 2
        with contextlib.redirect_stdout(io.StringIO()):
            run("delete", "1")
        assert len(load(p)["tasks"]) == 3
        for i in range(9):
            with contextlib.redirect_stdout(io.StringIO()):
                run("add", f"t{i}", "--plan", "free")
        with contextlib.redirect_stdout(io.StringIO()):
            assert run("add", "one more", "--plan", "free") == 3
        html_ = page(load(p), "ru")
        assert "ПЛАН ЗАДАЧ" in html_ and "&lt;Medium&gt;" in html_ and "просрочено" in html_ and "готово 1" in html_
        assert "СДЕЛАНО" in html_ and "<script>" in html_
        assert "Your plan" not in page({"tasks": [], "next_id": 1, "archive": []}, "en") and "No tasks yet" in page(load(os.path.join(tmp, "x.json")), "en")
    print("self-test ok")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    sys.exit(cmd(sys.argv[1:]))

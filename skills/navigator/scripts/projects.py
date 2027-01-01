#!/usr/bin/env python3
"""PARASITER projects (№153): several projects in one account, each with its own role, journal, links, goals and tasks.

The user's PARASITER folder is the first project ("main"): nothing in it moves. Every other project is a folder
projects/<slug>/ with the same parasite-seo-* files. The list and the project in work: parasite-seo-projects.json.
Everything stays on the user's computer.

Usage (in the PARASITER folder or inside a project; every command except page prints JSON for Claude):
  python3 projects.py where                       # the project in work and its folder: run the other scripts THERE
  python3 projects.py list [--all]                # all projects with numbers (--all adds the archived ones)
  python3 projects.py new "NAME" --type startup [--site https://…] [--goal "…"] [--plan free]   # creates and switches to it
  python3 projects.py switch "NAME"               # number, name or slug; "main" = the first project
  python3 projects.py set "NAME" [--name "…"] [--type …] [--site …] [--goal "…"]
  python3 projects.py mark "NAME" pixel done      # launch checklist: done | now | skip | open
  python3 projects.py platforms                   # platforms my other projects use and the one in work doesn't
  python3 projects.py archive "NAME" | restore "NAME"   # never deletes files
  python3 projects.py page [--lang en|ru|uk] [--out projects.html] [--artifact URL]   # one branded page with all projects
  python3 projects.py --self-test

Types: affiliate · startup · services · ecommerce · local · influencer · infoproduct (as in references/roles.md).
Free plan: one project (`--plan free` on new); Pro / Insider: no limit.
"""
import html
import json
import os
import re
import sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "work-log", "scripts"))

FILE = "parasite-seo-projects.json"
JOURNAL = "parasite-seo-progress.csv"
ROLE = {"affiliate": "affiliate", "startup": "project", "infoproduct": "project", "services": "business",
        "ecommerce": "business", "local": "business", "influencer": "creator"}
# The launch checklist of an own product: site = the official source, profiles = official channels,
# parasite = outside pages that talk about it, ads = retargeting and new audience.
STEPS = ["site", "search-console", "analytics", "pixel", "schema", "blog", "profiles", "competitors", "platforms", "parasite", "ads"]
STATES = ("done", "now", "skip", "open")

L = {
    "en": dict(eb="PROJECTS", title="My projects", work="IN WORK", site="Site pages", par="Parasite pages", new="New in 7 days", goo="In Google",
               gone="Removed", check="To check", task="Urgent or due", goal="Goal", launch="Launch", say="switch to", copied="Copied",
               foot="PARASITER by Rumer · your projects stay in your folder", never="not checked",
               steps=dict(zip(STEPS, ["Site", "Search Console", "Analytics", "Pixel", "Schema", "Blog", "Brand profiles", "Competitors", "Platform list", "Parasite pages", "Ads"]))),
    "ru": dict(eb="ПРОЕКТЫ", title="Мои проекты", work="В РАБОТЕ", site="Страниц на сайте", par="Паразитных страниц", new="Новых за 7 дней", goo="В Google",
               gone="Удалены", check="Проверить", task="Срочные задачи", goal="Цель", launch="Запуск", say="переключись на", copied="Скопировано",
               foot="PARASITER by Rumer · проекты хранятся в вашей папке", never="не проверяли",
               steps=dict(zip(STEPS, ["Сайт", "Search Console", "Аналитика", "Пиксель", "Разметка", "Блог", "Профили бренда", "Конкуренты", "Список площадок", "Паразитные страницы", "Реклама"]))),
    "uk": dict(eb="ПРОЄКТИ", title="Мої проєкти", work="У РОБОТІ", site="Сторінок на сайті", par="Паразитних сторінок", new="Нових за 7 днів", goo="У Google",
               gone="Видалені", check="Перевірити", task="Термінові завдання", goal="Ціль", launch="Запуск", say="перемкнись на", copied="Скопійовано",
               foot="PARASITER by Rumer · проєкти зберігаються у вашій папці", never="не перевіряли",
               steps=dict(zip(STEPS, ["Сайт", "Search Console", "Аналітика", "Піксель", "Розмітка", "Блог", "Профілі бренду", "Конкуренти", "Список майданчиків", "Паразитні сторінки", "Реклама"]))),
}


def die(text):
    raise SystemExit("error: " + text)


def find_root(start=None):
    """The PARASITER folder: the nearest one up the tree with the projects file, else the current folder."""
    here = d = os.path.abspath(start or os.getcwd())
    while True:
        if os.path.isfile(os.path.join(d, FILE)):
            return d
        up = os.path.dirname(d)
        if up == d:
            return here
        d = up


def load(root):
    path = os.path.join(root, FILE)
    if not os.path.exists(path):
        return {"version": 1, "active": "main", "projects": [{"slug": "main", "name": "Main", "status": "active"}]}
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except ValueError:                      # never start over on top of a damaged file
        die(f"{path} is damaged. Nothing was changed; fix or rename it first.")


def save(root, d):
    path = os.path.join(root, FILE)
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    os.replace(path + ".tmp", path)


def slugify(name):
    return re.sub(r"[^\w]+", "-", name.lower(), flags=re.U).strip("-_") or die("the name needs letters or digits")


def folder(root, p):
    return root if p["slug"] == "main" else os.path.join(root, "projects", p["slug"])


def live(d):
    return [p for p in d["projects"] if p.get("status") != "archived"]


def find(d, key, archived=True):
    pool = d["projects"] if archived else live(d)
    k = str(key).strip().lower()
    for p in pool:
        if k in (p["slug"], p["name"].lower()):
            return p
    num = k.lstrip("#")
    if num.isdigit() and 1 <= int(num) <= len(live(d)):
        return live(d)[int(num) - 1]
    die(f"no project “{key}”. Projects: " + ", ".join(p["name"] for p in d["projects"]))


def numbers(root, p, today=None):
    """Counted from the project's own files; None = nothing to count from."""
    import tasks
    import worklog as wl
    today = today or date.today()
    fo = folder(root, p)
    out = dict(site_pages=0, parasite_pages=0, new_7d=0, in_google=None, removed=0, to_check=0, tasks_now=0)
    j = os.path.join(fo, JOURNAL)
    if os.path.exists(j):
        pages = [x for x in wl.page_states(wl.read_rows(j), today).values() if not x["moved"]]
        gone = [x for x in pages if wl.health(x) in wl.GONE]
        ok = [x for x in pages if x not in gone]
        out["site_pages"] = sum(x["platform"] == "own-site" for x in ok)
        out["parasite_pages"] = len(ok) - out["site_pages"]
        out["new_7d"] = sum(bool(x["published"]) and x["published"] > today - timedelta(days=7) for x in ok)
        out["removed"] = len(gone)
        out["to_check"] = sum(wl.next_check(x) <= today for x in ok)
        if any(x["last_check"] for x in ok):
            out["in_google"] = sum(x["status"] == "indexed" for x in ok)
    t = os.path.join(fo, tasks.FILE)
    if os.path.exists(t):
        out["tasks_now"] = sum(x["status"] == "open" and (x["prio"] == "high" or x["due_state"] in ("over", "today"))
                               for x in tasks.view(tasks.load(t))["tasks"])
    return out


def card(root, d, p, full=True):
    nums = {x["slug"]: i for i, x in enumerate(live(d), 1)}
    out = {"n": nums.get(p["slug"]), "slug": p["slug"], "name": p["name"], "in_work": p["slug"] == d["active"],
           "status": p.get("status", "active"), "type": p.get("type"), "role": ROLE.get(p.get("type")),
           "site": p.get("site"), "goal": p.get("goal"), "folder": folder(root, p)}
    if p.get("type") and p["type"] != "affiliate":
        out["launch"] = {s: p.get("launch", {}).get(s, "open") for s in STEPS}
    if full:
        out.update(numbers(root, p))
    return out


def show(x):
    print(json.dumps(x, ensure_ascii=False, indent=1))
    return 0


def opt(argv, name, default=None):
    if name not in argv:
        return default
    i = argv.index(name)
    if i + 1 >= len(argv):
        die(f"{name} needs a value")
    v = argv[i + 1]
    del argv[i:i + 2]
    return v


def put(p, argv):
    kind, site, goal = opt(argv, "--type"), opt(argv, "--site"), opt(argv, "--goal")
    if kind is not None:
        if kind not in ROLE:
            die("type is one of: " + ", ".join(ROLE))
        p["type"] = kind
    if site is not None:
        if not re.match(r"https?://[^\s]+$", site):
            die("--site is a full address: https://…")
        p["site"] = site
    if goal is not None:
        p["goal"] = goal


def cmd(argv, start=None):
    argv = list(argv)
    if not argv:
        print(__doc__)
        return 2
    c = argv.pop(0)
    root = find_root(start)
    d = load(root)
    need = lambda: argv.pop(0) if argv else die("which project?")  # noqa: E731
    if c == "where":
        p = find(d, d["active"])
        return show({"projects": len(live(d)), "root": root, **card(root, d, p, full=False)})
    if c == "list":
        pool = d["projects"] if "--all" in argv else live(d)
        return show({"root": root, "artifact": d.get("artifact"), "projects": [card(root, d, p) for p in pool]})
    if c == "platforms":
        import worklog as wl
        cur = find(d, d["active"])
        used = {}
        for p in live(d):
            j = os.path.join(folder(root, p), JOURNAL)
            states = wl.page_states(wl.read_rows(j), date.today()).values() if os.path.exists(j) else []
            used[p["slug"]] = {x["platform"] for x in states if x["platform"] not in ("", "own-site") and not x["moved"] and wl.health(x) not in wl.GONE}
        mine = used.pop(cur["slug"], set())
        out = {}
        for s, names in used.items():
            for n in names - mine:
                out.setdefault(n, []).append(find(d, s)["name"])
        return show({"project": cur["name"], "not_used_here": [{"platform": k, "used_in": v} for k, v in sorted(out.items())]})
    if c == "page":
        lang, out, art = opt(argv, "--lang", "en"), opt(argv, "--out", os.path.join(root, "projects.html")), opt(argv, "--artifact")
        if art:
            d["artifact"] = art
            save(root, d)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page([card(root, d, p) for p in live(d)], lang))
        print(os.path.abspath(out))
        return 0
    if c == "new":
        if (opt(argv, "--plan") or "").lower() == "free":
            show({"error": "free_limit", "limit": 1})
            return 3
        name = need().strip()
        p = {"slug": slugify(name), "name": name, "status": "active", "created": date.today().isoformat()}
        if p["slug"] == "main" or any(p["slug"] == x["slug"] or name.lower() == x["name"].lower() for x in d["projects"]):
            die(f"a project “{name}” already exists")
        put(p, argv)
        if "type" not in p:
            die("--type is needed: " + ", ".join(ROLE))
        os.makedirs(folder(root, p), exist_ok=True)
        d["projects"].append(p)
        d["active"] = p["slug"]
    elif c == "switch":
        p = find(d, need(), archived=False)
        d["active"] = p["slug"]
    elif c == "set":
        p = find(d, need())
        name = opt(argv, "--name")
        if name:
            if any(x is not p and name.lower() in (x["slug"], x["name"].lower()) for x in d["projects"]):
                die(f"a project “{name}” already exists")
            p["name"] = name                      # the folder keeps its name, so nothing moves
        put(p, argv)
    elif c == "mark":
        p = find(d, need())
        if len(argv) != 2 or argv[0] not in STEPS or argv[1] not in STATES:
            die("mark NAME STEP STATE; steps: " + ", ".join(STEPS) + "; states: " + ", ".join(STATES))
        p.setdefault("launch", {})[argv[0]] = argv[1]
    elif c in ("archive", "restore"):
        p = find(d, need())
        if p["slug"] == "main":
            die("the first project can't be archived")
        p["status"] = "archived" if c == "archive" else "active"
        if c == "archive" and d["active"] == p["slug"]:
            d["active"] = "main"
    else:
        die(f"unknown command '{c}'")
    save(root, d)
    return show({"in_work": find(d, d["active"])["name"], "project": card(root, d, p)})


def page(cards, lang="en"):
    from dayplan import CSS
    e = lambda s: html.escape(str(s if s is not None else ""))  # noqa: E731
    t = L.get(lang, L["en"])
    out = [f'<header><div><div class="eb mono">{e(t["eb"])} · {date.today().isoformat()}</div><h1>{e(t["title"])}</h1></div></header>']
    for c in cards:
        kp = [(t["par"], c["parasite_pages"]), (t["site"], c["site_pages"]), (t["new"], c["new_7d"]),
              (t["goo"], t["never"] if c["in_google"] is None else c["in_google"]), (t["check"], c["to_check"]), (t["task"], c["tasks_now"])]
        if c["removed"]:
            kp.append((t["gone"], c["removed"]))
        steps = "".join(f'<span class="tag st-{s}">{dict(done="✓", now="●", skip="–").get(s, "○")} {e(t["steps"][k])}</span>'
                        for k, s in c.get("launch", {}).items())
        out.append(
            f'<section class="pj{" on" if c["in_work"] else ""}"><div class="ph"><h2>{c["n"]}. {e(c["name"])}</h2>'
            + (f'<b class="mono">{e(t["work"])}</b>' if c["in_work"] else f'<button data-copy="{e(t["say"])} {e(c["name"])}">{e(t["say"])} {e(c["name"])}</button>')
            + "</div><p>" + " · ".join(e(x) for x in (c["type"], c["site"]) if x) + "</p>"
            + (f'<p>{e(t["goal"])}: {e(c["goal"])}</p>' if c["goal"] else "")
            + '<div class="kpis">' + "".join(f'<div class="kpi"><div class="l">{e(a)}</div><div class="v{" txt" if isinstance(b, str) else ""}">{e(b)}</div></div>' for a, b in kp) + "</div>"
            + (f'<div class="l mono">{e(t["launch"])}</div><div class="tags">{steps}</div>' if steps else "") + "</section>")
    out.append(f'<footer class="mono">{e(t["foot"])}</footer>')
    css = """.pj{border:1px solid var(--l);border-radius:14px;padding:18px;margin:16px 0}.pj.on{border-color:var(--a)}
.pj h2{margin:0;font-size:20px;letter-spacing:0;text-transform:none;color:inherit}.pj p{margin:6px 0;color:var(--m);overflow-wrap:anywhere}
.ph{display:flex;gap:12px;justify-content:space-between;align-items:center;flex-wrap:wrap}.ph b{color:var(--a);font-size:12px}
.pj .tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.pj .v.txt{font-size:14px}.st-done{color:var(--ok)!important}.st-now{color:var(--a)!important}
.ph button{font:inherit;font-size:13px;color:var(--a);background:none;border:1px solid var(--l);border-radius:8px;padding:6px 10px;cursor:pointer}.pj .l.mono{margin-top:14px}"""
    js = ("document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{const o=b.textContent,k=()=>{b.textContent=" + json.dumps(t["copied"], ensure_ascii=False)
          + ";setTimeout(()=>b.textContent=o,1200)};try{navigator.clipboard.writeText(b.dataset.copy).then(k,()=>{})}catch(e){}}));")
    return (f'<!doctype html><html lang="{e(lang)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>PARASITER · {e(t["title"])}</title><style>{CSS}\n{css}</style></head><body><div class="wrap">{"".join(out)}</div><script>{js}</script></body></html>')


def self_test():
    import contextlib
    import io
    import tempfile
    import tasks
    with tempfile.TemporaryDirectory() as tmp:
        root = os.path.realpath(tmp)

        def run(*a, at=None):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = cmd(list(a), at or root)
            return code, (json.loads(buf.getvalue()) if a[0] != "page" else buf.getvalue())

        def refused(*a):
            try:
                run(*a)
            except SystemExit:
                return True
            return False

        head = "date,event,page_url,platform,status\n"
        now = date.today().isoformat()
        with open(os.path.join(root, JOURNAL), "w") as f:
            f.write(head + "2026-01-02,published,https://medium.com/@me/a,medium,live\n2026-01-02,published,https://forum-x.com/t/1,forum-x,live\n")
        before = open(os.path.join(root, JOURNAL)).read()
        code, w = run("where")
        assert w["folder"] == root and w["slug"] == "main" and not os.path.exists(os.path.join(root, FILE))   # no projects: nothing is written
        assert run("new", "X", "--type", "startup", "--plan", "free")[0] == 3 and not os.path.exists(os.path.join(root, FILE))
        code, r = run("new", "My Service", "--type", "startup", "--site", "https://app.example.com", "--goal", "50 sign-ups")
        fo = r["project"]["folder"]
        assert r["in_work"] == "My Service" and fo == os.path.join(root, "projects", "my-service") and r["project"]["role"] == "project"
        assert refused("new", "my service", "--type", "startup") and refused("new", "Y") and refused("new", "Z", "--type", "nope")
        assert refused("set", "main", "--name", "My Service") and refused("archive", "main") and refused("switch", "9")
        with open(os.path.join(fo, JOURNAL), "w") as f:
            f.write(head + f"{now},published,https://app.example.com/blog/a,own-site,live\n{now},published,https://medium.com/@me/b,medium,live\n"
                    f"{now},check,https://medium.com/@me/b,medium,indexed\n")
        with contextlib.redirect_stdout(io.StringIO()):
            tasks.cmd(["add", "pixel", "--prio", "high"], os.path.join(fo, tasks.FILE))
        assert run("where", at=fo)[1]["folder"] == fo                                         # works from inside a project
        ps = run("list")[1]["projects"]
        a, b = ps
        assert (a["parasite_pages"], a["site_pages"], a["in_google"], a["new_7d"]) == (2, 0, None, 0), a
        assert (b["parasite_pages"], b["site_pages"], b["in_google"], b["new_7d"], b["tasks_now"]) == (1, 1, 1, 2, 1), b
        assert run("platforms")[1]["not_used_here"] == [{"platform": "forum-x", "used_in": ["Main"]}]
        run("set", "main", "--name", "Supplements <x>", "--type", "affiliate")
        run("mark", "My Service", "pixel", "done")
        assert refused("mark", "My Service", "pixel", "maybe")
        for lang in L:
            run("page", "--lang", lang)
            h = open(os.path.join(root, "projects.html"), encoding="utf-8").read()
            assert "Supplements &lt;x&gt;" in h and "✓ " + L[lang]["steps"]["pixel"] in h and L[lang]["work"] in h
        assert run("switch", "1")[1]["in_work"] == "Supplements <x>"
        run("switch", "My Service")
        assert run("archive", "My Service")[1]["in_work"] == "Supplements <x>" and os.path.exists(os.path.join(fo, JOURNAL))
        assert len(run("list")[1]["projects"]) == 1 and len(run("list", "--all")[1]["projects"]) == 2 and refused("switch", "My Service")
        run("restore", "My Service")
        assert open(os.path.join(root, JOURNAL)).read() == before                             # the first project is never touched
        open(os.path.join(root, FILE), "w").write("{broken")
        assert refused("list") and open(os.path.join(root, FILE)).read() == "{broken"
    print("self-test ok")
    return 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else cmd(sys.argv[1:]))

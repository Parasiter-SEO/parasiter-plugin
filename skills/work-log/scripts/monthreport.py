#!/usr/bin/env python3
"""PARASITER — "My month" (№149): one page with the month's work, results, costs and profit, and the counts for Telegram and email.

  python3 monthreport.py expense JOURNAL --amount 15 --what "DataForSEO balance" [--category seo-data] [--currency USD] [--date 2026-12-05] [--monthly]
  python3 monthreport.py expenses JOURNAL [--month 2026-12]          # what was spent
  python3 monthreport.py stop JOURNAL --what "text" [--date …]        # a monthly cost ended (its last month is the one of --date)
  python3 monthreport.py no-costs JOURNAL [--month 2026-12]          # the user says they spent nothing: a real zero
  python3 monthreport.py build JOURNAL [--month 2026-12] [--lang ru] [--share] [--no-money] [--no-pdf] [--out NAME] [--today …]
  python3 monthreport.py --self-test

build: last month by default. Writes parasiter-month-YYYY-MM.html + .pdf next to the journal and prints a COUNTS line: whole numbers
only, the single thing that may go to the monthly_report tool. --no-money: without sales, costs and profit (Free).
--share: the version to show to others, without private Web 2.0 platforms.
Costs live in parasite-seo-expenses.csv (date, category, what, amount, currency, repeat, until). Indexing prices logged with
`submitted … --cost` count too, unless purchases of indexing were logged for that month: then only the purchases count.
Profit = commission − costs in one currency, and only when both are known. Unknown is never zero.
"""
import argparse
import calendar
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reportpage as rp  # noqa: E402  (adds client-reports/scripts to the path)
import visual_report as vr  # noqa: E402
import worklog as wl  # noqa: E402

COLS = ["date", "category", "what", "amount", "currency", "repeat", "until"]
CATS = ("seo-data", "indexing", "placements", "accounts", "content", "subscriptions", "other")
KEYS = ("title", "head", "head_money", "head0", "work", "articles", "live", "indexed", "top10", "platforms", "searches", "found", "checks", "audits", "tasks", "plans",
        "commission", "costs", "profit", "pending", "by_month", "money_months", "by_platform", "by_offer", "by_cost", "vs", "this", "before", "metric",
        "t_articles", "t_searches", "t_tasks", "t_costs", "category", "passed", "source", "next", "n_sales", "n_check", "n_index", "n_gone", "n_plan",
        "missing", "g_sales", "g_costs", "g_part", "g_cur", "foot", "nothing", "c_names")
W = {k: dict(zip(KEYS, v)) for k, v in {
 "en": ("My month", "{m}: articles published: {n}", "{m}: profit {p}", "{m}: no articles in the journal", "Work done", "Articles", "Live", "In Google", "In the top 10", "Platforms posted on", "Platform searches", "Platforms found", "Page checks", "Audits", "Plan tasks done", "Days with a plan",
        "Commission", "Costs", "Profit", "incl. pending {p}", "Articles by month", "Commission and costs by month", "Articles by platform", "Commission by offer", "Costs by category", "Compared with the month before", "This month", "Month before", "What",
        "Articles of the month", "Platform searches", "Finished tasks", "Costs", "Category", "Passed the check", "Source", "Next month", "Upload the sales reports: {p}.", "Check whether these pages are alive: {n}.", "Get these pages into Google: {n}.", "Republish the pages that were lost: {n}.", "Open tasks in your plan: {n}.",
        "What is not known", "No sales report for this month, so commission and profit are unknown.", "No costs logged for this month. Say what you spent, or say you spent nothing.", "No sales report yet from: {p}.", "Commission and costs are in different currencies, so profit is not calculated.",
        "Page statuses are as of {d}. Numbers come only from your own files.", "Nothing in the journal for this month.", ("SEO data", "Indexing", "Paid placements", "Accounts", "Content", "Subscriptions", "Other")),
 "ru": ("Мой месяц", "{m}: опубликовано статей: {n}", "{m}: прибыль {p}", "{m}: статей в журнале нет", "Сделано", "Статьи", "Живые", "В Google", "В топ-10", "Площадок с постами", "Поиски площадок", "Найдено площадок", "Проверки страниц", "Аудиты", "Задачи плана выполнены", "Дни с планом",
        "Комиссия", "Затраты", "Прибыль", "в т. ч. ожидает {p}", "Статьи по месяцам", "Комиссия и затраты по месяцам", "Статьи по площадкам", "Комиссия по офферам", "Затраты по категориям", "Сравнение с прошлым месяцем", "Этот месяц", "Прошлый месяц", "Что",
        "Статьи месяца", "Поиски площадок", "Выполненные задачи", "Затраты", "Категория", "Прошли проверку", "Источник", "Следующий месяц", "Загрузить отчёты о продажах: {p}.", "Проверить, живы ли страницы: {n}.", "Завести в Google страницы: {n}.", "Перепубликовать потерянные страницы: {n}.", "Открытых задач в плане: {n}.",
        "Что неизвестно", "Отчёта о продажах за этот месяц нет, поэтому комиссия и прибыль неизвестны.", "Затраты за этот месяц не записаны. Скажите, что потратили, или что затрат не было.", "Нет отчёта о продажах от: {p}.", "Комиссия и затраты в разных валютах, поэтому прибыль не посчитана.",
        "Статусы страниц на {d}. Цифры только из ваших файлов.", "За этот месяц в журнале ничего нет.", ("SEO-данные", "Индексация", "Платные размещения", "Аккаунты", "Контент", "Подписки", "Другое")),
 "uk": ("Мій місяць", "{m}: опубліковано статей: {n}", "{m}: прибуток {p}", "{m}: статей у журналі немає", "Зроблено", "Статті", "Живі", "У Google", "У топ-10", "Платформ із постами", "Пошуки платформ", "Знайдено платформ", "Перевірки сторінок", "Аудити", "Завдань плану виконано", "Дні з планом",
        "Комісія", "Витрати", "Прибуток", "з них очікує {p}", "Статті по місяцях", "Комісія і витрати по місяцях", "Статті по платформах", "Комісія по оферах", "Витрати по категоріях", "Порівняння з минулим місяцем", "Цей місяць", "Минулий місяць", "Що",
        "Статті місяця", "Пошуки платформ", "Виконані завдання", "Витрати", "Категорія", "Пройшли перевірку", "Джерело", "Наступний місяць", "Завантажити звіти про продажі: {p}.", "Перевірити, чи живі сторінки: {n}.", "Завести в Google сторінки: {n}.", "Перепублікувати втрачені сторінки: {n}.", "Відкритих завдань у плані: {n}.",
        "Що невідомо", "Звіту про продажі за цей місяць немає, тому комісія і прибуток невідомі.", "Витрати за цей місяць не записані. Скажіть, що витратили, або що витрат не було.", "Немає звіту про продажі від: {p}.", "Комісія і витрати в різних валютах, тому прибуток не пораховано.",
        "Статуси сторінок на {d}. Цифри лише з ваших файлів.", "За цей місяць у журналі нічого немає.", ("SEO-дані", "Індексація", "Платні розміщення", "Акаунти", "Контент", "Підписки", "Інше")),
 "es": ("Mi mes", "{m}: artículos publicados: {n}", "{m}: beneficio {p}", "{m}: sin artículos en el diario", "Trabajo hecho", "Artículos", "Vivos", "En Google", "En el top 10", "Plataformas usadas", "Búsquedas de plataformas", "Plataformas encontradas", "Revisiones de páginas", "Auditorías", "Tareas del plan hechas", "Días con plan",
        "Comisión", "Gastos", "Beneficio", "incl. pendiente {p}", "Artículos por mes", "Comisión y gastos por mes", "Artículos por plataforma", "Comisión por oferta", "Gastos por categoría", "Comparado con el mes anterior", "Este mes", "Mes anterior", "Qué",
        "Artículos del mes", "Búsquedas de plataformas", "Tareas terminadas", "Gastos", "Categoría", "Pasaron la revisión", "Fuente", "Próximo mes", "Subir los informes de ventas: {p}.", "Revisar si siguen vivas las páginas: {n}.", "Llevar a Google las páginas: {n}.", "Republicar las páginas perdidas: {n}.", "Tareas abiertas en tu plan: {n}.",
        "Qué no se sabe", "No hay informe de ventas de este mes, así que la comisión y el beneficio son desconocidos.", "No hay gastos registrados este mes. Di qué gastaste o que no gastaste nada.", "Falta el informe de ventas de: {p}.", "La comisión y los gastos están en monedas distintas, por eso no se calcula el beneficio.",
        "Estados de las páginas a {d}. Los números vienen solo de tus archivos.", "No hay nada en el diario este mes.", ("Datos SEO", "Indexación", "Publicaciones de pago", "Cuentas", "Contenido", "Suscripciones", "Otros")),
 "pt": ("Meu mês", "{m}: artigos publicados: {n}", "{m}: lucro {p}", "{m}: nenhum artigo no diário", "Trabalho feito", "Artigos", "Vivos", "No Google", "No top 10", "Plataformas usadas", "Buscas de plataformas", "Plataformas encontradas", "Verificações de páginas", "Auditorias", "Tarefas do plano feitas", "Dias com plano",
        "Comissão", "Custos", "Lucro", "incl. pendente {p}", "Artigos por mês", "Comissão e custos por mês", "Artigos por plataforma", "Comissão por oferta", "Custos por categoria", "Comparado com o mês anterior", "Este mês", "Mês anterior", "O quê",
        "Artigos do mês", "Buscas de plataformas", "Tarefas concluídas", "Custos", "Categoria", "Passaram na verificação", "Fonte", "Próximo mês", "Enviar os relatórios de vendas: {p}.", "Verificar se as páginas estão vivas: {n}.", "Colocar no Google as páginas: {n}.", "Republicar as páginas perdidas: {n}.", "Tarefas abertas no seu plano: {n}.",
        "O que não se sabe", "Não há relatório de vendas deste mês, então a comissão e o lucro são desconhecidos.", "Nenhum custo registrado neste mês. Diga o que gastou ou que não gastou nada.", "Falta o relatório de vendas de: {p}.", "Comissão e custos estão em moedas diferentes, por isso o lucro não foi calculado.",
        "Status das páginas em {d}. Os números vêm só dos seus arquivos.", "Nada no diário neste mês.", ("Dados de SEO", "Indexação", "Publicações pagas", "Contas", "Conteúdo", "Assinaturas", "Outros")),
}.items()}


# ---------- costs ----------

def expenses_path(journal):
    return os.path.join(os.path.dirname(os.path.abspath(journal)), "parasite-seo-expenses.csv")


def read_expenses(journal):
    out = []
    for r in wl.read_csv(expenses_path(journal)):
        d, a = wl.pdate(r.get("date")), wl.num(r.get("amount"))
        if d and a is not None:
            out.append({**{c: (r.get(c) or "").strip() for c in COLS}, "_d": d, "_a": a, "currency": (r.get("currency") or "USD").upper()})
    return out


def month_add(m, n):
    y, k = divmod(int(m[:4]) * 12 + int(m[5:]) - 1 + n, 12)
    return f"{y}-{k + 1:02d}"


def bounds(m):
    y, k = int(m[:4]), int(m[5:])
    return date(y, k, 1), date(y, k, calendar.monthrange(y, k)[1])


def costs_of(journal, rows, m, share=()):
    """[(date, category, what, amount, currency)] of a month, or None when nothing says what was spent."""
    s, e = bounds(m)
    out, said_none = [], False
    for x in read_expenses(journal):
        if x["category"] == "none":
            said_none = said_none or x["date"][:7] == m
        elif x["repeat"] == "monthly":
            if x["date"][:7] <= m and (not x["until"] or m <= x["until"][:7]):
                out.append((min(date(s.year, s.month, min(x["_d"].day, e.day)), e), x["category"], x["what"], x["_a"], x["currency"]))
        elif s <= x["_d"] <= e:
            out.append((x["_d"], x["category"], x["what"], x["_a"], x["currency"]))
    if not any(c[1] == "indexing" for c in out):           # prices per page, unless the purchase itself was logged
        by = defaultdict(float)
        for r in rows:
            d = wl.pdate(r.get("date"))
            if d and s <= d <= e and r["event"] == "submitted" and wl.num(r.get("cost")):
                by[re.sub(r"^via ", "", r.get("note") or "").split(";")[0].strip() or "indexing"] += wl.num(r["cost"])
        out += [(e, "indexing", k, round(v, 2), "USD") for k, v in by.items()]
    return out if out or said_none else None


# ---------- the month ----------

def read_table(folder, name):
    p = os.path.join(folder, name)
    return wl.read_csv(p) if os.path.exists(p) else []


def sales_known(rows, sales, m):
    """Something says how the month sold: a sale in it, a sales report imported after it began, or the user's "no sales"."""
    s, e = bounds(m)
    if any(s.isoformat() <= x["date"] <= e.isoformat() for x in sales):
        return True
    for r in rows:
        d, note = wl.pdate(r.get("date")), r.get("note") or ""
        if d and r["event"] == "import" and "sales" in note:
            span = re.search(r" for (\d{4}-\d{2})\b", note)
            if (span and span[1] == m) or (not span and (d > e or s <= d <= e and wl.NO_SALES_NOTE in note)):
                return True
    return False


def facts(journal, d, rows, m):
    """Everything known about one month. None = unknown."""
    s, e = bounds(m)
    a, z, folder = s.isoformat(), e.isoformat(), os.path.dirname(os.path.abspath(journal))
    pages = [p for p in d["pages"] if p["published"] and a <= p["published"] <= z]
    ev = [r for r in rows if (x := wl.pdate(r.get("date"))) and s <= x <= e]
    runs = [r for r in read_table(folder, "pattern-runs.csv") if a <= (r.get("date") or "")[:10] <= z]
    tasks, open_tasks = [], 0
    tp = os.path.join(folder, "parasite-seo-tasks.json")
    if os.path.exists(tp):
        try:
            with open(tp, encoding="utf-8") as f:
                t = json.load(f)
        except ValueError:
            t = {}
        done = {str(x.get("id") or x.get("title")): x for x in t.get("archive", []) + t.get("tasks", []) if x.get("status", "done") == "done" and a <= (x.get("done_at") or "")[:10] <= z}
        tasks = sorted(done.values(), key=lambda x: x["done_at"])
        open_tasks = sum(1 for x in t.get("tasks", []) if x.get("status") != "done")
    com, pend = defaultdict(float), defaultdict(float)
    sales = [x for x in d["sales"] if a <= x["date"] <= z]
    for x in sales:
        if x["counted"]:
            com[x["currency"]] += x["commission"]
            if x["status"] == "pending":
                pend[x["currency"]] += x["commission"]
    return {"month": m, "pages": pages, "live": sum(p["status"] in wl.ALIVE for p in pages), "indexed": sum(p["status"] in wl.INDEXED for p in pages),
            "top10": sum(p["position"] is not None and p["position"] <= wl.TOP and p["status"] not in wl.GONE for p in pages),
            "platforms": len({(p["platform"] or "").lower() for p in pages}), "runs": runs, "found": sum(int(wl.num(r.get("passed")) or 0) for r in runs),
            "checks": sum(r["event"] == "check" for r in ev), "audits": sum(r["event"] == "audit" for r in ev), "tasks": tasks, "open_tasks": open_tasks,
            "plans": len(glob.glob(os.path.join(glob.escape(folder), "plans", m + "-*.html"))),
            "sales": sales, "com": dict(com) if sales_known(rows, d["sales"], m) else None, "pend": dict(pend), "costs": costs_of(journal, rows, m)}


def profit(f):
    """(currency, commission, costs, profit); None where unknown; profit only in one currency."""
    spent = None
    if f["costs"] is not None:
        spent = defaultdict(float)
        for c in f["costs"]:
            spent[c[4]] += c[3]
    if f["com"] is None or spent is None:
        return f["com"], spent, None, ""
    curs = {k for k, v in [*f["com"].items(), *spent.items()] if v}
    if len(curs) > 1:
        return f["com"], spent, None, "currencies"
    cur = next(iter(curs), "USD")
    return f["com"], spent, (cur, round(f["com"].get(cur, 0) - spent.get(cur, 0), 2)), ""


def cash(x):
    return None if x is None else " + ".join(rp.money(v, k) for k, v in x.items() if v) or "0"


def signed(p):
    return ("−" if p[1] < 0 else "") + rp.money(abs(p[1]), p[0])


def spec_of(a, d, rows, today, w, b):
    m, f = a.month, facts(a.journal, d, rows, a.month)
    prev = facts(a.journal, d, rows, month_add(m, -1))
    com, spent, pr, why = profit(f)
    mn, names = rp.month_name(m), dict(zip(CATS, w["c_names"]))
    counts = {"published": len(f["pages"]), "live": f["live"], "indexed": f["indexed"], "top10": f["top10"], "platforms": f["platforms"], "searches": len(f["runs"]),
              "platforms_found": f["found"], "checks": f["checks"], "audits": f["audits"], "tasks_done": len(f["tasks"])}
    head = (w["head_money"].format(m=mn, p=signed(pr)) if pr and not a.no_money else w["head"].format(m=mn, n=len(f["pages"])) if f["pages"] else w["head0"].format(m=mn))
    kp = [{"label": w["articles"], "value": str(len(f["pages"]))}, {"label": w["indexed"], "value": str(f["indexed"]), "tone": "good"}, {"label": w["top10"], "value": str(f["top10"])}]
    if not a.no_money:
        pend = {k: v for k, v in f["pend"].items() if v}
        kp += [{"label": w["commission"], "value": cash(com), "note": w["pending"].format(p=cash(pend)) if com is not None and pend else ""}, {"label": w["costs"], "value": cash(spent)},
               {"label": w["profit"], "value": signed(pr) if pr else None, "tone": "none" if not pr else "good" if pr[1] >= 0 else "bad"}]
    seg = Counter(p["status"] for p in f["pages"])
    order = [*rp.TONE, *(x for x in seg if x not in rp.TONE)]
    out = {"title": f'PARASITER: {w["title"]}, {mn}', "report": w["title"], "headline": head, "kpis": kp, "charts": [], "tables": [], "sections": [], "period": mn}
    if f["pages"]:
        out["ring"] = {"center": str(f["live"]), "note": rp.W.get(a.lang[:2], rp.W["en"])["live_of"].format(n=len(f["pages"])),
                       "segments": [{"label": b["s"].get(x, x), "value": seg[x], "tone": rp.TONE.get(x, "none")} for x in order if seg[x]]}
    hist = [facts(a.journal, d, rows, month_add(m, -k)) for k in range(5, -1, -1)]
    while len(hist) > 2 and not hist[0]["pages"] and not hist[0]["com"] and not hist[0]["costs"]:
        hist.pop(0)
    lab = [rp.month_name(h["month"]) for h in hist]
    out["charts"].append({"title": w["by_month"], "labels": lab, "series": [{"name": w["articles"], "values": [len(h["pages"]) for h in hist]}]})
    if not a.no_money:
        cur = next(iter([*(com or {}), *(spent or {})]), d["currency"])
        cs = [None if h["com"] is None else round(h["com"].get(cur, 0), 2) for h in hist]
        ks = [None if h["costs"] is None else round(sum(c[3] for c in h["costs"] if c[4] == cur), 2) for h in hist]
        if any(v is not None for v in cs + ks):
            out["charts"].append({"title": f'{w["money_months"]}, {cur}', "labels": lab, "unit": rp.SIGN.get(cur, cur), "series": [{"name": w["commission"], "values": cs}, {"name": w["costs"], "values": ks}]})
    if f["pages"]:
        c = Counter(p["platform"] or "—" for p in f["pages"]).most_common(10)
        out["charts"].append({"type": "hbars", "title": w["by_platform"], "labels": [x for x, _ in c], "values": [n for _, n in c]})
    if not a.no_money:
        cur = d["currency"]
        by = defaultdict(float)
        for x in f["sales"]:
            if x["counted"] and x["currency"] == cur:
                by[x["offer"] or x["program"] or "—"] += x["commission"]
        top = [(k, round(v, 2)) for k, v in sorted(by.items(), key=lambda y: -y[1]) if v > 0][:8]
        if top:
            out["charts"].append({"type": "hbars", "title": w["by_offer"], "labels": [k for k, _ in top], "values": [v for _, v in top], "unit": rp.SIGN.get(cur, cur)})
        cc = {x[4] for x in f["costs"] or []}
        if len(cc) == 1 and len({x[1] for x in f["costs"]}) > 1:
            by = defaultdict(float)
            for x in f["costs"]:
                by[x[1]] += x[3]
            by = sorted(by.items(), key=lambda y: -y[1])
            k = cc.pop()
            out["charts"].append({"type": "hbars", "title": w["by_cost"], "labels": [names.get(x, x) for x, _ in by], "values": [round(v, 2) for _, v in by], "tones": ["warn"] * len(by), "unit": rp.SIGN.get(k, k)})
    due = wl.due_lists(rows, wl.read_sales(wl.sales_path(a.journal), wl.page_states(rows, today)), wl.page_states(rows, today), today)
    seen = {p["url"] for p in d["pages"]}                  # a shared version must not count or name what it hides
    n = {k: sum(1 for x in due[k] if x[0]["url"] in seen) for k in ("check", "imported", "not_indexed", "republish")}
    left = sorted({p["program"] for p in d["pages"] if p["program"] and p["program"].lower() not in d["cov"][0]}, key=str.lower)
    todo = [w["n_sales"].format(p=", ".join(left[:5]))] if left and not a.no_money else []
    todo += [w[k].format(n=v) for k, v in (("n_check", n["check"] + n["imported"]), ("n_index", n["not_indexed"]), ("n_gone", n["republish"]), ("n_plan", f["open_tasks"])) if v]
    if todo:
        out["sections"].append({"title": w["next"], "items": todo})
    gaps = []
    if not a.no_money:
        if com is None:
            gaps.append({"value": w["commission"], "text": w["g_sales"]})
        elif left:
            gaps.append({"value": str(len(left)), "text": w["g_part"].format(p=", ".join(left[:6]))})
        if spent is None:
            gaps.append({"value": w["costs"], "text": w["g_costs"]})
        if why:
            gaps.append({"value": w["profit"], "text": w["g_cur"]})
    out["gaps"] = {"title": w["missing"], "items": gaps}
    pc, ps, pp, _ = profit(prev)
    cmp = [(w["articles"], len(f["pages"]), len(prev["pages"])), (w["searches"], len(f["runs"]), len(prev["runs"])), (w["found"], f["found"], prev["found"]), (w["checks"], f["checks"], prev["checks"]),
           (w["audits"], f["audits"], prev["audits"]), (w["tasks"], len(f["tasks"]), len(prev["tasks"])), (w["plans"], f["plans"], prev["plans"])]
    cmp = [x for x in cmp if x[1] or x[2]] + ([] if a.no_money else [(w["commission"], cash(com), cash(pc)), (w["costs"], cash(spent), cash(ps)), (w["profit"], signed(pr) if pr else None, signed(pp) if pp else None)])
    if cmp:
        out["tables"].append({"title": w["vs"], "columns": [w["metric"], w["this"], w["before"]], "rows": [list(x) for x in cmp]})
    if f["pages"]:
        out["tables"].append({"title": w["t_articles"], "columns": [b["page"], b["platform"], b["published"], b["status"]], "search": len(f["pages"]) > 10, "filters": [1],
                              "rows": [[{"text": p["topic"] or p["url"], "url": p["url"], "note": p["offer"]}, p["platform"], p["published"], rp.status_cell(p, b)] for p in sorted(f["pages"], key=lambda p: p["published"], reverse=True)]})
    if f["runs"]:
        out["tables"].append({"title": w["t_searches"], "columns": [b["date"], w["category"], w["source"], w["found"], w["passed"]], "rows": [[r.get("date"), r.get("category") or "—", r.get("source") or "—", r.get("found") or "—", r.get("passed") or "—"] for r in f["runs"]]})
    if f["tasks"]:
        out["tables"].append({"title": w["t_tasks"], "columns": [b["date"], w["tasks"]], "rows": [[x["done_at"][:10], x.get("title") or ""] for x in f["tasks"]]})
    if f["costs"] and not a.no_money:
        out["tables"].append({"title": w["t_costs"], "columns": [b["date"], w["category"], w["metric"], w["costs"]], "rows": [[x[0].isoformat(), names.get(x[1], x[1]), x[2] or "—", rp.money(x[3], x[4])] for x in sorted(f["costs"], key=lambda x: x[0])]})
    out["footnote"] = w["foot"].format(d=today.isoformat())
    if not (any(counts.values()) or f["sales"] or f["costs"]):
        out["subtitle"] = w["nothing"]
    return out, counts


def build(a):
    today = wl.pdate(a.today) if a.today else date.today()
    a.month = a.month or month_add(today.strftime("%Y-%m"), -1)
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", a.month) or a.month > today.strftime("%Y-%m"):
        sys.exit("--month must be YYYY-MM, a month that has started")
    a.platform = a.priority = a.topic = None
    lang = a.lang[:2].lower()
    w, b, d = W.get(lang, W["en"]), rp.mb.L.get(lang, rp.mb.L["en"]), rp.load(a, today)
    rows = wl.read_rows(a.journal)
    if a.share:
        shown = {p["url"] for p in d["pages"]}
        rows = [r for r in rows if not r.get("page_url") or r["page_url"] in shown]
    spec, counts = spec_of(a, d, rows, today, w, b)
    spec.update(lang=lang, date=today.isoformat(), private_words=d["words"])
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.journal)), f"parasiter-month-{a.month}" + ("-share" if a.share else ""))
    lines = vr.build(spec, re.sub(r"\.(html|pdf)$", "", out), not a.no_pdf, a.share)
    if d["private"] and not a.share:
        lines.append(f"Private: {len(d['private'])} Web 2.0 platform(s) may be on this page. To show it to someone, make the version with --share.")
    if not a.share:
        lines.append(f"COUNTS {a.month}: " + json.dumps(counts))
    return spec, counts, lines


# ---------- commands ----------

def add_expense(a, category=None, amount=None):
    d = a.date or date.today().isoformat()
    if not wl.pdate(d):
        sys.exit("--date must be YYYY-MM-DD")
    row = {"date": d, "category": category or a.category, "what": " ".join((a.what or "").split()), "amount": f"{amount if amount is not None else a.amount:g}", "currency": a.currency.upper(), "repeat": "monthly" if a.monthly else "", "until": ""}
    wl.append(expenses_path(a.journal), COLS, [row])
    return row


def main():
    if "--self-test" in sys.argv:
        return self_test()
    a = parser().parse_args()
    if not os.path.exists(a.journal):
        sys.exit("Journal not found: " + a.journal)
    if a.cmd == "build":
        return print("\n".join(x for x in build(a)[2] if x))
    if a.cmd == "expense":
        if a.amount <= 0:
            sys.exit("--amount must be above zero; nothing spent → no-costs")
        r = add_expense(a)
        return print(f"Logged: {r['date']} · {r['what']} · {rp.money(a.amount, r['currency'])} · {r['category']}" + (" · every month" if r["repeat"] else ""))
    if a.cmd == "no-costs":
        a.month = a.month or month_add(date.today().strftime("%Y-%m"), -1)
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", a.month):
            sys.exit("--month must be YYYY-MM")
        a.date, a.what, a.currency, a.monthly = a.month + "-01", "no costs, said by the user", "USD", False
        add_expense(a, "none", 0)
        return print(f"Logged: no costs in {a.month}")
    if a.cmd == "stop":
        path, hit = expenses_path(a.journal), 0
        until = a.date or date.today().isoformat()
        if not wl.pdate(until):
            sys.exit("--date must be YYYY-MM-DD")
        rows = wl.read_csv(path)
        for r in rows:
            if r.get("repeat") == "monthly" and not r.get("until") and a.what.lower() in (r.get("what") or "").lower():
                r["until"], hit = until, hit + 1
        if hit != 1:
            sys.exit(f"{hit} monthly costs match “{a.what}”: name exactly one")
        with open(path + ".tmp", "w", newline="", encoding="utf-8") as f:
            wr = csv.DictWriter(f, COLS, extrasaction="ignore")
            wr.writeheader()
            wr.writerows(rows)
        os.replace(path + ".tmp", path)
        return print(f"Stopped: the last month of this cost is {until[:7]}")
    m = a.month or date.today().strftime("%Y-%m")
    got = costs_of(a.journal, wl.read_rows(a.journal), m)
    if got is None:
        return print(f"{m}: UNKNOWN, no costs logged and no \"no costs\" said")
    print(f"| Date | Category | What | Amount |\n|---|---|---|---|")
    tot = defaultdict(float)
    for x in sorted(got, key=lambda x: x[0]):
        tot[x[4]] += x[3]
        print(f"| {x[0]} | {x[1]} | {x[2]} | {rp.money(x[3], x[4])} |")
    print(f"\n{m}: " + (cash(tot) or "0"))


def parser():
    ap = argparse.ArgumentParser(description="PARASITER: my month")
    sub = ap.add_subparsers(dest="cmd", required=True)
    x = sub.add_parser("expense")
    x.add_argument("journal"); x.add_argument("--amount", type=float, required=True); x.add_argument("--what", required=True)
    x.add_argument("--category", choices=CATS, default="other"); x.add_argument("--currency", default="USD"); x.add_argument("--date"); x.add_argument("--monthly", action="store_true")
    x = sub.add_parser("no-costs"); x.add_argument("journal"); x.add_argument("--month")
    x = sub.add_parser("stop"); x.add_argument("journal"); x.add_argument("--what", required=True); x.add_argument("--date")
    x = sub.add_parser("expenses"); x.add_argument("journal"); x.add_argument("--month")
    x = sub.add_parser("build")
    x.add_argument("journal"); x.add_argument("--month"); x.add_argument("--lang", default="en"); x.add_argument("--today"); x.add_argument("--out")
    x.add_argument("--share", action="store_true"); x.add_argument("--no-money", action="store_true"); x.add_argument("--no-pdf", action="store_true")
    return ap


def self_test():
    import contextlib
    import io
    import tempfile
    td = tempfile.mkdtemp()
    j = os.path.join(td, "parasite-seo-progress.csv")

    def write(path, head, body):
        with open(path, "w", encoding="utf-8", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(head)
            wr.writerows(body)
    write(j, ["date", "event", "page_url", "platform", "offer", "program", "main_query", "status", "position", "note", "cost"], [
        ("2026-11-10", "published", "https://a.example/0", "alpha", "offer-a", "Net A", "q0", "", "", "", ""), ("2026-12-03", "published", "https://a.example/1", "alpha", "offer-a", "Net A", "q1", "", "", "", ""),
        ("2026-12-09", "published", "https://hidden.example/x", "hiddenplace", "offer-b", "Net A", "q2", "", "", "", ""), ("2026-12-10", "submitted", "https://a.example/1", "alpha", "", "", "", "", "", "via Indexer One", "0.5"),
        ("2026-12-20", "check", "https://a.example/1", "alpha", "", "", "", "indexed", "7", "", ""), ("2026-12-20", "check", "https://hidden.example/x", "hiddenplace", "", "", "", "removed", "", "", "")])
    write(wl.platforms_path(j), ["platform", "domain", "type", "state", "class"], [("alpha", "a.example", "forum", "active", "proven"), ("hiddenplace", "hidden.example", "forum", "active", "web2")])
    write(os.path.join(td, "pattern-runs.csv"), ["date", "category", "source", "queries", "products", "found", "passed"], [("2026-12-05", "1.1", "live", 5, "x", 9, 4), ("2026-11-05", "1.1", "live", 5, "x", 9, 9)])
    with open(os.path.join(td, "parasite-seo-tasks.json"), "w", encoding="utf-8") as f:
        json.dump({"tasks": [{"id": 1, "title": "Task <b>one</b>", "status": "done", "done_at": "2026-12-07"}, {"id": 2, "title": "open", "status": "open"}], "archive": [{"id": 3, "title": "old", "status": "done", "done_at": "2026-11-07"}]}, f)

    def go(*x):
        spec, counts, lines = build(parser().parse_args(["build", j, "--today", "2027-01-02", "--no-pdf", *x]))
        return spec, counts, lines, open(lines[0].split(": ", 1)[1], encoding="utf-8").read()

    def cmd(*x):
        old, sys.argv = sys.argv, ["x", *x]
        try:
            with contextlib.redirect_stdout(io.StringIO()) as o:
                main()
        finally:
            sys.argv = old
        return o.getvalue()
    spec, counts, lines, page = go()
    assert counts == {"published": 2, "live": 1, "indexed": 1, "top10": 1, "platforms": 2, "searches": 1, "platforms_found": 4, "checks": 2, "audits": 0, "tasks_done": 1}, counts
    k = {x["label"]: x["value"] for x in spec["kpis"]}
    assert k["Commission"] is None and k["Profit"] is None and k["Costs"] == "$0.50", k
    assert "profit are unknown" in page and "<b>one</b>" not in page and lines[-1].startswith("COUNTS 2026-12: {")
    write(wl.sales_path(j), ["date", "program", "network", "offer", "page_url", "commission", "currency", "status", "source"],
          [("2026-12-15", "Net A", "", "offer-a", "https://a.example/1", "40", "USD", "approved", "import:x"), ("2026-12-16", "Net A", "", "offer-b", "https://hidden.example/x", "30", "USD", "pending", "import:x"),
           ("2026-12-17", "Net A", "", "offer-a", "", "99", "USD", "reversed", "import:x")])
    cmd("expense", j, "--amount", "15", "--what", "SEO data", "--category", "seo-data", "--date", "2026-12-05")
    cmd("expense", j, "--amount", "10", "--what", "Tool plan", "--category", "subscriptions", "--date", "2026-10-31", "--monthly")
    spec, _, _, page = go()
    k = {x["label"]: x for x in spec["kpis"]}
    assert k["Commission"]["value"] == "$70.00" and k["Costs"]["value"] == "$25.50" and k["Profit"]["value"] == "$44.50" and "30.00" in k["Commission"]["note"], k
    assert "profit $44.50" in spec["headline"] and "2026-12-31" in page, "a cost of the 31st stays in its month"
    cmd("expense", j, "--amount", "20", "--what", "Indexer credits", "--category", "indexing", "--date", "2026-12-06")
    assert "$45.00" in cmd("expenses", j, "--month", "2026-12"), "a purchase of credits replaces the price per page"
    cmd("stop", j, "--what", "tool plan", "--date", "2026-11-30")
    assert "$35.00" in cmd("expenses", j, "--month", "2026-12")
    cmd("expense", j, "--amount", "5", "--what", "Account", "--currency", "EUR", "--date", "2026-12-08")
    spec, *_ = go()
    assert spec["kpis"][-1]["value"] is None and any("currencies" in x["text"] for x in spec["gaps"]["items"])
    spec, counts, lines, page = go("--share", "--lang", "ru")
    assert not re.search("hiddenplace|hidden.example|offer-b", page) and not any(x.startswith("COUNTS") for x in lines), "the shared version hides the private platform"
    assert {x["label"]: x["value"] for x in spec["kpis"]}["Комиссия"] == "$40.00"
    spec, _, _, page = go("--no-money")
    assert "$" not in re.sub(r"<(script|style)>.*?</\1>", "", page, flags=re.S) and "Commission" not in page
    assert go("--month", "2026-09")[0]["subtitle"] == W["en"]["nothing"] and "UNKNOWN" in cmd("expenses", j, "--month", "2026-09")
    cmd("no-costs", j, "--month", "2026-09")
    assert "UNKNOWN" not in cmd("expenses", j, "--month", "2026-09")
    assert all(len(v) == len(KEYS) and len(v["c_names"]) == len(CATS) for v in W.values())
    print("monthreport self-test: OK")


if __name__ == "__main__":
    main()

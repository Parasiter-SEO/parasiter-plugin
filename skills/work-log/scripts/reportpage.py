#!/usr/bin/env python3
"""PARASITER — "📊 Visualization" of the journal, the platforms and the sales (№148): a branded page and a PDF.

Usage: python3 reportpage.py JOURNAL [--report journal|platforms|sales] [--lang ru] [--share] [--no-pdf]
                             [--out NAME] [--platform P] [--topic T] [--priority high] [--today YYYY-MM-DD]   |  --self-test

Writes NAME.html and NAME.pdf next to the journal (default parasiter-journal / -platforms / -sales; with --share the name ends in
-share). --share: the version to show to others, without the user's Web 2.0 platforms (their private finds), their pages and
the sales tied to them. Reads the same files as worklog.py and never writes to them. Look: client-reports/scripts/visual_report.py.
"""
import argparse
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "client-reports", "scripts")]
import mybase as mb  # noqa: E402
import visual_report as vr  # noqa: E402
import worklog as wl  # noqa: E402

RECHECK = 14                                               # days between alive checks (work-log, check queue)
TONE = {"live": "live", "indexed": "good", "not-indexed": "warn", "dropped": "warn", "noindex": "bad", "removed": "bad", "dead": "bad"}
KEYS = ("journal", "platforms", "sales", "head", "head_p", "head_s", "head_s0", "due", "sub", "months", "nodate", "positions", "missing",
        "g_sales", "g_part", "g_check", "g_query", "by_month", "by_program", "by_offer", "by_platform", "nomonth", "tied", "live_of", "share")
W = {k: dict(zip(KEYS, v)) for k, v in {
    "en": ("Journal", "My platforms", "Sales", "Live pages: {a} of {n}", "Pages on {n} platforms: {a}", "Commission: {m}", "No sales counted yet", "waiting for a check: {k}",
           "Pages are checked again every {d} days.", "Published by month", "Without a date: {k}", "Positions in Google", "What the journal is missing", "No sales report imported yet, so earnings are unknown.",
           "No sales report yet from: {p}.", "pages waiting for an alive check.", "pages without a main query: their position can't be checked.", "Commission by month", "Commission by program", "Commission by offer",
           "Commission by platform", "“?” is a month with no rows in your files.", "Only sales tied to a page.", "live of {n}", "Version to share: private platforms are left out."),
    "ru": ("Журнал", "Мои площадки", "Продажи", "Живых страниц: {a} из {n}", "Страниц на {n} площадках: {a}", "Комиссия: {m}", "Засчитанных продаж пока нет", "ждут проверки: {k}",
           "Страницы проверяются заново каждые {d} дней.", "Опубликовано по месяцам", "Без даты: {k}", "Позиции в Google", "Чего не хватает в журнале", "Отчёт о продажах ещё не загружен, поэтому заработок неизвестен.",
           "Нет отчёта о продажах от: {p}.", "страниц ждут проверки, живы ли они.", "страниц без главного запроса: их позицию не проверить.", "Комиссия по месяцам", "Комиссия по программам", "Комиссия по офферам",
           "Комиссия по площадкам", "«?» — месяц, за который в ваших файлах нет строк.", "Только продажи, привязанные к странице.", "живы из {n}", "Версия для показа: личные площадки убраны."),
    "uk": ("Журнал", "Мої платформи", "Продажі", "Живих сторінок: {a} з {n}", "Сторінок на {n} платформах: {a}", "Комісія: {m}", "Зарахованих продажів поки немає", "чекають перевірки: {k}",
           "Сторінки перевіряються знову кожні {d} днів.", "Опубліковано по місяцях", "Без дати: {k}", "Позиції в Google", "Чого бракує в журналі", "Звіт про продажі ще не завантажено, тому заробіток невідомий.",
           "Немає звіту про продажі від: {p}.", "сторінок чекають перевірки, чи вони живі.", "сторінок без головного запиту: їхню позицію не перевірити.", "Комісія по місяцях", "Комісія по програмах", "Комісія по оферах",
           "Комісія по платформах", "«?» — місяць, за який у ваших файлах немає рядків.", "Лише продажі, прив'язані до сторінки.", "живі з {n}", "Версія для показу: приватні платформи прибрано."),
    "es": ("Diario", "Mis plataformas", "Ventas", "Páginas vivas: {a} de {n}", "Páginas en {n} plataformas: {a}", "Comisión: {m}", "Aún no hay ventas contadas", "pendientes de revisión: {k}",
           "Las páginas se revisan cada {d} días.", "Publicadas por mes", "Sin fecha: {k}", "Posiciones en Google", "Qué falta en el diario", "Aún no hay informe de ventas, así que los ingresos son desconocidos.",
           "Falta el informe de ventas de: {p}.", "páginas pendientes de revisar si siguen vivas.", "páginas sin consulta principal: no se puede revisar su posición.", "Comisión por mes", "Comisión por programa", "Comisión por oferta",
           "Comisión por plataforma", "«?» es un mes sin filas en tus archivos.", "Solo ventas atribuidas a una página.", "vivas de {n}", "Versión para compartir: sin plataformas privadas."),
    "pt": ("Diário", "Minhas plataformas", "Vendas", "Páginas vivas: {a} de {n}", "Páginas em {n} plataformas: {a}", "Comissão: {m}", "Ainda não há vendas contadas", "aguardando verificação: {k}",
           "As páginas são verificadas a cada {d} dias.", "Publicadas por mês", "Sem data: {k}", "Posições no Google", "O que falta no diário", "Nenhum relatório de vendas importado, então os ganhos são desconhecidos.",
           "Falta o relatório de vendas de: {p}.", "páginas aguardando verificar se estão vivas.", "páginas sem consulta principal: não dá para checar a posição.", "Comissão por mês", "Comissão por programa", "Comissão por oferta",
           "Comissão por plataforma", "“?” é um mês sem linhas nos seus arquivos.", "Só vendas ligadas a uma página.", "vivas de {n}", "Versão para compartilhar: sem plataformas privadas."),
}.items()}
SIGN = {"USD": "$", "EUR": "€", "GBP": "£"}


def money(v, cur):
    return f"{SIGN[cur]}{v:,.2f}" if cur in SIGN else f"{v:,.2f} {cur}"


def months(keys, last=12):
    """Every month from the first to the last one, so an empty month is seen."""
    if not keys:
        return []
    (y, m), end, out = map(int, min(keys).split("-")), max(keys), []
    while f"{y}-{m:02d}" <= end:
        out.append(f"{y}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out[-last:]


def month_name(k):
    return f"{k[5:]}.{k[:4]}"


def load(a, today):
    d = mb.collect(a.journal, today, None, a.platform, a.priority, a.topic)
    d["private"] = {p["platform"].lower() for p in d["platforms"] if p["class"] == "web2"}
    d["words"] = [w for p in d["platforms"] if p["class"] == "web2" for w in (p["platform"], p["domain"]) if w]
    if a.platform or a.priority or a.topic:                # a filtered report counts only its own pages and their sales
        urls, names = {p["url"] for p in d["pages"]}, {p["platform"].lower() for p in d["pages"]}
        d["sales"] = [s for s in d["sales"] if s["page"] in urls]
        d["platforms"] = [p for p in d["platforms"] if p["platform"].lower() in names]
    if a.share:
        hidden = {p["url"] for p in d["pages"] if (p["platform"] or "").lower() in d["private"]}
        d["pages"] = [p for p in d["pages"] if p["url"] not in hidden]
        d["platforms"] = [p for p in d["platforms"] if p["platform"].lower() not in d["private"]]
        d["sales"] = [s for s in d["sales"] if s["page"] not in hidden]
    d["pages"] = [p for p in d["pages"] if p["status"] != "moved"]
    rows = wl.read_rows(a.journal)
    d["cov"] = wl.sales_coverage(rows, wl.read_sales(wl.sales_path(a.journal), wl.page_states(rows, today)))
    return d


def totals(sales):
    out = defaultdict(float)
    for s in sales:
        if s["counted"]:
            out[s["currency"]] += s["commission"]
    return {k: v for k, v in out.items() if v}


def status_cell(p, b):
    notes = [f'{b["position"]} {p["position"]:g}'] if p["position"] is not None else []
    if p["last_check"]:
        notes.append(p["last_check"])
    return {"text": b["s"].get(p["status"], p["status"]), "tone": TONE.get(p["status"], "none"), "note": " · ".join(notes)}


def stack(pages, b, top=14):
    by = defaultdict(Counter)
    for p in pages:
        by[p["platform"] or "—"][p["status"]] += 1
    names = sorted(by, key=lambda k: (-sum(by[k].values()), k.lower()))[:top]
    order = list(TONE) + ["not checked yet"]
    return {"type": "stack", "title": b["by_platform"], "labels": names,
            "rows": [[{"value": n, "tone": TONE.get(s, "none"), "label": f"{b['s'].get(s, s)}: {n}"} for s, n in sorted(by[k].items(), key=lambda x: order.index(x[0]) if x[0] in order else 99)] for k in names]}


def missing(d, w, due, query=True):
    """What keeps the report from being complete. An unknown is named, never counted as zero."""
    reported, manual, any_report = d["cov"]
    items = []
    if not any_report and not d["sales"]:
        items.append({"value": w["sales"], "text": w["g_sales"]})
    else:
        left = sorted({p["program"] for p in d["pages"] if p["program"] and p["program"].lower() not in reported}, key=str.lower)
        if left:
            items.append({"value": str(len(left)), "text": w["g_part"].format(p=", ".join(left[:6]) + ("…" if len(left) > 6 else ""))})
    if due:
        items.append({"value": str(due), "text": w["g_check"]})
    nq = sum(1 for p in d["pages"] if not p["query"])
    if nq and query:
        items.append({"value": str(nq), "text": w["g_query"]})
    return {"title": w["missing"], "items": items}


def sales_kpis(d, w, b):
    tot = totals(d["sales"])
    if not d["sales"] and not d["cov"][2]:
        return [{"label": b["k_sales"], "value": None}]
    n = sum(1 if s["commission"] > 0 else -1 if s["commission"] < 0 else 0 for s in d["sales"] if s["counted"])
    return [{"label": b["k_sales"], "value": str(n)}, {"label": b["k_commission"], "value": " + ".join(money(v, k) for k, v in tot.items()) or money(0, d["currency"])}]


def journal_spec(d, w, b, today):
    pages, n = d["pages"], len(d["pages"])
    alive = [p for p in pages if p["status"] in wl.ALIVE]
    due = sum(1 for p in pages if p["status"] not in wl.GONE and (not p["last_check"] or (today - date.fromisoformat(p["last_check"])).days >= RECHECK))
    by = Counter(p["status"] for p in pages)
    dated = Counter(p["published"][:7] for p in pages if p["published"])
    ms, nodate = months(list(dated)), sum(1 for p in pages if not p["published"])
    ranked = sorted((p for p in pages if p["position"] is not None and p["status"] not in wl.GONE), key=lambda p: p["position"])
    head = w["head"].format(a=len(alive), n=n) + (", " + w["due"].format(k=due) if due else "")
    charts = [stack(pages, b)]
    if ms:
        charts.append({"title": w["months"], "labels": [month_name(m) for m in ms], "series": [{"name": w["journal"], "values": [dated[m] for m in ms]}], **({"note": w["nodate"].format(k=nodate)} if nodate else {})})
    tables = []
    if ranked:
        tables.append({"title": w["positions"], "columns": [b["query"], b["platform"], b["position"], b["pos_date"]],
                       "rows": [[{"text": p["query"] or p["topic"], "url": p["url"]}, p["platform"], {"text": f'#{p["position"]:g}', "tone": "good" if p["position"] <= wl.TOP else "none"}, p["pos_date"] or None] for p in ranked[:14]]})
    tables.append({"title": b["sheet_posts"], "columns": [b["page"], b["platform"], b["published"], b["status"]], "search": True, "filters": [1, 3],
                   "rows": [[{"text": ("★ " if p["priority"] == "high" else "") + (p["topic"] or p["url"]), "url": p["url"], "note": p["offer"]}, p["platform"], p["published"] or b["unknown_date"], status_cell(p, b)] for p in pages]})
    return {"title": f'PARASITER: {w["journal"]}', "report": w["journal"], "headline": head, "subtitle": w["sub"].format(d=RECHECK) if due else "",
            "kpis": [{"label": b["k_posts"], "value": str(n)}, {"label": b["k_platforms"], "value": str(len({(p["platform"] or "").lower() for p in pages}))},
                     {"label": b["k_indexed"], "value": str(sum(p["status"] in wl.INDEXED for p in pages)), "tone": "good"}, {"label": b["k_top10"], "value": str(sum(p["position"] <= wl.TOP for p in ranked))}] + sales_kpis(d, w, b),
            "ring": {"center": str(len(alive)), "note": w["live_of"].format(n=n), "segments": [{"label": b["s"].get(s, s), "value": by[s], "tone": TONE.get(s, "none")} for s in [*TONE, *(x for x in by if x not in TONE)] if by[s]]},
            "charts": charts, "gaps": missing(d, w, due), "tables": tables, "footnote": b["foot"]}


def platforms_spec(d, w, b, today):
    pl = [p for p in d["platforms"]]
    known = d["cov"][2] or bool(d["sales"])
    total = sum(p["pages"] for p in pl)
    return {"title": f'PARASITER: {w["platforms"]}', "report": w["platforms"], "headline": w["head_p"].format(n=len(pl), a=total),
            "kpis": [{"label": b["k_platforms"], "value": str(len(pl))}, {"label": b["alive"], "value": str(sum(p["alive"] for p in pl)), "tone": "live"}, {"label": b["indexed"], "value": str(sum(p["indexed"] for p in pl)), "tone": "good"},
                     {"label": b["gone"], "value": str(sum(p["gone"] for p in pl)), "tone": "bad"}, {"label": b["unchecked"], "value": str(sum(p["unchecked"] for p in pl)), "tone": "none"}],
            "charts": [stack(d["pages"], b)] if d["pages"] else [], "footnote": b["foot"],
            "tables": [{"title": w["platforms"], "columns": [b["platform"], b["state"], b["pages"], b["alive"], b["indexed"], b["top10"], b["gone"], b["commission"], b["last_page"]], "search": len(pl) > 8, "filters": [1],
                        "rows": [[{"text": ("★ " if p["priority"] == "high" else "") + p["platform"], "note": p["type"]}, b["s"].get(p["state"], p["state"]), p["pages"], p["alive"], p["indexed"], p["top10"], p["gone"],
                                  money(p["commission"], d["currency"]) if p["commission"] else (None if not known else "—"), p["last_page"] or "—"] for p in pl]}]}


def sales_spec(d, w, b, today):
    cur, counted = d["currency"], [s for s in d["sales"] if s["counted"]]
    main = [s for s in counted if s["currency"] == cur]
    unit, plat = SIGN.get(cur, cur), {p["url"]: p["platform"] for p in d["pages"]}

    def top(key):
        c = defaultdict(float)
        for s in main:
            if key(s):
                c[key(s)] += s["commission"]
        c = sorted(c.items(), key=lambda x: -x[1])[:10]
        return {"type": "hbars", "labels": [k for k, _ in c], "values": [round(v, 2) for _, v in c], "unit": unit} if c and c[0][1] > 0 else None
    by = defaultdict(float)
    for s in main:
        by[s["date"][:7]] += s["commission"]
    ms, charts = months(list(by)), []
    if ms:
        charts.append({"title": f'{w["by_month"]}, {cur}', "labels": [month_name(m) for m in ms], "unit": unit, "note": w["nomonth"] if any(m not in by for m in ms) else "",
                       "series": [{"name": b["commission"], "values": [round(by[m], 2) if m in by else None for m in ms]}]})
    for title, key, note in ((w["by_program"], lambda s: s["program"], ""), (w["by_offer"], lambda s: s["offer"], ""), (w["by_platform"], lambda s: plat.get(s["page"]), w["tied"])):
        c = top(key)
        if c:
            charts.append({**c, "title": title, "note": note})
    tot = totals(d["sales"])
    return {"title": f'PARASITER: {w["sales"]}', "report": w["sales"], "headline": w["head_s"].format(m=" + ".join(money(v, k) for k, v in tot.items())) if tot else w["head_s0"],
            "kpis": sales_kpis(d, w, b), "charts": charts, "gaps": missing(d, w, 0, query=False), "footnote": b["foot"],
            "tables": [{"title": w["sales"], "columns": [b["date"], b["program"], b["offer"], b["platform"], b["commission"], b["sale_status"]], "search": len(d["sales"]) > 14, "filters": [1, 5],
                        "rows": [[s["date"], s["program"] or "—", s["offer"] or "—", plat.get(s["page"]) or "—", money(s["commission"], s["currency"]), {"text": b["s"].get(s["status"], s["status"]), "tone": {"approved": "good", "pending": "warn", "reversed": "bad"}.get(s["status"], "none")}]
                                 for s in d["sales"]]}] if d["sales"] else []}


def make(a):
    today = wl.pdate(a.today) if a.today else date.today()
    lang = a.lang[:2].lower()
    w, b, d = W.get(lang, W["en"]), mb.L.get(lang, mb.L["en"]), load(a, today)
    if not d["pages"] and a.report != "sales":
        sys.exit(b["no_data"])
    spec = {"journal": journal_spec, "platforms": platforms_spec, "sales": sales_spec}[a.report](d, w, b, today)
    spec.update(lang=lang, date=d["today"], private_words=d["words"])
    if a.share:
        spec["footnote"] = w["share"] + " " + spec["footnote"]
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.journal)), f"parasiter-{a.report}" + ("-share" if a.share else ""))
    lines = vr.build(spec, re.sub(r"\.(html|pdf)$", "", out), not a.no_pdf, a.share)
    if d["private"] and not a.share:
        lines.append(f"Private: {len(d['private'])} Web 2.0 platform(s) are on this page. To show it to someone, make the version with --share.")
    return spec, lines


def parser():
    ap = argparse.ArgumentParser(description="PARASITER: the journal, platforms or sales as a branded page and a PDF")
    ap.add_argument("journal", nargs="?"); ap.add_argument("--report", default="journal", choices=["journal", "platforms", "sales"])
    ap.add_argument("--lang", default="en"); ap.add_argument("--share", action="store_true", help="without the private Web 2.0 platforms")
    ap.add_argument("--no-pdf", action="store_true"); ap.add_argument("--out"); ap.add_argument("--today")
    ap.add_argument("--platform"); ap.add_argument("--topic"); ap.add_argument("--priority", choices=wl.PRIORITIES)
    ap.add_argument("--self-test", action="store_true")
    return ap


def self_test():
    import json
    import tempfile
    td = tempfile.mkdtemp()
    j = os.path.join(td, "parasite-seo-progress.csv")
    rows = [("2026-10-05", "published", "https://a.example/one", "alpha", "offer-a", "Net A", "", "best one", "", ""), ("2026-12-01", "published", "https://a.example/two", "alpha", "offer-a", "Net A", "", "", "", ""),
            ("2026-12-02", "published", "https://hidden.example/x", "hiddenplace", "offer-b", "Net B", "", "best x", "", ""), ("2026-12-20", "check", "https://a.example/one", "alpha", "", "", "", "", "indexed", "4"),
            ("2026-12-20", "check", "https://hidden.example/x", "hiddenplace", "", "", "", "", "removed", "")]
    cols = ["date", "event", "page_url", "platform", "offer", "program", "sub_id", "main_query", "status", "position"]

    def write(path, head, body):
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(",".join(x) for x in [head, *body]) + "\n")
    write(j, cols, rows)
    write(wl.platforms_path(j), ["platform", "domain", "type", "state", "class"], [("alpha", "a.example", "forum", "active", "proven"), ("hiddenplace", "hidden.example", "forum", "active", "web2")])

    def go(*x):
        spec, lines = make(parser().parse_args([j, "--today", "2026-12-29", "--no-pdf", *x]))
        return spec, lines, open(lines[0].split(": ", 1)[1], encoding="utf-8").read()
    spec, lines, page = go()
    assert spec["headline"].startswith("Live pages: 1 of 3") and "check: 1" in spec["headline"], spec["headline"]
    assert spec["kpis"][-1]["value"] is None and "earnings are unknown" in page and "$0" not in page, "no report is not zero"
    assert "hiddenplace" in page and any(x.startswith("Private: 1") for x in lines)
    for r in ("journal", "platforms", "sales"):
        spec, lines, page = go("--report", r, "--share", "--lang", "ru")
        assert not re.search("hiddenplace|hidden.example", page) and lines[0].endswith("-share.html"), r
    write(wl.sales_path(j), ["date", "program", "network", "offer", "page_url", "commission", "currency", "status", "source"],
          [("2026-10-10", "Net A", "", "offer-a", "https://a.example/one", "40", "USD", "approved", "import:x"), ("2026-12-10", "Net B", "", "offer-b", "https://hidden.example/x", "60", "USD", "approved", "import:x")])
    spec, _, page = go("--report", "sales")
    assert spec["headline"] == "Commission: $100.00" and spec["charts"][0]["series"][0]["values"] == [40.0, None, 60.0], spec
    spec, _, page = go("--report", "sales", "--share")
    assert spec["headline"] == "Commission: $40.00" and not re.search("hiddenplace|hidden.example", page), spec["headline"]
    assert all(set(W[k]) == set(KEYS) and len(v) == len(KEYS) for k, v in W.items()) and json.dumps(spec)
    print("reportpage self-test: OK")


def main():
    ap = parser()
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.journal or not os.path.exists(a.journal):
        sys.exit("Journal not found: " + str(a.journal))
    print("\n".join(x for x in make(a)[1] if x))


if __name__ == "__main__":
    main()

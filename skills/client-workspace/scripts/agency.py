#!/usr/bin/env python3
"""PARASITER — clients of an agency (№123): brief, approvals, content plan, month 0, interim results, reports.

Run in the user's PARASITER folder. Everything stays in clients/<slug>/ on the user's computer; nothing is sent anywhere.

  agency   --name "Northwind Digital" [--accent "#0E8F6E"] [--lang en]             once: the name and colour on client reports
  new      NAME --site URL [--type services] [--country US] [--lang en] [--approver "Ann Lee"] [--approvals brief,plan,text]
  list
  add      CLIENT --month 2027-01 --date 2027-01-12 --topic T --query Q --platform P [--format F] [--to URL] [--cost 0] [--kind piece|profile|paid]
  edit     CLIENT ID --topic ... --platform ...        a changed row goes back to "idea" and needs approval again
  send     CLIENT brief|plan|text|report [--ids 1,2] [--month 2027-01] [--item 2027-01]      what went to the client, with the date
  answer   CLIENT brief|plan|text|report approved|changes --by "Ann Lee" [--ids 1,2 | --except 4] [--month M] [--item I] [--note "..."]
  written  CLIENT ID                                   a new version of the text is ready
  link     CLIENT ID                                   the client's page with UTM and the sub-ID for this piece
  published CLIENT ID URL [--date D]                   only an approved text; also writes the page to the client's journal
  metric   CLIENT PERIOD key=value ... [--source S]    PERIOD = M0 (before the work) or 2027-01
  gsc      CLIENT PERIOD FILE --brand "acme,ac me"     Search Console export (.zip or .csv) → clicks, impressions, brand clicks
  position CLIENT PERIOD QUERY NUMBER|- [--url URL]    "-" = checked, not found
  today    [--today D]                                 all clients: what waits for the client, what to do, what is due
  status   CLIENT [--today D]                          the weekly 5 lines for the client, in the client's language
  report   CLIENT start|plan|day14|month [--period 2027-01] [--hide-private] [--today D] [--no-pdf]     page + PDF in the agency's name
  history  CLIENT                                      who approved what, when, which version
  --self-test

Stages open only after the client's yes: brief → plan → text → published. A stage the client doesn't approve is left out of --approvals.
"""
import argparse
import csv
import io
import json
import os
import re
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "..", "work-log", "scripts"), os.path.join(HERE, "..", "..", "client-reports", "scripts")]
import visual_report as vr  # noqa: E402
import worklog as wl  # noqa: E402

ROOT = Path("clients")
PLAN = ["id", "month", "date", "kind", "topic", "query", "platform", "format", "to", "cost", "status", "version", "sub_id", "url", "note"]
LOG = ["date", "stage", "item", "version", "event", "by", "note"]
METRICS = ["period", "key", "value", "source"]
POSITIONS = ["period", "query", "position", "url"]
STAGES = ("brief", "plan", "text", "report")
REMIND = 3                                                 # days without an answer before a reminder
CHECKPOINTS = (14, 30, 60, 90)
DONE = ("published",)
NAMES = {"linkedin": "LinkedIn", "youtube": "YouTube", "tiktok": "TikTok", "einpresswire": "EIN Presswire", "globenewswire": "GlobeNewswire", "producthunt": "Product Hunt", "slideshare": "SlideShare"}   # as the client knows them

L = {
    "en": dict(start="Where we start", start_h="Where {c} stands before the work", plan="Content plan", plan_h="Pieces for your approval: {n}", d14="First results", d14_h="Live pages: {a} of {n}", month="Monthly report",
               month_h="Live pages: {n}, visits to your site: {v}", m0="Before the work", now="Now", clicks="Clicks from Google", impressions="Impressions in Google", brand="Clicks from searches for your brand", visits="Visits from our pages",
               conv="Leads and sales from our pages", top10="Your queries in the top 10", pages="Pages published", live="Live", indexed="In Google", notyet="Not in Google yet", gone="Removed", gone1="Removed", unchecked1="Not checked yet", unchecked="Not checked yet",
               queries="Your queries", query="Query", position="Position", page="Page", platform="Platform", status="Status", topic="Topic", when="Date", cost="Cost", form="Format", nf="not found", unk="unknown", was="was {x}", of="of {n}",
               did="What we did", need="What needs attention", nxt="What's next", by_platform="Visits by platform", by_month="Visits from our pages by month", brand_month="Clicks from searches for your brand", our="Our pages",
               d_pub="Published: {a} of {n} planned pieces", d_wait="Waiting for your answer: {n}", d_gone="{p}: the page was removed, we will place it again", d_noidx="Pages not in Google yet: {n}. New pages often need several weeks.",
               d_nochk="Pages not checked yet: {n}", d_nopos="Positions of our pages have not been checked yet", d_early="It is too early to judge positions: Google keeps moving new pages in the first weeks.", d_next="{d} · {t} ({p})", d_strong="Strengthen: {t}, position {x}",
               d_nothing="Nothing is waiting", foot="Visits: your Google Analytics, only links from our pages. Clicks: your Search Console, your own site. Unknown means there is no data, not zero. Search positions can't be guaranteed.",
               avg="“Before the work” is an average for 30 days.", held="Pages shown without the platform's name: {n}.", hidden="name on request", partial="days of the month: {n}", planask="Reply “approved”, or name the rows to change.",
               st_t="Status for the week {a} – {b}", st_pub="Published: {x}", st_live="Live pages: {a} of {n}, in Google: {i}", st_wait="Waiting for you: {x}", st_next="Next: {x}", st_gone="Removed and being replaced: {x}", none="nothing", texts="texts to approve", briefw="the brief", planw="the plan", reportw="the report"),
    "ru": dict(start="Откуда начинаем", start_h="{c}: что есть до начала работ", plan="Контент-план", plan_h="Публикаций на утверждение: {n}", d14="Первые результаты", d14_h="Живых страниц: {a} из {n}", month="Отчёт за месяц",
               month_h="Живых страниц: {n}, визитов на ваш сайт: {v}", m0="До начала работ", now="Сейчас", clicks="Клики из Google", impressions="Показы в Google", brand="Клики по запросам с вашим брендом", visits="Визиты с наших страниц",
               conv="Заявки и продажи с наших страниц", top10="Ваши запросы в топ-10", pages="Опубликовано страниц", live="Живые", indexed="В Google", notyet="Ещё не в Google", gone="Удалены", gone1="Удалена", unchecked1="Ещё не проверена", unchecked="Ещё не проверены",
               queries="Ваши запросы", query="Запрос", position="Позиция", page="Страница", platform="Площадка", status="Статус", topic="Тема", when="Дата", cost="Стоимость", form="Формат", nf="не найден", unk="неизвестно", was="было {x}", of="из {n}",
               did="Что сделали", need="На что обратить внимание", nxt="Что дальше", by_platform="Визиты по площадкам", by_month="Визиты с наших страниц по месяцам", brand_month="Клики по запросам с вашим брендом", our="Наши страницы",
               d_pub="Опубликовано {a} из {n} по плану", d_wait="Ждут вашего ответа: {n}", d_gone="{p}: страницу удалили, разместим заново", d_noidx="Страниц ещё не в Google: {n}. Новым страницам часто нужно несколько недель.",
               d_nochk="Страниц ещё не проверено: {n}", d_nopos="Позиции наших страниц ещё не проверялись", d_early="О позициях судить рано: первые недели Google часто двигает новые страницы.", d_next="{d} · {t} ({p})", d_strong="Усилить: {t}, позиция {x}",
               d_nothing="Ничего не ждёт", foot="Визиты: ваша Google Аналитика, только ссылки с наших страниц. Клики: ваша Search Console, ваш сайт. «Неизвестно» значит, что данных нет, а не ноль. Позиции в поиске гарантировать нельзя.",
               avg="«До начала работ»: среднее за 30 дней.", held="Страниц показано без названия площадки: {n}.", hidden="название по запросу", partial="дней месяца: {n}", planask="Ответьте «одобрено» или назовите строки, которые нужно изменить.",
               st_t="Статус за неделю {a} – {b}", st_pub="Опубликовано: {x}", st_live="Живых страниц: {a} из {n}, в Google: {i}", st_wait="Ждём от вас: {x}", st_next="Дальше: {x}", st_gone="Удалены, размещаем заново: {x}", none="ничего", texts="одобрить тексты", briefw="бриф", planw="план", reportw="отчёт"),
    "uk": dict(start="Звідки починаємо", start_h="{c}: що є до початку робіт", plan="Контент-план", plan_h="Публікацій на затвердження: {n}", d14="Перші результати", d14_h="Живих сторінок: {a} з {n}", month="Звіт за місяць",
               month_h="Живих сторінок: {n}, візитів на ваш сайт: {v}", m0="До початку робіт", now="Зараз", clicks="Кліки з Google", impressions="Покази в Google", brand="Кліки за запитами з вашим брендом", visits="Візити з наших сторінок",
               conv="Заявки та продажі з наших сторінок", top10="Ваші запити в топ-10", pages="Опубліковано сторінок", live="Живі", indexed="У Google", notyet="Ще не в Google", gone="Видалені", gone1="Видалена", unchecked1="Ще не перевірена", unchecked="Ще не перевірені",
               queries="Ваші запити", query="Запит", position="Позиція", page="Сторінка", platform="Платформа", status="Статус", topic="Тема", when="Дата", cost="Вартість", form="Формат", nf="не знайдено", unk="невідомо", was="було {x}", of="з {n}",
               did="Що зробили", need="На що звернути увагу", nxt="Що далі", by_platform="Візити за платформами", by_month="Візити з наших сторінок по місяцях", brand_month="Кліки за запитами з вашим брендом", our="Наші сторінки",
               d_pub="Опубліковано {a} з {n} за планом", d_wait="Чекають вашої відповіді: {n}", d_gone="{p}: сторінку видалили, розмістимо знову", d_noidx="Сторінок ще не в Google: {n}. Новим сторінкам часто потрібно кілька тижнів.",
               d_nochk="Сторінок ще не перевірено: {n}", d_nopos="Позиції наших сторінок ще не перевірялися", d_early="Про позиції судити рано: перші тижні Google часто рухає нові сторінки.", d_next="{d} · {t} ({p})", d_strong="Підсилити: {t}, позиція {x}",
               d_nothing="Нічого не чекає", foot="Візити: ваша Google Аналітика, лише посилання з наших сторінок. Кліки: ваша Search Console, ваш сайт. «Невідомо» означає, що даних немає, а не нуль. Позиції в пошуку гарантувати не можна.",
               avg="«До початку робіт»: середнє за 30 днів.", held="Сторінок показано без назви платформи: {n}.", hidden="назва за запитом", partial="днів місяця: {n}", planask="Відповідайте «затверджено» або назвіть рядки, які треба змінити.",
               st_t="Статус за тиждень {a} – {b}", st_pub="Опубліковано: {x}", st_live="Живих сторінок: {a} з {n}, у Google: {i}", st_wait="Чекаємо від вас: {x}", st_next="Далі: {x}", st_gone="Видалені, розміщуємо знову: {x}", none="нічого", texts="затвердити тексти", briefw="бриф", planw="план", reportw="звіт"),
    "es": dict(start="Punto de partida", start_h="{c}: la situación antes del trabajo", plan="Plan de contenidos", plan_h="Publicaciones por aprobar: {n}", d14="Primeros resultados", d14_h="Páginas activas: {a} de {n}", month="Informe mensual",
               month_h="Páginas activas: {n}, visitas a tu sitio: {v}", m0="Antes del trabajo", now="Ahora", clicks="Clics desde Google", impressions="Impresiones en Google", brand="Clics de búsquedas de tu marca", visits="Visitas desde nuestras páginas",
               conv="Contactos y ventas desde nuestras páginas", top10="Tus consultas en el top 10", pages="Páginas publicadas", live="Activas", indexed="En Google", notyet="Aún no en Google", gone="Eliminadas", gone1="Eliminada", unchecked1="Aún sin revisar", unchecked="Aún sin revisar",
               queries="Tus consultas", query="Consulta", position="Posición", page="Página", platform="Plataforma", status="Estado", topic="Tema", when="Fecha", cost="Coste", form="Formato", nf="no aparece", unk="desconocido", was="antes {x}", of="de {n}",
               did="Qué hicimos", need="Qué requiere atención", nxt="Qué sigue", by_platform="Visitas por plataforma", by_month="Visitas desde nuestras páginas por mes", brand_month="Clics de búsquedas de tu marca", our="Nuestras páginas",
               d_pub="Publicadas {a} de {n} del plan", d_wait="Esperan tu respuesta: {n}", d_gone="{p}: eliminaron la página, la publicaremos de nuevo", d_noidx="Páginas aún no en Google: {n}. Las páginas nuevas suelen necesitar varias semanas.",
               d_nochk="Páginas aún sin revisar: {n}", d_nopos="Las posiciones de nuestras páginas aún no se han revisado", d_early="Es pronto para juzgar posiciones: Google mueve las páginas nuevas en las primeras semanas.", d_next="{d} · {t} ({p})", d_strong="Reforzar: {t}, posición {x}",
               d_nothing="No hay nada pendiente", foot="Visitas: tu Google Analytics, solo enlaces de nuestras páginas. Clics: tu Search Console, tu propio sitio. Desconocido significa sin datos, no cero. No se pueden garantizar posiciones.",
               avg="«Antes del trabajo» es una media de 30 días.", held="Páginas mostradas sin el nombre de la plataforma: {n}.", hidden="nombre a petición", partial="días del mes: {n}", planask="Responde «aprobado» o indica las filas que hay que cambiar.",
               st_t="Estado de la semana {a} – {b}", st_pub="Publicado: {x}", st_live="Páginas activas: {a} de {n}, en Google: {i}", st_wait="Esperamos de ti: {x}", st_next="Siguiente: {x}", st_gone="Eliminadas, las publicamos de nuevo: {x}", none="nada", texts="aprobar textos", briefw="el brief", planw="el plan", reportw="el informe"),
    "pt": dict(start="Ponto de partida", start_h="{c}: a situação antes do trabalho", plan="Plano de conteúdo", plan_h="Publicações para aprovar: {n}", d14="Primeiros resultados", d14_h="Páginas no ar: {a} de {n}", month="Relatório mensal",
               month_h="Páginas no ar: {n}, visitas ao seu site: {v}", m0="Antes do trabalho", now="Agora", clicks="Cliques do Google", impressions="Impressões no Google", brand="Cliques de buscas pela sua marca", visits="Visitas das nossas páginas",
               conv="Contatos e vendas das nossas páginas", top10="Suas consultas no top 10", pages="Páginas publicadas", live="No ar", indexed="No Google", notyet="Ainda não no Google", gone="Removidas", gone1="Removida", unchecked1="Ainda não verificada", unchecked="Ainda não verificadas",
               queries="Suas consultas", query="Consulta", position="Posição", page="Página", platform="Plataforma", status="Status", topic="Tema", when="Data", cost="Custo", form="Formato", nf="não encontrada", unk="desconhecido", was="antes {x}", of="de {n}",
               did="O que fizemos", need="O que precisa de atenção", nxt="Próximos passos", by_platform="Visitas por plataforma", by_month="Visitas das nossas páginas por mês", brand_month="Cliques de buscas pela sua marca", our="Nossas páginas",
               d_pub="Publicadas {a} de {n} do plano", d_wait="Aguardam sua resposta: {n}", d_gone="{p}: a página foi removida, vamos publicar de novo", d_noidx="Páginas ainda não no Google: {n}. Páginas novas costumam precisar de várias semanas.",
               d_nochk="Páginas ainda não verificadas: {n}", d_nopos="As posições das nossas páginas ainda não foram verificadas", d_early="É cedo para julgar posições: o Google move páginas novas nas primeiras semanas.", d_next="{d} · {t} ({p})", d_strong="Reforçar: {t}, posição {x}",
               d_nothing="Nada pendente", foot="Visitas: seu Google Analytics, só links das nossas páginas. Cliques: seu Search Console, seu próprio site. Desconhecido significa sem dados, não zero. Não é possível garantir posições.",
               avg="“Antes do trabalho” é uma média de 30 dias.", held="Páginas mostradas sem o nome da plataforma: {n}.", hidden="nome sob consulta", partial="dias do mês: {n}", planask="Responda “aprovado” ou indique as linhas a mudar.",
               st_t="Status da semana {a} – {b}", st_pub="Publicado: {x}", st_live="Páginas no ar: {a} de {n}, no Google: {i}", st_wait="Aguardamos de você: {x}", st_next="A seguir: {x}", st_gone="Removidas, publicando de novo: {x}", none="nada", texts="aprovar textos", briefw="o briefing", planw="o plano", reportw="o relatório"),
}

BRIEF = """# {name}: client brief
Site: {site} · Type: {type} · Country: {country} · Language of texts and reports: {lang} · Approves: {approver}

Fill from the client's site first. What the site doesn't say is [ASK CLIENT]. Never guess a fact, a price or a claim.

## 1. Business
- What they sell, top 3 to push: [ASK CLIENT]
- Price level or offer:
- Who buys and what problem it solves:
- What makes them different (the client's words):
- Competitors, 2–5 with sites:

## 2. The result we work for
- Target action (order, lead, call, sign-up, booking):
- What one such action is worth to the client: [ASK CLIENT]
- What the client calls a success after 90 days: [ASK CLIENT]

## 3. Where visitors go
- Main page for our links:
- Other pages and channels (YouTube, LinkedIn, Instagram…):

## 4. Search queries, 5–15
| Query | Why it matters | Page that should answer it |
|---|---|---|

## 5. Voice and limits
- Tone, words to avoid:
- Claims the client allows and can prove: [ASK CLIENT]
- Legal limits (health, finance, regulated products): [ASK CLIENT]
- Topics, sites or competitors we must not name: [ASK CLIENT]

## 6. Work and approvals
- Pieces a month and budget for paid placements: [ASK CLIENT]
- Who approves, within how many days, how many rounds of edits: [ASK CLIENT]
- Day and form of the report:

## 7. Access (viewer rights only, never passwords)
- Search Console: [ASK CLIENT]
- Google Analytics 4: [ASK CLIENT]
- Logo, colours, product photos: [ASK CLIENT]
"""


def die(text):
    sys.exit(text)


def slug(text):
    s = re.sub(r"[^\w]+", "-", text.lower(), flags=re.U).strip("-_")
    return s or die("The name needs letters or digits.")


def read(path, cols):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{c: (r.get(c) or "") for c in cols} for r in csv.DictReader(f)]


def write(path, cols, rows):
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)                                  # a broken write never eats the approvals


def day(text):
    try:
        return date.fromisoformat(text)
    except (TypeError, ValueError):
        die(f"Not a date (YYYY-MM-DD): {text}")


def period_ok(p):
    if p == "M0" or re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", p or ""):
        return p
    die(f"Period is M0 (before the work) or a month like 2027-01, not: {p}")


class Client:
    def __init__(self, name):
        found = [d for d in sorted(ROOT.glob("*/client.json"))]
        want = name.lower()
        hit = [d for d in found if d.parent.name == want or d.parent.name == slug(name) or json.loads(d.read_text(encoding="utf-8"))["name"].lower() == want]
        if not hit:
            die(f"No client “{name}”. Clients: " + (", ".join(d.parent.name for d in found) or "none yet, start with: new NAME --site URL"))
        self.dir = hit[0].parent
        self.slug = self.dir.name
        self.info = json.loads(hit[0].read_text(encoding="utf-8"))
        self.plan = read(self.dir / "content-plan.csv", PLAN)
        self.log = read(self.dir / "approvals.csv", LOG)
        self.metrics = read(self.dir / "metrics.csv", METRICS)
        self.positions = read(self.dir / "positions.csv", POSITIONS)
        self.t = L.get(self.info.get("lang", "en")[:2], L["en"])

    @property
    def journal(self):
        return str(self.dir / "parasite-seo-progress.csv")

    def save(self):
        write(self.dir / "content-plan.csv", PLAN, self.plan)
        write(self.dir / "approvals.csv", LOG, self.log)
        write(self.dir / "metrics.csv", METRICS, self.metrics)
        write(self.dir / "positions.csv", POSITIONS, self.positions)

    def note(self, when, stage, item, event, by="", note="", version=""):
        self.log.append(dict(date=when.isoformat(), stage=stage, item=str(item), version=str(version), event=event, by=by, note=note))

    def needs(self, stage):
        return stage in self.info.get("approvals", ["brief", "plan", "text"])

    def last(self, stage, item=""):
        rows = [r for r in self.log if r["stage"] == stage and r["item"] == str(item)]
        return rows[-1] if rows else None

    def row(self, rid):
        return next((r for r in self.plan if r["id"] == str(rid)), None) or die(f"No row {rid} in the plan of {self.info['name']}.")

    def pages(self, today):
        """Our pages from the client's journal, without the client's own site."""
        states = wl.page_states(wl.read_rows(self.journal), today) if os.path.exists(self.journal) else {}
        return [p for p in states.values() if p["platform"] != "own-site"]

    def visits(self, month=None):
        """(visits, conversions, by platform) from our links; None = nothing was imported for the period."""
        if not os.path.exists(self.journal):
            return None, None, {}
        rows = [r for r in wl.read_rows(self.journal) if r["event"] == "traffic" and (not month or r["_d"].isoformat()[:7] == month)]
        if not rows:
            return None, None, {}
        by = defaultdict(float)
        for r in rows:
            by[r["platform"] or "?"] += wl.num(r.get("views")) or 0
        conv = [wl.num(r.get("sales")) for r in rows if (r.get("sales") or "").strip()]
        return sum(by.values()), (sum(conv) if conv else None), dict(by)

    def metric(self, period, key):
        r = next((m for m in reversed(self.metrics) if m["period"] == period and m["key"] == key), None)
        return wl.num(r["value"]) if r else None

    def set_metric(self, period, key, value, source=""):
        self.metrics = [m for m in self.metrics if not (m["period"] == period and m["key"] == key)]
        self.metrics.append(dict(period=period, key=key, value=str(value), source=source))

    def private(self):
        base = wl.read_platforms(wl.platforms_path(self.journal))
        own = wl.read_platforms("parasite-seo-platforms.csv") if os.path.exists("parasite-seo-platforms.csv") else {}
        return {k.lower() for b in (base, own) for k, r in b.items() if (r.get("class") or "").lower() == "web2"}


def agency_info():
    f = ROOT / "agency.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def clients():
    return [Client(f.parent.name) for f in sorted(ROOT.glob("*/client.json"))]


def pick(c, a, among):
    """Rows a command is about: --ids, else every row in the given states (of --month), minus --except."""
    if a.ids:
        rows = [c.row(i.strip()) for i in a.ids.split(",") if i.strip()]
    else:
        rows = [r for r in c.plan if r["status"] in among and (not a.month or r["month"] == a.month)]
    skip = {i.strip() for i in (getattr(a, "except_", "") or "").split(",") if i.strip()}
    for i in skip:
        c.row(i)
    return [r for r in rows if r["id"] not in skip]


def cmd_agency(a):
    ROOT.mkdir(exist_ok=True)
    d = agency_info()
    d.update({k: v for k, v in dict(name=a.name, accent=a.accent, lang=a.lang).items() if v})
    if not d.get("name"):
        die("Say the agency's name: agency --name \"…\"")
    if d.get("accent") and not re.fullmatch(r"#?[0-9a-fA-F]{6}", d["accent"]):
        die("The colour is six digits like #0E8F6E.")
    (ROOT / "agency.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Agency on client reports: {d['name']}" + (f", colour {d['accent']}" if d.get("accent") else ""))


def cmd_new(a):
    s = slug(a.client)
    d = ROOT / s
    if (d / "client.json").exists():
        die(f"The client {s} already exists.")
    if a.site and not re.match(r"https?://", a.site):
        a.site = "https://" + a.site
    ap = [x.strip() for x in a.approvals.split(",") if x.strip()]
    if set(ap) - {"brief", "plan", "text"}:
        die("--approvals is a list of: brief, plan, text")
    (d / "reports").mkdir(parents=True, exist_ok=True)
    info = dict(name=a.client, site=a.site, type=a.type, country=a.country, lang=a.lang or agency_info().get("lang", "en"), approver=a.approver, approvals=ap, since=a.today.isoformat())
    (d / "client.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "client-brief.md").write_text(BRIEF.format(**{k: v or "[ASK CLIENT]" for k, v in info.items()}), encoding="utf-8")
    c = Client(s)
    c.save()
    print(f"Client {a.client}: folder {d}\nNext: fill {d / 'client-brief.md'} from the site, then: send {s} brief")


def cmd_list(a):
    for c in clients():
        st = Counter(r["status"] for r in c.plan)
        print(f"{c.slug} · {c.info['name']} · {c.info.get('site') or 'no site'} · " + (", ".join(f"{k}: {v}" for k, v in st.items()) or "no plan yet"))
    if not clients():
        print("No clients yet.")


FIELDS = ("month", "date", "kind", "topic", "query", "platform", "format", "to", "cost", "note")


def cmd_add(a):
    c = Client(a.client)
    when = day(a.date).isoformat() if a.date else ""
    month = a.month or when[:7]
    period_ok(month) if month else die("Say --date or --month.")
    n = 1 + max([int(r["id"]) for r in c.plan if r["id"].isdigit()] or [0])
    r = {k: "" for k in PLAN} | {k: (getattr(a, k) or "") for k in FIELDS} | dict(id=str(n), month=month, date=when, kind=a.kind or "piece", status="idea", version="0")
    if not r["topic"] or not r["platform"]:
        die("A row needs --topic and --platform.")
    r["to"] = r["to"] or c.info.get("site", "")
    words = [w for w in re.split(r"[^a-z0-9]+", (r["query"] or r["topic"]).lower()) if w][:4]
    r["sub_id"] = "-".join([re.sub(r"[^a-z0-9]+", "", r["platform"].lower())[:10] or "page"] + words + [str(n)])
    c.plan.append(r)
    c.save()
    print(f"Row {n}: {r['topic']} · {r['platform']} · {r['date'] or r['month']}")
    if r["platform"].lower() in c.private():
        print(f"! {r['platform']} is your private Web 2.0 platform: the client will see its name in the plan. Use report --hide-private, or choose another one.")


def cmd_edit(a):
    c = Client(a.client)
    r = c.row(a.id)
    new = {k: getattr(a, k) for k in FIELDS if getattr(a, k) is not None and getattr(a, k) != r[k]}
    if not new:
        die("Nothing to change.")
    if r["status"] == "published":
        die("This piece is published. Add a new row for a new version.")
    r.update(new)
    if new.get("date"):
        r["month"] = day(new["date"]).isoformat()[:7]
    if set(new) - {"note"} and r["status"] != "idea":
        c.note(a.today, "plan", r["id"], "edited", note="was " + r["status"] + "; changed: " + ", ".join(new))
        r["status"] = "idea"
        print(f"Row {r['id']} changed, so it needs the client's approval again.")
    c.save()
    print(f"Row {r['id']}: {r['topic']} · {r['platform']} · {r['date'] or r['month']} · {r['status']}")


def brief_open(c):
    last = c.last("brief")
    return c.needs("brief") and not (last and last["event"] == "approved")


def cmd_send(a):
    c = Client(a.client)
    if a.stage == "brief":
        c.note(a.today, "brief", "", "sent", version=1 + sum(1 for r in c.log if r["stage"] == "brief" and r["event"] == "sent"))
        what = "brief"
        ask = (c.dir / "client-brief.md").read_text(encoding="utf-8").count("[ASK CLIENT]")
        if ask:
            what += f" ({ask} questions for the client are still open in it)"
    elif a.stage == "report":
        c.note(a.today, "report", a.item or a.month or die("Say which report: --item 2027-01 or --item day14"), "sent")
        what = f"report {a.item or a.month}"
    else:
        if a.stage == "plan" and brief_open(c):
            die("The brief is not approved yet. First: answer " + c.slug + " brief approved --by …")
        states = {"plan": ("idea", "plan-changes"), "text": ("written",)}[a.stage]
        rows = pick(c, a, states)
        wrong = [r["id"] for r in rows if r["status"] not in states]
        if wrong:
            die(f"Rows {', '.join(wrong)} are not ready to go to the client as {a.stage}: " + ", ".join(sorted({c.row(i)['status'] for i in wrong})))
        if not rows:
            die(f"Nothing to send: no rows in the state {' or '.join(states)}.")
        for r in rows:
            r["status"] = a.stage + "-sent"
            c.note(a.today, a.stage, r["id"], "sent", version=r["version"])
        what = f"{a.stage}: rows " + ", ".join(r["id"] for r in rows)
    c.save()
    print(f"{c.info['name']} · sent {a.today}: {what}. A reminder comes up in `today` after {REMIND} days without an answer.")


def cmd_answer(a):
    c = Client(a.client)
    by = a.by or c.info.get("approver") or die("Say who answered: --by \"name\". The record protects you in a dispute.")
    if a.stage in ("brief", "report"):
        item = "" if a.stage == "brief" else (a.item or a.month or die("Say which report: --item 2027-01"))
        prev = c.last(a.stage, item)
        if not prev:
            die(f"The {a.stage} was not sent to the client yet. First: send {c.slug} {a.stage}")
        c.note(a.today, a.stage, item, a.decision, by, a.note, prev["version"])
        rows = []
    else:
        rows = pick(c, a, (a.stage + "-sent",))
        wrong = [r["id"] for r in rows if r["status"] != a.stage + "-sent"]
        if wrong or not rows:
            die(f"Rows {', '.join(wrong) or '(none)'} were not sent to the client as {a.stage}, so there is nothing to answer.")
        for r in rows:
            r["status"] = {"approved": {"plan": "approved", "text": "client-approved"}[a.stage], "changes": a.stage + "-changes"}[a.decision]
            c.note(a.today, a.stage, r["id"], a.decision, by, a.note, r["version"])
    c.save()
    left = [r["id"] for r in c.plan if r["status"] == a.stage + "-sent"]
    print(f"{c.info['name']} · {a.stage} · {a.decision} by {by}, {a.today}" + (": rows " + ", ".join(r["id"] for r in rows) if rows else "") + (f". Still waiting: {', '.join(left)}" if left else ""))


def cmd_written(a):
    c = Client(a.client)
    r = c.row(a.id)
    ok = ("approved", "written", "text-sent", "text-changes", "client-approved") if c.needs("plan") else ("idea", "approved", "written", "text-sent", "text-changes", "client-approved")
    if r["status"] not in ok:
        die(f"Row {r['id']} is “{r['status']}”: the client has not approved it in the plan yet.")
    r["version"] = str(int(r["version"] or 0) + 1)
    r["status"] = "written"
    c.note(a.today, "text", r["id"], "written", version=r["version"], note=a.note)
    c.save()
    print(f"Row {r['id']}: text version {r['version']} is ready" + (f". Next: send {c.slug} text --ids {r['id']}" if c.needs("text") else ". Ready to publish."))


def tracked(c, r):
    u = urlsplit(r["to"] or c.info.get("site") or die("The row has no page to link to: edit it with --to URL."))
    q = [(k, v) for k, v in parse_qsl(u.query, keep_blank_values=True) if not k.startswith("utm_")]
    q += [("utm_source", re.sub(r"\s+", "-", r["platform"].lower())), ("utm_medium", "parasite"), ("utm_campaign", f"{c.slug}-{r['month']}"), ("utm_content", r["sub_id"])]
    return urlunsplit((u.scheme, u.netloc, u.path or "/", urlencode(q), u.fragment))


def cmd_link(a):
    c = Client(a.client)
    print(tracked(c, c.row(a.id)))


def cmd_published(a):
    c = Client(a.client)
    r = c.row(a.id)
    ready = ("client-approved",) if c.needs("text") else ("written", "client-approved")
    if r["kind"] == "profile":                             # a profile has no article: the plan's approval is enough
        ready += ("approved",)
    if r["status"] not in ready:
        die(f"Row {r['id']} is “{r['status']}”: the client has not approved this text yet, so it is not marked as published.")
    if not re.match(r"https?://", a.url):
        die("Give the full link of the live page.")
    when = day(a.date) if a.date else a.today
    r["status"], r["url"] = "published", a.url
    wl.append(c.journal, wl.COLUMNS, [wl.journal_row(date=when.isoformat(), event="published", page_url=a.url, platform=r["platform"], sub_id=r["sub_id"], main_query=r["query"],
                                                     content_type=r["format"], campaign=f"{c.slug}-{r['month']}", topic=r["topic"], link_target=r["to"], cost=r["cost"], status="live", note=f"plan row {r['id']}")])
    c.note(when, "text", r["id"], "published", version=r["version"], note=a.url)
    c.save()
    print(f"Row {r['id']} is published and stands in the journal of {c.info['name']}. The first check is due in {wl.CHECK_POINTS[0]} days.")


def cmd_metric(a):
    c = Client(a.client)
    p = period_ok(a.period)
    for kv in a.values:
        k, _, v = kv.partition("=")
        if wl.num(v) is None:
            die(f"Write key=number, for example gsc_clicks=1200, not: {kv}")
        c.set_metric(p, k.strip(), wl.num(v), a.source or "by hand")
    c.save()
    print(f"{c.info['name']} · {p}: " + ", ".join(a.values))


QHEAD = re.compile(r"quer|запрос|запит|consulta|requête|suchanfrag", re.I)


def cmd_gsc(a):
    """Totals come from the daily sheet: the query sheet leaves out rare queries, so its sum is smaller."""
    c = Client(a.client)
    p = period_ok(a.period)
    f = Path(a.file)
    if not f.exists():
        die(f"No such file: {f}")
    if f.suffix.lower() == ".zip":
        with zipfile.ZipFile(f) as z:
            texts = [z.read(n).decode("utf-8-sig", "replace") for n in z.namelist() if n.lower().endswith(".csv")]
    else:
        texts = [f.read_text(encoding="utf-8-sig", errors="replace")]
    days, queries = None, None
    for text in texts:
        rows = [r for r in csv.reader(io.StringIO(text)) if len(r) >= 3]
        if len(rows) < 2:
            continue
        if all(re.fullmatch(r"\d{4}-\d\d-\d\d", r[0].strip()) for r in rows[1:]):
            days = rows[1:]
        elif QHEAD.search(rows[0][0]):
            queries = rows[1:]
    if days is None and queries is None:
        die("This is not a Search Console performance export: no sheet by date and no sheet by query. In Search Console: Performance → Export → Download CSV.")
    src, said = f"Search Console, {f.name}", []
    if days:
        if p != "M0":
            days = [r for r in days if r[0].strip()[:7] == p]
            if not days:
                die(f"The export has no days of {p}. Choose this month in Search Console and export again.")
        n = len({r[0] for r in days})
        k = 30 / n if p == "M0" else 1                     # month 0 is an average for 30 days, so a 3-month export can be compared
        cl, im = (round(sum(wl.num(r[i]) or 0 for r in days) * k) for i in (1, 2))
        c.set_metric(p, "gsc_clicks", cl, src)
        c.set_metric(p, "gsc_impressions", im, src)
        c.set_metric(p, "gsc_days", n, src)
        said.append(f"clicks {cl}, impressions {im}" + (f" (average for 30 days, from {n} days)" if p == "M0" else f" ({n} days)"))
    if queries is not None and a.brand:
        words = [w.strip().lower() for w in a.brand.split(",") if w.strip()]
        br = sum(wl.num(r[1]) or 0 for r in queries if any(w in r[0].lower() for w in words))
        if p == "M0" and not days:
            die("For month 0 the export needs the sheet by date too: take the .zip file, not a single CSV.")
        br = round(br * (30 / n if p == "M0" else 1))
        c.set_metric(p, "gsc_brand_clicks", br, src)
        said.append(f"brand clicks {br} (only the queries Google shows)")
    elif not a.brand:
        said.append("brand clicks not counted: add --brand \"name,other spelling\"")
    c.save()
    print(f"{c.info['name']} · {p}: " + "; ".join(said))


def cmd_position(a):
    c = Client(a.client)
    p = period_ok(a.period)
    if a.position != "-" and not (wl.num(a.position) and wl.num(a.position) >= 1):
        die("The position is a number from 1, or - when the site was not found.")
    c.positions = [r for r in c.positions if not (r["period"] == p and r["query"].lower() == a.query.lower())]
    c.positions.append(dict(period=p, query=a.query, position=a.position, url=a.url or ""))
    c.save()
    print(f"{c.info['name']} · {p} · {a.query}: {a.position}")


def waiting(c):
    """(stage, item, since) of everything that lies with the client."""
    out = []
    for stage, items in (("brief", [""]), ("plan", [r["id"] for r in c.plan if r["status"] == "plan-sent"]), ("text", [r["id"] for r in c.plan if r["status"] == "text-sent"]),
                         ("report", sorted({r["item"] for r in c.log if r["stage"] == "report"}))):
        for i in items:
            last = c.last(stage, i)
            if last and last["event"] == "sent":
                out.append((stage, i, day(last["date"])))
    return out


def group_wait(c, today):
    g = defaultdict(list)
    for stage, item, since in waiting(c):
        g[(stage, since)].append(item)
    return [(stage, [i for i in items if i], (today - since).days) for (stage, since), items in sorted(g.items(), key=lambda x: x[0][1])]


def checkpoint(c, today):
    """The next interim report that is due and was not sent: day 14, then every 30 days from the first page."""
    dates = [p["published"] for p in c.pages(today)]
    if not dates:
        return None
    first, sent = min(dates), {r["item"] for r in c.log if r["stage"] == "report" and r["event"] == "sent"}
    n = (today - first).days
    points = [d for d in CHECKPOINTS if d <= n] + [d for d in range(120, n + 1, 30)]
    if not points:
        return None
    d = points[-1]                                         # only the newest one: a missed report isn't sent twice
    return None if f"day{d}" in sent else (d, first + timedelta(days=d))


def cmd_today(a):
    if not clients():
        die("No clients yet. Start with: new NAME --site URL")
    for c in clients():
        out, wait = [], group_wait(c, a.today)
        by = defaultdict(list)
        for r in c.plan:
            by[r["status"]].append(r)
        ids = lambda rows: ", ".join(r["id"] for r in rows)
        pages = c.pages(a.today)
        gone = [p for p in pages if wl.health(p) in wl.GONE]
        if gone:
            out.append(f"REPLACE: {len(gone)} page(s) removed or closed from Google: " + ", ".join(p["url"] for p in gone[:5]))
        cp = checkpoint(c, a.today)
        if cp:
            out.append(f"REPORT: day {cp[0]} was {cp[1]}: report {c.slug} {'day14' if cp[0] == 14 else 'month'}, then send {c.slug} report --item day{cp[0]}")
        if by["plan-changes"]:
            out.append(f"FIX THE PLAN: rows {ids(by['plan-changes'])} (client's notes in history)")
        if by["text-changes"]:
            out.append(f"EDIT TEXTS: rows {ids(by['text-changes'])} (client's notes in history)")
        ready = by["client-approved"] + ([] if c.needs("text") else by["written"])
        if ready:
            out.append(f"PUBLISH: rows {ids(ready)}")
        if c.needs("text") and by["written"]:
            out.append(f"SEND TEXTS: rows {ids(by['written'])}")
        todo = sorted(by["approved"] + ([] if c.needs("plan") else by["idea"]), key=lambda r: r["date"] or r["month"])
        due = [r for r in todo if (r["date"] or r["month"] + "-01") <= (a.today + timedelta(days=5)).isoformat()]
        if due:
            out.append("WRITE: " + "; ".join(f"{r['id']} {r['topic']} ({r['platform']}, {r['date'] or r['month']})" for r in due))
        check = [p for p in pages if not p["moved"] and wl.health(p) not in wl.GONE and wl.next_check(p) <= a.today]
        if check:
            out.append(f"CHECK: {len(check)} page(s) due for a live and Google check")
        if by["idea"] and c.needs("plan"):
            out.append(f"SEND THE PLAN: rows {ids(by['idea'])} are not with the client yet" + (" (the brief is not approved)" if brief_open(c) else ""))
        if c.metric("M0", "gsc_clicks") is None:
            out.append("MONTH 0: no Search Console data yet, so growth can't be shown later")
        print(f"## {c.info['name']}")
        for stage, items, n in wait:
            print(f"- WAITING FOR CLIENT: {stage}" + (f" {', '.join(items)}" if items else "") + f", {n} days" + (" → write a reminder" if n >= REMIND else ""))
        for x in out:
            print("- " + x)
        if not out and not wait:
            print("- nothing due")


def shown(p, hide, t):
    return t["hidden"] if hide and p.lower() in hide else NAMES.get(p.lower(), p[:1].upper() + p[1:])


def live(pages):
    return [p for p in pages if not p["moved"] and wl.health(p) not in wl.GONE]


def in_google(p):
    return p["last_check"] and p["status"] == "indexed"


def cmd_status(a):
    c = Client(a.client)
    t = c.t
    since = a.today - timedelta(days=6)
    pages = c.pages(a.today)
    new = [p for p in pages if p["published"] >= since]
    gone = [p for p in pages if wl.health(p) in wl.GONE]
    names = {"brief": t["briefw"], "plan": t["planw"], "text": t["texts"], "report": t["reportw"]}
    wait = Counter(s for s, _, _ in waiting(c))
    nxt = sorted((r for r in c.plan if r["status"] in ("approved", "written", "client-approved")), key=lambda r: r["date"] or r["month"])[:3]
    print(t["st_t"].format(a=since, b=a.today))
    print("1. " + t["st_pub"].format(x="; ".join(f"{p['topic'] or p['query'] or p['platform']}: {p['url']}" for p in new) or t["none"]))
    print("2. " + t["st_live"].format(a=len(live(pages)), n=len(pages), i=sum(1 for p in pages if in_google(p)) if any(p["last_check"] for p in pages) else t["unk"]))
    print("3. " + t["st_wait"].format(x=", ".join(names[s] + (f" ({n})" if s == "text" else "") for s, n in wait.items()) or t["none"]))
    print("4. " + t["st_next"].format(x="; ".join(r["topic"] for r in nxt) or t["none"]))
    if gone:
        print("5. " + t["st_gone"].format(x=", ".join(p["topic"] or p["url"] for p in gone)))


def pos_cell(c, period, q):
    r = next((x for x in c.positions if x["period"] == period and x["query"].lower() == q.lower()), None)
    if not r:
        return None
    return c.t["nf"] if r["position"] == "-" else f"{wl.num(r['position']):g}"


def top10(c, period):
    rows = [r for r in c.positions if r["period"] == period]
    return (sum(1 for r in rows if r["position"] != "-" and wl.num(r["position"]) <= 10), len(rows)) if rows else (None, 0)


def was(c, v):
    return c.t["was"].format(x=c.t["unk"] if v is None else f"{v:,.0f}")


def page_rows(c, pages, hide):
    t, out = c.t, []
    for p in sorted(pages, key=lambda p: p["published"], reverse=True):
        h = wl.health(p)
        text, tone = ((t["gone1"], "bad") if h in wl.GONE else (t["unchecked1"], "none") if not p["last_check"] else (t["indexed"], "good") if h == "indexed" else (t["notyet"], "warn"))
        secret = p["platform"].lower() in hide
        out.append([{"text": p["topic"] or p["query"] or p["url"], **({} if secret else {"url": p["url"]})}, shown(p["platform"], hide, t), p["published"].isoformat(), {"text": text, "tone": tone},
                    f"{p['position']:g}" if p["position"] is not None else None])
    return out


def cmd_report(a):
    c, ag = Client(a.client), agency_info()
    t = c.t
    if not ag.get("name"):
        die("Client reports carry your agency's name. First: agency --name \"…\" [--accent \"#0E8F6E\"]")
    hide = c.private() if a.hide_private else set()
    pages = c.pages(a.today)
    base = dict(lang=c.info["lang"], client=c.info["name"], prepared_by=ag["name"], logo_text=ag["name"], accent=ag.get("accent"), date=a.today.isoformat(), title=f"{c.info['name']}: " + t[{"day14": "d14"}.get(a.kind, a.kind)])
    qs = list(dict.fromkeys(r["query"] for r in c.positions))
    months = sorted({m["period"] for m in c.metrics if m["period"] != "M0"} | {r["_d"].isoformat()[:7] for r in (wl.read_rows(c.journal) if os.path.exists(c.journal) else []) if r["event"] == "traffic"})
    name = a.kind
    if a.kind == "start":
        t10, n = top10(c, "M0")
        spec = dict(headline=t["start_h"].format(c=c.info["name"]), kpis=[dict(label=t[k], value=None if (v := c.metric("M0", m)) is None else f"{v:,.0f}") for k, m in (("clicks", "gsc_clicks"), ("impressions", "gsc_impressions"), ("brand", "gsc_brand_clicks"))]
                    + [dict(label=t["top10"], value=None if t10 is None else str(t10), note=t["of"].format(n=n) if n else "")],
                    tables=[dict(title=t["queries"], columns=[t["query"], t["position"]], rows=[[q, pos_cell(c, "M0", q)] for q in qs])] if qs else [], footnote=t["avg"] + " " + t["foot"])
    elif a.kind == "plan":
        month = a.period or max([r["month"] for r in c.plan] or [""]) or die("The plan is empty.")
        rows = [r for r in c.plan if r["month"] == month and r["status"] in ("idea", "plan-changes", "plan-sent")] or [r for r in c.plan if r["month"] == month]
        if not rows:
            die(f"No rows for {month}.")
        paid = any(wl.num(r["cost"]) for r in rows)
        spec = dict(headline=t["plan_h"].format(n=len(rows)), subtitle=t["planask"], period=month,
                    tables=[dict(title=t["plan"], columns=["#", t["topic"], t["query"], t["platform"], t["form"], t["when"]] + ([t["cost"]] if paid else []),
                                 rows=[[r["id"], r["topic"], r["query"] or "—", shown(r["platform"], hide, t), r["format"] or "—", r["date"] or r["month"]] + ([r["cost"] or "0"] if paid else []) for r in sorted(rows, key=lambda r: (r["date"] or r["month"], int(r["id"])))])])
        name = f"plan-{month}"
    else:
        month = period_ok(a.period or (a.today.isoformat()[:7]))
        if a.kind == "month" and month == "M0":
            die("For month 0 use: report CLIENT start")
        if a.kind == "month":                              # the state at the end of that month, not today's
            end = min(a.today, wl.month_bounds(int(month[:4]), int(month[5:]))[1])
            pages = c.pages(end)
        if not pages:
            die("No published pages yet: there is nothing to report. Publish first, or send the weekly status.")
        ok, idx = live(pages), [p for p in pages if in_google(p)]
        un = [p for p in ok if not p["last_check"]]
        wait_g = [p for p in ok if p["last_check"] and not in_google(p)]
        gone = [p for p in pages if wl.health(p) in wl.GONE]
        ring = dict(center=str(len(ok)), note=t["live"].lower() + " " + t["of"].format(n=len(pages)), segments=[dict(label=t["indexed"], value=len(idx), tone="good"), dict(label=t["notyet"], value=len(wait_g), tone="warn"),
                    dict(label=t["unchecked"], value=len(un), tone="none"), dict(label=t["gone"], value=len(gone), tone="bad")])
        need = [t["d_gone"].format(p=shown(p["platform"], hide, t)) for p in gone]
        need += [t["d_noidx"].format(n=len(wait_g))] if wait_g else []
        need += [t["d_nochk"].format(n=len(un))] if un else []
        need += [t["d_nopos"]] if all(p["position"] is None for p in pages) else []
        need += [t["d_wait"].format(n=len(waiting(c)))] if waiting(c) else []
        nxt = [t["d_strong"].format(t=p["topic"] or p["query"], x=f"{p['position']:g}") for p in sorted((p for p in ok if p["position"] and 4 <= p["position"] <= 20), key=lambda p: p["position"])[:3]]
        nxt += [t["d_next"].format(d=r["date"] or r["month"], t=r["topic"], p=shown(r["platform"], hide, t)) for r in sorted((r for r in c.plan if r["status"] in ("approved", "written", "text-sent", "client-approved")), key=lambda r: r["date"] or r["month"])[:5]]
        planned = [r for r in c.plan if r["status"] not in ("idea", "plan-sent", "plan-changes") and (a.kind == "day14" or r["month"] == month)]
        done = [t["d_pub"].format(a=sum(1 for r in planned if r["status"] in DONE), n=len(planned))] if planned else []
        done += [f"{p['topic'] or p['query'] or p['url']} ({shown(p['platform'], hide, t)})" for p in pages if a.kind == "day14" or p["published"].isoformat()[:7] == month][:6]
        table = dict(title=t["our"], columns=[t["page"], t["platform"], t["when"], t["status"], t["position"]], rows=page_rows(c, pages, hide))
        foot = t["foot"]
        if hide and any(p["platform"].lower() in hide for p in pages):
            foot += " " + t["held"].format(n=sum(1 for p in pages if p["platform"].lower() in hide))
        if a.kind == "day14":
            spec = dict(headline=t["d14_h"].format(a=len(ok), n=len(pages)), ring=ring, kpis=[dict(label=t["pages"], value=str(len(pages))), dict(label=t["indexed"], value=str(len(idx)) if len(un) < len(pages) else None),
                        dict(label=t["our"] + ", top 10", value=None if all(p["position"] is None for p in pages) else str(sum(1 for p in ok if p["position"] and p["position"] <= 10)))],
                        sections=[dict(title=t["did"], items=done or [t["d_nothing"]]), dict(title=t["need"], items=need + [t["d_early"]]), dict(title=t["nxt"], items=nxt or [t["d_nothing"]])], tables=[table], footnote=foot)
        else:
            v, conv, by = c.visits(month)
            ndays = c.metric(month, "gsc_days")
            total = wl.month_bounds(int(month[:4]), int(month[5:]))[1].day
            part = " · " + t["partial"].format(n=f"{ndays:.0f}") if ndays and ndays < total else ""
            t10, n10 = top10(c, month)
            b10, _ = top10(c, "M0")
            kp = [dict(label=t["visits"], value=None if v is None else f"{v:,.0f}"), dict(label=t["conv"], value=None if conv is None else f"{conv:,.0f}")]
            for k, m in (("brand", "gsc_brand_clicks"), ("clicks", "gsc_clicks")):
                x = c.metric(month, m)
                kp.append(dict(label=t[k], value=None if x is None else f"{x:,.0f}", note=was(c, c.metric("M0", m)) + part))
            kp.append(dict(label=t["top10"], value=None if t10 is None else str(t10), note=(t["of"].format(n=n10) + " · " if n10 else "") + was(c, b10)))
            ch = []
            if by and v:
                merged = defaultdict(float)
                for k, x in by.items():
                    merged[shown(k, hide, t)] += x
                top = sorted(merged.items(), key=lambda x: -x[1])[:8]
                ch.append(dict(type="hbars", title=t["by_platform"], labels=[k for k, _ in top], values=[x for _, x in top]))
            upto = [m for m in months if m <= month]
            if len([m for m in upto if c.visits(m)[0] is not None]) > 1:
                ch.append(dict(type="bars", title=t["by_month"], labels=upto, series=[dict(name=t["visits"], values=[c.visits(m)[0] for m in upto])]))
            br = [c.metric(m, "gsc_brand_clicks") for m in ["M0"] + upto]
            if len([x for x in br if x is not None]) > 1:
                ch.append(dict(type="line", title=t["brand_month"], labels=[t["m0"]] + upto, series=[dict(name=t["brand"], values=br)]))
            tb = [dict(title=t["queries"], columns=[t["query"], t["m0"], t["now"]], rows=[[q, pos_cell(c, "M0", q), pos_cell(c, month, q)] for q in qs])] if qs else []
            spec = dict(headline=t["month_h"].format(n=len(ok), v=t["unk"] if v is None else f"{v:,.0f}"), period=month, ring=ring, kpis=kp, charts=ch,
                        sections=[dict(title=t["did"], items=done or [t["d_nothing"]]), dict(title=t["need"], items=need or [t["d_nothing"]]), dict(title=t["nxt"], items=nxt or [t["d_nothing"]])], tables=tb + [table], footnote=t["avg"] + " " + foot)
            name = f"report-{month}"
    out = c.dir / "reports" / f"{c.slug}-{name}"
    spec = {k: x for k, x in (base | spec).items() if x is not None}
    if hide:
        spec["private_words"] = sorted(hide)
        spec = vr.shared(spec)                             # stops if a hidden platform is still named in a topic or a chart
    out.parent.mkdir(exist_ok=True)
    print("\n".join(vr.build(spec, out, not a.no_pdf)))


def cmd_history(a):
    c = Client(a.client)
    print("| Date | Stage | Item | Version | What | Who | Note |\n|---|---|---|---|---|---|---|")
    for r in c.log:
        print(f"| {r['date']} | {r['stage']} | {r['item'] or '—'} | {r['version'] or '—'} | {r['event']} | {r['by'] or '—'} | {r['note'] or '—'} |")


def parser():
    ap = argparse.ArgumentParser(prog="agency.py", description="PARASITER: clients of an agency", epilog="Commands with examples: the top of this file.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def cmd(name, fn, /, *pos, **opts):
        p = sub.add_parser(name)
        for x in pos:
            p.add_argument(x) if isinstance(x, str) else p.add_argument(x[0], **x[1])
        for k, v in opts.items():
            flag = "--" + k.strip("_").replace("_", "-")
            p.add_argument(flag, dest=k, **(v if isinstance(v, dict) else {"default": v}))
        p.add_argument("--today", type=day, default=date.today())
        p.set_defaults(fn=fn)

    row = {k: None for k in FIELDS}
    row["kind"] = dict(choices=["piece", "profile", "paid"], default=None)
    cmd("agency", cmd_agency, name=None, accent=None, lang=dict(choices=sorted(L), default=None))
    cmd("new", cmd_new, "client", site="", type="services", country="", lang=dict(choices=sorted(L), default=None), approver="", approvals="brief,plan,text")
    cmd("list", cmd_list)
    cmd("add", cmd_add, "client", **row)
    cmd("edit", cmd_edit, "client", "id", **row)
    cmd("send", cmd_send, "client", ("stage", dict(choices=STAGES)), ids="", month="", item="", except_="")
    cmd("answer", cmd_answer, "client", ("stage", dict(choices=STAGES)), ("decision", dict(choices=["approved", "changes"])), by="", ids="", except_="", month="", item="", note="")
    cmd("written", cmd_written, "client", "id", note="")
    cmd("link", cmd_link, "client", "id")
    cmd("published", cmd_published, "client", "id", "url", date=None)
    cmd("metric", cmd_metric, "client", "period", ("values", dict(nargs="+")), source="")
    cmd("gsc", cmd_gsc, "client", "period", "file", brand="")
    cmd("position", cmd_position, "client", "period", "query", "position", url="")
    cmd("today", cmd_today)
    cmd("status", cmd_status, "client")
    cmd("report", cmd_report, "client", ("kind", dict(choices=["start", "plan", "day14", "month"])), period=None, hide_private=dict(action="store_true"), no_pdf=dict(action="store_true"))
    cmd("history", cmd_history, "client")
    return ap


def run(*args):
    a = parser().parse_args([str(x) for x in args])
    a.fn(a)


def self_test():
    import contextlib
    import tempfile
    os.chdir(tempfile.mkdtemp())

    def ok(*args):
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            run(*args)
        return b.getvalue()

    def no(*args):
        try:
            ok(*args)
        except SystemExit as e:
            return str(e)
        raise AssertionError(f"must be refused: {args}")

    assert {frozenset(v) for v in L.values()} == {frozenset(L["en"])}, "every language has every label"
    ok("agency", "--name", "Northwind Digital", "--accent", "#0E8F6E")
    ok("new", "Acme CRM", "--site", "acme.example/?a=1", "--approver", "Ann Lee", "--today", "2027-01-02")
    assert "already exists" in no("new", "acme crm")
    ok("add", "acme-crm", "--date", "2027-01-05", "--topic", "How to choose a CRM", "--query", "how to choose crm", "--platform", "medium")
    ok("add", "acme-crm", "--date", "2027-01-08", "--topic", "CRM price guide", "--query", "crm price", "--platform", "secretforum", "--cost", "150")
    assert "brief is not approved" in no("send", "acme-crm", "plan")
    assert "not sent" in no("answer", "acme-crm", "brief", "approved")
    assert "questions for the client" in ok("send", "acme-crm", "brief", "--today", "2027-01-02")
    assert "write a reminder" in ok("today", "--today", "2027-01-05") and "write a reminder" not in ok("today", "--today", "2027-01-04")
    ok("answer", "acme-crm", "brief", "approved", "--today", "2027-01-05")
    assert "not approved it in the plan" in no("written", "acme-crm", "1")
    ok("send", "acme-crm", "plan", "--today", "2027-01-05")
    assert "Still waiting: 2" in ok("answer", "acme-crm", "plan", "approved", "--except", "2", "--by", "Ann Lee")
    ok("answer", "acme-crm", "plan", "changes", "--ids", "2", "--note", "cheaper")
    assert "nothing to answer" in no("answer", "acme-crm", "plan", "approved")
    ok("edit", "acme-crm", "2", "--cost", "90")
    assert Client("acme-crm").row(2)["status"] == "idea"
    ok("send", "acme-crm", "plan")
    ok("answer", "acme-crm", "plan", "approved")
    assert "not approved this text" in no("published", "acme-crm", "1", "https://medium.com/x")
    for i in (1, 2):
        ok("written", "acme-crm", i)
    ok("send", "acme-crm", "text")
    ok("answer", "acme-crm", "text", "approved")
    ok("written", "acme-crm", "1")                         # the text changed after the yes: the yes is gone
    assert "not approved this text" in no("published", "acme-crm", "1", "https://medium.com/x")
    ok("send", "acme-crm", "text")
    ok("answer", "acme-crm", "text", "approved")
    u = ok("link", "acme-crm", "1").strip()
    assert "a=1" in u and "utm_medium=parasite" in u and "utm_content=medium-how-to-choose-crm-1" in u
    ok("published", "acme-crm", "1", "https://medium.com/x", "--date", "2027-01-06")
    ok("published", "acme-crm", "2", "https://secretforum.example/t/1", "--date", "2027-01-08")
    j = Client("acme-crm").journal
    wl.append(j, wl.COLUMNS, [wl.journal_row(date="2027-01-15", event="check", page_url="https://medium.com/x", status="indexed", position="7"),
                              wl.journal_row(date="2027-01-15", event="check", page_url="https://secretforum.example/t/1", status="not-indexed"),
                              wl.journal_row(date="2027-01-31", event="traffic", platform="medium", views="120", sales="4"),
                              wl.journal_row(date="2027-01-31", event="traffic", platform="secretforum", views="30")])
    assert "day 14" in ok("today", "--today", "2027-01-20") and "day14" in ok("today", "--today", "2027-01-20")
    ok("send", "acme-crm", "report", "--item", "day14", "--today", "2027-01-20")
    assert "REPORT" not in ok("today", "--today", "2027-01-21") and "day 30" in ok("today", "--today", "2027-02-06")
    st = ok("status", "acme-crm", "--today", "2027-01-20")
    assert "2 of 2, in Google: 1" in st and "the report" in st
    with zipfile.ZipFile("m0.zip", "w") as z:
        z.writestr("Диаграмма.csv", "Дата,Клики,Показы,CTR,Позиция\n" + "".join(f"2026-1{m}-{d:02d},10,100,10%,5\n" for m in (0, 1) for d in range(1, 31)))
        z.writestr("Запросы.csv", "Популярные запросы,Клики,Показы,CTR,Позиция\nacme crm,60,100,1%,1\ncrm,40,500,1%,9\n")
    assert "clicks 300, impressions 3000" in ok("gsc", "acme-crm", "M0", "m0.zip", "--brand", "acme")
    c = Client("acme-crm")
    assert c.metric("M0", "gsc_brand_clicks") == 30 and "no days of 2027-01" in no("gsc", "acme-crm", "2027-01", "m0.zip")
    Path("bad.csv").write_text("a,b,c\n1,2,3\n")
    assert "not a Search Console" in no("gsc", "acme-crm", "M0", "bad.csv") and "not:" in no("metric", "acme-crm", "January", "x=1")
    ok("metric", "acme-crm", "2027-01", "gsc_clicks=350", "gsc_brand_clicks=44", "gsc_days=20")
    ok("position", "acme-crm", "M0", "best crm", "-")
    ok("position", "acme-crm", "2027-01", "best crm", "8")
    for kind in ("start", "plan", "day14", "month"):
        ok("report", "acme-crm", kind, "--no-pdf", "--period", "2027-01", "--today", "2027-02-06")
    page = Path("clients/acme-crm/reports/acme-crm-report-2027-01.html").read_text(encoding="utf-8")
    for x in ("Northwind Digital", ">150<", "was 30", "days of the month: 20", "not found", "Secretforum", "position 7"):
        assert x in page, x
    assert "parasiter" not in page.lower() and "#3D74FF" not in page
    Path("clients/acme-crm/parasite-seo-platforms.csv").write_text("platform,domain,class\nsecretforum,secretforum.example,web2\n")
    ok("report", "acme-crm", "month", "--period", "2027-01", "--hide-private", "--no-pdf", "--today", "2027-02-06")
    page = Path("clients/acme-crm/reports/acme-crm-report-2027-01.html").read_text(encoding="utf-8")
    assert "secretforum" not in page.lower() and "name on request" in page and "without the platform" in page
    assert "| Ann Lee | cheaper |" in ok("history", "acme-crm")
    ok("new", "Клиент Два", "--lang", "ru", "--approvals", "plan")
    ok("add", "клиент-два", "--month", "2027-02", "--topic", "Тема", "--platform", "medium")
    assert "WRITE: 1 Тема" not in ok("today", "--today", "2027-02-01")
    ok("send", "клиент-два", "plan")
    ok("new", "Trusting", "--approvals", "")
    ok("add", "trusting", "--date", "2027-02-01", "--topic", "Topic", "--platform", "medium", "--to", "https://t.example")
    assert "WRITE: 1 Topic" in ok("today", "--today", "2027-02-01")
    ok("written", "trusting", "1")
    ok("published", "trusting", "1", "https://medium.com/t")
    assert "Клиент Два" in ok("list") and "No client" in no("report", "nobody", "plan")
    assert shown("linkedin", set(), L["en"]) == "LinkedIn" and shown("medium", set(), L["en"]) == "Medium"
    print("agency self-test: OK")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        run(*sys.argv[1:])

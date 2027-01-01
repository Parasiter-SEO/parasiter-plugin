#!/usr/bin/env python3
"""PARASITER — "Where is my data?": shows the user the exact folder and files that hold their base,
so they can open them and see for themselves that nothing lives on the PARASITER server.

Usage:
  python3 wheredata.py [FOLDER] [--lang en|ru|uk] [--json]

FOLDER defaults to the current folder (the user's project folder). For agencies pass clients/<slug>, for another project projects/<slug>.
Read-only: lists files, sizes, rows and last change. Never opens the network, never writes.
Standard library only.
"""
import argparse
import json
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from export import collect_files  # noqa: E402  (same list of PARASITER files as "export my base")

T = {
    "en": {
        "title": "Your PARASITER data — where it lives",
        "folder": "Folder on this computer",
        "none": "No PARASITER files here yet. Your base is created in this folder as soon as you log your first page, sale or goal.",
        "cols": ("File", "What it is", "Size", "Rows", "Last change"),
        "total": "Files",
        "never_h": "Never sent to the PARASITER server",
        "never": "page URLs, journal, sales, affiliate links, platforms, texts, profile, goals — everything in the files above.",
        "server_h": "What the server knows about you",
        "server": "email, plan and payment dates, a hash of your key, your Telegram ID if linked, notification settings, "
                  "scheduled paid checks described in words (never URLs), and after a page check only counts "
                  "(\"40 checked, 2 removed\") plus the bare platform domain where pages were lost (kept 7 days, without your name).",
        "check_h": "Check it yourself",
        "check": ["Open this folder: the files are plain CSV and Markdown, readable in Excel or any text editor.",
                  "The plugin code is public: https://github.com/Parasiter-SEO/parasiter-plugin",
                  "Privacy policy: https://parasiter.affiliatecredo.com/privacy-en.html · plain-language page: https://parasiter.affiliatecredo.com/data.html"],
        "note": "Your AI assistant (Claude) processes what you work on with it under Anthropic's privacy policy; Rumer as the author has no access to it.",
    },
    "ru": {
        "title": "Ваши данные PARASITER — где они лежат",
        "folder": "Папка на этом компьютере",
        "none": "Файлов PARASITER здесь пока нет. База появится в этой папке, как только вы внесёте первую страницу, продажу или цель.",
        "cols": ("Файл", "Что это", "Размер", "Строк", "Изменён"),
        "total": "Всего файлов",
        "never_h": "Никогда не отправляется на сервер PARASITER",
        "never": "URL страниц, журнал, продажи, партнёрские ссылки, площадки, тексты, профиль, цели — всё, что в файлах выше.",
        "server_h": "Что сервер знает о вас",
        "server": "email, тариф и даты оплат, хеш ключа, Telegram ID (если привязан), настройки уведомлений, "
                  "платные проверки по расписанию, описанные словами (никогда не URL), а после проверки страниц — только числа "
                  "(«проверено 40, удалено 2») и голый домен площадки, где пропали страницы (7 дней, без вашего имени).",
        "check_h": "Проверьте сами",
        "check": ["Откройте эту папку: файлы — обычные CSV и Markdown, открываются в Excel или любом редакторе.",
                  "Код плагина открыт: https://github.com/Parasiter-SEO/parasiter-plugin",
                  "Политика конфиденциальности: https://parasiter.affiliatecredo.com/privacy-en.html · простыми словами: https://parasiter.affiliatecredo.com/data.html"],
        "note": "Ваш ИИ-ассистент (Claude) обрабатывает то, с чем вы в нём работаете, по политике Anthropic; у Rumer как автора доступа к этому нет.",
    },
    "uk": {
        "title": "Ваші дані PARASITER — де вони лежать",
        "folder": "Папка на цьому комп'ютері",
        "none": "Файлів PARASITER тут поки немає. База з'явиться в цій папці, щойно ви внесете першу сторінку, продаж або ціль.",
        "cols": ("Файл", "Що це", "Розмір", "Рядків", "Змінено"),
        "total": "Усього файлів",
        "never_h": "Ніколи не надсилається на сервер PARASITER",
        "never": "URL сторінок, журнал, продажі, партнерські посилання, платформи, тексти, профіль, цілі — усе, що у файлах вище.",
        "server_h": "Що сервер знає про вас",
        "server": "email, тариф і дати оплат, хеш ключа, Telegram ID (якщо прив'язаний), налаштування сповіщень, "
                  "платні перевірки за розкладом, описані словами (ніколи не URL), а після перевірки сторінок — лише числа "
                  "(«перевірено 40, видалено 2») і голий домен платформи, де зникли сторінки (7 днів, без вашого імені).",
        "check_h": "Перевірте самі",
        "check": ["Відкрийте цю папку: файли — звичайні CSV і Markdown, відкриваються в Excel або будь-якому редакторі.",
                  "Код плагіна відкритий: https://github.com/Parasiter-SEO/parasiter-plugin",
                  "Політика конфіденційності: https://parasiter.affiliatecredo.com/privacy.html · простими словами: https://parasiter.affiliatecredo.com/data-uk.html"],
        "note": "Ваш ШІ-асистент (Claude) обробляє те, з чим ви в ньому працюєте, за політикою Anthropic; у Rumer як автора доступу до цього немає.",
    },
}


# №114 data-sharing view: every call the plugin makes to the PARASITER server, what it sends, and how to switch it off.
# (call, when, what it sends, how to switch it off)
OUTBOUND = {
    "en": [
        ("account_info · account_set_plan", "start of a session; when you tell your Claude plan", "your key (to check the plan); your Claude plan (pro / max / team)", "always on — the key is how the plan works; remove the key to stop every call"),
        ("platforms_search · platform_get · feed_latest · top10_week · indexing_rate · news_latest · news_seen · analysis_latest · starter_offers · patterns_get · method_get · insider_method · free_base · free_scout", "when you ask for platforms, news, Top-10, GIR, offers, a pattern or a method", "the filters you chose (niche, type, language), a platform name or the method's name — never your pages, products or texts", "don't ask for them; work from your own base"),
        ("exclusions_get · private_hashes", "before a platform search", "nothing of yours — it downloads the stop list", "—"),
        ("usage_event · path_step · free_event", "first run of a skill; each step of the beginner path; Free milestones", "names only: the skill, the step, the milestone (first page, indexed, top 10) — never a page, link, product or text", "say \"turn off usage stats\" (profile: usage_stats: off) — stops all three; Free milestone cards and the 🏅 code then don't come"),
        ("repeat_result", "when you run \"repeat this result\"", "only the fact of a run (it counts the Free weekly limit) — never the page URL", "on while you use the feature"),
        ("pages_report", "after a page check — only if you turned it on (off by default)", "counts only (\"40 checked, 2 removed\") + the bare domain of a platform where pages were lost — never URLs", "off unless you say \"share check summaries\"; say \"stop sharing check summaries\" to turn it off"),
        ("weekly_checkin", "Monday check-in", "only the fact \"logged\" — never sales or traffic", "turn the Monday check-in off (\"Telegram settings\")"),
        ("monthly_report", "\"my month\" — only if you said yes to the summary", "whole-number counts (articles, in Google, searches, checks, tasks) and the link of your private page, passed on to your own Telegram and email and not stored — never sales, costs, profit or page addresses", "say \"turn off the monthly summary\" or /month off in the bot"),
        ("paid_check_schedule · paid_check_pending · paid_check_report", "only if you set up a scheduled paid check", "day, time, which pages in words, estimated and real cost — never URLs", "cancel the schedule"),
        ("telegram_link · telegram_status · telegram_settings · telegram_unlink", "when you connect or change Telegram", "your choices for alerts, digest, morning message; the bot keeps which button you tapped (Done / Nothing today) and the day — never what you logged", "unlink Telegram"),
    ],
    "uk": [
        ("account_info · account_set_plan", "початок сесії; коли називаєте свій план Claude", "ваш ключ (перевірка тарифу); ваш план Claude (pro / max / team)", "завжди — ключ і є тариф; видаліть ключ, щоб зупинити всі виклики"),
        ("platforms_search · platform_get · feed_latest · top10_week · indexing_rate · news_latest · news_seen · analysis_latest · starter_offers · patterns_get · method_get · insider_method · free_base · free_scout", "коли просите площадки, новини, Топ-10, GIR, офери, патерн чи метод", "вибрані фільтри (ніша, тип, мова), назва площадки чи методу — ніколи ваші сторінки, продукти чи тексти", "не просіть їх; працюйте з власною базою"),
        ("exclusions_get · private_hashes", "перед пошуком площадок", "нічого вашого — завантажується стоп-лист", "—"),
        ("usage_event · path_step · free_event", "перший запуск скіла; кожен крок шляху новачка; етапи Free", "лише назви: скіл, крок, етап (перша сторінка, індексація, топ-10) — ніколи сторінка, посилання, продукт чи текст", "скажіть \"вимкни статистику використання\" (профіль: usage_stats: off) — зупиняє всі три; картки етапів Free і код 🏅 тоді не приходять"),
        ("repeat_result", "коли запускаєте \"повтори цей результат\"", "лише факт запуску (рахує тижневий ліміт Free) — ніколи URL сторінки", "працює, поки ви користуєтеся функцією"),
        ("pages_report", "після перевірки сторінок — лише якщо ви це ввімкнули (за замовчуванням вимкнено)", "лише лічильники (\"40 перевірено, 2 видалено\") + голий домен площадки, де зникли сторінки — ніколи URL", "вимкнено, доки не скажете \"ділитися підсумками перевірок\"; \"не ділитися підсумками\" — вимкнути"),
        ("weekly_checkin", "понеділковий check-in", "лише факт \"записано\" — ніколи продажі чи трафік", "вимкніть понеділковий check-in (\"налаштування Telegram\")"),
        ("monthly_report", "\"мій місяць\" — лише якщо ви погодилися на зведення", "цілі числа (статті, в Google, пошуки, перевірки, завдання) і посилання на вашу приватну сторінку, які передаються у ваш Telegram та email і не зберігаються — ніколи продажі, витрати, прибуток чи адреси сторінок", "скажіть \"вимкни місячне зведення\" або /month off у боті"),
        ("paid_check_schedule · paid_check_pending · paid_check_report", "лише якщо ви налаштували платну перевірку за розкладом", "день, час, які сторінки словами, оцінена і реальна вартість — ніколи URL", "скасуйте розклад"),
        ("telegram_link · telegram_status · telegram_settings · telegram_unlink", "коли підключаєте або змінюєте Telegram", "ваш вибір сповіщень, дайджесту, ранкового повідомлення; бот зберігає, яку кнопку ви натиснули (Done / Nothing today) і день — ніколи що саме ви записали", "відключіть Telegram"),
    ],
}
OUT_T = {
    "en": ("Every call to the PARASITER server", ("Call", "When", "What it sends", "How to switch it off"),
           "Nothing else leaves your computer for the PARASITER server. Your own SerpApi / DataForSEO checks go from your Claude straight to those services, on your account."),
    "uk": ("Кожен виклик до сервера PARASITER", ("Виклик", "Коли", "Що надсилає", "Як вимкнути"),
           "Більше нічого не йде з вашого комп'ютера на сервер PARASITER. Ваші перевірки SerpApi / DataForSEO йдуть з вашого Claude напряму в ці сервіси, на вашому акаунті."),
}


def print_outbound(lang):
    lang = lang if lang in OUTBOUND else "en"
    title, cols, foot = OUT_T[lang]
    print(f"## {title}\n")
    print(f"| {' | '.join(cols)} |")
    print("|" + "---|" * len(cols))
    for row in OUTBOUND[lang]:
        print("| " + " | ".join(row) + " |")
    print(f"\n{foot}\n")


def human(n):
    for unit in ("B", "KB", "MB"):
        if n < 1024 or unit == "MB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def rows(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            n = sum(1 for line in f if line.strip())
    except OSError:
        return None
    return max(n - 1, 0) if path.endswith(".csv") else n


def scan(folder):
    out = []
    for name, desc in collect_files(folder):
        p = os.path.join(folder, name)
        st = os.stat(p)
        out.append({"file": name, "what": desc, "bytes": st.st_size, "rows": rows(p),
                    "changed": datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M")})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default=".")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    folder = os.path.abspath(a.folder)
    if not os.path.isdir(folder):
        sys.exit(f"Not a folder: {folder}")
    files = scan(folder)
    if a.json:
        print(json.dumps({"folder": folder, "files": files,
                          "outbound": [dict(zip(("call", "when", "sends", "off"), r))
                                       for r in OUTBOUND.get(a.lang, OUTBOUND["en"])]}, ensure_ascii=False, indent=2))
        return
    t = T.get(a.lang, T["en"])
    print(f"# {t['title']}\n")
    print(f"**{t['folder']}:** `{folder}`\n")
    if not files:
        print(t["none"] + "\n")
    else:
        c = t["cols"]
        print(f"| {' | '.join(c)} |")
        print("|" + "---|" * len(c))
        for f in files:
            r = "—" if f["rows"] is None else str(f["rows"])
            print(f"| `{f['file']}` | {f['what']} | {human(f['bytes'])} | {r} | {f['changed']} |")
        print(f"\n{t['total']}: {len(files)}, {human(sum(f['bytes'] for f in files))}\n")
    print(f"**{t['never_h']}:** {t['never']}\n")
    print(f"**{t['server_h']}:** {t['server']}\n")
    print_outbound(a.lang)
    print(f"**{t['check_h']}:**")
    for line in t["check"]:
        print(f"- {line}")
    print(f"\n_{t['note']}_")


if __name__ == "__main__":
    main()

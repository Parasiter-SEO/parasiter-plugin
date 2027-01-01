#!/usr/bin/env python3
"""PARASITER — other sites built on the same software (№143).

  enginescan.py identify URL [URL …]
  enginescan.py twins VENDOR_PAGE [--hint /community/] [--limit 300] [--offset 0] [--exclusions exclusions.json]
                [--known hosts.txt] [--out engine-twins.csv] [--dry-run]
  enginescan.py twins --from-json saved.json [...]
  enginescan.py hosted forumhost.example [--words "review|coupon"] [--limit 100] [--country us] [--dry-run]
  enginescan.py score engine-checks.csv [--today YYYY-MM-DD]

identify — free: opens a page and reads what it runs on (generator tag, "Powered by …" with its link, URL shape).
           Nothing recognised = probably custom-built (or drawn by scripts: look at the footer by hand).
twins    — paid: one DataForSEO Backlinks request. Forums and communities on ready-made software usually link to the
           software's own page from the footer, so the sites linking to VENDOR_PAGE (one per domain) are the twins.
           --from-json reads a saved answer of the same request instead (free).
hosted   — paid: one DataForSEO Labs request, for software that gives every site a subdomain of its own domain: which
           of those sites have pages in Google's top 100 for buyer queries (review, coupon, promo code…), one row per site.
           Labs data is a crawl snapshot (dates shown), not a live SERP.
score    — free: the software's success, counted from the checks of its sites. Columns of the CSV:
           host, opened (yes / blocked / no), gate (PASS / FAIL / BY HAND), promo_newest (date of the newest live promo
           post), promo_removed (yes / no), google (checked / not checked), promo_top20 (yes / no), own_top20 (yes / no)
A twin is only a candidate: every one goes through platformscan.py --gate before it is shown (№115).
Credentials: only through the dataforseo_run tool (inherited pipe, --auth-fd).
"""
import argparse
import csv
import html as H
import json
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import platformscan as ps  # noqa: E402

BACKLINKS = "https://api.dataforseo.com/v3/backlinks"
PER_REQUEST, PER_ROW = 0.024, 0.000036          # pay-as-you-go price, checked 2026-12-29
LABS = "https://api.dataforseo.com/v3/dataforseo_labs/google"
BUYER_WORDS = "review|complaint|coupon|promo code|referral code|discount code"
LIVE_DAYS = 60
MIN_OPENED = 5
# What the whole site stands on: not the software of its forum or community.
BASE_LAYER = ("shopify", "wordpress", "wix", "squarespace", "webflow", "woocommerce", "cloudflare", "google", "drupal",
              "joomla", "magento", "bigcommerce")
SHAPES = [
    ("XenForo", re.compile(r"/threads/[^/?#]+\.\d+", re.I)),
    ("Invision Community", re.compile(r"/topic/\d+-[^/?#]+|index\.php\?/(forums/)?topic/", re.I)),
    ("ProBoards / Freeforums", re.compile(r"(proboards\.com|freeforums\.net)/|/thread/\d+/[^/?#]+", re.I)),
    ("vBulletin", re.compile(r"/showthread\.php\?(t=)?\d+|/forumdisplay\.php", re.I)),
    ("phpBB", re.compile(r"/viewtopic\.php\?", re.I)),
    ("MyBB", re.compile(r"/showthread\.php\?tid=", re.I)),
    ("Discourse", re.compile(r"/t/[^/?#]+/\d+", re.I)),
    ("WoltLab Suite", re.compile(r"/thread/\d+-[^/?#]+", re.I)),
    ("Flarum", re.compile(r"^https?://[^/]+/(?:forum/)?d/\d+-[^/?#]+", re.I)),
    ("ActiveBoard", re.compile(r"activeboard\.com/t\d+", re.I)),
    ("Khoros", re.compile(r"/t5/[^/?#]+/", re.I)),
    ("Telligent (Verint Community)", re.compile(r"/f/[^/?#]+/\d+/[^/?#]+", re.I)),
]
# №154 software that leaves no "Powered by", only its own file addresses in the page code.
MARKERS = [("Telligent (Verint Community)", re.compile(r"telligent\.evolution|/cfs-filesystemfile/", re.I)),
           ("wpForo", re.compile(r"/plugins/wpforo/", re.I)),
           ("NodeBB", re.compile(r"""(?:src|href)=["'][^"']*/nodebb[^"']*\.js""", re.I)),
           ("Flarum", re.compile(r"""id=["']flarum-""", re.I)),
           ("WoltLab Suite", re.compile(r"woltlab\.com[^<]{0,80}>[^<]*WoltLab", re.I))]
POWERED = re.compile(r"(?:powered|software|hosted|built|created|made)\s+(?:by|with|on)\s*:?\s*", re.I)
LINK = re.compile(r"""<a\b[^>]*href=["']([^"']+)["'][^>]*>(.*?)</a>""", re.I | re.S)


def by_address(url):
    """№150 the software told by the shape of a post's address alone: free, no network. '' = the address doesn't say."""
    for name, rx in SHAPES:
        if rx.search(url or "") and not (name == "vBulletin" and "tid=" in url):
            return name
    return ""


def _text(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"(?s)<[^>]+>", " ", s))).strip()


def identify(url, html):
    """[{engine, how, link, layer}] — the forum / community software first, the site's base layer last."""
    found = []

    def add(name, how, link=""):
        name = re.sub(r"[\s®™.,|·©]+$", "", _text(name))[:40]
        if not name or any(name.lower() == f["engine"].lower() for f in found):
            return
        layer = "base" if any(b in name.lower() for b in BASE_LAYER) else "engine"
        found.append({"engine": name, "how": how, "link": link, "layer": layer})
    clean = re.sub(r"(?is)<(script|style|template)\b[^>]*>.*?</\1>", " ", html)
    for m in POWERED.finditer(clean):
        tail = clean[m.end():m.end() + 400]
        a = LINK.search(tail)
        if a and not _text(tail[:a.start()]):                     # "Powered by <a href=vendor>Name</a>"
            name = _text(a.group(2)) or ps.host_of(a.group(1))
            add(name, f'"{_text(m.group(0))}" with a link', H.unescape(a.group(1)))
        else:
            w = re.match(r"([A-Z][\w+.-]*(?: [A-Z][\w+.-]*){0,2})", _text(tail))
            if w and _text(m.group(0)).lower().startswith("powered"):
                add(w.group(1), '"Powered by" text')
    for tag in ps.META_TAG.findall(html):
        if ps._attr(tag, "name").lower() == "generator":
            add(ps._attr(tag, "content"), "generator tag")
    for name, rx in MARKERS:
        if rx.search(html):
            add(name, "page code")
    if by_address(url):
        add(by_address(url), "URL shape")
    return sorted(found, key=lambda f: f["layer"] == "base")


def run_identify(urls):
    print("| Page | Software | How it was read | Vendor page | |\n|---|---|---|---|---|")
    for u in urls:
        try:
            status, final, _, body = ps.fetch(u)
        except Exception as e:  # noqa: BLE001 — a page that does not open is a row, not a crash
            print(f"| {u} | could not open | {str(e)[:60]} | | read the footer by hand |")
            continue
        got = identify(final or u, body.decode("utf-8", "replace")) if status == 200 else identify(u, "")
        if not got:
            why = f"HTTP {status}" if status != 200 else "no signature: custom-built, or the footer is drawn by scripts"
            print(f"| {u} | not recognised | {why} | | read the footer by hand |")
        for g in got:
            note = "what the site stands on, not its forum software" if g["layer"] == "base" else ""
            print(f"| {u} | {g['engine']} | {g['how']} | {g['link'] or '—'} | {note} |")


def items_of(d):
    if d.get("tasks"):
        return [it for t in d["tasks"] for r in (t.get("result") or []) for it in (r.get("items") or [])]
    return d.get("items") or []


def twins_of(items, vendor="", hint="", ex=None, known=()):
    """(rows, skipped): one row per site. `likely` = the linking page looks like the forum itself."""
    vh = ps.host_of(vendor) if vendor else ""
    known = {ps.host_of(k if "://" in k else "https://" + k) for k in known if k.strip()}
    rows, skipped, seen = [], {"vendor": 0, "excluded": 0, "known": 0}, set()
    for it in items:
        url = it.get("url_from") or ""
        host = ps.host_of(url) if url else ""
        if not host or host in seen:
            continue
        seen.add(host)
        if vh and (host == vh or host.endswith("." + vh)):
            skipped["vendor"] += 1
        elif ex and ps.excluded(url, "", ex):
            skipped["excluded"] += 1
        elif host in known:
            skipped["known"] += 1
        else:
            anchor = _text(it.get("anchor") or "")
            likely = it.get("semantic_location") == "footer" or bool(hint and hint.lower() in url.lower()) or bool(re.search(r"powered|software by", (
                (it.get("text_pre") or "") + " " + anchor), re.I))
            rows.append({"host": host, "url": url, "anchor": anchor, "seen": (it.get("last_seen") or "")[:10],
                         "footer_year": max(re.findall(r"\b(20[0-3]\d)\b", anchor), default=""),
                         "likely": "yes" if likely else ""})
    # An old year in the footer = software nobody has updated: the semi-abandoned forums (№95) come first.
    rows.sort(key=lambda r: (r["likely"] != "yes", r["footer_year"] or "9999", r["host"]))
    return rows, skipped


def run_twins(a):
    if a.from_json:
        with open(a.from_json, encoding="utf-8") as f:
            items = items_of(json.load(f))
    else:
        if not (a.what_args and a.what_args[0].startswith("http")):
            sys.exit("twins needs the full address of the software's own page (the link behind \"Powered by …\")")
        target = a.what_args[0]
        print(f"Sites linking to {target} · 1 request · about ${PER_REQUEST + a.limit * PER_ROW:.3f} at most")
        if a.dry_run:
            return
        login, password = ps.rc.read_auth(a.auth_fd)
        if not (login and password):
            sys.exit(ps.rc.NO_CREDS)
        items = items_of(ps.rc.call("POST", "/backlinks/live", login, password,
                                    [{"target": target, "mode": "one_per_domain", "limit": a.limit, "offset": a.offset,
                                      "backlinks_status_type": "live"}], base=BACKLINKS))
    known = []
    if a.known:
        with open(a.known, encoding="utf-8") as f:
            known = f.read().split()
    rows, sk = twins_of(items, (a.what_args or [""])[0], a.hint, ps.load_exclusions(a.exclusions), known)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["host", "url", "anchor", "seen", "footer_year", "likely"])
        w.writeheader()
        w.writerows(rows)
    n = sum(r["likely"] == "yes" for r in rows)
    print(f"{len(rows)} sites → {a.out}: {n} look like the forum itself, {len(rows) - n} other pages that link to the vendor")
    old = sum(bool(r["footer_year"]) and int(r["footer_year"]) <= date.today().year - 3 for r in rows)
    if old:
        print(f"{old} show a footer year 3+ years old: likely semi-abandoned, they are listed first")
    print(f"left out: {sk['excluded']} on the PARASITER lists · {sk['known']} already in the user's base · {sk['vendor']} the vendor's own")
    print("These are candidates, not finds: open them through platformscan.py --gate before showing any (№115).")


def hosted_of(items, ex=None):
    """Ranking keywords on *.host → one row per site, best position first."""
    sites = {}
    for it in items:
        se = it.get("ranked_serp_element") or {}
        si = se.get("serp_item") or {}
        url, pos = si.get("url"), si.get("rank_group")
        if not url or not pos or se.get("is_lost") or (ex and ps.excluded(url, "", ex)):
            continue
        s = sites.setdefault(ps.host_of(url), {"best": 999, "url": "", "hits": [], "seen": ""})
        if pos < s["best"]:
            s["best"], s["url"] = pos, url
        kd = it.get("keyword_data") or {}
        s["hits"].append((pos, kd.get("keyword", ""), (kd.get("keyword_info") or {}).get("search_volume") or 0))
        s["seen"] = max(s["seen"], (se.get("last_updated_time") or "")[:10])
    for s in sites.values():
        s["hits"].sort()
    return sorted(sites.items(), key=lambda x: x[1]["best"])


def run_hosted(a):
    if a.from_json:
        with open(a.from_json, encoding="utf-8") as f:
            items = items_of(json.load(f))
    else:
        host = ps.host_of(a.what_args[0] if "://" in a.what_args[0] else "https://" + a.what_args[0]) if a.what_args else ""
        if "." not in host:
            sys.exit("hosted needs the software's own domain, e.g. forumhost.example")
        loc = ps.rc.COUNTRIES.get(a.country.lower()) or sys.exit("Unknown --country")
        limit = min(a.limit, 100) if a.limit == 300 else a.limit
        print(f"Buyer queries on *.{host} · google {a.country} · 1 request · about ${0.0113 + limit * 0.0001:.3f} at most")
        if a.dry_run:
            return
        login, password = ps.rc.read_auth(a.auth_fd)
        if not (login and password):
            sys.exit(ps.rc.NO_CREDS)
        items = items_of(ps.rc.call("POST", "/ranked_keywords/live", login, password,
                                    [{"target": host, "location_code": loc, "language_code": a.language, "limit": limit,
                                      "include_subdomains": True, "item_types": ["organic"],
                                      "filters": [["keyword_data.keyword", "regex", a.words]],
                                      "order_by": ["ranked_serp_element.serp_item.rank_group,asc"]}], base=LABS))
    sites = hosted_of(items, ps.load_exclusions(a.exclusions))
    if not sites:
        print("No site on this software has a page in the top 100 for buyer queries in this country.")
        return
    top = [s for _, s in sites if s["best"] <= 20]
    print(f"{len(sites)} sites have pages for buyer queries, {len(top)} of them in the top 20")
    print("\n| Best pos. | Page | Queries (position, searches a month) | Seen |\n|---|---|---|---|")
    for _, s in sites[:60]:
        print(f"| {s['best']} | {s['url']} | {'; '.join(f'{q} ({p}, {v})' for p, q, v in s['hits'][:3])} | {s['seen']} |")
    print("\nThese are candidates, not finds: open them through platformscan.py --gate before showing any (№115).")


def score(rows, today=None):
    """The software's success from counts only — no weights, so the user can see where the word comes from."""
    today = date.fromisoformat(today) if today else date.today()
    yes = lambda r, k: (r.get(k) or "").strip().lower() in ("yes", "y", "1", "true")

    def live(r):
        try:
            return 0 <= (today - date.fromisoformat((r.get("promo_newest") or "").strip()[:10])).days <= LIVE_DAYS
        except ValueError:
            return False
    opened = [r for r in rows if yes(r, "opened")]
    checked = [r for r in opened if (r.get("google") or "").strip().lower() == "checked"]
    s = {"sites": len(rows), "opened": len(opened), "live": sum(live(r) for r in opened),
         "passed": sum((r.get("gate") or "").strip().upper() == "PASS" for r in opened),
         "removed": sum(yes(r, "promo_removed") for r in opened), "google": len(checked),
         "promo_top20": sum(yes(r, "promo_top20") for r in checked), "own_top20": sum(yes(r, "own_top20") for r in checked)}
    if s["live"] >= 3 and s["promo_top20"]:
        s["verdict"], s["why"] = "strong", "promo posts live on 3+ sites and at least one of them in Google's top 20"
    elif s["live"]:
        s["verdict"] = "works"
        s["why"] = ("promo posts are live" + (", none in the top 20 yet" if checked and not s["promo_top20"] else "")
                    + ("" if checked else ", Google not checked"))
    elif s["opened"] >= MIN_OPENED:
        s["verdict"], s["why"] = "quiet", f"{s['opened']} sites opened, no promo post from the last {LIVE_DAYS} days"
    else:
        s["verdict"], s["why"] = "too few checks", f"only {s['opened']} opened, {MIN_OPENED} needed"
    s["cleans"] = s["removed"] > s["live"]
    return s


def run_score(a):
    if not a.what_args:
        sys.exit("score needs the CSV of checked sites")
    with open(a.what_args[0], encoding="utf-8") as f:
        s = score(list(csv.DictReader(f)), a.today)
    print(f"Software verdict: {s['verdict'].upper()} — {s['why']}")
    print(f"sites {s['sites']} · opened {s['opened']} · live promo posts on {s['live']} · passed the gate {s['passed']} · "
          f"promo posts removed on {s['removed']}")
    print(f"Google checked for {s['google']}: promo posts in the top 20 on {s['promo_top20']}, the site's own topics on {s['own_top20']}")
    if s["cleans"]:
        print("Posts are removed on more sites than they stay on: expect cleanups.")


def self_test():
    page = ('<html><head><meta name="generator" content="WordPress 6.8"></head><body><footer>Powered by '
            '<a href="https://apps.example.com/boardkit">BoardKit</a></footer></body></html>')
    got = identify("https://shop.example/community/boardkit/topic/12/hello", page)
    assert [g["engine"] for g in got] == ["BoardKit", "WordPress 6.8"], got
    assert got[0]["link"] == "https://apps.example.com/boardkit" and got[1]["layer"] == "base"
    assert identify("https://f.example/threads/hello.123/", "")[0]["engine"] == "XenForo"
    assert identify("https://f.example/t/hello/12", "<p>Powered by Discourse, best viewed</p>")[0]["engine"] == "Discourse"
    tell = identify("https://c.example/general/f/general---forum/61714/hello",
                    '<script src="/cfs-filesystemfile/__key/system/js/telligent.evolution.min.js"></script>')
    assert [(g["engine"], g["how"]) for g in tell] == [("Telligent (Verint Community)", "page code")], tell
    assert by_address("https://c.example/general/f/general---forum/61714/hello") == "Telligent (Verint Community)"
    for u, e in (("https://f.example/thread/1675-hello/", "WoltLab Suite"), ("https://f.example/d/117-hello", "Flarum"),
                 ("https://x.activeboard.com/t735/hello/", "ActiveBoard"), ("https://f.example/thread/12/hello", "ProBoards / Freeforums")):
        assert by_address(u) == e, (u, by_address(u))
    assert by_address("https://docs.example/document/d/123-abc/edit") == ""
    assert identify("https://f.example/x", '<link href="/wp-content/plugins/wpforo/a.css">')[0]["engine"] == "wpForo"
    assert identify("https://own.example/post/1", "<p>Made with love in Ohio</p>") == []
    items = [{"url_from": "https://a.example/community/bk", "anchor": "BoardKit", "last_seen": "2026-12-01 00:00:00"},
             {"url_from": "https://a.example/other"}, {"url_from": "https://blog.example/top-apps", "anchor": "x"},
             {"url_from": "https://apps.example.com/list"}, {"url_from": "https://mine.example/community/bk"}]
    foot = [{"url_from": "https://z.example/x", "semantic_location": "footer"}]
    assert twins_of(foot)[0][0]["likely"] == "yes"                 # the vendor's link sits in the site's footer
    rows, sk = twins_of(items, "https://apps.example.com/boardkit", "/community/", None, ["mine.example"])
    assert [r["host"] for r in rows] == ["a.example", "blog.example"] and rows[0]["likely"] == "yes" and not rows[1]["likely"]
    assert sk == {"vendor": 1, "excluded": 0, "known": 1}, sk
    assert items_of({"tasks": [{"result": [{"items": items}]}]}) == items == items_of({"items": items})
    old = twins_of([{"url_from": "https://new.example/", "anchor": "Forum software ©2010-2026", "semantic_location": "footer"},
                    {"url_from": "https://old.example/", "anchor": "Forum software ©2010-2017", "semantic_location": "footer"}])[0]
    assert [r["footer_year"] for r in old] == ["2017", "2026"]      # not updated for years = first
    k = lambda u, pos, q: {"keyword_data": {"keyword": q, "keyword_info": {"search_volume": 50}}, "ranked_serp_element": {
        "serp_item": {"url": u, "rank_group": pos}, "last_updated_time": "2026-12-09 1"}}
    hs = hosted_of([k("https://a.h.example/1", 31, "x review"), k("https://b.h.example/2", 7, "y coupon"),
                    k("https://a.h.example/3", 12, "z review")])
    assert [(h, s["best"], len(s["hits"])) for h, s in hs] == [("b.h.example", 7, 1), ("a.h.example", 12, 2)], hs
    r = lambda **k: {"opened": "yes", "gate": "FAIL", **k}
    d = "2026-12-20"
    strong = [r(promo_newest=d, google="checked", promo_top20="yes"), r(promo_newest=d), r(promo_newest=d)]
    assert score(strong, "2026-12-29")["verdict"] == "strong"
    assert score(strong[1:], "2026-12-29")["verdict"] == "works"
    assert score([r(promo_newest="2026-05-01")] * 5, "2026-12-29")["verdict"] == "quiet"
    assert score([r()] * 2 + [{"opened": "blocked"}] * 9, "2026-12-29")["verdict"] == "too few checks"
    assert score([r(promo_removed="yes")] * 5, "2026-12-29")["cleans"]
    own = score([r(google="checked", own_top20="yes")] * 5, "2026-12-29")
    assert own["verdict"] == "quiet" and own["own_top20"] == 5       # the site's own topics never prove promo posts
    print("enginescan self-test: OK")


def main():
    ap = argparse.ArgumentParser(description="Other sites built on the same software, and how well it works for promo posts")
    ap.add_argument("what", nargs="?", choices=["identify", "twins", "hosted", "score"])
    ap.add_argument("what_args", nargs="*", metavar="URL or CSV")
    ap.add_argument("--hint", default="", help="part of the address where this software puts the forum, e.g. /community/")
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--offset", type=int, default=0, help="skip the first N sites (the next batch of a big software)")
    ap.add_argument("--exclusions", help="saved JSON answer of the server's exclusions_get")
    ap.add_argument("--known", help="file with the hosts already in the user's base, one per line")
    ap.add_argument("--from-json", help="a saved answer of the backlinks request (free)")
    ap.add_argument("--out", default="engine-twins.csv")
    ap.add_argument("--words", default=BUYER_WORDS, help="buyer words the query must contain (hosted)")
    ap.add_argument("--country", default="us"); ap.add_argument("--language", default="en")
    ap.add_argument("--today"); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--auth-fd", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.self_test:
        self_test()
    elif a.what == "identify" and a.what_args:
        run_identify(a.what_args)
    elif a.what == "twins":
        run_twins(a)
    elif a.what == "hosted":
        run_hosted(a)
    elif a.what == "score":
        run_score(a)
    else:
        ap.error("say what to run: identify URL, twins VENDOR_PAGE, hosted DOMAIN or score CSV")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""PARASITER — is it in Google, and what does the site rank for (№144): one found platform or the whole list.

  googlecheck.py found.tsv [--only 3,5 | --only forum.example.com] [--provider dataforseo|serpapi] [--country us]
                 [--index-only] [--again] [--out google-checks.csv] [--dry-run]
  googlecheck.py status found.tsv [--out google-checks.csv]
  googlecheck.py --self-test

found.tsv — the platforms just shown to the user, one per line, in the order they were shown:
  post URL <TAB> post title <TAB> date of the post (YYYY-MM-DD, may be empty) <TAB> buyer query (may be empty)
  <TAB> forum folder (only when the forum sits inside a shop or company site, e.g. /community/)
  <TAB> software (XenForo, MyBB… as read from the page; empty = told by the post's address when it can be)
Give the address the post opens at: some networks move a thread to a sister domain.

Two answers for every row:
  In Google     — a site: search with the words of the title. Seen = indexed. Not seen is not a proof that the page is
                  missing, so it is written "not seen in Google". A post younger than a day reads "too early".
  Google top 20 — DataForSEO: one Labs request per site, its pages in the top 20 with their queries, best first
                  (a crawl snapshot with dates, not a live SERP). SerpApi can't list a site's rankings: there the
                  answer is the position of this post for its buyer query, when a query is given.
The script does not decide which of the site's pages are promo posts: read the titles in the list and say it apart.

status prints the badges for a list without any network: checked rows with their date, the rest "not checked".
Rows checked less than 7 days ago are taken from --out and cost nothing; --again checks them anew.
The cost is printed before anything runs; --dry-run stops there.
Credentials: only through the dataforseo_run / serpapi_run tool (inherited pipe, --auth-fd).
"""
import argparse
import csv
import os
import re
import sys
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "platform-analyzer", "scripts"))
import platformscan as ps  # noqa: E402
import platformpulse as pp  # noqa: E402
import enginescan as es  # noqa: E402
rc = ps.rc

FRESH_DAYS = 7
LABS_LIMIT = 100
LABS_USD = 0.0113 + LABS_LIMIT * 0.0001
INDEX_USD = rc.serp_price("site:x", 10, live=True)
FIELDS = ["key", "url", "host", "folder", "country", "index", "index_checked", "query", "position", "position_checked",
          "top20", "top10", "best", "rating_checked", "rating_seen"]
SEEN, NOT_SEEN, EARLY = "seen", "not seen", "too early"


def read_found(path):
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for ln in f:
            if not ln.strip() or ln.startswith("#"):
                continue
            c = [x.strip() for x in ln.rstrip("\n").split("\t")] + [""] * 5
            if not c[0].startswith("http"):
                sys.exit(f"Not a post URL: {c[0]!r} (line format: URL<TAB>title<TAB>date<TAB>query<TAB>folder<TAB>software)")
            if c[2] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[2]):
                sys.exit(f"Not a date: {c[2]!r} (use YYYY-MM-DD or leave it empty)")
            folder = "/" + c[4].strip("/") + "/" if c[4].strip("/") else ""
            rows.append({"n": len(rows) + 1, "url": c[0], "title": c[1], "posted": c[2], "query": c[3], "folder": folder,
                         "software": c[5] or es.by_address(c[0]) or "not recognised",
                         "host": ps.host_of(c[0]),
                         "key": ps._key(re.sub(r"/(post-\d+|page-\d+|latest|unread)/?$", "", c[0].split("#")[0]))})
    if not rows:
        sys.exit("No platforms in " + path)
    return rows


def choose(rows, only):
    """--only takes numbers from the list or domains; an unknown one is an error, never a silent full run."""
    if not only:
        return rows
    out = []
    for x in (y.strip().lower() for y in only.split(",") if y.strip()):
        hit = [r for r in rows if str(r["n"]) == x or r["host"] == x.removeprefix("www.")]
        if not hit:
            sys.exit(f"{x!r} is not in the list (1–{len(rows)} or a domain from it)")
        out += [r for r in hit if r not in out]
    return out


def words_of(row):
    src = row["title"] or " ".join(ps.expected_tokens(row["url"]))
    words = re.findall(r"[^\W_]+", src)
    return " ".join(words[:9])


def index_query(row):
    return f"site:{row['host']} {words_of(row)}".strip()


def too_early(row, today):
    return bool(row["posted"]) and (today - date.fromisoformat(row["posted"])).days < 1


def fresh(saved, field, today):
    try:
        return 0 <= (today - date.fromisoformat(saved.get(field) or "")).days < FRESH_DAYS
    except ValueError:
        return False


def load(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        return {(r.get("key") or "", r.get("country") or ""): r for r in csv.DictReader(f)}


def save(path, table):
    with open(path, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        wr.writeheader()
        wr.writerows(table.values())


def plan(rows, table, a, today):
    """What really has to be asked: {"index": [row], "rating": [(host, folder)], "position": [row], "reused": n}."""
    todo = {"index": [], "rating": [], "position": [], "reused": 0}
    for r in rows:
        s = {} if a.again else table.get((r["key"], a.country), {})
        # "not seen" of a young post changes within hours: only a seen page is worth remembering for a week
        need_i = not (fresh(s, "index_checked", today) and s.get("index") == SEEN) \
            and not (s.get("index_checked") == today.isoformat() and s.get("index") == NOT_SEEN)
        if need_i:
            todo["index"].append(r)
        need_r = False
        if not a.index_only:
            if a.provider == "dataforseo":
                site = (r["host"], r["folder"])
                need_r = not any(fresh(t, "rating_checked", today) for t in ([] if a.again else table.values())
                                 if (t.get("host"), t.get("folder") or "", t.get("country")) == (*site, a.country))
                if need_r and site not in todo["rating"]:
                    todo["rating"].append(site)
            elif r["query"]:
                need_r = not (fresh(s, "position_checked", today) and s.get("query") == r["query"])
                if need_r:
                    todo["position"].append(r)
        todo["reused"] += not (need_i or need_r)
    return todo


def cost(todo, provider):
    i, r, p = len(todo["index"]), len(todo["rating"]), len(todo["position"])
    if provider == "serpapi":
        return f"{i + 2 * p} SerpApi searches at most ({i} in Google, {p} positions in the top 20)"
    return f"about ${i * INDEX_USD + r * LABS_USD:.2f} DataForSEO at most ({i} posts in Google, {r} sites' top 20)"


def labs_search(a):
    login, password = rc.read_auth(a.auth_fd)
    if not (login and password):
        sys.exit(rc.NO_CREDS)
    loc = rc.COUNTRIES.get(a.country.lower()) or sys.exit("Unknown --country: " + ", ".join(sorted(rc.COUNTRIES)))

    def serp(q, depth):
        return ps.dfs_search(q, depth, login, password, loc, a)

    def rating(host, folder):
        filters = [["ranked_serp_element.serp_item.rank_group", "<=", 20]]
        if folder:
            filters += ["and", ["ranked_serp_element.serp_item.relative_url", "like", folder + "%"]]
        t = ps.dfs_task("/ranked_keywords/live", login, password,
                    [{"target": host, "location_code": loc, "language_code": a.language, "limit": LABS_LIMIT,
                      "item_types": ["organic"], "filters": filters,
                      "order_by": ["ranked_serp_element.serp_item.rank_group,asc"]}], base=pp.LABS)
        res = (t.get("result") or [{}])[0] or {}
        return res.get("items") or []
    return serp, rating


def check_index(row, serp, today):
    hits = ps.real_urls(serp(index_query(row), 10))
    own = next((h for h in hits if ps.same_page(row["url"], h["url"])), None)
    if own:
        return SEEN, len(hits)
    return (EARLY if too_early(row, today) else NOT_SEEN), len(hits)


def rating_of(items):
    pages = pp.pages_of(items)
    qs = sorted((pos, q, vol, p["url"]) for p in pages for pos, q, vol in p["queries"])
    return {"pages": pages, "top20": len(qs), "top10": sum(q[0] <= 10 for q in qs),
            "best": f"#{qs[0][0]} {qs[0][1]}" if qs else "", "seen": max((p["seen"] for p in pages), default="")}


def answers(fn, items):
    """(item, answer or None, why it failed) in the list's order, four requests at a time: a live search takes up to a minute."""
    def one(x):
        try:
            return x, fn(x), ""
        except SystemExit as e:
            return x, None, str(e)
    with ThreadPoolExecutor(4) as pool:
        yield from pool.map(one, items)


def badge_index(s):
    d = (s.get("index_checked") or "")[5:]
    return {SEEN: f"✅ in Google ({d})", NOT_SEEN: f"❌ not seen in Google ({d})",
            EARLY: f"⏳ too early, check tomorrow ({d})"}.get(s.get("index"), "⚪ not checked")


def badge_rating(s, row):
    if s.get("rating_checked"):
        d, n = s["rating_checked"][5:], int(s.get("top20") or 0)
        return f"{n} queries, {s.get('top10') or 0} in the top 10 · best {s['best']} ({d})" if n else f"nothing in the top 20 ({d})"
    if s.get("position_checked") and s.get("query") == row["query"]:
        d = s["position_checked"][5:]
        return f"this post #{s['position']} for “{s['query']}” ({d})" if s.get("position") else f"this post is not in the top 20 for “{s['query']}” ({d})"
    return "⚪ not checked"


def site_rating(table, row, country):
    """The site's rating found with any of its posts: one site is asked once, not once per post."""
    own = table.get((row["key"], country), {})
    if own.get("rating_checked"):
        return own
    same = [t for t in table.values() if t.get("rating_checked")
            and (t.get("host"), t.get("folder") or "", t.get("country")) == (row["host"], row["folder"], country)]
    return max(same, key=lambda t: t["rating_checked"]) if same else own


def table_out(rows, table, country):
    print("| # | Site | Software | Post | In Google | Google top 20 |\n|---|---|---|---|---|---|")
    for r in rows:
        s = table.get((r["key"], country), {})
        print(f"| {r['n']} | {r['host']} | {r['software']} | {r['url']} | {badge_index(s)} | {badge_rating(site_rating(table, r, country), r)} |")


def run(a, today=None, serp=None, rating=None):
    today = today or date.today()
    rows = choose(read_found(a.found), a.only)
    table = load(a.out)
    if a.status:
        table_out(rows, table, a.country)
        return table
    todo = plan(rows, table, a, today)
    print(f"Google check · google {a.country} · {len(rows)} of the list · {cost(todo, a.provider)}"
          + (f" · {todo['reused']} checked this week: free" if todo["reused"] else ""))
    no_query = [r["n"] for r in rows if a.provider == "serpapi" and not a.index_only and not r["query"]]
    if no_query:
        print("No buyer query for " + ", ".join(map(str, no_query)) + ": SerpApi can only check the index there.")
    if a.dry_run:
        print("Dry run: nothing was searched.")
        return table
    if (todo["index"] or todo["rating"] or todo["position"]) and serp is None:
        if a.provider == "serpapi":
            serp = ps._provider_search(a)
        else:
            serp, rating = labs_search(a)
    iso, notes, lists = today.isoformat(), [], []

    def row_of(r):
        s = table.setdefault((r["key"], a.country), {})
        s.update(key=r["key"], url=r["url"], host=r["host"], folder=r["folder"], country=a.country)
        return s
    try:                    # paid answers are saved at once, even when a later request fails or the run is stopped
        for r, got, why in answers(lambda r: check_index(r, serp, today), todo["index"]):
            if got is None:
                notes.append(f"{r['n']}. {r['host']}: the search failed, still not checked ({why})")
                continue
            state, others = got
            row_of(r).update(index=state, index_checked=iso)
            save(a.out, table)
            if state != SEEN:
                notes.append(f"{r['n']}. {r['host']}: " + ("other pages of the site are in Google, this post was not among them"
                                                          if others else "no page of the site came up for this search"))
        for r, hits, why in answers(lambda r: ps.real_urls(serp(r["query"], 20)), todo["position"]):
            if hits is None:
                notes.append(f"{r['n']}. {r['host']}: the position search failed, still not checked ({why})")
                continue
            hit = next((h for h in hits if ps.same_page(r["url"], h["url"])), None)
            s = row_of(r)
            s.update(query=r["query"], position=hit["position"] if hit else "", position_checked=iso)
            if hit:
                s.update(index=SEEN, index_checked=iso)          # a ranking page is in the index
            save(a.out, table)
        for host, folder in todo["rating"]:
            try:
                g = rating_of(rating(host, folder))
            except SystemExit as e:
                notes.append(f"{host}: the rating request failed, still not checked ({e})")
                continue
            for r in rows:
                if (r["host"], r["folder"]) != (host, folder):
                    continue
                s = row_of(r)
                s.update(top20=g["top20"], top10=g["top10"], best=g["best"], rating_checked=iso, rating_seen=g["seen"])
                if any(ps.same_page(r["url"], p["url"]) for p in g["pages"]):
                    s.update(index=SEEN, index_checked=iso)
                    notes.append(f"{r['n']}. {host}: this very post is in the top 20")
            if g["pages"]:
                lists.append((host + folder, g))
    finally:
        save(a.out, table)
    print()
    table_out(rows, table, a.country)
    if notes:
        print("\n" + "\n".join("- " + n for n in notes))
    for name, g in lists:
        print(f"\n### {name}: pages in the top 20 (seen by Labs up to {g['seen']})")
        for p in g["pages"][:8]:
            pos, q, vol = p["queries"][0]
            print(f"- #{pos} “{q}” ({vol} a month) · {p['url']}")
        if len(g["pages"]) > 8:
            print(f"- … {len(g['pages']) - 8} more pages")
    if lists:
        print("\nSay apart which of these pages are promo / off-topic posts and which are the site's own topics.")
    print(f"\nSaved to {a.out}")
    return table


def self_test():
    import contextlib
    import io
    import tempfile
    day = date(2026, 12, 29)
    td = tempfile.mkdtemp()
    found, out = os.path.join(td, "found.tsv"), os.path.join(td, "g.csv")
    with open(found, "w", encoding="utf-8") as f:
        f.write("https://a.example/threads/best-pump-review.12/post-40\tBest pump review\t2026-12-10\tbest pump\n"
                "https://b.example/showthread.php?tid=77\t[NEW] Pump code!\t2026-12-29\n"
                "https://shop.example/community/forum/topic/5/hi\tHi\t2026-12-01\t\tcommunity/forum\n"
                "https://a.example/threads/second.13/\tSecond\t2026-12-10\n")

    def args(**kw):
        d = dict(found=found, only="", provider="dataforseo", country="us", language="en", device="desktop", index_only=False,
                 again=False, out=out, dry_run=False, status=False, auth_fd=None)
        return argparse.Namespace(**{**d, **kw})
    asked = []

    def serp(q, depth):
        asked.append(q)
        if q.startswith("site:a.example Best"):
            return [{"position": 1, "url": "https://www.a.example/threads/best-pump-review.12/"}]
        if q.startswith("site:b.example"):
            return [{"position": 1, "url": "https://b.example/showthread.php?tid=78"}]     # another thread, not ours
        if q.startswith("site:shop.example"):                                    # the folder above is not the post
            return [{"position": 1, "url": "https://shop.example/community/forum"}]
        if q == "best pump":
            return [{"position": 14, "url": "https://a.example/threads/best-pump-review.12/"}]
        return []

    def rating(host, folder):
        asked.append(host + folder)
        if host != "a.example":
            return []
        return [{"keyword_data": {"keyword": k, "keyword_info": {"search_volume": 50}},
                 "ranked_serp_element": {"last_updated_time": "2026-12-20 00:00:00", "serp_item": {"rank_group": p, "url": u}}}
                for k, p, u in (("a forum", 4, "https://a.example/"), ("pump review", 15, "https://a.example/threads/second.13/"))]

    def go(**kw):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            t = run(args(**kw), day, serp, rating)
        return t, buf.getvalue()
    t, text = go(status=True)
    assert text.count("⚪ not checked") == 8 and not asked, text           # never an empty cell, never a request
    assert [x.split(" | ")[2] for x in text.splitlines()[2:]] == ["XenForo", "MyBB", "not recognised", "XenForo"], text      # №150
    t, text = go(dry_run=True)
    assert not asked and "4 posts in Google, 3 sites' top 20" in text and "$0.11" in text, text
    t, text = go()
    st = {k[0]: v for k, v in t.items()}
    assert st["a.example/threads/best-pump-review.12"]["index"] == SEEN, st
    assert st["b.example/showthread.php?t=77"]["index"] == EARLY, st       # posted today; thread 78 is not thread 77
    assert st["shop.example/community/forum/topic/5/hi"]["index"] == NOT_SEEN
    assert st["a.example/threads/second.13"]["index"] == SEEN, "a page in the top 20 is in the index"
    assert "2 queries, 1 in the top 10 · best #4 a forum" in text and "nothing in the top 20" in text, text
    assert "this very post is in the top 20" in text and "shop.example/community/forum/" in asked and asked.count("a.example") == 1
    asked.clear()
    t, text = go(only="1")
    assert not asked and "1 checked this week: free" in text, (asked, text)
    t, text = go(only="1", again=True)
    assert len(asked) == 2, asked
    asked.clear()
    t, text = go(only="a.example,2", provider="serpapi", out=os.path.join(td, "s.csv"))
    assert "this post #14 for “best pump”" in text and "No buyer query for 4, 2" in text, text
    assert "5 SerpApi searches at most" in text and not any("/" in q for q in asked), (text, asked)
    def broken(q, depth):
        raise ps.SearchFailed("40101")
    with contextlib.redirect_stdout(io.StringIO()) as buf:
        t = run(args(only="1", index_only=True, out=os.path.join(td, "f.csv")), day, broken, rating)
    assert "still not checked" in buf.getvalue() and "⚪ not checked" in buf.getvalue() and not t, "no answer is not 'not in Google'"
    with contextlib.redirect_stdout(io.StringIO()):
        t = run(args(only="1", index_only=True, out=os.path.join(td, "h.csv")), day,
                lambda q, d: [{"position": 1, "url": "https://www.google.com/goto?url=x"}], rating)
    assert not t, "redirect links are no answer"
    sent = []
    rc_call, rc._call = rc._call, lambda *x: sent.append(rc.with_real_urls(rc.API + x[1], x[4])) or {"status_code": 20000, "tasks": []}
    ps.dfs_search("site:a.example x", 10, "l", "p", 2840, args())
    rc._call = rc_call
    assert sent[0][0]["resolve_goto_urls"] is True, "a live answer without real addresses recognises nobody"
    assert abs(rc.serp_price("site:a.b x", 10, True) - 0.012) < 1e-9 and abs(rc.serp_price("plain words", 20) - 0.0018) < 1e-9
    for bad in ("9", "other.example"):
        try:
            choose(read_found(found), bad)
        except SystemExit:
            pass
        else:
            raise AssertionError("an unknown --only must stop the run")
    print("googlecheck self-test: OK")


def main():
    ap = argparse.ArgumentParser(description="Is a found post in Google, and what does its site rank for")
    ap.add_argument("found", nargs="*", help="found.tsv, or: status found.tsv")
    ap.add_argument("--only", default="", help="numbers from the list or domains, comma-separated; without it the whole list")
    ap.add_argument("--provider", default="dataforseo", choices=["dataforseo", "serpapi"])
    ap.add_argument("--country", default="us"); ap.add_argument("--language", default="en")
    ap.add_argument("--device", default="desktop", choices=["desktop", "mobile"])
    ap.add_argument("--index-only", action="store_true", help="skip the rating")
    ap.add_argument("--again", action="store_true", help="check anew what was checked this week")
    ap.add_argument("--out", default="google-checks.csv")
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--auth-fd", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    a.status = bool(a.found) and a.found[0] == "status"
    a.found = a.found[1:] if a.status else a.found
    if len(a.found) != 1:
        ap.error("give one file with the found platforms")
    a.found = a.found[0]
    a.country = a.country.lower()
    run(a)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""PARASITER — how often people post on a platform and which of its pages rank (№126).

  platformpulse.py pace --ids 7978@2026-09-16T05:19 17551@2026-12-18T19:55 17662@2026-12-19T13:46
  platformpulse.py pace --dates 2026-12-19T13:46 2026-12-19T13:22 2026-12-19T09:10 ...
  platformpulse.py niches forum.example.com [--path /community/] [--country us] [--limit 200] [--dry-run]

pace   — free, no network: new threads per day from thread numbers in the URLs (two or more posts with
         known dates, the trend comes from three), or from the dates of consecutive newest posts.
niches — one paid DataForSEO Labs request (about $0.0113 + $0.0001 per keyword): the platform's pages in
         Google's top 10 / top 20, one row per page with its queries, so the pages can be grouped by niche.
         Labs data is a crawl snapshot (dates shown), not a live SERP. --path counts only one folder: a forum
         inside a shop's site must not get credit for the shop's own pages (№143).
Credentials: only through the dataforseo_run tool (inherited pipe, --auth-fd).
"""
import argparse
import os
import sys
from datetime import datetime, timezone

LABS = "https://api.dataforseo.com/v3/dataforseo_labs/google"


def when(s):
    try:
        d = datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    except ValueError:
        sys.exit(f"Not a date: {s!r} (use 2026-12-19 or 2026-12-19T13:46)")
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def level(per_day):
    return "quiet" if per_day < 5 else "active" if per_day <= 50 else "crowded"


def num(x):
    return f"{x:.0f}" if x >= 10 else f"{x:.1f}"


def pace_ids(items):
    """[(when, number)] → [(from, to, per day)] between neighbouring posts, oldest first."""
    pts = sorted(items)
    if len(pts) < 2:
        sys.exit("Need two posts or more with their numbers and dates")
    out = []
    for (d1, n1), (d2, n2) in zip(pts, pts[1:]):
        days = (d2 - d1).total_seconds() / 86400
        if days <= 0 or n2 <= n1:
            sys.exit("The numbers do not grow with the dates: this platform's numbers can't be used, count post dates instead")
        out.append((d1, d2, (n2 - n1) / days))
    return out


def pace_dates(dates):
    ds = sorted(dates)
    if len(ds) < 3:
        sys.exit("Need the dates of three consecutive newest posts or more")
    days = (ds[-1] - ds[0]).total_seconds() / 86400
    if days <= 0:
        sys.exit("All the dates are the same: use dates with a time, or older posts too")
    return (len(ds) - 1) / days


def pages_of(items, depth=20):
    """Ranking keywords → one row per page (one page with nine queries is one win, not nine)."""
    pages = {}
    for it in items:
        kd, se = it["keyword_data"], it["ranked_serp_element"]
        si = se.get("serp_item") or {}
        pos, url = si.get("rank_group"), si.get("url")
        if not url or not pos or pos > depth or se.get("is_lost"):
            continue
        p = pages.setdefault(url, {"url": url, "best": 999, "queries": [], "seen": ""})
        p["best"] = min(p["best"], pos)
        p["queries"].append((pos, kd["keyword"], (kd.get("keyword_info") or {}).get("search_volume") or 0))
        p["seen"] = max(p["seen"], (se.get("last_updated_time") or "")[:10])
    for p in pages.values():
        p["queries"].sort()
    return sorted(pages.values(), key=lambda p: (p["best"], -max(q[2] for q in p["queries"])))


def run_pace(a):
    if a.ids:
        items = []
        for x in a.ids:
            n, _, d = x.partition("@")
            if not n.isdigit() or not d:
                sys.exit(f"Not NUMBER@DATE: {x!r}")
            items.append((when(d), int(n)))
        steps = pace_ids(items)
        for d1, d2, v in steps:
            print(f"- {d1:%Y-%m-%d} → {d2:%Y-%m-%d}: about {num(v)} a day")
        v = steps[-1][2]
        trend = ""
        if len(steps) > 1:
            k = v / steps[0][2]
            trend = " · growing" if k >= 1.3 else " · falling" if k <= 0.7 else " · steady"
        print(f"Publication frequency: about {num(v)} new posts a day · {level(v)}{trend} (estimate from post numbers)")
        if (steps[-1][1] - steps[-1][0]).total_seconds() < 6 * 3600:
            print("The last two posts are less than 6 hours apart: take an older one for a fair number.")
    elif a.dates:
        v = pace_dates([when(x) for x in a.dates])
        print(f"Publication frequency: about {num(v)} new posts a day · {level(v)} (from {len(a.dates)} post dates)")
    else:
        sys.exit("pace needs --ids or --dates")


def run_niches(a):
    host = (a.domain or "").split("://")[-1].split("/")[0].lower().removeprefix("www.")
    if "." not in host:
        sys.exit("niches needs the platform's domain, with its subdomain when the posts sit on one: forum.example.com")
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "work-log", "scripts"))
    import rankcheck as rc  # noqa: E402
    login, password = rc.read_auth(a.auth_fd)
    loc = rc.COUNTRIES.get(a.country.lower()) or sys.exit("Unknown --country")
    path = "/" + a.path.strip("/") + "/" if a.path.strip("/") else ""
    filters = [["ranked_serp_element.serp_item.rank_group", "<=", 20]]
    if path:
        filters += ["and", ["ranked_serp_element.serp_item.relative_url", "like", path + "%"]]
    print(f"What ranks on {host}{path} · google {a.country} · 1 request · about ${0.0113 + a.limit * 0.0001:.2f} at most")
    if a.dry_run:
        return
    if not (login and password):
        sys.exit(rc.NO_CREDS)
    d = rc.call("POST", "/ranked_keywords/live", login, password,
                [{"target": host, "location_code": loc, "language_code": a.language, "limit": a.limit,
                  "item_types": ["organic"], "filters": filters,
                  "order_by": ["ranked_serp_element.serp_item.rank_group,asc"]}], base=LABS)
    res = ((d.get("tasks") or [{}])[0].get("result") or [{}])[0] or {}
    pages = pages_of(res.get("items") or [])
    top = [p for p in pages if p["best"] <= 10]
    print(f"{len(top)} pages in the top 10, {len(pages) - len(top)} more in the top 20")
    if not pages:
        print("Nothing in the top 20 in this country: no niche ranks here yet.")
        return
    print("\n| Best pos. | Page | Queries (position, searches a month) | Seen |\n|---|---|---|---|")
    for p in pages[:60]:
        qs = "; ".join(f"{q} ({pos}, {vol})" for pos, q, vol in p["queries"][:3])
        more = f" +{len(p['queries']) - 3}" if len(p["queries"]) > 3 else ""
        print(f"| {p['best']} | {p['url']} | {qs}{more} | {p['seen']} |")
    if len(pages) > 60:
        print(f"… {len(pages) - 60} more pages not shown")


def self_test():
    d = when
    s = pace_ids([(d("2026-12-19T13:46"), 17662), (d("2026-09-16T05:19"), 7978), (d("2026-12-18T19:55"), 17551)])
    assert 100 < s[0][2] < 104 and 148 < s[1][2] < 151, s
    assert round(pace_dates([d("2026-12-01"), d("2026-12-02"), d("2026-12-03")]), 6) == 1
    assert [level(x) for x in (1, 5, 50, 51)] == ["quiet", "active", "active", "crowded"]
    try:
        pace_ids([(d("2026-12-01"), 9), (d("2026-12-02"), 3)])
    except SystemExit:
        pass
    else:
        raise AssertionError("falling numbers must be refused")

    def it(url, pos, kw, vol=10, lost=False):
        return {"keyword_data": {"keyword": kw, "keyword_info": {"search_volume": vol}},
                "ranked_serp_element": {"is_lost": lost, "last_updated_time": "2026-12-01 00:00:00 +00:00",
                                        "serp_item": {"rank_group": pos, "url": url}}}
    p = pages_of([it("u1", 7, "a"), it("u1", 3, "b"), it("u2", 15, "c"), it("u3", 2, "d", lost=True), it("u4", 40, "e")])
    assert [(x["url"], x["best"], len(x["queries"])) for x in p] == [("u1", 3, 2), ("u2", 15, 1)], p
    assert pages_of([]) == []
    print("self-test ok")


def main():
    ap = argparse.ArgumentParser(description="Publication frequency of a platform and the niches that rank on it")
    ap.add_argument("what", nargs="?", choices=["pace", "niches"])
    ap.add_argument("domain", nargs="?")
    ap.add_argument("--ids", nargs="+", metavar="NUMBER@DATE")
    ap.add_argument("--dates", nargs="+", metavar="DATE")
    ap.add_argument("--country", default="us"); ap.add_argument("--language", default="en")
    ap.add_argument("--path", default="", help="only this folder of the site, e.g. /community/")
    ap.add_argument("--limit", type=int, default=200, help="keywords to read, best positions first")
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--auth-fd", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.self_test:
        self_test()
    elif a.what == "pace":
        run_pace(a)
    elif a.what == "niches":
        run_niches(a)
    else:
        ap.error("say what to run: pace or niches")


if __name__ == "__main__":
    main()

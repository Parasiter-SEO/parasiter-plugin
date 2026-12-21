#!/usr/bin/env python3
"""№98 The user's research log: every platform / opportunity PARASITER has already shown or the user looked into,
so nothing already researched or parked comes back as NEW. Local file, never sent to the server.

File: parasite-seo-research-log.csv (next to the journal)
Columns: host, status, product, first_seen, last_seen, reason, source

Status: researched (shown in a result, no decision) · parked (looked into, put aside) · rejected (not for me) ·
used (the user published there — the journal then has it too).

    python3 researchlog.py list   [--log FILE] [--status parked]
    python3 researchlog.py park   HOST [--reason "no dofollow"] [--product X]
    python3 researchlog.py reject HOST [--reason "..."]
    python3 researchlog.py use    HOST
    python3 researchlog.py check  HOST [HOST…]           → NEW / SEEN line per host
    python3 researchlog.py seen   HOST [HOST…] [--source top10]   → mark shown hosts researched (decisions kept) — №131
    python3 researchlog.py --self-test
"""
import argparse
import csv
import os
import re
import sys
from datetime import date

LOG = "parasite-seo-research-log.csv"
COLS = ["host", "status", "product", "first_seen", "last_seen", "reason", "source"]
STATUSES = ("researched", "parked", "rejected", "used")


def norm_host(x: str) -> str:
    x = (x or "").strip().lower()
    x = re.sub(r"^[a-z]+://", "", x).split("/")[0].split("?")[0]
    return x[4:] if x.startswith("www.") else x


def path_for(base: str = "") -> str:
    """The log sits next to the journal (or in the current folder)."""
    folder = os.path.dirname(os.path.abspath(base)) if base else os.getcwd()
    return os.path.join(folder, LOG)


def load(path: str) -> dict:
    out = {}
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                h = norm_host(r.get("host", ""))
                if h:
                    out[h] = {c: r.get(c, "") or "" for c in COLS} | {"host": h}
    return out


def save(path: str, rows: dict):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=COLS)
        wr.writeheader()
        for h in sorted(rows):
            wr.writerow(rows[h])
    os.replace(tmp, path)


def mark(path: str, host: str, status: str = "researched", product: str = "", reason: str = "", source: str = "",
         today: str = "") -> dict:
    """Add or update one host. 'researched' never overwrites a decision (parked / rejected / used)."""
    assert status in STATUSES, status
    today = today or date.today().isoformat()
    rows = load(path)
    h = norm_host(host)
    r = rows.get(h) or {"host": h, "status": status, "product": "", "first_seen": today, "last_seen": today,
                        "reason": "", "source": ""}
    if status != "researched":                  # a user decision always wins; "researched" never overwrites one
        r["status"] = status
    r["last_seen"] = today
    if product and product not in (r["product"] or "").split("; "):
        r["product"] = "; ".join(x for x in [r["product"], product] if x)[:200]
    if reason:
        r["reason"] = reason
    if source and not r["source"]:
        r["source"] = source
    rows[h] = r
    save(path, rows)
    return r


def mark_many(path: str, hosts, source: str = "", product_of=None, today: str = ""):
    """After a result is shown: every host in it becomes 'researched' (decisions kept). One write."""
    today = today or date.today().isoformat()
    rows = load(path)
    for host in hosts:
        h = norm_host(host)
        if not h:
            continue
        r = rows.get(h) or {"host": h, "status": "researched", "product": "", "first_seen": today, "last_seen": today,
                            "reason": "", "source": source}
        r["last_seen"] = today
        prod = (product_of or {}).get(host) or ""
        if prod and prod not in (r["product"] or "").split("; "):
            r["product"] = "; ".join(x for x in [r["product"], prod] if x)[:200]
        rows[h] = r
    if path:
        save(path, rows)


def label(entry: dict | None) -> str:
    """Discovery label for a host: NEW when the log never saw it."""
    if not entry:
        return "NEW"
    why = f": {entry['reason']}" if entry.get("reason") else ""
    return f"SEEN {entry.get('first_seen', '?')} · {entry.get('status', 'researched')}{why}"


def self_test():
    import tempfile
    d = tempfile.mkdtemp()
    try:
        p = os.path.join(d, LOG)
        assert label(load(p).get("a.com")) == "NEW"
        mark_many(p, ["https://www.a.com/x", "b.org"], source="platform-finder", today="2026-12-01")
        assert load(p)["a.com"]["status"] == "researched"
        mark(p, "a.com", "parked", reason="no dofollow", today="2026-12-02")
        mark_many(p, ["a.com"], today="2026-12-08")                 # shown again: the decision stays
        e = load(p)["a.com"]
        assert e["status"] == "parked" and e["first_seen"] == "2026-12-01" and e["last_seen"] == "2026-12-08"
        assert label(e) == "SEEN 2026-12-01 · parked: no dofollow"
        mark(p, "b.org", "rejected", reason="spam")
        assert load(p)["b.org"]["status"] == "rejected"
        main(["seen", "b.org", "c.net", "--log", p, "--source", "top10"])     # №131 Top-10 marks, decisions kept
        rows = load(p)
        assert rows["b.org"]["status"] == "rejected" and rows["c.net"]["status"] == "researched"
        assert rows["c.net"]["source"] == "top10"
        print("self-test ok")
    finally:
        import shutil
        shutil.rmtree(d, ignore_errors=True)
    return 0


def main(argv=None):
    if "--self-test" in (argv or sys.argv[1:]):
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["list", "park", "reject", "use", "check", "seen"])
    ap.add_argument("hosts", nargs="*")
    ap.add_argument("--log", default="")
    ap.add_argument("--base", default="", help="the journal CSV: the log sits next to it")
    ap.add_argument("--reason", default="")
    ap.add_argument("--product", default="")
    ap.add_argument("--status", default="")
    ap.add_argument("--source", default="")
    a = ap.parse_args(argv)
    path = a.log or path_for(a.base)
    if a.cmd == "list":
        rows = [r for r in load(path).values() if not a.status or r["status"] == a.status]
        if not rows:
            print("Research log is empty." if not a.status else f"Nothing {a.status}.")
        for r in sorted(rows, key=lambda r: (r["status"], r["host"])):
            print(f"{r['host']}\t{r['status']}\t{r['first_seen']}→{r['last_seen']}\t{r['product']}\t{r['reason']}")
        return 0
    if not a.hosts:
        ap.error("HOST is required")
    if a.cmd == "check":
        log = load(path)
        for h in a.hosts:
            print(f"{norm_host(h)}\t{label(log.get(norm_host(h)))}")
        return 0
    if a.cmd == "seen":
        mark_many(path, a.hosts, source=a.source or "shown")
        log = load(path)
        for h in a.hosts:
            print(f"{norm_host(h)}\t{label(log.get(norm_host(h)))}")
        return 0
    st = {"park": "parked", "reject": "rejected", "use": "used"}[a.cmd]
    for h in a.hosts:
        r = mark(path, h, st, product=a.product, reason=a.reason, source="user")
        print(f"{r['host']}: {r['status']}" + (f" ({r['reason']})" if r["reason"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())

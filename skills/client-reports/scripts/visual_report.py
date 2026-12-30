#!/usr/bin/env python3
"""PARASITER — the visual page of any report (№148): one JSON spec in, a branded page and a PDF out.

Usage: python3 visual_report.py spec.json [--out name] [--no-pdf] [--share]     |  --self-test

Writes <out>.html (dark blue PARASITER look: charts, tables with search; only web fonts load from outside) and
<out>.pdf (A4, same look) when Playwright, WeasyPrint or Chrome is available. The page gets its "Download PDF" button only
when the PDF was made: publish both files together, the page as index.html and the PDF under its own name.
--share: the version to show to others. Table rows with "private": true are left out of the page and the PDF; the script
stops if a chart, tile or text still names one of the texts in "private_words".

Spec (all keys optional except title). Text in the user's working language. Numbers are plain numbers, unknown = null:
{
  "title": "Journal", "headline": "24 of 36 pages are live, the check is overdue",   # the finding, else the title is shown
  "subtitle": "One line under it", "report": "Journal", "date": "2026-12-29", "period": "December 2026",
  "client": "...", "prepared_by": "...", "lang": "en",                                # en ru uk es pt: labels of the page
  "kpis":   [{"label": "Live", "value": "24", "note": "last check 12-28", "tone": "live"}],
  "ring":   {"center": "24", "note": "live of 36", "segments": [{"label": "Live", "value": 24, "tone": "live"}, ...]},
  "charts": [{"type": "bars",  "title": "...", "labels": ["Jan", ...], "series": [{"name": "A", "values": [..]}], "unit": "$", "note": "..."},
             {"type": "line",  same keys as bars},
             {"type": "hbars", "title": "...", "labels": [...], "values": [...], "tones": ["live", ...], "unit": ""},
             {"type": "stack", "title": "...", "labels": [...], "rows": [[{"value": 3, "tone": "live"}, {"value": 1, "tone": "bad"}], ...]}],
  "gaps":   {"title": "What is missing", "items": [{"value": "Sales", "text": "No export yet, so earnings are unknown."}]},
  "tables": [{"title": "...", "columns": ["Page", "Platform", "Status"], "search": true, "filters": [1, 2], "note": "...",
              "rows": [[{"text": "Post", "url": "https://..."}, "medium", {"text": "live", "tone": "live", "note": "indexed"}],
                       {"private": true, "cells": [...]}]}],
  "sections": [{"title": "What worked", "items": ["...", "..."]}],
  "footnote": "Where the numbers come from.",
  "private_words": ["name of a private platform"],
  "logo_text": "Northwind Digital", "accent": "#0E8F6E"                               # an agency's own report (№123): its name and colour, PARASITER is not named anywhere
}
Tones: live (blue) · good (cyan) · warn (gold) · bad (red) · none (grey, not checked / unknown).
Everything is escaped; links only to http(s). A null is shown as "unknown", never as zero.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

E = html.escape
TONES = {"live": "var(--blue)", "good": "var(--good)", "warn": "var(--gold)", "bad": "var(--red)", "none": "var(--non)"}
SERIES = ["#3D74FF", "#2FD3E0", "#FFC44D", "#A78BFA", "#FF7A85", "#8FB0FF", "#5FE3B0", "#93A0B3"]
T = {
    "en": dict(pdf="Download PDF", done="Saved", fail="Not saved, press again", find="Search", all="All", shown="Shown", of="of", unk="unknown", by="Prepared by"),
    "ru": dict(pdf="Скачать PDF", done="Сохранено", fail="Не сохранилось, нажмите ещё раз", find="Поиск", all="Все", shown="Показано", of="из", unk="неизвестно", by="Подготовил"),
    "uk": dict(pdf="Завантажити PDF", done="Збережено", fail="Не збереглося, натисніть ще раз", find="Пошук", all="Усі", shown="Показано", of="з", unk="невідомо", by="Підготував"),
    "es": dict(pdf="Descargar PDF", done="Guardado", fail="No se guardó, pulsa otra vez", find="Buscar", all="Todos", shown="Se muestran", of="de", unk="desconocido", by="Preparado por"),
    "pt": dict(pdf="Baixar PDF", done="Salvo", fail="Não salvou, toque de novo", find="Buscar", all="Todos", shown="Mostrando", of="de", unk="desconhecido", by="Preparado por"),
}
t = T["en"]


def tone(x):
    return TONES.get(x or "live", TONES["none"])


def fill(x):
    return "linear-gradient(90deg,#3D74FF,#2FD3E0)" if (x or "live") == "live" else tone(x)


def fmt(v, unit=""):
    if v is None:
        return t["unk"]
    s = f"{v:,.0f}" if abs(v) >= 100 or float(v).is_integer() else f"{v:,.2f}"
    return unit + s if unit in ("$", "€", "£") else f"{s} {unit}".strip()


def nice_max(m):
    if m <= 0:
        return 1
    mag = 10 ** (len(str(int(m))) - 1)
    return next((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= m), 10 * mag)


def legend(series):
    if len(series) < 2:
        return ""
    return '<div class="legend">' + "".join(f'<span><i style="background:{SERIES[i % 8]}"></i>{E(str(s["name"]))}</span>' for i, s in enumerate(series)) + "</div>"


def axes(c, W, H, L, B, top, vmax, unit):
    ph = H - B - top
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{E(str(c["title"]))}"><defs><linearGradient id="gv" x1="0" y1="1" x2="0" y2="0">'
           '<stop stop-color="#1B3FA8"/><stop offset=".6" stop-color="#3D74FF"/><stop offset="1" stop-color="#2FD3E0"/></linearGradient></defs>']
    n = next((k for k in (4, 5, 2, 3) if vmax % k == 0), 1) if float(vmax).is_integer() else 4      # whole numbers on the axis
    for k in range(n + 1):
        y = top + ph - ph * k / n
        out.append(f'<line x1="{L}" x2="{W - 8}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/><text x="{L - 8}" y="{y + 4:.1f}" class="ax" text-anchor="end">{E(fmt(vmax * k / n, unit))}</text>')
    return out


def x_labels(labels, xs, H, edge=False):
    every = max(1, -(-len(labels) // 8))                   # at most 8 labels, so they never overlap
    return "".join(f'<text x="{x:.1f}" y="{H - 8}" class="ax" text-anchor="{"end" if edge and i and i == len(labels) - 1 else "middle"}">{E(str(lab))}</text>' for i, (lab, x) in enumerate(zip(labels, xs)) if i % every == 0)


def bars(c):
    labels, series, unit = c["labels"], c["series"], c.get("unit", "")
    W, H, L, B, top = 520, 270, 56, 30, 24
    vmax = nice_max(max([v for s in series for v in s["values"] if v is not None] or [0]))
    ph, gw, n = H - B - top, (W - L - 8) / max(1, len(labels)), max(1, len(series))
    bw = max(3, min(64 if n == 1 else 26, (gw - 10) / n - 2))
    out = axes(c, W, H, L, B, top, vmax, unit)
    for gi, lab in enumerate(labels):
        x0 = L + gi * gw + (gw - n * (bw + 2) + 2) / 2
        for si, s in enumerate(series):
            v = s["values"][gi]
            h = ph * (v or 0) / vmax
            x, y = x0 + si * (bw + 2), top + ph - h
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(h, 0):.1f}" rx="{min(5, bw / 2, h / 2 if h > 0 else 0):.1f}" fill="{"url(#gv)" if n == 1 else SERIES[si % 8]}">'
                       f'<title>{E(str(s["name"]))} · {E(str(lab))}: {E(fmt(v, s.get("unit", unit)))}</title></rect>')
            if n == 1 and len(labels) <= 14:
                out.append(f'<text x="{x + bw / 2:.1f}" y="{y - 7:.1f}" class="val" text-anchor="middle">{E("?" if v is None else fmt(v, unit))}</text>')
    return legend(series) + "".join(out) + x_labels(labels, [L + (i + .5) * gw for i in range(len(labels))], H) + "</svg>"


def line(c):
    labels, series, unit = c["labels"], c["series"], c.get("unit", "")
    W, H, L, B, top = 520, 270, 56, 30, 18
    vmax = nice_max(max([v for s in series for v in s["values"] if v is not None] or [0]))
    ph, step = H - B - top, (W - L - 24) / max(1, len(labels) - 1)
    out = axes(c, W, H, L, B, top, vmax, unit)
    for si, s in enumerate(series):
        col, runs = SERIES[si % 8], [[]]
        for i, v in enumerate(s["values"]):                # an unknown value breaks the line, it is not a zero
            if v is None:
                runs.append([])
            else:
                runs[-1].append((L + 8 + i * step, top + ph - ph * v / vmax, v, labels[i]))
        for run in runs:
            if len(run) > 1:
                out.append(f'<polyline points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in run)}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
            out += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{col}" class="pt"><title>{E(str(s["name"]))} · {E(str(lab))}: {E(fmt(v, unit))}</title></circle>' for x, y, v, lab in run]
    return legend(series) + "".join(out) + x_labels(labels, [L + 8 + i * step for i in range(len(labels))], H, True) + "</svg>"


def rows_chart(c):
    unit = c.get("unit", "")
    rows = c.get("rows") or [[{"value": v, "tone": (c.get("tones") or [])[i] if i < len(c.get("tones") or []) else "live"}] for i, v in enumerate(c["values"])]
    sums = [sum(p["value"] or 0 for p in r) if any(p["value"] is not None for p in r) else None for r in rows]
    vmax = max([s for s in sums if s] or [1])
    return '<div class="hbars">' + "".join(
        f'<div class="hb"><span>{E(str(lab))}</span><span class="ht">' + "".join(f'<i style="width:{100 * (p["value"] or 0) / vmax:.1f}%;background:{fill(p.get("tone"))}" title="{E(str(p.get("label") or ""))}"></i>' for p in r if p["value"])
        + f"</span><b>{E(fmt(s, unit))}</b></div>" for lab, r, s in zip(c["labels"], rows, sums)) + "</div>"


def chart(c):
    kind = c.get("type", "bars")
    body = {"bars": bars, "line": line, "hbars": rows_chart, "stack": rows_chart}[kind](c)
    note = f'<p class="s">{E(str(c["note"]))}</p>' if c.get("note") else ""
    return f'<figure class="hud"><h2>{E(str(c["title"]))}</h2>{note}{body}</figure>'


def ring(r):
    segs = [s for s in r.get("segments", []) if s.get("value")]
    total, c, o, arcs = sum(s["value"] for s in segs) or 1, 2 * 3.14159265 * 84, 0.0, []
    for s in segs:
        ln = c * s["value"] / total
        gap = 3 if len(segs) > 1 and ln > 6 else 0
        col = "url(#lg)" if s.get("tone", "live") == "live" else tone(s.get("tone"))
        arcs.append(f'<circle cx="100" cy="100" r="84" fill="none" stroke-width="22" style="stroke:{col}" stroke-dasharray="{ln - gap:.2f} {c - ln + gap:.2f}" stroke-dashoffset="{-o:.2f}" transform="rotate(-90 100 100)"/>')
        o += ln
    keys = "".join(f'<span><i style="background:{tone(s.get("tone"))}"></i>{E(str(s["label"]))} <b>{E(fmt(s["value"]))}</b></span>' for s in segs)
    return ('<div class="ringbox"><div class="ring"><svg viewBox="0 0 200 200" role="img" aria-label="' + E(str(r.get("center", "")) + " " + str(r.get("note", ""))) + '"><defs><linearGradient id="lg" x1="0" y1="1" x2="1" y2="0">'
            '<stop stop-color="#2FD3E0"/><stop offset="1" stop-color="#3D74FF"/></linearGradient></defs>' + "".join(arcs)
            + f'</svg><div><b>{E(str(r.get("center", "")))}</b><span class="s">{E(str(r.get("note", "")))}</span></div></div><div class="legend">{keys}</div></div>')


LINK = re.compile(r'^<a\s+[^>]*?href="([^"]+)"[^>]*>(.*?)</a>$', re.S)


def cell(v):
    """(html, plain text) of a cell. A link is rebuilt from its address, never passed through."""
    if isinstance(v, str) and (m := LINK.match(v.strip())):
        v = {"text": html.unescape(re.sub(r"<[^>]+>", "", m[2])), "url": html.unescape(m[1])}
    if not isinstance(v, dict):
        v = {"text": t["unk"] if v is None else v}
    text = str(t["unk"] if v.get("text") is None else v["text"])
    out = E(text)
    if re.match(r"https?://", str(v.get("url") or ""), re.I):
        out = f'<a href="{E(str(v["url"]))}" target="_blank" rel="noopener">{out}</a>'
    if v.get("tone"):
        out = f'<i class="dot" style="background:{tone(v["tone"])}"></i>{out}'
    if v.get("note"):
        out += f'<small>{E(str(v["note"]))}</small>'
    return out, text


def table(tb, i):
    rows = [[cell(v) for v in (r["cells"] if isinstance(r, dict) else r)] for r in tb["rows"]]
    tools = ""
    if tb.get("search"):
        tools = f'<div class="f"><input type="search" id="q{i}" placeholder="{t["find"]}" aria-label="{t["find"]}">'
        for c in tb.get("filters", []):
            opts = "".join(f"<option>{E(x)}</option>" for x in sorted({r[c][1] for r in rows if r[c][1]}, key=str.lower))
            tools += f'<select id="q{i}c{c}" data-c="{c}" aria-label="{E(str(tb["columns"][c]))}"><option value="">{E(str(tb["columns"][c]))}: {t["all"].lower()}</option>{opts}</select>'
        tools += f'</div><p class="s n" role="status"></p>'
    body = "".join("<tr>" + "".join(f'<td data-l="{E(str(tb["columns"][k]))}" data-t="{E(x[1])}">{x[0]}</td>' for k, x in enumerate(r)) + "</tr>" for r in rows)
    note = f'<p class="s">{E(str(tb["note"]))}</p>' if tb.get("note") else ""
    return (f'<section class="hud tbl{" long" if len(rows) > 14 else ""}"><h2>{E(str(tb["title"]))}</h2>{note}{tools}<table><thead><tr>'
            + "".join(f"<th>{E(str(c))}</th>" for c in tb["columns"]) + f"</tr></thead><tbody>{body}</tbody></table></section>")


CSS = """
:root{color-scheme:dark;--bg:#07090D;--pan:#0D121A;--line:#1C2533;--ink:#E8EDF4;--sub:#93A0B3;--blue:#3D74FF;--cyan:#2FD3E0;--gold:#FFC44D;--red:#FF4D5E;--non:#445063;--good:#2fd3e0}
*{box-sizing:border-box;min-width:0}
body{margin:0;min-height:100vh;color:var(--ink);font:16px/1.5 Geist,system-ui,"Segoe UI",sans-serif;overflow-x:clip;background:radial-gradient(900px 600px at 82% 40px,rgba(61,116,255,.30),transparent 65%),radial-gradient(800px 700px at 0 900px,rgba(47,211,224,.13),transparent 65%),radial-gradient(rgba(127,139,156,.17) 1.1px,transparent 1.3px) 0 0/26px 26px,var(--bg)}
main{max-width:1180px;margin:auto;padding:26px max(16px,3vw) 60px}
header{display:flex;gap:10px 18px;flex-wrap:wrap;align-items:center;margin-bottom:26px}.brand{font:500 16px "Geist Mono",ui-monospace,monospace;color:var(--cyan);margin-right:auto}
h1{font-size:clamp(30px,5vw,48px);line-height:1.06;letter-spacing:-.03em;margin:0;font-weight:650;text-wrap:balance;overflow-wrap:break-word}h2{font-size:22px;letter-spacing:-.01em;margin:0 0 6px;line-height:1.25}p{margin:0}.s{color:var(--sub);font-size:14px}
a{color:#8FB0FF;text-decoration-color:#3D74FF88;text-underline-offset:3px;overflow-wrap:anywhere}:focus-visible{outline:2px solid var(--cyan);outline-offset:2px}
.dl{background:linear-gradient(90deg,#2B5FF0,#1F57E6);color:#fff;text-decoration:none;border-radius:10px;min-height:44px;padding:0 18px;display:inline-flex;align-items:center;font-size:15px;font-weight:600;box-shadow:0 0 26px -4px #3D74FF}
.hero{display:grid;gap:34px;align-items:center}.hero.r{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}.hero .sub{color:var(--sub);margin-top:14px;max-width:62ch}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:18px 22px;margin-top:26px}.kpis b{display:block;font-size:36px;line-height:1.05;letter-spacing:-.03em;overflow-wrap:anywhere}.kpis small{display:block;color:var(--sub);font-size:13px}
.dot,.kpis i,.legend i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px}
.ring{position:relative;max-width:310px;margin:auto}.ring svg{display:block;width:100%;overflow:visible;filter:drop-shadow(0 0 22px #3D74FF88)}.ring div{position:absolute;inset:0;display:grid;place-content:center;text-align:center}.ring b{font-size:60px;line-height:1;letter-spacing:-.04em}
.legend{display:flex;gap:6px 18px;flex-wrap:wrap;font-size:14px;color:var(--sub);margin:12px 0 4px}.ringbox .legend{justify-content:center;margin-top:18px}.legend b{color:var(--ink)}
.hud{position:relative;background:rgba(13,18,26,.9);border:1px solid var(--line);border-radius:18px;padding:24px;margin:26px 0 0;box-shadow:0 30px 80px -40px #3D74FF66}
.hud::before,.hud::after{content:"";position:absolute;width:18px;height:18px;border:2px solid var(--cyan);pointer-events:none}.hud::before{left:-5px;top:-5px;border-right:0;border-bottom:0}.hud::after{right:-5px;bottom:-5px;border-left:0;border-top:0}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:26px}.two>.odd{grid-column:1/-1}
figure svg{width:100%;height:auto;display:block;margin-top:14px}.grid{stroke:var(--line)}.ax{font-size:13px;fill:var(--sub)}.val{font-size:15px;font-weight:600;fill:var(--ink)}.pt{stroke:var(--pan);stroke-width:2}
.hb{display:grid;grid-template-columns:minmax(90px,34%) 1fr auto;gap:12px;align-items:center;margin-top:10px;font-size:15px}.hb span:first-child{overflow-wrap:anywhere}.ht{display:flex;gap:2px;height:16px}.ht i{border-radius:4px}.hb b{min-width:28px;text-align:right}
.gaps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:22px;margin-top:10px}.gaps b{display:block;font-size:32px;line-height:1.15;letter-spacing:-.03em;color:var(--gold)}
ul{margin:8px 0 0;padding-left:20px}li{margin:7px 0}li::marker{color:var(--cyan)}
.f{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 8px}input,select{font:inherit;color:inherit;background:var(--bg);border:1px solid var(--line);border-radius:10px;min-height:44px;padding:0 12px;max-width:100%}input{flex:1 1 200px}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:8px}th{text-align:left;color:var(--sub);font-weight:500;font-size:14px}td,th{padding:10px 12px 10px 0;border-bottom:1px solid var(--line);vertical-align:top;overflow-wrap:break-word}td small{display:block;color:var(--sub);font-size:13px}
.foot{margin-top:26px}
@media (max-width:760px){.two,.hero.r{grid-template-columns:minmax(0,1fr)}thead{display:none}tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 14px;padding:10px 0;border-bottom:1px solid var(--line)}td{display:block;border:0;padding:2px 0}td:first-child{grid-column:1/-1}td:not(:first-child)::before{content:attr(data-l) ": ";color:var(--sub)}td small{display:inline;margin-left:8px}}
@media (prefers-reduced-motion:no-preference){.ht i{transform-origin:left;animation:w .8s cubic-bezier(.2,.8,.2,1)}@keyframes w{from{transform:scaleX(0)}}}
@page{size:A4;margin:9mm 0;background:#07090D}
@media print{html{background:#07090D}body{min-height:0}*{animation:none!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}body{zoom:.68}main{padding-top:0;padding-bottom:0}.dl,.f,.n{display:none!important}.hero.r,.two{grid-template-columns:repeat(2,minmax(0,1fr))}.ring svg{filter:none}.hud{box-shadow:none;break-inside:avoid;margin-top:20px;padding:20px 24px}.hud.long{break-inside:auto;border:0;background:none;padding:0 6px}.hud.long::before,.hud.long::after{display:none}thead{display:table-header-group}tr{display:table-row;break-inside:avoid}td{display:table-cell;padding:6px 12px 6px 0;font-size:14px;border-bottom:1px solid var(--line)}td::before{display:none!important}td small{display:inline;margin-left:8px}}
"""

# In a Claude artifact a plain download link does nothing: the "downloads" capability saves the file. As a local file the link works.
JS = """
for(const s of document.querySelectorAll('.tbl')){const f=s.querySelector('.f');if(!f)continue;const q=f.querySelector('input'),rs=[...s.querySelectorAll('tbody tr')],n=s.querySelector('.n');
const go=()=>{let k=0;const w=q.value.toLowerCase();for(const r of rs){const ok=(!w||r.textContent.toLowerCase().includes(w))&&[...f.querySelectorAll('select')].every(x=>!x.value||r.cells[+x.dataset.c].dataset.t===x.value);r.hidden=!ok;r.style.display=ok?'':'none';k+=ok}n.textContent=`${L.shown} ${k} ${L.of} ${rs.length}`};f.addEventListener('input',go);go()}
const b=document.querySelector('a.dl');if(b&&window.claude?.use){let d;claude.use('downloads').then(x=>{d=x;if(!x)b.hidden=true}).catch(()=>{});
b.addEventListener('click',async e=>{e.preventDefault();const old=b.textContent;try{d??=await claude.use('downloads');const r=await fetch(b.getAttribute('href'));if(!d||!r.ok)throw 0;await d.save({filename:b.getAttribute('href'),data:await r.blob()});b.textContent=L.done}catch{b.textContent=L.fail}setTimeout(()=>b.textContent=old,3000)})}
"""


def mix(c, to, k):
    return tuple(round(a + (b - a) * k) for a, b in zip(c, to))


def light(c):
    f = [(x / 255 / 12.92 if x / 255 <= .03928 else ((x / 255 + .055) / 1.055) ** 2.4) for x in c]
    return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]


def rebrand(page, accent):
    """The agency's colour instead of the PARASITER blue. Status colours (good, warning, problem) stay, so they keep their meaning."""
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", str(accent or "").strip())
    if not m:
        return page
    c = tuple(int(m[1][i:i + 2], 16) for i in (0, 2, 4))
    for _ in range(12):                                    # readable on the dark page (contrast 4.5 and more)
        if (light(c) + .05) / (light((7, 9, 13)) + .05) >= 4.5:
            break
        c = mix(c, (255, 255, 255), .15)
    hx = lambda x: "#%02x%02x%02x" % x
    white, black = (255, 255, 255), (0, 0, 0)
    on = "#fff" if 1.05 / (light(c) + .05) >= 4.5 else "#07090d"
    page = page.replace("linear-gradient(90deg,#2B5FF0,#1F57E6);color:#fff", f"{hx(c)};color:{on}")
    for old, new in (("#3D74FF", hx(c)), ("#2FD3E0", hx(mix(c, white, .4))), ("#8FB0FF", hx(mix(c, white, .55))), ("#1B3FA8", hx(mix(c, black, .5))),
                     ("rgba(61,116,255", "rgba(%d,%d,%d" % c), ("rgba(47,211,224", "rgba(%d,%d,%d" % mix(c, white, .4))):
        page = page.replace(old, new)
    return page


def shared(spec):
    """The version for other people: private rows leave the page, and nothing else may still name what they hide."""
    spec = json.loads(json.dumps(spec))
    for tb in spec.get("tables", []):
        tb["rows"] = [r for r in tb["rows"] if not (isinstance(r, dict) and r.get("private"))]
    words = [w.lower() for w in spec.pop("private_words", []) if w.strip()]
    left = json.dumps(spec, ensure_ascii=False).lower()
    found = [w for w in words if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", left)]
    if found:
        sys.exit("Not shared: the report still names private platforms in its charts, tiles or text: " + ", ".join(found) + ". Build it without them.")
    return spec


def render(spec, pdf=""):
    global t
    lang = spec.get("lang", "en")[:2]
    t = T.get(lang, T["en"])
    head = spec.get("headline") or spec["title"]
    meta = " · ".join(E(str(spec[k])) if k != "prepared_by" else f'{t["by"]}: {E(str(spec[k]))}' for k in ("client", "period", "date", "prepared_by") if spec.get(k))
    kp = "".join(f'<div><b>{E(str(t["unk"] if k.get("value") is None else k["value"]))}</b><span class="s">' + (f'<i style="background:{tone(k["tone"])}"></i>' if k.get("tone") else "")
                 + f'{E(str(k["label"]))}</span>' + (f'<small>{E(str(k["note"]))}</small>' if k.get("note") else "") + "</div>" for k in spec.get("kpis", []))
    rg = ring(spec["ring"]) if spec.get("ring") else ""
    cards = [chart(c) for c in spec.get("charts", [])] + [f'<section class="hud"><h2>{E(str(s["title"]))}</h2><ul>' + "".join(f"<li>{E(str(i))}</li>" for i in s.get("items", [])) + "</ul></section>" for s in spec.get("sections", [])]
    if len(cards) % 2:
        cards[-1] = cards[-1].replace('class="hud', 'class="odd hud', 1)
    g = spec.get("gaps") or {}
    gaps = (f'<section class="hud"><h2>{E(str(g["title"]))}</h2><div class="gaps">' + "".join(f'<p><b>{E(str(i["value"]))}</b>{E(str(i["text"]))}</p>' for i in g["items"]) + "</div></section>") if g.get("items") else ""
    brand = E(str(spec["logo_text"])) if spec.get("logo_text") else "PARASITER" + (" / " + E(str(spec["report"])) if spec.get("report") else "")
    about = "Client report: key figures, charts and tables, with a PDF." if spec.get("logo_text") else (
        "PARASITER visual report: key figures, charts and tables of a parasite SEO report, with search and a PDF. Dark dashboard with blue and cyan charts.")
    page = ('<!DOCTYPE html>\n<html lang="' + E(lang) + '"><head><meta charset="utf-8"><title>' + E(str(spec["title"])) + '</title>'
            f'<meta name="claude:search" content="{about}">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&amp;family=Geist+Mono:wght@500&amp;display=swap">'
            f"<style>{CSS}</style></head><body><main><header><span class=\"brand\">{brand}</span><span class=\"s\">{meta}</span>"
            + (f'<a class="dl" href="{E(pdf)}" download>{t["pdf"]}</a>' if pdf else "")
            + f'</header><div class="hero{" r" if rg else ""}"><div><h1>{E(str(head))}</h1>' + (f'<p class="sub">{E(str(spec["subtitle"]))}</p>' if spec.get("subtitle") else "")
            + (f'<div class="kpis">{kp}</div>' if kp else "") + f"</div>{rg}</div>" + (f'<div class="two">{"".join(cards)}</div>' if cards else "") + gaps
            + "".join(table(x, i) for i, x in enumerate(spec.get("tables", []))) + (f'<p class="s foot">{E(str(spec["footnote"]))}</p>' if spec.get("footnote") else "")
            + "</main><script>{const L=" + json.dumps(t, ensure_ascii=False).replace("<", "\\u003c") + ";" + JS + "}</script></body></html>\n")
    return rebrand(page, spec.get("accent"))


def to_pdf(html_path, pdf_path):
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1160, "height": 1600})
            pg.goto(html_path.resolve().as_uri())
            pg.emulate_media(media="print")
            pg.wait_for_timeout(400)
            pg.pdf(path=str(pdf_path), print_background=True, prefer_css_page_size=True)
            b.close()
        return "playwright"
    except Exception:
        pass
    for exe in ("chromium", "chromium-browser", "google-chrome", "chrome", "msedge", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"):
        path = shutil.which(exe) or (exe if Path(exe).is_file() else "")
        if path:
            try:
                r = subprocess.run([path, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path.resolve()}", html_path.resolve().as_uri()], capture_output=True, timeout=120)
            except (OSError, subprocess.TimeoutExpired):
                continue
            if r.returncode == 0 and pdf_path.exists():
                return "Chrome"
    try:
        from weasyprint import HTML
        HTML(filename=str(html_path)).write_pdf(str(pdf_path))
        return "weasyprint"
    except Exception:
        return ""


def build(spec, out, pdf=True, share=False):
    """Write <out>.html (and <out>.pdf); returns the lines to print."""
    spec = shared(spec) if share else {k: v for k, v in spec.items() if k != "private_words"}
    out = Path(out)
    page, doc, how = out.with_name(out.name + ".html"), out.with_name(re.sub(r"[^\w.-]+", "-", out.name) + ".pdf"), ""
    page.write_text(render(spec), encoding="utf-8")
    doc.unlink(missing_ok=True)                            # never leave last month's PDF beside a new page
    if pdf:
        how = to_pdf(page, doc)
        if how:
            page.write_text(render(spec, doc.name), encoding="utf-8")
    return [f"Page: {page}", f"PDF: {doc} (via {how})" if how else "PDF: not created" + (" (no Playwright, Chrome or WeasyPrint here): open the page in a browser and print it to PDF" if pdf else "")]


def self_test():
    import tempfile
    sp = {"title": "Demo", "lang": "ru", "headline": "2 of 3 <b>live</b>", "private_words": ["Hidden Forum"], "kpis": [{"label": "Sales", "value": None}],
          "ring": {"center": "2", "note": "of 3", "segments": [{"label": "Live", "value": 2}, {"label": "Bad", "value": 1, "tone": "bad"}]},
          "charts": [{"title": "M", "labels": ["a", "b"], "series": [{"name": "x", "values": [3, None]}]}, {"type": "line", "title": "L", "labels": ["a", "b", "c"], "series": [{"name": "x", "values": [1, None, 2]}]},
                     {"type": "hbars", "title": "H", "labels": ["a", "b"], "values": [2, None]}, {"type": "stack", "title": "S", "labels": ["a"], "rows": [[{"value": 1}, {"value": 2, "tone": "bad"}]]},
                     {"type": "bars", "title": "E", "labels": [], "series": []}],
          "gaps": {"title": "G", "items": [{"value": "?", "text": "t"}]},
          "tables": [{"title": "T", "columns": ["Page", "Platform"], "search": True, "filters": [1],
                      "rows": [['<a href="https://a.example/x?a=1&amp;b=2" onclick="x()">A &amp; B</a>', "one"], [{"text": "js", "url": "javascript:alert(1)"}, None],
                               {"private": True, "cells": ["Secret post", "Hidden Forum"]}, ["<a href='x'><script>bad</script>", "two"]]}]}
    h = render(sp, "d.pdf")
    assert "&lt;b&gt;live" in h and "onclick" not in h and "javascript:alert" not in h and "<script>bad" not in h
    assert 'href="https://a.example/x?a=1&amp;b=2"' in h and ">A &amp; B</a>" in h
    assert "неизвестно" in h and h.count("<polyline") == 0, "an unknown value is said, and never drawn as zero"
    assert "Hidden Forum" in h and 'href="d.pdf"' in h and 'class="dl"' not in render(sp)
    s = render(shared(sp))
    assert "Hidden Forum" not in s and "Secret post" not in s
    sp["charts"][2]["labels"][0] = "hidden forum"
    try:
        shared(sp)
    except SystemExit:
        pass
    else:
        raise AssertionError("a chart that names a private platform must stop the shared version")
    ag = render({**sp, "charts": [], "tables": [], "logo_text": "Northwind", "accent": "#0b3d2e"})
    assert "PARASITER" not in ag and "Northwind" in ag and "#3D74FF" not in ag and "#2fd3e0" in ag and "#0b3d2e" not in ag, "own name, own colour, made readable"
    assert "PARASITER" in render(sp) and render({**sp, "accent": "red;}"}) == render(sp)
    td = Path(tempfile.mkdtemp())
    (td / "r.pdf").write_text("old")
    assert "not created" in build(sp, td / "r", pdf=False)[1] and not (td / "r.pdf").exists()
    assert "Hidden Forum" not in json.dumps(json.loads(json.dumps(shared({**sp, "charts": []}))))
    print("visual_report self-test: OK")


def main():
    args = sys.argv[1:]
    if "--self-test" in args:
        return self_test()
    if not args or args[0] in ("-h", "--help"):
        return print(__doc__)
    spec = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    out = args[args.index("--out") + 1] if "--out" in args else str(Path(args[0]).with_suffix(""))
    print("\n".join(build(spec, re.sub(r"\.(html|pdf)$", "", out), "--no-pdf" not in args, "--share" in args)))


if __name__ == "__main__":
    main()

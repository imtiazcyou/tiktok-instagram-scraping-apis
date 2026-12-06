#!/usr/bin/env python3
"""Regenerate catalog/README.md and docs/actors.json from data/*.json.

Usage:  python3 scripts/build_catalog.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data/actors.json").read_text())
cfg = json.loads((ROOT / "data/sections.json").read_text())
actors = data["actors"]
by_id = {a["id"]: a for a in actors}
PLAT = {"tiktok": "TikTok", "instagram": "Instagram", "multi": "Multi"}


def fmt_users(n):
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def stars(r, n):
    return f"⭐ {r:.1f} ({n})" if r else "new"


def anchor(s):
    return s["id"].replace("_", "-")


lines = []
w = lines.append
w("<div align=\"center\">\n")
w("# 🗂️ Actor Catalog\n")
w(f"**{len(actors)} hand-picked TikTok & Instagram scrapers, grouped by the job you need done.**\n")
w(f"Every link below was checked live (HTTP 200) on **{data['meta']['generated']}**. Stats are a snapshot from the Apify Store.\n")
w("[⬅ Back to README](../README.md) · [Playbooks](../playbooks/) · [Search it on the website](https://imtiazcyou.github.io/tiktok-instagram-scraping-apis/)\n")
w("</div>\n")
w("## Jump to a section\n")
w("| Section | Actors | What it's for |")
w("|---|---:|---|")
for s in cfg["sections"]:
    n = sum(1 for a in actors if a["section"] == s["id"])
    w(f"| {s['emoji']} [{s['title']}](#{anchor(s)}) | {n} | {s['blurb']} |")
w("")
w("## ⚡ Best picks by goal\n")
w("Not sure where to start? These are the safest first choices for each goal: popular, well-reviewed and actively used.\n")
for key, p in cfg["picks"].items():
    w(f"### {p['emoji']} {p['title']}\n")
    w(f"_{p['why']}._\n")
    w("| Actor | Platform | Why pick it |")
    w("|---|---|---|")
    for i in p["ids"]:
        a = by_id[i]
        w(f"| [{a['title']}]({a['url']}) | {PLAT[a['platform']]} | {a['summary']} |")
    w("")
w("---\n")
w("**How to read the tables:** _Users (30d)_ = people who ran the actor in the last 30 days (a good live-ness signal). _Rating_ = Apify Store review score (number of reviews). All of these use Apify's pay-per-event pricing with a free monthly credit; open the actor page for exact prices.\n")
for s in cfg["sections"]:
    rows = sorted([a for a in actors if a["section"] == s["id"]], key=lambda a: -a["users30d"])
    w(f"<a id=\"{anchor(s)}\"></a>\n")
    w(f"## {s['emoji']} {s['title']}\n")
    w(f"{s['blurb']}\n")
    w("| Actor | Platform | What it does | Users (30d) | Rating |")
    w("|---|---|---|---:|---|")
    for a in rows:
        w(f"| [**{a['title']}**]({a['url']})<br><sub>`{a['id']}`</sub> | {PLAT[a['platform']]} | {a['summary']} | {fmt_users(a['users30d'])} | {stars(a['rating'], a['reviews'])} |")
    w("\n<sub>[↑ back to top](#jump-to-a-section)</sub>\n")
w("---\n")
w("Missing a great actor? See [CONTRIBUTING.md](../CONTRIBUTING.md). Want to re-check the links yourself? Run `python3 scripts/check_links.py`.\n")
(ROOT / "catalog/README.md").write_text("\n".join(lines))
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs/actors.json").write_text(json.dumps({"meta": data["meta"], "sections": cfg["sections"], "picks": cfg["picks"], "actors": actors}, ensure_ascii=False))
print(f"catalog: {len(actors)} actors")

#!/usr/bin/env python3
"""Check every actor URL in data/actors.json still answers HTTP 200.

Usage:  python3 scripts/check_links.py      (exit code 1 if any link is dead)
"""
import json, pathlib, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
actors = json.loads((ROOT / "data/actors.json").read_text())["actors"]


def check(a):
    req = urllib.request.Request(a["url"], headers={"User-Agent": "Mozilla/5.0 (link-check)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return a["url"], r.status
    except Exception as e:  # noqa: BLE001
        return a["url"], getattr(e, "code", str(e))


with ThreadPoolExecutor(8) as ex:
    results = list(ex.map(check, actors))
bad = [(u, s) for u, s in results if s != 200]
print(f"checked {len(results)} links, {len(bad)} problem(s)")
for u, s in bad:
    print(f"  {s}  {u}")
sys.exit(1 if bad else 0)

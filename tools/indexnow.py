#!/usr/bin/env python3
"""Meldet alle URLs aus sitemap.xml per IndexNow (Bing/Copilot, ChatGPT-Suche nutzt Bing-Index, Yandex, Seznam, Naver).
Aufruf nach jedem Push: python3 tools/indexnow.py  [optional: einzelne URLs als Argumente]
Schlüsseldatei liegt im Repo-Root: a6ae834a92208bd1427057705a31cc0a.txt"""
import json, re, sys, pathlib, urllib.request
KEY = "a6ae834a92208bd1427057705a31cc0a"
HOST = "aiclicks.de"
root = pathlib.Path(__file__).resolve().parent.parent
urls = sys.argv[1:] or re.findall(r"<loc>(https://aiclicks\.de/[^<]*)</loc>", (root / "sitemap.xml").read_text())
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=20) as r:
    print(r.status, len(urls), "URLs gemeldet")

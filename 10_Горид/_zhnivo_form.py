# -*- coding: utf-8 -*-
import urllib.request
from pathlib import Path

url = "https://db.zhnivo.com/by/belarus-genealogical-databases/"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 kinship-research"})
with urllib.request.urlopen(req, timeout=60) as response:
    html = response.read().decode("utf-8", "replace")
out = Path(__file__).resolve().parent / "sources" / "zhnivo-form.html"
out.write_text(html, encoding="utf-8")
print("len", len(html))
for token in ("form", "api", "search", "prozv", "surname"):
    print(token, html.lower().count(token))

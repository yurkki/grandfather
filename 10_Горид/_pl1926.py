# -*- coding: utf-8 -*-
import re
import urllib.request
from pathlib import Path

urls = [
    "https://www.polska1926.pl/karty/17245",
    "https://www.polska1926.pl/podpisy/1172919",
]
out = Path(__file__).resolve().parent / "sources"
ua = {"User-Agent": "Mozilla/5.0 kinship-research"}
for url in urls:
    req = urllib.request.Request(url, headers=ua)
    with urllib.request.urlopen(req, timeout=60) as response:
        html = response.read().decode("utf-8", "replace")
    name = url.rstrip("/").split("/")[-1] + ".html"
    (out / ("polska1926-" + name)).write_text(html, encoding="utf-8")
    print("===", url, "len", len(html))
    for match in re.findall(r'https?://[^"\']+\.(?:jpg|jpeg|png|webp)', html, flags=re.I):
        print("IMG", match)
    for match in re.findall(r'href="([^"]*Horyd[^"]*)"', html, flags=re.I):
        print("HREF", match)
    for match in re.findall(r'href="(/podpisy/\d+)"', html):
        print("PODPIS", match)

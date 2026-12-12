# -*- coding: utf-8 -*-
import re
import urllib.request
from pathlib import Path

url = "https://geneteka.genealodzy.pl/index.php?op=gt&lang=pol&bdm=B&w=22br&rid=3164"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 kinship-research"})
with urllib.request.urlopen(req, timeout=60) as response:
    html = response.read().decode("utf-8", "replace")
    print("status", response.status, "len", len(html), "ctype", response.headers.get("content-type"))
out = Path(__file__).resolve().parent / "sources" / "geneteka-search.html"
out.write_text(html, encoding="utf-8")
for match in re.findall(r'src="([^"]+\.js[^"]*)"', html):
    print("JS", match)
print("getAct", html.find("getAct"))
print("search_lastname", html.find("search_lastname"))

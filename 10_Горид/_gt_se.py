# -*- coding: utf-8 -*-
import urllib.request
from pathlib import Path

url = "https://geneteka.genealodzy.pl/index.php?op=se&lang=pol&w=&search_surname=Horyd"
req = urllib.request.Request(
    url,
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept": "text/html",
    },
)
with urllib.request.urlopen(req, timeout=60) as response:
    html = response.read().decode("utf-8", "replace")
    print("status", response.status, "len", len(html))
out = Path(__file__).resolve().parent / "sources" / "geneteka-se.html"
out.write_text(html, encoding="utf-8")
print("Horyd count", html.count("Horyd"))
print("Goryd count", html.count("Goryd"))

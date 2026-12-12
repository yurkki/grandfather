# -*- coding: utf-8 -*-
import urllib.request
from pathlib import Path

out = Path(__file__).resolve().parent / "sources"
ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
pages = {
    "polska1926-wladyslawa.html": "https://www.polska1926.pl/podpisy/1172914",
    "polska1926-michal.html": "https://www.polska1926.pl/podpisy/1172898",
    "polska1926-olkiewicze.html": "https://www.polska1926.pl/karty/17265",
    "polska1926-wojniewicze.html": "https://www.polska1926.pl/karty/17279",
}
for name, url in pages.items():
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Referer": "https://www.polska1926.pl/"})
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            data = response.read()
        (out / name).write_bytes(data)
        print(name, response.status, len(data))
    except Exception as exc:
        print(name, type(exc).__name__, exc)

img = "https://www.polska1926.pl/uploads/volumes/060/0283.jpg"
req = urllib.request.Request(img, headers={"User-Agent": ua, "Referer": "https://www.polska1926.pl/karty/17245"})
try:
    with urllib.request.urlopen(req, timeout=60) as response:
        data = response.read()
    (out / "zienowszczyzna-1926-p283.jpg").write_bytes(data)
    print("image", response.status, len(data), response.headers.get("content-type"))
except Exception as exc:
    print("image", type(exc).__name__, exc)

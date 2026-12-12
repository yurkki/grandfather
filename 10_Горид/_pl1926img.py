# -*- coding: utf-8 -*-
import urllib.request
from pathlib import Path

out = Path(__file__).resolve().parent / "sources"
ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
files = {
    "olkiewicze-1926-p013.jpg": "https://www.polska1926.pl/uploads/volumes/061/0013.jpg",
    "wojniewicze-1926-p027.jpg": "https://www.polska1926.pl/uploads/volumes/061/0027.jpg",
}
for name, url in files.items():
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Referer": "https://www.polska1926.pl/"})
    with urllib.request.urlopen(req, timeout=60) as response:
        data = response.read()
    (out / name).write_bytes(data)
    print(name, len(data), response.headers.get("content-type"))

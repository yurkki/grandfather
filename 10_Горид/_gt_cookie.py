# -*- coding: utf-8 -*-
import json
import urllib.parse
import urllib.request

page = "https://geneteka.genealodzy.pl/index.php?op=gt&lang=pol&bdm=B&w=22br&rid=3164&search_lastname=Horyd&exac=1"
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
opener.addheaders = [("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 kinship-research")]
opener.open(page, timeout=45).read()

params = [
    ("op", "gt"),
    ("lang", "pol"),
    ("bdm", "B"),
    ("w", "22br"),
    ("rid", "3164"),
    ("search_lastname", "Horyd"),
    ("exac", "1"),
    ("draw", "2"),
    ("start", "0"),
    ("length", "25"),
    ("search[value]", ""),
    ("search[regex]", "false"),
    ("order[0][column]", "0"),
    ("order[0][dir]", "asc"),
]
for i in range(10):
    params.extend([
        ("columns[%s][data]" % i, str(i)),
        ("columns[%s][searchable]" % i, "true"),
        ("columns[%s][orderable]" % i, "true"),
        ("columns[%s][search][value]" % i, ""),
        ("columns[%s][search][regex]" % i, "false"),
    ])
url = "https://geneteka.genealodzy.pl/api/getAct.php?" + urllib.parse.urlencode(params)
req = urllib.request.Request(
    url,
    headers={"Referer": page, "X-Requested-With": "XMLHttpRequest"},
)
raw = opener.open(req, timeout=45).read().decode("utf-8", "replace")
data = json.loads(raw)
print("filtered", data.get("recordsFiltered"), "total", data.get("recordsTotal"), "n", len(data.get("data") or []))
print("parishes", str(data.get("parishes"))[:300])
for row in (data.get("data") or [])[:15]:
    print(" | ".join(str(part)[:100] for part in row[:8]))

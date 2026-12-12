# -*- coding: utf-8 -*-
import json
import urllib.parse
import urllib.request

base = "https://geneteka.genealodzy.pl/api/getAct.php"
params = [
    ("op", "gt"),
    ("lang", "pol"),
    ("bdm", "B"),
    ("w", "22br"),
    ("rid", "3164"),
    ("search_lastname", "Horyd"),
    ("exac", "1"),
    ("draw", "1"),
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
        ("columns[%s][name]" % i, ""),
        ("columns[%s][searchable]" % i, "true"),
        ("columns[%s][orderable]" % i, "true" if i < 9 else "false"),
        ("columns[%s][search][value]" % i, ""),
        ("columns[%s][search][regex]" % i, "false"),
    ])
url = base + "?" + urllib.parse.urlencode(params)
req = urllib.request.Request(
    url,
    headers={
        "User-Agent": "Mozilla/5.0 kinship-research",
        "Referer": "https://geneteka.genealodzy.pl/index.php?op=gt&lang=pol&bdm=B&w=22br&rid=3164&search_lastname=Horyd&exac=1",
        "X-Requested-With": "XMLHttpRequest",
    },
)
raw = urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "replace")
data = json.loads(raw)
print("keys", sorted(data.keys()))
print("filtered", data.get("recordsFiltered"), "total", data.get("recordsTotal"), "n", len(data.get("data") or []))
print("exec", data.get("execTime"), "sql", str(data.get("sql"))[:400])
for row in (data.get("data") or [])[:12]:
    print(" | ".join(str(part)[:90] for part in row[:8]))

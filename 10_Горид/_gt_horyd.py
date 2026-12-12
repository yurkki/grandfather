# -*- coding: utf-8 -*-
"""Targeted Geneteka lookups for surname variants of Горид. Not a parish dump."""
import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

base = "https://geneteka.genealodzy.pl/api/getAct.php"
UA = {"User-Agent": "Mozilla/5.0 kinship-research"}
out_dir = Path(__file__).resolve().parent / "sources"

SURNAMES = ["Horyd", "Goryd", "Gorid", "Horid", "Horyda", "Goryda"]
TERRITORIES = ["22br", "23lt"]


def fetch(params):
    url = base + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.loads(response.read().decode("utf-8", "replace"))


def notes_of(cell):
    if not isinstance(cell, str):
        return []
    titles = re.findall(r'title="([^"]*)"', cell)
    return [html.unescape(title).replace("\r", " ").replace("\n", " | ") for title in titles]


def pull(params):
    rows = []
    start = 0
    total = None
    while True:
        params = dict(params)
        params["start"] = start
        params["length"] = 50
        data = fetch(params)
        chunk = data.get("data") or []
        total = data.get("recordsFiltered")
        for row in chunk:
            rows.append({"row": row[:9], "notes": notes_of(row[9]) if len(row) > 9 else []})
        start += len(chunk)
        if not chunk or (total is not None and start >= int(total)) or len(chunk) < 50 or start > 400:
            break
        time.sleep(0.4)
    return total, rows


def main():
    lines = []
    errors = []
    for w in TERRITORIES:
        for bdm in ("B", "S", "D"):
            for surname in SURNAMES:
                label = "%s-%s-%s" % (w, bdm, surname)
                params = {
                    "op": "gt",
                    "lang": "pol",
                    "bdm": bdm,
                    "w": w,
                    "exac": "1",
                    "search_lastname": surname,
                    "draw": 1,
                }
                try:
                    total, rows = pull(params)
                except Exception as exc:
                    errors.append("%s %s" % (label, str(exc)[:240]))
                    time.sleep(0.4)
                    continue
                lines.append("%s filtered=%s rows=%s" % (label, total, len(rows)))
                for item in rows:
                    lines.append(
                        "  "
                        + " | ".join(str(part) for part in item["row"])
                        + " || "
                        + " ; ".join(item["notes"][:6])
                    )
                time.sleep(0.35)
    lines.append("ERRORS %s" % len(errors))
    lines.extend(errors)
    text = "\n".join(lines)
    (out_dir / "geneteka-horyd.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

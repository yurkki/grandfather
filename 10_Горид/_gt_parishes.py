# -*- coding: utf-8 -*-
import re
from pathlib import Path

html = Path(__file__).with_name("sources").joinpath("_gt_page.html").read_text(encoding="utf-8")
opts = re.findall(r'<option\s+value="(\d+)"([^>]*)>([^<]+)</option>', html)
print("options", len(opts))
for val, attrs, name in opts:
    if "3164" in attrs or val == "3164" or "upr" in name.lower():
        print("HIT", val, name, attrs[:240])
keys = (
    "żupr", "zupr", "oszm", "krew", "soł", "soly", "holsz", "grau",
    "cudz", "snip", "śnip", "wojn", "mys", "kucew", "polan", "borun",
)
for val, attrs, name in opts:
    low = name.lower()
    if any(k in low for k in keys):
        def attr(key):
            found = re.search(key + r'="([^"]*)"', attrs)
            return found.group(1) if found else ""
        print(
            "%s | b=%s s=%s d=%s | %s"
            % (name, attr("data-b"), attr("data-s"), attr("data-d"), attr("data-years"))
        )

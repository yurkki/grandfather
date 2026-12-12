# -*- coding: utf-8 -*-
from pathlib import Path

html = Path(r"c:\qa\projects\grandfather\10_Горид\sources\_gt_page.html").read_text(encoding="utf-8")
idx = html.lower().find("upr")
print("upr idx", idx)
print(html[idx - 80:idx + 120] if idx >= 0 else "no upr")
idx2 = html.find("3164")
print("count 3164", html.count("3164"))
# show option snippets containing 3164
start = 0
n = 0
while n < 5:
    i = html.find("3164", start)
    if i < 0:
        break
    print("---", html[max(0, i - 60):i + 40].replace("\n", " "))
    start = i + 4
    n += 1

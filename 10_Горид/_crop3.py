# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image

base = Path(__file__).resolve().parent / "sources"
img = Image.open(base / "wojniewicze-1926-p027.jpg")
w, h = img.size
img.crop((int(w * 0.08), int(h * 0.62), int(w * 0.55), int(h * 0.82))).save(base / "wojniewicze-helena2.jpg", quality=90)
img2 = Image.open(base / "zienowszczyzna-1926-p283.jpg")
w, h = img2.size
img2.crop((int(w * 0.10), int(h * 0.38), int(w * 0.92), int(h * 0.58))).save(base / "zienowszczyzna-top-names.jpg", quality=90)
print("ok", w, h)

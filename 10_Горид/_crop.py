# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image

src = Path(__file__).resolve().parent / "sources" / "zienowszczyzna-1926-p283.jpg"
img = Image.open(src)
print(img.size)
w, h = img.size
# lower half of the written block, where Franciszka / Władysława are described
crop = img.crop((int(w * 0.12), int(h * 0.55), int(w * 0.90), int(h * 0.82)))
out = Path(__file__).resolve().parent / "sources" / "zienowszczyzna-wladyslawa-crop.jpg"
crop.save(out, quality=90)
print("crop", crop.size)

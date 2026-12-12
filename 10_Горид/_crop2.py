# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image

base = Path(__file__).resolve().parent / "sources"

def crop(name, box, dest):
    img = Image.open(base / name)
    w, h = img.size
    px = (int(w * box[0]), int(h * box[1]), int(w * box[2]), int(h * box[3]))
    img.crop(px).save(base / dest, quality=90)
    print(dest, img.size, px)

crop("olkiewicze-1926-p013.jpg", (0.08, 0.18, 0.92, 0.48), "olkiewicze-header.jpg")
crop("olkiewicze-1926-p013.jpg", (0.08, 0.42, 0.92, 0.62), "olkiewicze-first-lines.jpg")
crop("wojniewicze-1926-p027.jpg", (0.08, 0.40, 0.92, 0.68), "wojniewicze-helena.jpg")

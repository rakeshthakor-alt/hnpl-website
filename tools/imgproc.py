"""Turn the photos in tools/photos into 1600 px and 900 px WebP files in assets/img.

manifest.json maps each photo spot (e.g. "plant-dusk") to a file in tools/photos.
To use a new photo: copy it into tools/photos, point its spot at it in
manifest.json, then run  python3 tools/imgproc.py && python3 tools/build.py
meta.json holds author/licence for third-party photos (shown as footer credits);
your own photos need no entry. A spot whose file is missing gets a dark stand-in.
"""
import json, os, sys, glob
from PIL import Image, ImageOps, ImageDraw
SCR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(SCR), "assets", "img")
os.makedirs(OUT, exist_ok=True)
man = json.load(open(os.path.join(SCR, "manifest.json")))
meta = json.load(open(os.path.join(SCR, "meta.json"))) if os.path.exists(os.path.join(SCR, "meta.json")) else {}
ALT = {
 "Control room of stage six.jpg": "Engineers' consoles in a power station control room",
 "Beaches of Vizag 06.jpg": "The coastline near Visakhapatnam under a monsoon sky",
 "Beaches of Vizag 01.jpg": "Sunrise over the beach at Visakhapatnam",
 "A Ship enters into Inner Harbour at Vizag seaport 02.JPG": "A cargo ship entering the inner harbour at Visakhapatnam",
 "Substation Area - Sasapasi - Dhenkanal 2018-01-25 9737.JPG": "A substation behind trees, with villagers nearby",
}
alts = {}
dims, credits, missing = {}, [], []
def find(src):
    stem = src.replace(" ", "_").rsplit(".", 1)[0][:60]
    for d in ("photos",):
        hits = glob.glob(os.path.join(SCR, d, stem + ".*"))
        if hits: return hits[0]
for key, src in man.items():
    path = find(src)
    if path:
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    else:
        missing.append(key)
        im = Image.new("RGB", (1600, 1000), (28, 30, 32))
        ImageDraw.Draw(im).text((40, 40), "photo pending: " + key, fill=(90, 92, 90))
    for w in (1600, 900):
        r = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(os.path.join(OUT, f"{key}-{w}.webp"), "WEBP", quality=78, method=6)
    big = Image.open(os.path.join(OUT, f"{key}-1600.webp"))
    dims[key] = big.size
    if src in ALT: alts[key] = ALT[src]
    m = meta.get(src)
    if m and path and not any(c["url"] == m["url"] for c in credits):
        credits.append({"title": src.rsplit(".", 1)[0], "artist": m["artist"], "license": m["license"], "url": m["url"]})
json.dump(dims, open(os.path.join(OUT, "dims.json"), "w"), indent=1)
json.dump(alts, open(os.path.join(OUT, "alts.json"), "w"), indent=1)
json.dump(credits, open(os.path.join(OUT, "credits.json"), "w"), indent=1)
print("missing:", missing)
print("sizes KB:", sum(os.path.getsize(f) for f in glob.glob(OUT + "/*.webp")) // 1024)

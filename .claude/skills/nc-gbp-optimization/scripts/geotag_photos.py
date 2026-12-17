#!/usr/bin/env python3
"""Prepare a batch of client photos for a Google Business Profile.

For each photo: resize, save as JPEG, give it a keyword file name, and write
GPS + description + keywords into the photo's EXIF data. Then write a
photo-map.csv (which photo got which point) and zip everything.

Usage:
    python3 geotag_photos.py --in PHOTOS_DIR --out OUT_DIR \
        --business "Team Up Athletics" \
        --points "37.2090,-93.2923,Springfield;37.0434,-93.2946,Nixa" \
        --radius-miles 3 \
        --keywords "youth sports training;speed and agility training;sports performance"

--points   one or more "lat,lng,Town" separated by ";". Each photo is given a
           random point within --radius-miles of one of these (round robin),
           so the photos spread across the real service area. Use the
           business address as the first point. Look up coordinates; never guess.
--keywords phrases used, in turn, for file names and descriptions.

Honest note for reports: Google strips EXIF from photos when they're
uploaded, so geotags are a tidy-up step, not a ranking lever. Never tell a
client geotagging moves rankings.

Needs Pillow only (python3 -m pip install pillow if missing).
"""
import argparse
import csv
import math
import pathlib
import random
import re
import zipfile

from PIL import Image, ImageOps
from PIL.ExifTags import IFD

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".bmp"}
MAX_EDGE = 2048  # GBP recommends at least 720x720 and under 5 MB; 2048 keeps detail and size sane.


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def random_point(lat, lng, radius_miles):
    r = radius_miles * math.sqrt(random.random())
    theta = random.random() * 2 * math.pi
    dlat = (r * math.cos(theta)) / 69.0
    dlng = (r * math.sin(theta)) / (69.0 * math.cos(math.radians(lat)))
    return round(lat + dlat, 6), round(lng + dlng, 6)


def to_dms(value):
    value = abs(value)
    d = int(value)
    m_float = (value - d) * 60
    m = int(m_float)
    s = round((m_float - m) * 60, 2)
    return (d, m, s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--business", required=True)
    ap.add_argument("--points", required=True)
    ap.add_argument("--radius-miles", type=float, default=3.0)
    ap.add_argument("--keywords", required=True)
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args()
    if a.seed is not None:
        random.seed(a.seed)

    points = []
    for chunk in a.points.split(";"):
        lat, lng, town = [x.strip() for x in chunk.split(",", 2)]
        points.append((float(lat), float(lng), town))
    keywords = [k.strip() for k in a.keywords.split(";") if k.strip()]

    src = pathlib.Path(a.src)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS)
    skipped = sorted(p.name for p in src.iterdir() if p.is_file() and p.suffix.lower() not in EXTS)
    if not files:
        raise SystemExit(f"No photos found in {src}")

    rows = []
    used = set()
    for i, f in enumerate(files):
        lat0, lng0, town = points[i % len(points)]
        kw = keywords[i % len(keywords)]
        lat, lng = random_point(lat0, lng0, a.radius_miles)

        base = f"{slug(kw)}-{slug(town)}-{slug(a.business)}"
        name, n = f"{base}.jpg", 2
        while name in used:
            name, n = f"{base}-{n}.jpg", n + 1
        used.add(name)

        img = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        img.thumbnail((MAX_EDGE, MAX_EDGE))
        desc = f"{kw.capitalize()} by {a.business} in {town}"

        exif = Image.Exif()
        exif[0x010E] = desc                       # ImageDescription
        exif[0x013B] = a.business                 # Artist
        exif[0x8298] = a.business                 # Copyright
        exif[0x9C9B] = desc.encode("utf-16le")    # XPTitle
        exif[0x9C9E] = f"{kw};{town};{a.business}".encode("utf-16le")  # XPKeywords
        gps = exif.get_ifd(IFD.GPSInfo)
        gps[0] = b"\x02\x02\x00\x00"
        gps[1] = "N" if lat >= 0 else "S"
        gps[2] = to_dms(lat)
        gps[3] = "E" if lng >= 0 else "W"
        gps[4] = to_dms(lng)

        img.save(out / name, "JPEG", quality=85, optimize=True, exif=exif)
        rows.append({"file": name, "original": f.name, "town": town, "keyword": kw,
                     "lat": lat, "lng": lng, "map": f"https://maps.google.com/?q={lat},{lng}"})

    with open(out / "photo-map.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    zpath = out.parent / f"{slug(a.business)}-gbp-photos.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for r in rows:
            z.write(out / r["file"], r["file"])
        z.write(out / "photo-map.csv", "photo-map.csv")

    print(f"Prepared {len(rows)} photos in {out}")
    print(f"Zip: {zpath}")
    if skipped:
        print("Skipped (not a photo type I can read, e.g. HEIC: ask for JPG or a screenshot):", ", ".join(skipped))


if __name__ == "__main__":
    main()

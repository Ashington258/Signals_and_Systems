# -*- coding: utf-8 -*-
"""Step 3/3 - build a lightweight combined PDF of every homework page.

The PDFs that _slice_homework.ps1 produces keep the original embedded images, so the 109 homework
pages add up to ~155 MB - above GitHub's 100 MB per-file limit. This script instead rebuilds the
same booklet from the 130 dpi PNGs, which lands around 20 MB.

Usage:  python _make_merged_pdf.py [output.pdf]
"""
import os
import re
import sys
import csv

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "homework_pages.tsv")
PNGDIR = os.path.join(HERE, "PNG")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "作业合集.pdf")
RESOLUTION = 130  # dpi, must match -Dpi used by _slice_homework.ps1


def chapter_key(name):
    head = name.split(" ")[0]
    digits = "".join(ch for ch in head if ch.isdigit())
    return (int(digits[0]) if digits else 99, name)


def page_no(filename):
    m = re.search(r"-p\d+-(\d+)\.png$", filename)
    return int(m.group(1)) if m else 0


def main():
    with open(TSV, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if (r.get("Note") or "").strip() != "NO-HOMEWORK"]

    rows.sort(key=lambda r: chapter_key(r["File"]))

    pages = []
    for r in rows:
        stem = os.path.splitext(r["File"])[0]
        pngs = sorted(
            (p for p in os.listdir(PNGDIR) if p.startswith(stem + "-p") and p.endswith(".png")),
            key=page_no,
        )
        if not pngs:
            print(f"  ! no PNG for {r['File']}")
            continue
        for p in pngs:
            pages.append(os.path.join(PNGDIR, p))

    if not pages:
        raise SystemExit("no PNG pages found - run _slice_homework.ps1 -Png first")

    images = []
    for p in pages:
        im = Image.open(p)
        if im.mode != "RGB":
            im = im.convert("RGB")
        images.append(im)

    images[0].save(
        OUT,
        save_all=True,
        append_images=images[1:],
        resolution=RESOLUTION,
        quality=72,
    )
    size_mb = os.path.getsize(OUT) / 1024 / 1024
    print(f"wrote {OUT}: {len(images)} pages, {size_mb:.1f} MB")


if __name__ == "__main__":
    main()

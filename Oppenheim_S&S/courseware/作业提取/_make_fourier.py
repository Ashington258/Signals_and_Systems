# -*- coding: utf-8 -*-
"""Build the Fourier-only homework booklet.

Reads fourier_pages.tsv and produces two artefacts next to it:

  * 傅里叶作业合集.pdf - the selected pages, copied verbatim out of the lecture
    PDFs (pypdf keeps the original page objects, so quality and file size match
    the source decks; a PNG rebuild would be smaller but visibly softer).
  * 傅里叶习题.md      - the same problems transcribed to Markdown + LaTeX, with
    every page embedded by reference to ./PNG/ so the figures and the handwritten
    answers stay visible.

Usage:  python _make_fourier.py
"""
import csv
import os
import sys

from pypdf import PdfReader, PdfWriter

# The repo paths are Chinese and the default Windows console code page cannot encode
# them, so force UTF-8 on the streams the script writes to.
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "fourier_pages.tsv")
COURSEWARE = os.path.dirname(HERE)
PNG_REL = "PNG"
OUT_PDF = os.path.join(HERE, "傅里叶作业合集.pdf")
OUT_MD = os.path.join(HERE, "傅里叶习题.md")


def read_selection():
    with open(TSV, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    rows.sort(key=lambda r: int(r["Order"]))
    return rows


def page_png(row, page):
    """PNG name produced by _slice_homework.ps1 for one page of one lecture."""
    stem = os.path.splitext(row["File"])[0]
    return "{0}-p{1:02d}-{1:02d}.png".format(stem, page)


def build_pdf(rows):
    writer = PdfWriter()
    pages = []
    for row in rows:
        src = os.path.join(COURSEWARE, row["File"])
        reader = PdfReader(src)
        for page in range(int(row["Start"]), int(row["End"]) + 1):
            writer.add_page(reader.pages[page - 1])
            pages.append((row, page))
    with open(OUT_PDF, "wb") as f:
        writer.write(f)
    return pages


def build_md(pages):
    """Append the generated page index to the hand written body of the .md."""
    body_path = os.path.join(HERE, "_fourier_body.md")
    with open(body_path, encoding="utf-8") as f:
        body = f.read().rstrip() + "\n"

    lines = ["", "## 附：页码对照", "",
             "| 顺序 | 讲义 | 页码 | 版本 | 对应图片 |",
             "| --- | --- | --- | --- | --- |"]
    for i, (row, page) in enumerate(pages, 1):
        lines.append("| {} | `{}` | p{} | {} | `{}` |".format(
            i, row["File"], page, row["Variant"], page_png(row, page)))
    lines += ["", "> `傅里叶作业合集.pdf` 的 {} 页与本表一一对应，顺序相同。".format(len(pages)), ""]

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write(body + "\n".join(lines))
    return len(pages)


def main():
    rows = read_selection()
    pages = build_pdf(rows)
    n = build_md(pages)
    size_mb = os.path.getsize(OUT_PDF) / 1024 / 1024
    print("wrote {0}: {1} pages, {2:.1f} MB".format(OUT_PDF, len(pages), size_mb))
    print("wrote {0}: {1} page entries".format(OUT_MD, n))


if __name__ == "__main__":
    sys.exit(main())

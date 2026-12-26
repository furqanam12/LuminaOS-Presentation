# -*- coding: utf-8 -*-
"""Inspect the rendered PDFs: page count, A4 size, selectable text, key strings.

Usage:
  python check.py            # verify + print report
  python check.py --pages    # also write pages.json with technical-report section pages
"""
import json
import os
import sys

import pymupdf as fitz

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))

PDFS = [
    ("LuminaOS-Technical-Report.pdf", ["LuminaOS 1.1", "Technical Report", "What LuminaOS is", "Release gate", "A-08", "C-11", "1.1.1 fixes", "Evidence manifest summary", "795b7ae8"]),
    ("LuminaOS-Executive-Summary.pdf", ["Executive Summary", "2.65", "2,069", "65", "69", "1.01", "241", "Next step", "What is proven", "What is pending"]),
    ("LuminaOS-Speaker-Notes.pdf", ["Speaker Notes", "Opening", "Main", "Technical", "Caveat", "Transition", "Remember this", "Run of show"]),
    ("LuminaOS-Known-Issues.pdf", ["Known Issues", "Defect register", "A-08", "C-11", "2 h endurance is not proof of no leak", "The 1.1 ISO lacks the 1.1.1 fixes", "Offline scope"]),
]

TECH_SECTIONS = [
    ("01", "What LuminaOS is"),
    ("02", "What we built vs Debian"),
    ("03", "Architecture"),
    ("04", "Build pipeline"),
    ("05", "Testing methodology"),
    ("06", "Performance results"),
    ("07", "Reliability"),
    ("08", "Release gate"),
    ("09", "Deep test"),
    ("10", "1.1.1 fixes"),
    ("11", "What remains unverified"),
    ("12", "How to try"),
    ("13", "Evidence manifest summary"),
]


def main():
    write_pages = "--pages" in sys.argv
    ok = True
    for fn, needles in PDFS:
        path = os.path.join(OUT, fn)
        if not os.path.exists(path):
            print(f"MISSING {fn}")
            ok = False
            continue
        size = os.path.getsize(path)
        doc = fitz.open(path)
        pages = doc.page_count
        texts = [p.get_text() for p in doc]
        full = "\n".join(texts)
        rects = [(round(p.rect.width, 1), round(p.rect.height, 1)) for p in doc]
        a4 = all(abs(w - 595.0) < 2.5 and abs(h - 842.0) < 2.5 for w, h in rects)
        chars = [len(t.strip()) for t in texts]
        low = full.lower()
        missing = [n for n in needles if n.lower() not in low]
        print(f"== {fn}")
        print(f"   size {size:,} bytes ({size/1024:.0f} KB) | pages {pages} | A4 {a4} | text chars {sum(chars):,} | min/page {min(chars)}")
        print(f"   page sizes: {sorted(set(rects))}")
        print(f"   chars per page: {chars}")
        if missing:
            print(f"   MISSING STRINGS: {missing}")
            ok = False
        if min(chars) < 20:
            print("   WARNING: a page has almost no selectable text")
            ok = False
        if not a4:
            ok = False
        if fn == "LuminaOS-Technical-Report.pdf":
            found = {}
            for num, title in TECH_SECTIONS:
                pg = None
                if num == "01":
                    pg = 2
                else:
                    for i in range(2, pages):  # skip cover + TOC page
                        if f"{num} {title}" in texts[i]:
                            pg = i + 1
                            break
                found[num] = pg
            print(f"   section pages: {found}")
            if write_pages:
                with open(os.path.join(HERE, "pages.json"), "w", encoding="utf-8") as f:
                    json.dump(found, f, indent=1)
                print("   wrote pages.json")
        doc.close()
    print("RESULT:", "OK" if ok else "PROBLEMS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

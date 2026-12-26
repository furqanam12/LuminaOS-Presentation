# -*- coding: utf-8 -*-
"""Build the four report HTML sources into reports-pdf/src/."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import doc_tech
import doc_exec
import doc_notes
import doc_issues

DOCS = [
    ("technical-report.html", doc_tech.build),
    ("executive-summary.html", doc_exec.build),
    ("speaker-notes.html", doc_notes.build),
    ("known-issues.html", doc_issues.build),
]


def main():
    for fn, builder in DOCS:
        html = builder()
        path = os.path.join(HERE, fn)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"wrote {fn}: {len(html):,} chars")


if __name__ == "__main__":
    main()

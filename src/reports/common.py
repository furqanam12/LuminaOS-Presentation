# -*- coding: utf-8 -*-
"""Build the four LuminaOS 1.1 A4 report HTML sources from data/*.json + release evidence.

Usage: python build_reports.py [pages.json]
Writes technical-report.html, executive-summary.html, speaker-notes.html,
known-issues.html into this folder (reports-pdf/src/).
"""
import html
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.abspath(os.path.join(HERE, "..", "deck"))
DATA = os.path.join(DECK, "data")
EVID = os.environ.get("LUMINAOS_EVIDENCE", r"E:/LuminaOS/Source/LuminaOS-1.1-tree/release/evidence")
ARTIFACTS = os.environ.get("LUMINAOS_ARTIFACTS", r"E:/LuminaOS/Artifacts")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


release = load_json(os.path.join(DATA, "release.json"))
facts = load_json(os.path.join(DATA, "facts.json"))
gate = load_json(os.path.join(DATA, "gate.json"))
apps = load_json(os.path.join(DATA, "apps.json"))
notes = load_json(os.path.join(DATA, "notes.json"))
appendix = load_json(os.path.join(DATA, "appendix.json"))
quiz = load_json(os.path.join(DATA, "quiz.json"))

gate_full = load_json(os.path.join(EVID, "release-gate.json"))
manifest = load_json(os.path.join(ARTIFACTS, "LuminaOS-1.1-amd64.iso.manifest.json"))
endurance = load_json(os.path.join(EVID, "reliability", "endurance-summary.json"))
lowmem = load_json(os.path.join(EVID, "reliability", "lowmem.json"))
sleep = load_json(os.path.join(EVID, "reliability", "sleep-resume.json"))
net = load_json(os.path.join(EVID, "reliability", "net-disconnect.json"))
launch = load_json(os.path.join(EVID, "perf", "launch.json"))
idle_bal = load_json(os.path.join(EVID, "perf", "idle_mem_balanced.json"))
idle_lp = load_json(os.path.join(EVID, "perf", "idle_mem_lowpower.json"))
idle_10 = load_json(os.path.join(EVID, "perf", "idle_mem_1.0.json"))
lb_bal = load_json(os.path.join(EVID, "perf", "luminabench-balanced.json"))
lb_lp = load_json(os.path.join(EVID, "perf", "luminabench-lowpower.json"))
lb_10 = load_json(os.path.join(EVID, "perf", "luminabench-1.0-default.json"))
frames = load_json(os.path.join(EVID, "perf", "frame-summary.json"))
bench_bal = load_json(os.path.join(EVID, "perf", "benchmark-performance-balanced.json"))
ux = load_json(os.path.join(EVID, "ux", "795b7ae8", "ux-evidence.json"))
updates = load_json(os.path.join(EVID, "updates", "e02-f05-after-policy-fix.json"))
install_val = load_json(os.path.join(EVID, "install", "install-validation.json"))
bios_val = load_json(os.path.join(EVID, "boot", "bios-validate-guest.json"))
uefi_val = load_json(os.path.join(EVID, "boot", "uefi-validate-guest.json"))
build_record = load_json(os.path.join(EVID, "records", "iso-build-2026-12-25.json"))

PAGES = {}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    PAGES = load_json(sys.argv[1])

SHA = release["sha256"]
SHA_SHORT = SHA[:8] + "…" + SHA[-4:]
ISO_BYTES = release["isoBytes"]
GIT = release["gitRevision"]
GIT_FULL = manifest["gitRevision"]
GATE_GEN = gate_full["generated"]
E = html.escape


def fmt_int(n):
    return f"{n:,}"


def badge(text, cls):
    return f'<span class="badge {cls}">{E(text)}</span>'


def status_badge(status):
    if status == "evidenced":
        return badge("Evidenced", "b-ok")
    if status == "pending":
        return badge("Pending", "b-pend")
    return badge("Failed", "b-fail")


READINESS_LABEL = {"closed": "Closed", "implemented_untested": "Implemented, untested", "pending_hardware": "Pending hardware"}


def readiness_badge(readiness):
    if readiness == "closed":
        return badge("Closed", "b-ok")
    if readiness == "implemented_untested":
        return badge("Implemented, untested", "b-pend")
    return badge("Pending hardware", "b-hw")


def level_badge(level):
    if level == "runtime":
        return badge("Runtime", "b-rt")
    if level == "source":
        return badge("Source", "b-src")
    return badge("None", "b-src")


def table(headers, rows, cls="", widths=None, aligns=None):
    """headers: list of (label, align) ; rows: list of lists of html strings."""
    out = [f'<table class="{cls}">']
    if widths:
        out.append("<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>")
    out.append("<thead><tr>")
    for i, (h, al) in enumerate(headers):
        c = {"r": "r", "c": "c"}.get(al, "")
        out.append(f'<th class="{c}">{h}</th>')
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append("<tr>")
        for i, cell in enumerate(row):
            al = aligns[i] if aligns else (headers[i][1] if i < len(headers) else "")
            c = {"r": "r", "c": "c"}.get(al, "")
            out.append(f'<td class="{c}">{cell}</td>')
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


# ----------------------------------------------------------------------------
# Shared print CSS
# ----------------------------------------------------------------------------
BASE_CSS = r"""
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Segoe UI", "Segoe UI Variable Text", Arial, sans-serif;
  font-size: 9.3pt; line-height: 1.42; color: #171a22;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
  font-variant-numeric: tabular-nums;
}
p { margin: 0 0 2.1mm; }
strong { font-weight: 650; color: #0f1118; }
em { font-style: italic; }
.mono { font-family: Consolas, "Cascadia Mono", monospace; font-size: 0.93em; letter-spacing: -0.01em; }
.small { font-size: 7.8pt; color: #5b6170; }
.muted { color: #5b6170; }
.dim { color: #8a90a0; }
.nowrap { white-space: nowrap; }
h1, h2, h3, h4 { color: #0f1118; margin: 0; font-weight: 650; }
h2.sec {
  font-size: 15pt; letter-spacing: -0.012em; line-height: 1.15;
  margin: 0 0 1.6mm; padding-top: 1.6mm; border-top: 1.5pt solid #171a22;
  break-after: avoid;
}
h2.sec .num { color: #d92b50; font-size: 9.5pt; font-weight: 700; letter-spacing: .06em; margin-right: 2.2mm; }
h2.sec + .lede { margin-top: 0; }
.lede { color: #4c5262; font-size: 9.4pt; margin: 0 0 2.8mm; }
h3 { font-size: 10pt; margin: 3.2mm 0 1.3mm; break-after: avoid; }
h3 .tag { font-size: 7pt; font-weight: 700; letter-spacing: .06em; color: #d92b50; margin-left: 1.6mm; text-transform: uppercase; }
h4 { font-size: 7.4pt; text-transform: uppercase; letter-spacing: .08em; color: #6a7080; margin: 2.4mm 0 1.1mm; break-after: avoid; }
.section { break-before: page; }
.keep { break-inside: avoid; }

table { width: 100%; border-collapse: collapse; margin: 1mm 0 2.8mm; font-size: 8pt; line-height: 1.32; }
thead { display: table-header-group; }
th { text-align: left; font-size: 6.7pt; text-transform: uppercase; letter-spacing: .07em; color: #565c6c; font-weight: 700; padding: 1.3mm 1.5mm; border-bottom: 1.1pt solid #171a22; background: #f2f3f7; }
td { padding: 1.15mm 1.5mm; border-bottom: 0.5pt solid #dfe2ea; vertical-align: top; }
tr { break-inside: avoid; }
tbody tr:nth-child(even) td { background: #fafbfc; }
td.r, th.r { text-align: right; white-space: nowrap; }
td.c, th.c { text-align: center; }
table.compact { font-size: 7.3pt; line-height: 1.28; margin-bottom: 2.2mm; }
table.compact td { padding: 0.78mm 1.3mm; }
table.compact th { padding: 1.0mm 1.3mm; font-size: 6.3pt; }
table.kv { font-size: 8.2pt; }
table.kv td:first-child { width: 34mm; color: #565c6c; font-weight: 600; }
table.kv tbody tr:nth-child(even) td { background: transparent; }
table.kv td { border-bottom: 0.5pt solid #e6e8ee; }
table.kv td.k { width: 34mm; color: #565c6c; font-weight: 600; }
table.kv4 td.k { width: 22mm; color: #565c6c; font-weight: 600; }
table.kv4 td { border-bottom: 0.5pt solid #e6e8ee; }
table.kv4 tbody tr:nth-child(even) td { background: transparent; }

.badge { display: inline-block; font-size: 6.3pt; font-weight: 700; letter-spacing: .05em; text-transform: uppercase; padding: 0.3mm 1.2mm; border-radius: 1.1mm; white-space: nowrap; line-height: 1.35; }
.b-ok { background: #e2f3ea; color: #12603b; }
.b-pend { background: #fdf0d2; color: #855600; }
.b-fail { background: #fbe7e5; color: #9e2119; }
.b-src { background: #eceef3; color: #4b5161; }
.b-rt { background: #e5effa; color: #1a568f; }
.b-branch { background: #edeafb; color: #4b38b8; }
.b-hw { background: #fdebed; color: #ad1f40; }
.b-iso { background: #fdebed; color: #ad1f40; }
.b-neutral { background: #eceef3; color: #4b5161; }

.callout { border: 0.6pt solid #dfe2ea; border-left: 2.2pt solid #d92b50; background: #fbfbfc; padding: 2.1mm 2.8mm; margin: 1.8mm 0 2.8mm; break-inside: avoid; font-size: 8.4pt; line-height: 1.4; }
.callout.warn { border-left-color: #c4860f; background: #fffaf0; }
.callout.good { border-left-color: #1b8555; background: #f3faf6; }
.callout.info { border-left-color: #2a6aa8; background: #f4f8fc; }
.callout .t { font-weight: 700; font-size: 6.9pt; text-transform: uppercase; letter-spacing: .08em; color: #5b6170; display: block; margin-bottom: 0.7mm; }
.callout p:last-child { margin-bottom: 0; }

.kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.4mm; margin: 2.2mm 0 3.2mm; }
.kpi { border: 0.6pt solid #dfe2ea; border-top: 2pt solid #d92b50; padding: 2.4mm 2.8mm 2.2mm; background: #fff; break-inside: avoid; }
.kpi .v { font-size: 18.5pt; font-weight: 700; letter-spacing: -0.025em; line-height: 1.02; color: #0f1118; }
.kpi .v small { font-size: 9.5pt; font-weight: 600; color: #5b6170; letter-spacing: 0; }
.kpi .l { font-size: 7.5pt; color: #4c5262; margin-top: 1mm; line-height: 1.32; }

.cols2 { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; }
.cols2.g3 { gap: 3.5mm; }
.cols3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3.4mm; }
.cols4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 2.6mm; }
.gap-s { margin-bottom: 2mm; }

ul.tight { margin: 0 0 2mm; padding-left: 4mm; }
ul.tight li { margin: 0 0 0.85mm; }
ul.tight li::marker { color: #d92b50; }
ol.tight { margin: 0 0 2mm; padding-left: 4.6mm; }
ol.tight li { margin: 0 0 0.85mm; }
ul.plain { list-style: none; margin: 0; padding: 0; }
ul.plain li { margin: 0 0 1mm; }

.card { border: 0.6pt solid #dfe2ea; background: #fff; padding: 2.4mm 2.8mm; break-inside: avoid; }
.card h4 { margin-top: 0; }
.card p:last-child, .card ul:last-child { margin-bottom: 0; }
.card.accent { border-top: 2pt solid #d92b50; }
.card.good { border-top: 2pt solid #1b8555; }
.card.warn { border-top: 2pt solid #c4860f; }
.card.info { border-top: 2pt solid #2a6aa8; }

.pill { display: inline-block; font-size: 7pt; font-weight: 600; padding: 0.5mm 1.8mm; border-radius: 3mm; background: #f0f1f5; color: #3d4352; margin: 0 1mm 1mm 0; }
.pill.red { background: #fdebed; color: #ad1f40; }
.pill.amber { background: #fdf0d2; color: #855600; }
.pill.green { background: #e2f3ea; color: #12603b; }
.pill.blue { background: #e5effa; color: #1a568f; }
.pill.violet { background: #edeafb; color: #4b38b8; }

/* cover */
.cover { page: cover; height: 296mm; overflow: hidden; position: relative; background: #09090f; color: #f5f5f8; padding: 24mm 20mm 18mm; }
.cover .glow { position: absolute; border-radius: 50%; }
.cover .g1 { width: 170mm; height: 170mm; right: -55mm; top: -55mm; background: radial-gradient(circle, rgba(255,55,95,.46) 0%, rgba(255,55,95,0) 68%); }
.cover .g2 { width: 150mm; height: 150mm; left: -50mm; bottom: 8mm; background: radial-gradient(circle, rgba(34,211,238,.20) 0%, rgba(34,211,238,0) 68%); }
.cover .g3 { width: 130mm; height: 130mm; right: 10mm; bottom: -40mm; background: radial-gradient(circle, rgba(167,139,250,.24) 0%, rgba(167,139,250,0) 68%); }
.cover .inner { position: relative; z-index: 2; height: 100%; display: flex; flex-direction: column; }
.cover .top { display: flex; justify-content: space-between; align-items: baseline; font-size: 7.6pt; letter-spacing: .16em; text-transform: uppercase; color: #b9bac8; }
.cover .top b { color: #ff6b8e; font-weight: 700; }
.cover .mid { margin-top: 34mm; }
.cover .kicker { font-size: 9pt; letter-spacing: .18em; text-transform: uppercase; color: #ff6b8e; font-weight: 700; margin-bottom: 4mm; }
.cover h1 { color: #fff; font-size: 46pt; line-height: 0.98; letter-spacing: -0.035em; font-weight: 700; margin: 0 0 3mm; }
.cover h1 span { color: #ff375f; }
.cover .sub { font-size: 21pt; font-weight: 300; color: #e6e6ee; letter-spacing: -0.01em; margin-bottom: 5mm; }
.cover .tag { font-size: 10.5pt; color: #b9bac8; max-width: 130mm; line-height: 1.45; }
.cover .meta { margin-top: auto; display: grid; grid-template-columns: 1fr 1fr; gap: 2.2mm 8mm; border-top: 0.6pt solid rgba(255,255,255,.18); padding-top: 4.5mm; }
.cover .meta .k { font-size: 6.8pt; letter-spacing: .12em; text-transform: uppercase; color: #8f90a4; margin-bottom: 0.5mm; }
.cover .meta .v { font-size: 9pt; color: #f0f0f5; line-height: 1.35; }
.cover .meta .v.mono { font-size: 8pt; word-break: break-all; }
.cover .foot { margin-top: 4.5mm; display: flex; justify-content: space-between; align-items: center; font-size: 7.4pt; color: #8f90a4; }
.cover .chip { display: inline-block; border: 0.6pt solid rgba(255,255,255,.28); border-radius: 3mm; padding: 0.9mm 2.6mm; font-size: 6.4pt; letter-spacing: .05em; text-transform: uppercase; color: #f0f0f5; white-space: nowrap; }
.cover .chip.red { border-color: rgba(255,55,95,.7); color: #ff8fa8; }

/* TOC */
.toc { margin: 0 0 3mm; }
.toc ol { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 7mm; }
.toc li { display: flex; align-items: baseline; gap: 1.6mm; font-size: 8.4pt; padding: 0.75mm 0; border-bottom: 0.4pt dotted #cfd3dc; break-inside: avoid; }
.toc .n { color: #d92b50; font-weight: 700; font-size: 7.4pt; width: 5.5mm; flex: none; }
.toc .t { flex: 1; }
.toc .p { color: #565c6c; font-weight: 600; font-size: 7.8pt; }

/* stack diagram */
.stack { display: flex; flex-direction: column; gap: 1.6mm; margin: 1.6mm 0 3mm; }
.layer { display: grid; grid-template-columns: 34mm 1fr; gap: 3mm; align-items: center; border: 0.6pt solid #dfe2ea; border-left: 3pt solid #d92b50; padding: 2.2mm 3mm; background: #fff; break-inside: avoid; }
.layer .ln { font-size: 7pt; text-transform: uppercase; letter-spacing: .09em; font-weight: 700; color: #565c6c; }
.layer .ln b { display: block; font-size: 9.4pt; letter-spacing: 0; text-transform: none; color: #0f1118; margin-top: 0.4mm; }
.layer .ld { font-size: 8.2pt; color: #2a2e3a; line-height: 1.38; }
.layer.l1 { border-left-color: #ff375f; }
.layer.l2 { border-left-color: #a78bfa; }
.layer.l3 { border-left-color: #22b8d4; }
.layer.l4 { border-left-color: #1b8555; }
.layer.l5 { border-left-color: #c4860f; }

/* pipeline */
.pipe { display: grid; grid-template-columns: 1fr 5mm 1fr 5mm 1fr 5mm 1fr; align-items: stretch; margin: 1.8mm 0 3mm; }
.pipe .node { border: 0.6pt solid #dfe2ea; border-top: 2pt solid #d92b50; padding: 2.4mm 2.6mm; background: #fff; break-inside: avoid; }
.pipe .node .k { font-size: 6.6pt; text-transform: uppercase; letter-spacing: .09em; color: #6a7080; font-weight: 700; }
.pipe .node .t { font-size: 9.6pt; font-weight: 700; margin: 0.6mm 0 0.8mm; }
.pipe .node .d { font-size: 7.4pt; color: #4c5262; line-height: 1.32; }
.pipe .arrow { display: flex; align-items: center; justify-content: center; color: #d92b50; font-size: 12pt; font-weight: 700; }

/* speaker notes */
.note { break-inside: avoid; border: 0.6pt solid #dfe2ea; border-left: 2.4pt solid #d92b50; background: #fff; padding: 2.2mm 2.8mm 2.0mm; margin: 0 0 2.5mm; }
.note .nh { display: flex; align-items: baseline; gap: 2.2mm; border-bottom: 0.5pt solid #e6e8ee; padding-bottom: 1.1mm; margin-bottom: 1.1mm; }
.note .nh .n { font-size: 12pt; font-weight: 700; color: #d92b50; letter-spacing: -0.02em; min-width: 7mm; }
.note .nh .t { font-size: 10.2pt; font-weight: 650; flex: 1; }
.note .nh .k { font-size: 6.6pt; text-transform: uppercase; letter-spacing: .08em; color: #6a7080; font-weight: 700; }
.note .nh .time { font-size: 8pt; font-weight: 700; color: #0f1118; background: #f0f1f5; border-radius: 2.4mm; padding: 0.4mm 2mm; white-space: nowrap; }
.note .row { display: grid; grid-template-columns: 16.5mm 1fr; gap: 2mm; margin-top: 0.9mm; }
.note .lab { font-size: 6.5pt; text-transform: uppercase; letter-spacing: .08em; font-weight: 700; color: #6a7080; padding-top: 0.55mm; }
.note .row p { margin: 0; font-size: 8.9pt; line-height: 1.38; }
.note .row.cav .lab { color: #9a6400; }
.note .row.trn .lab { color: #1a568f; }
.note .row.trn p { color: #3d4352; font-style: italic; }

/* exec summary */
.exec h1 { font-size: 23pt; letter-spacing: -0.025em; line-height: 1.08; margin: 0 0 1.6mm; }
.exec .sub { font-size: 10.2pt; color: #3d4352; margin: 0 0 3mm; max-width: 170mm; }
.exec .verdict { display: flex; gap: 3mm; align-items: center; border: 0.6pt solid #dfe2ea; border-left: 3pt solid #c4860f; background: #fffaf0; padding: 2.4mm 3mm; margin: 0 0 3mm; }
.exec .verdict .vt { font-size: 7pt; text-transform: uppercase; letter-spacing: .09em; font-weight: 700; color: #855600; white-space: nowrap; }
.exec .verdict .vb { font-size: 8.8pt; line-height: 1.38; }
.exec .kpi { border-top-color: #d92b50; padding: 2.6mm 3mm 2.4mm; }
.exec .kpi .v { font-size: 22pt; }
.exec .kpi .l { font-size: 7.8pt; }
.exec h3 { font-size: 9.6pt; margin: 0 0 1.4mm; padding-bottom: 0.9mm; border-bottom: 1pt solid #171a22; }
.exec ul.tight li { font-size: 8.5pt; line-height: 1.36; margin-bottom: 0.75mm; }
.exec .next { border: 0.6pt solid #dfe2ea; border-top: 2pt solid #d92b50; background: #fff; padding: 2.4mm 2.8mm; margin-top: 2.6mm; }
.exec .next .big { font-size: 10.5pt; font-weight: 700; margin-bottom: 0.8mm; }
.exec .src { margin-top: 2.6mm; padding-top: 1.6mm; border-top: 0.5pt solid #dfe2ea; font-size: 7.1pt; color: #6a7080; line-height: 1.35; }
"""


def page_css(doc_title, footer_left, cover=True, header_right="26 December 2026", margins="18mm 15mm 16mm 15mm"):
    top = margins.split()[0]
    side = margins.split()[1]
    bottom = margins.split()[2]
    css = f"""
@page {{
  size: A4;
  margin: {margins};
  @top-left {{ content: "{doc_title}"; font: 600 6.9pt "Segoe UI", sans-serif; letter-spacing: .09em; text-transform: uppercase; color: #7a8090; vertical-align: bottom; padding-bottom: 2.2mm; }}
  @top-right {{ content: "{header_right}"; font: 500 6.9pt "Segoe UI", sans-serif; letter-spacing: .04em; color: #7a8090; vertical-align: bottom; padding-bottom: 2.2mm; }}
  @bottom-left {{ content: "{footer_left}"; font: 500 6.6pt "Segoe UI", sans-serif; color: #8a90a0; vertical-align: top; padding-top: 2.4mm; }}
  @bottom-right {{ content: "Page " counter(page) " of " counter(pages); font: 600 6.9pt "Segoe UI", sans-serif; color: #565c6c; vertical-align: top; padding-top: 2.4mm; }}
}}
"""
    if cover:
        css += """
@page cover {
  margin: 0;
  @top-left { content: none; } @top-right { content: none; }
  @bottom-left { content: none; } @bottom-right { content: none; }
}
"""
    return css


def html_doc(title, css, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


# ----------------------------------------------------------------------------
# Derived values (all from data/*.json + evidence)
# ----------------------------------------------------------------------------
sections = release["gate"]["sections"]
gate_checks = gate_full["checks"]
gate_by_id = {c["id"]: c for c in gate_checks}
pending_ids = [c["id"] for c in gate_checks if c["status"] == "pending"]
runtime_ids = [c["id"] for c in gate_checks if c["evidenceLevel"] == "runtime"]
source_ids = [c["id"] for c in gate_checks if c["evidenceLevel"] == "source"]
none_ids = [c["id"] for c in gate_checks if c["evidenceLevel"] == "none"]
runtime_pending_ids = [c["id"] for c in gate_checks if c.get("runtimePending")]
source_only_ids = [c["id"] for c in gate_checks if c.get("runtimePending") and c["status"] == "evidenced"]
READINESS = {
    "closed": ["A-01","A-04","A-05","A-06","A-07","A-09","A-10","A-13","A-14","B-01","B-03","B-09","B-11","B-12","C-01","C-02","C-03","C-05","C-06","C-07","C-08","C-10","C-12","D-07","D-08","D-09","D-12","E-02","E-03","E-05","E-06","E-07","F-02","F-04","F-05","F-08","F-09","F-10","F-11","F-12"],
    "implemented_untested": ["A-02","A-03","A-11","A-12","B-02","B-04","B-05","B-06","B-07","B-08","B-10","C-04","C-09","D-01","D-02","D-03","D-04","D-05","D-06","D-10","D-11","E-01","E-04","E-08","E-09","F-01","F-03","F-06","F-07"],
    "pending_hardware": ["A-08","C-11"],
}
READINESS_BY_ID = {cid: r for r, ids in READINESS.items() for cid in ids}


def readiness_of(c):
    return c.get("readiness") or READINESS_BY_ID.get(c["id"], "closed" if c["status"] == "evidenced" else "pending_hardware")


closed_ids = [c["id"] for c in gate_checks if readiness_of(c) == "closed"]
untested_ids = [c["id"] for c in gate_checks if readiness_of(c) == "implemented_untested"]
hardware_ids = [c["id"] for c in gate_checks if readiness_of(c) == "pending_hardware"]
N_CLOSED, N_UNTESTED, N_HARDWARE = len(closed_ids), len(untested_ids), len(hardware_ids)

app_inst_pass = sum(1 for a in apps if a["inst"] == "PASS")
app_live_pass = sum(1 for a in apps if a["live"] == "PASS")
builtin = [a for a in apps if a["origin"] == "LuminaOS"]
debian_apps = [a for a in apps if a["origin"] == "Debian"]
EXTRA_BUILTIN = ("Android apps", "Install System", "First-run setup")
builtin_apps = [a for a in builtin if a["name"] not in EXTRA_BUILTIN]
N_BUILTIN = release["builtIn"]
N_DEBIAN = release["debian"]
builtin_inst = sum(1 for a in builtin if a["inst"] == "PASS")
builtin_live = sum(1 for a in builtin if a["live"] == "PASS")
debian_inst = sum(1 for a in debian_apps if a["inst"] == "PASS")
debian_live = sum(1 for a in debian_apps if a["live"] == "PASS")
inst_fail = [a for a in apps if a["inst"] != "PASS"]
live_fail = [a for a in apps if a["live"] != "PASS"]

# launch probe
launch_rows = []
for key, v in launch["apps"].items():
    r1, r2 = v["rounds"]
    launch_rows.append((v["title"], r1, r2))
launch_rows.sort(key=lambda x: x[1]["windowMappedMs"])
api_all = [r["apiMs"] for _, r1, r2 in launch_rows for r in (r1, r2)]
proc_all = [r["processVisibleMs"] for _, r1, r2 in launch_rows for r in (r1, r2)]
cold_all = [r1["windowMappedMs"] for _, r1, r2 in launch_rows]
warm_all = [r2["windowMappedMs"] for _, r1, r2 in launch_rows]

# frames
frame_rows = []
for scen, label in [("start_open_close", "Start menu open/close"), ("control_centre_open_close", "Control Centre open/close"),
                    ("notifications_open_close", "Notifications open/close"), ("launchpad_open_close", "Launchpad open/close"),
                    ("dock_hover_sweep", "Dock hover sweep"), ("files_window_open_close", "File Explorer open/close")]:
    b = frames["profiles"]["balanced"]["scenarios"][scen]
    l = frames["profiles"]["low-power"]["scenarios"][scen]
    frame_rows.append((label, b["shellCombined"]["fps"], b["keyWindowMainBurst"]["fps"], b["keyWindow"],
                       l["shellCombined"]["fps"], l["keyWindowMainBurst"]["fps"]))

# net phases
net_phases = net["phases"]
net_rows = []
for ph, label in [("baseline", "Baseline"), ("offline", "Offline (link off)"), ("reconnect", "Reconnect (link on)")]:
    p = net_phases[ph]
    iface = list(p["interfaces"].values())[0]
    api_health = p["api"]["/api/health"]
    net_rows.append((label, f'{iface["operstate"]}, carrier {iface["carrier"]}',
                     p["curlGateway"]["out"], p["curlInternet"]["out"],
                     "resolves" if p["dnsLookup"]["rc"] == 0 else "fails",
                     f'ok ({api_health["latencyMs"]} ms)', ", ".join(str(x) for x in p["shellPids"])))

# evidence dir stats
ev_files = []
for root, dirs, files in os.walk(EVID):
    for fn in files:
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, EVID).replace("\\", "/")
        ev_files.append((rel, os.path.getsize(p)))
ev_bytes = sum(s for _, s in ev_files)
ev_ext = Counter(os.path.splitext(p)[1].lower() for p, _ in ev_files)
ev_top = Counter(p.split("/")[0] if "/" in p else "." for p, _ in ev_files)

# runtime check short evidence notes (hand-written from the gate evidence text)
RUNTIME_SHORT = {
    "A-01": "ISO rebuilt from patched 8916ec5 rootfs (git 226bf53); mksquashfs + grub-mkrescue rc=0; sha256sum -c OK",
    "A-04": "VirtualBox 7.2.22 BIOS, DVD-only, 2048 MB / 2 vCPU: GRUB → live desktop; validate-guest 38/38; desktop at 140 s",
    "A-05": "VirtualBox 7.2.22 EFI, DVD-only, 2048 MB / 2 vCPU: EFI GRUB → live desktop; validate-guest 38/38; desktop at 130 s",
    "A-06": "Live session (BIOS + UEFI): validate-guest 38/38; Calculator opened via API; 65-app catalogue",
    "A-07": "Calamares installed to blank 20 GB VDI (ext4, MSDOS, /dev/sda): 37/37 jobs, completion succeeded",
    "A-09": "Install with NIC removed (only lo, no route): Calamares 37/37 jobs offline; installed system booted",
    "A-10": "As-installed GRUB booted from disk with ISO detached: greeter at 44 s, desktop at 1024×768",
    "A-13": "ISO ejected (SATA-1-0=emptydrive); VM booted from disk to greeter and furqan desktop",
    "C-01": "1.0 baseline on published 1.0 ISO (16a8802f…) in VirtualBox live VM, 2048 MB / 2 vCPU",
    "C-02": "LuminaBench 1.1-balanced on installed 1.1: IdleBench 0.0% median / 7.1% p95; MemoryBench 72.7%",
    "C-03": "LuminaBench 1.1-low-power: IdleBench 1.0% median / 5.2% p95; MemoryBench 72.2%",
    "C-05": "60 s /proc/stat probe: balanced 1.01% median / 1.77% mean / 8.12% p95; low-power 0.98% / 1.24% / 4.12%",
    "C-06": "60 s probe: 72.8% used (1,436.5 MiB of 1,973.6 MiB, 537.2 MiB free); PSS 1,136.7 MiB / 23 procs",
    "C-07": "8 built-in apps via POST /api/app/open: process 20–152 ms; window 0.99–4.62 s cold; API 4.3–68.1 ms",
    "C-08": "XDamage probe, 6 animations: shell combined 17.6–35.5 fps balanced; overlay burst 21.6–30.1 fps",
    "C-10": "2 h endurance, 241 samples: quiet window 914.2 → 983.2 MiB (905.7–987.2, median 951.3), no climb",
    "D-07": "memhog 1,056 MiB → MemAvailable 196.7 MiB (90.0% used); API answered, shell alive, no OOM lines",
    "D-08": "POST /api/power suspend → lock screen → unlock: same boot id, shell pid 7787 survived, API ok",
    "D-09": "NIC link off/on: offline curl 000, DNS fails, API ok 30.1 ms, shell alive; reconnect restored",
    "D-12": "2 h endurance run completed (7,200 s, 241 samples, 17:14:05Z–19:14:07Z); verdict observed",
    "E-02": "Update Centre: check job done (3 updates), install job done, 3 packages upgraded, history entries",
    "E-06": "Archive holds previous 2025-11-20 release + earlier 1.1 builds (1fe92a0, 42ed9f86, ea06af85)",
    "F-02": "Calculator.desktop on ~/Desktop appeared in icon grid; real double-click launched Calculator",
    "F-05": "Lumina Store: remove Mines (dpkg not-installed), install (dpkg installed), restore; history entries",
    "F-08": "Keyboard-only: Super opens Start, Escape closes, type 'calc' + Down + Enter launches Calc; Tab focus",
    "F-09": "Theme light → dark via /api/settings; screenshots mean gray 0.4156 → 0.199; native GTK dark",
    "F-10": "Display set to 1366×768 via /api/display (xrandr confirmed); desktop, Start, Settings captured",
    "F-11": "1920×1080 and 2560×1600 captured; UI scale 150 → text-scaling-factor 1.5",
}

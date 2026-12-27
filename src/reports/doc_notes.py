# -*- coding: utf-8 -*-
"""LuminaOS-Speaker-Notes.html — 15 slides, 5 sections each."""
from common import *

SLIDES = [
    ("Cover", "LuminaOS 1.1 — Release briefing"),
    ("The basics", "What LuminaOS is"),
    ("Architecture", "How LuminaOS is put together"),
    ("Build pipeline", "How the ISO is built"),
    ("The shell", "The desktop"),
    ("Software", "65 apps in the menu"),
    ("Everyday use", "Store and updates"),
    ("For everyone", "Security, privacy, accessibility and language"),
    ("Speed and stability", "Performance and reliability"),
    ("Testing", "How it was tested"),
    ("The release gate", "40 closed · 29 implemented, untested · 2 pending hardware"),
    ("After the gate", "What the deep test found"),
    ("Not done yet", "What is still open"),
    ("Using it · owner view", "How to use it"),
    ("The short version", "Remember this"),
]


def secs(t):
    return int(t.replace("~", "").replace("s", "").strip())


def mmss(total):
    m, s = divmod(total, 60)
    return f"{m} min {s:02d} s" if m else f"{s} s"


def build():
    css = BASE_CSS + page_css("LuminaOS 1.1 — Speaker Notes", "15 slides · companion to LuminaOS-1.1-slides.pdf", cover=False,
                              header_right="26 December 2026")
    css += """
.notes-head { border-top: 1.5pt solid #171a22; padding-top: 2mm; margin-bottom: 3mm; }
.notes-head .k { font-size: 7.4pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: #d92b50; }
.notes-head h1 { font-size: 24pt; letter-spacing: -0.025em; line-height: 1.08; margin: 1mm 0 1.4mm; }
.notes-head .sub { font-size: 9.6pt; color: #3d4352; max-width: 165mm; }
.ros td { font-size: 7.8pt; }
.ros td.n { color: #d92b50; font-weight: 700; }
.ros td.t { font-weight: 600; }
.ros tr.total td { border-top: 1pt solid #171a22; font-weight: 700; background: #f4f5f8 !important; }
"""
    total = sum(secs(n["time"]) for n in notes)
    ros_rows = []
    run = 0
    for i, n in enumerate(notes, 1):
        s = secs(n["time"])
        run += s
        kick, title = SLIDES[i - 1]
        ros_rows.append([f'<span class="n">{i:02d}</span>', f'<span class="t">{E(title)}</span>', E(kick), f'~{s} s', mmss(run)])
    ros_rows.append(["", "<b>Total — sum of slide timings</b>", "", f"<b>~{total} s</b>", f"<b>{mmss(total)}</b>"])
    ros = table([("#", ""), ("Slide", ""), ("Section", ""), ("Time", "r"), ("Running total", "r")], ros_rows, cls="compact ros",
                widths=["10mm", "72mm", "42mm", "22mm", "34mm"])
    # mark total row
    ros = ros.replace("<tr><td class=\"\"></td><td><b>Total", "<tr class=\"total\"><td class=\"\"></td><td><b>Total")

    blocks = []
    for i, n in enumerate(notes, 1):
        kick, title = SLIDES[i - 1]
        rows = [
            ("Opening", "opening", ""),
            ("Main", "main", ""),
            ("Technical", "tech", ""),
            ("Caveat", "caveat", "cav"),
            ("Transition", "transition", "trn"),
        ]
        rh = "\n".join(f'<div class="row {cls}"><div class="lab">{lab}</div><p>{E(n[key])}</p></div>' for lab, key, cls in rows)
        blocks.append(f"""
<div class="note">
  <div class="nh"><span class="n">{i:02d}</span><span class="t">{E(title)}</span><span class="k">{E(kick)}</span><span class="time">{E(n["time"])}</span></div>
  {rh}
</div>""")

    page1 = f"""
<div class="notes-head">
  <div class="k">LuminaOS 1.1 · Release briefing companion</div>
  <h1>Speaker Notes</h1>
  <div class="sub">Fifteen slides, five sections each — Opening, Main, Technical, Caveat and Transition — with per-slide timings from the briefing notes. Total run time is about {mmss(total)} (sum of slide timings).</div>
</div>
<h3 style="margin-top:0">Run of show</h3>
{ros}
<div class="cols2 g3">
  <div class="callout info"><span class="t">How to use these notes</span>Each slide has one short paragraph per section. <b>Opening</b> sets the frame, <b>Main</b> is the point to land, <b>Technical</b> is the number or mechanism to have ready, <b>Caveat</b> is the honest limit to say out loud, and <b>Transition</b> hands over to the next slide.</div>
  <div class="callout warn"><span class="t">Two rules for the presenter</span>Say the caveat on every slide that has one — the briefing’s credibility rests on separating what is proven from what is pending. And never quote a number without its condition: the performance numbers are from the installed 1.1 system on a VirtualBox VM with software rendering, and the 1.1 ISO does not contain the 1.1.1 fixes.</div>
</div>
"""
    body = page1 + '<div class="section">' + "\n".join(blocks) + "</div>"
    return html_doc("LuminaOS 1.1 — Speaker Notes", css, body)

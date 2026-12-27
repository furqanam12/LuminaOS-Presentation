"""Build the LuminaOS 1.1 release briefing as a PowerPoint deck (16:9, 15 slides)."""
import os
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml.ns import qn

W, H = 1920, 1080
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pptx-img") + os.sep
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "presentation", "luminaos-1.1-briefing.pptx")

PANEL = RGBColor(0x12, 0x12, 0x1A)
PANEL2 = RGBColor(0x1B, 0x1B, 0x26)
PANEL3 = RGBColor(0x22, 0x22, 0x2E)
CHIP = RGBColor(0x1E, 0x1E, 0x2A)
CHIP_LINE = RGBColor(0x2E, 0x2E, 0x3C)
LINE = RGBColor(0x2A, 0x2A, 0x38)
TEXT = RGBColor(0xF5, 0xF5, 0xF8)
MUTED = RGBColor(0xA8, 0xA8, 0xB8)
DIM = RGBColor(0x76, 0x76, 0x8C)
ACCENT = RGBColor(0xFF, 0x37, 0x5F)
ACCENT2 = RGBColor(0xFF, 0x6B, 0x8E)
ACCENT_SOFT = RGBColor(0x29, 0x0D, 0x17)
ACCENT_LINE = RGBColor(0x4B, 0x14, 0x23)
ACCENT_TEXT = RGBColor(0xFF, 0xD7, 0xE0)
GOOD = RGBColor(0x34, 0xD3, 0x99)
GOOD_SOFT = RGBColor(0x0E, 0x2A, 0x22)
GOOD_LINE = RGBColor(0x1B, 0x5A, 0x45)
WARN = RGBColor(0xFB, 0xBF, 0x24)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Segoe UI"


def P(v):
    return Emu(int(round(v * 6350)))


def FS(px):
    return Pt(px / 2.0)


def add_slide(prs, bg="bg.jpg"):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(IMG + bg, 0, 0, width=P(W), height=P(H))
    return s


def text(s, x, y, w, h, content, size=28, color=TEXT, bold=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.15):
    box = s.shapes.add_textbox(P(x), P(y), P(w), P(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    tf.auto_size = MSO_AUTO_SIZE.NONE
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line
    if isinstance(content, str):
        content = [(content, {})]
    for t, o in content:
        r = p.add_run()
        r.text = t
        r.font.size = FS(o.get("size", size))
        r.font.bold = o.get("bold", bold)
        r.font.color.rgb = o.get("color", color)
        r.font.name = FONT
    return box


def card(s, x, y, w, h, fill=PANEL, line=LINE, radius=20, lw=1.0):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, P(x), P(y), P(w), P(h))
    sh.adjustments[0] = min(0.5, radius / float(min(w, h)))
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(lw)
    sh.shadow.inherit = False
    return sh


def circle(s, cx, cy, d, fill, label=None, size=24, color=WHITE):
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, P(cx - d / 2.0), P(cy - d / 2.0), P(d), P(d))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.fill.background()
    sh.shadow.inherit = False
    if label is not None:
        tf = sh.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        r.font.size = FS(size)
        r.font.bold = True
        r.font.color.rgb = color
        r.font.name = FONT
    return sh


def hline(s, x, y, w, color=LINE, lw=1.0):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, P(x), P(y), P(x + w), P(y))
    c.line.color.rgb = color
    c.line.width = Pt(lw)
    return c


def arrow(s, x1, y1, x2, y2, color=ACCENT2, lw=2.0, dash=True, head=True):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, P(x1), P(y1), P(x2), P(y2))
    c.line.color.rgb = color
    c.line.width = Pt(lw)
    if dash:
        c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    if head:
        ln = c.line._get_or_add_ln()
        tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
        ln.append(tail)
    return c


def header(s, y, kicker, title, lead=None, title_size=64):
    text(s, 120, y, 1680, 32, kicker, size=23, color=ACCENT2, bold=True)
    text(s, 120, y + 34, 1680, 76, title, size=title_size, color=TEXT, bold=True, line=1.0)
    if lead:
        text(s, 120, y + 114, 1560, 50, lead, size=31, color=MUTED, line=1.25)


def strip(s, y, txt, h=80):
    card(s, 120, y, 1680, h, fill=ACCENT_SOFT, line=ACCENT_LINE, radius=16)
    text(s, 148, y + 20, 1620, 44, txt, size=27, color=ACCENT_TEXT)


def caption(s, y, txt):
    text(s, 120, y, 1680, 36, txt, size=25, color=DIM)


def chip(s, x, y, label, size=22, h=38, pad=12):
    w = pad * 2 + len(label) * size * 0.50
    card(s, x, y, w, h, fill=CHIP, line=CHIP_LINE, radius=10)
    text(s, x, y + 6, w, h - 6, label, size=size, color=RGBColor(0xE7, 0xE7, 0xEE), align=PP_ALIGN.CENTER)
    return w


def chiprow(s, x, y, maxw, items, size=22, h=38, gap=9, pad=12):
    cx, cy = x, y
    for it in items:
        w = pad * 2 + len(it) * size * 0.50
        if cx + w > x + maxw and cx > x:
            cx = x
            cy += h + gap
        chip(s, cx, cy, it, size=size, h=h, pad=pad)
        cx += w + gap
    return cy + h


def badge(s, x, y, label, w=250, h=42, fill=GOOD_SOFT, line=GOOD_LINE, color=GOOD, size=20):
    card(s, x, y, w, h, fill=fill, line=line, radius=21)
    text(s, x, y + 8, w, h - 8, label, size=size, color=color, bold=True, align=PP_ALIGN.CENTER)


prs = Presentation()
prs.slide_width = P(W)
prs.slide_height = P(H)

# ---------------------------------------------------------------- 1 cover
s = add_slide(prs, "cover.jpg")
text(s, 130, 250, 1600, 40, "Release briefing \u00b7 26 December 2026", size=27, color=ACCENT2, bold=True)
text(s, 130, 292, 1600, 170, [("LuminaOS ", {"color": TEXT}), ("1.1", {"color": ACCENT2})], size=150, bold=True, line=1.0)
text(s, 130, 480, 1500, 60, "A familiar desktop. Built on Debian. In English and Urdu.", size=42, color=RGBColor(0xCF, 0xCF, 0xDB))
text(s, 130, 540, 1500, 30, "One installation image \u00b7 a custom desktop experience \u00b7 an evidence-driven approach to development", size=22, color=MUTED)
for i, (v, l) in enumerate([("2.65", "GB ISO file"), ("2,069", "packages inside"), ("65", "apps in the menu"), ("40", "/ 71 gate checks closed")]):
    x = 130 + i * 330
    card(s, x, 580, 310, 150, fill=RGBColor(0x16, 0x16, 0x20), line=RGBColor(0x33, 0x33, 0x44))
    text(s, x + 26, 594, 270, 70, v, size=54, bold=True)
    text(s, x + 26, 668, 270, 40, l, size=23, color=MUTED)
text(s, 130 + 3 * 330 + 26, 700, 270, 26, "29 untested · 2 hardware", size=18, color=MUTED)
text(s, 130, 780, 1600, 40, "Captain \u00b7 LuminaOS project", size=24, color=DIM)

# ---------------------------------------------------------------- 2 what it is
s = add_slide(prs)
text(s, 120, 150, 820, 30, "The basics", size=23, color=ACCENT2, bold=True)
text(s, 120, 184, 820, 76, "What LuminaOS is", size=64, bold=True, line=1.0)
text(s, 120, 286, 800, 100, "An operating system you can try from a USB stick or a virtual machine, and install on a disk.", size=31, color=MUTED, line=1.3)
feats = [("Built on Debian 13", "A well-known Linux base, so normal Linux programs work."),
         ("Its own desktop", "Top bar, dock, widgets, Start menu, search, lock screen."),
         ("Two languages", "English and Urdu, with a full right-to-left layout."),
         ("Designed for PCs and VMs", "BIOS and UEFI tested in VirtualBox; physical hardware validation pending.")]
fy = 410
for t, d in feats:
    card(s, 120, fy, 54, 54, fill=ACCENT_SOFT, line=ACCENT_LINE, radius=16)
    circle(s, 147, fy + 27, 14, ACCENT2)
    text(s, 196, fy - 2, 720, 40, t, size=30, bold=True)
    text(s, 196, fy + 40, 720, 50, d, size=25, color=MUTED, line=1.25)
    fy += 104
s.shapes.add_picture(IMG + "desktop-light.jpg", P(1000), P(190), width=P(800))
card(s, 1000, 190, 800, 600, fill=None, line=RGBColor(0x44, 0x44, 0x55), radius=14)
card(s, 1560, 690, 250, 86, fill=RGBColor(0x0A, 0x0A, 0x12), line=RGBColor(0x33, 0x33, 0x44), radius=16)
text(s, 1580, 700, 220, 34, "English + \u0627\u0631\u062f\u0648", size=24, bold=True)
text(s, 1580, 736, 220, 28, "2,374 keys each", size=18, color=MUTED)
strip(s, 880, "Under the hood: 2,069 packages \u00b7 65 apps \u00b7 one 2.65 GB ISO file")

# ---------------------------------------------------------------- 3 architecture
s = add_slide(prs)
header(s, 110, "Architecture", "How LuminaOS is put together")
layers = [
    ("You", ["apps", "files", "settings", "search", "notifications"], "English \u00b7 \u0627\u0631\u062f\u0648", ACCENT_SOFT, ACCENT_LINE),
    ("LuminaOS apps", ["23 built-in apps", "Python backend", "local API on :7700", "Store \u00b7 Files \u00b7 Settings \u00b7 Task Manager"], "65 apps in the menu", PANEL, RGBColor(0x4A, 0x24, 0x33)),
    ("LuminaOS shell", ["top bar", "dock", "widgets", "Start menu", "lock screen", "notifications"], "drawn by WebKitGTK", PANEL, RGBColor(0x33, 0x2A, 0x55)),
    ("Debian 13 base", ["2,069 packages", "kernel 6.12", "systemd", "polkit", "APT"], "the same base as Debian trixie", PANEL, RGBColor(0x14, 0x3A, 0x44)),
    ("Hardware or VM", ["BIOS / UEFI PC", "VirtualBox", "2 vCPU \u00b7 4 GB RAM"], "1024\u00d7768 up to 2560\u00d71600", PANEL, LINE),
]
ly = 260
for i, (name, chips, note, fill, line) in enumerate(layers):
    card(s, 120, ly, 1680, 104, fill=fill, line=line, radius=20)
    text(s, 148, ly + 34, 250, 40, name, size=29, bold=True)
    chiprow(s, 400, ly + 14, 1040, chips, size=22, h=38)
    text(s, 1380, ly + 38, 390, 34, note, size=22, color=DIM, align=PP_ALIGN.RIGHT)
    if i < 4:
        arrow(s, 960, ly + 106, 960, ly + 126, color=RGBColor(0x66, 0x66, 0x80), lw=1.5, dash=False)
    ly += 130

# ---------------------------------------------------------------- 4 build pipeline
s = add_slide(prs)
header(s, 110, "Build pipeline", "How the ISO is built")
nodes = [("Source code", "git repository"), ("build.sh", "builds the rootfs"), ("Root filesystem", "the whole system"),
         ("squashfs", "compressed system"), ("ISO file", "2.65 GB")]
for i, (t, d) in enumerate(nodes):
    x = 190 + i * 320
    hot = i == 4
    card(s, x, 280, 260, 140, fill=(ACCENT_SOFT if hot else PANEL), line=(ACCENT if hot else LINE), radius=20, lw=(2.0 if hot else 1.0))
    text(s, x, 326, 260, 40, t, size=29, bold=True, align=PP_ALIGN.CENTER)
    text(s, x, 368, 260, 34, d, size=21, color=MUTED, align=PP_ALIGN.CENTER)
    if i < 4:
        arrow(s, x + 264, 350, x + 316, 350)
arrow(s, 1600, 420, 1600, 480, dash=False, head=False)
arrow(s, 1600, 480, 1270, 480, dash=False, head=False)
arrow(s, 1270, 480, 1270, 598)
arrow(s, 1600, 480, 1600, 598)
for x, t, d in [(1120, "Try it live", "runs from the ISO"), (1450, "Install to disk", "then first boot")]:
    card(s, x, 600, 300, 110)
    text(s, x, 632, 300, 40, t, size=29, bold=True, align=PP_ALIGN.CENTER)
    text(s, x, 672, 300, 34, d, size=21, color=MUTED, align=PP_ALIGN.CENTER)
facts = [("sha256 795b7ae8\u2026", "the fingerprint every check is tied to"),
         ("2,069 packages", "Debian 13 base plus the LuminaOS parts"),
         ("2.65 GB \u00b7 25 Dec 2026", "built at 21:33 PKT, one file")]
for i, (b, d) in enumerate(facts):
    x = 120 + i * 560
    card(s, x, 780, 540, 100)
    text(s, x + 24, 798, 500, 34, b, size=26, bold=True)
    text(s, x + 24, 836, 500, 30, d, size=21, color=MUTED)

# ---------------------------------------------------------------- 5 the desktop
s = add_slide(prs)
header(s, 110, "The shell", "The desktop")
s.shapes.add_picture(IMG + "start-menu.jpg", P(120), P(250), width=P(1120))
card(s, 120, 250, 1120, 700, fill=None, line=RGBColor(0x44, 0x44, 0x55), radius=14)
for n, px, py in [("1", 0.46, 0.015), ("2", 0.024, 0.08), ("3", 0.935, 0.16), ("4", 0.60, 0.95), ("5", 0.48, 0.76)]:
    circle(s, 120 + px * 1120, 250 + py * 700, 42, ACCENT, n, size=21)
parts = [("Top bar", "App name, search, clock and status icons."),
         ("Desktop icons", "This PC, Trash, and any files you put on the desktop."),
         ("Widgets", "Clock, system meters, calendar and quick notes."),
         ("Dock", "Pinned and running apps, plus a hidden-apps chevron."),
         ("Start menu", "Apps, search, launchpad and a command palette (Ctrl+K).")]
py = 250
for i, (t, d) in enumerate(parts):
    circle(s, 1310, py + 22, 40, ACCENT, str(i + 1), size=21)
    text(s, 1352, py, 470, 36, t, size=28, bold=True)
    text(s, 1352, py + 38, 470, 60, d, size=23, color=MUTED, line=1.25)
    py += 110
caption(s, 960, "Also: control centre, notifications, lock screen, light and dark themes.")

# ---------------------------------------------------------------- 6 apps
s = add_slide(prs)
header(s, 150, "Software", "65 apps in the menu")
builtin = ["Store", "Files", "Settings", "Notepad", "Calculator", "Photos", "Task Manager", "Terminal", "Updates",
           "Security Centre", "Kali Terminal", "Maintenance", "Rescue", "Welcome", "AI Assistant",
           "Compatibility Wizard", "Performance", "Snip", "Check", "About", "Android apps", "Install System", "First-run setup"]
debian = ["Firefox", "Chromium", "LibreOffice", "GIMP", "Blender", "Kdenlive", "OBS Studio", "Audacity", "Inkscape",
          "Krita", "Darktable", "VLC", "Rhythmbox", "Thunderbird", "FileZilla", "Remmina", "GParted", "Disks",
          "Document Viewer", "Wireshark", "and 22 more"]
for i, (num, label, items) in enumerate([("23", "built by LuminaOS", builtin), ("42", "from Debian", debian)]):
    x = 120 + i * 852
    card(s, x, 330, 828, 470)
    text(s, x + 30, 356, 120, 70, num, size=64, bold=True)
    text(s, x + 150, 382, 400, 40, label, size=27, color=MUTED)
    chiprow(s, x + 30, 450, 768, items, size=24, h=44, gap=9, pad=14)
caption(s, 830, "Deep test: 58 of 65 opened on the installed system, 53 of 65 in the live session \u2014 the rest need classification.")

# ---------------------------------------------------------------- 7 store and updates
s = add_slide(prs)
header(s, 110, "Everyday use", "Store and updates")
s.shapes.add_picture(IMG + "store.jpg", P(120), P(240), width=P(720))
card(s, 120, 240, 720, 540, fill=None, line=RGBColor(0x44, 0x44, 0x55), radius=14)
s.shapes.add_picture(IMG + "updates.jpg", P(1080), P(240), width=P(720))
card(s, 1080, 240, 720, 540, fill=None, line=RGBColor(0x44, 0x44, 0x55), radius=14)
text(s, 120, 800, 720, 40, "Lumina Store", size=30, bold=True)
text(s, 120, 842, 720, 40, "Install, remove and restore apps from the catalogue.", size=24, color=MUTED)
text(s, 1080, 800, 720, 40, "Update Centre", size=30, bold=True)
text(s, 1080, 842, 720, 40, "Check for updates, install them, and see the history.", size=24, color=MUTED)
strip(s, 910, "Offline install: the installer needs no internet \u00b7 Store and updates fetch new packages online")

# ---------------------------------------------------------------- 8 security, privacy, accessibility, language
s = add_slide(prs)
header(s, 150, "For everyone", "Security, privacy, accessibility and language")
cards8 = [("Security Centre", "A checklist of system checks, polkit permissions, backups, snapshots and a rescue mode."),
          ("Privacy Centre", "Data Saver mode, and a local API protected by a token. Passwords never go on the command line."),
          ("Accessibility", "Orca screen reader, keyboard navigation with skip links, high contrast, UI scale 80\u2013150%, reduced motion."),
          ("Language", "English and Urdu, 2,374 keys each, right-to-left layout and an Urdu keyboard.")]
for i, (t, d) in enumerate(cards8):
    x = 120 + (i % 2) * 852
    y = 330 + (i // 2) * 252
    card(s, x, y, 828, 230)
    card(s, x + 30, y + 26, 54, 54, fill=ACCENT_SOFT, line=ACCENT_LINE, radius=16)
    circle(s, x + 57, y + 53, 14, ACCENT2)
    text(s, x + 30, y + 96, 760, 40, t, size=31, bold=True)
    text(s, x + 30, y + 142, 760, 80, d, size=26, color=MUTED, line=1.3)
s.shapes.add_picture(IMG + "urdu-desktop.jpg", P(120), P(830), height=P(200))
text(s, 410, 880, 1300, 80, "Urdu desktop on the installed 1.1 system \u2014 right-to-left layout, Urdu widgets, icons and search.", size=24, color=MUTED, line=1.35)

# ---------------------------------------------------------------- 9 performance
s = add_slide(prs)
header(s, 110, "Speed and stability", "Performance and reliability")
stats9 = [("1.01", "%", "idle CPU, 60 s probe median"), ("20\u2013152", " ms", "app process start \u00b7 window 0.99\u20134.62 s"),
          ("2", " h", "endurance run, 241 samples"), ("0.77", " s", "shell startup, was 1.55 s \u00b7 50.3% faster")]
for i, (v, unit, l) in enumerate(stats9):
    x = 120 + (i % 2) * 318
    y = 250 + (i // 2) * 190
    card(s, x, y, 300, 170)
    text(s, x + 24, y + 20, 260, 70, [(v, {"color": TEXT}), (unit, {"color": MUTED, "size": 24})], size=54, bold=True)
    text(s, x + 24, y + 96, 260, 60, l, size=22, color=MUTED, line=1.25)
card(s, 760, 250, 1040, 560)
text(s, 790, 272, 980, 34, "Cold launch: request \u2192 window on screen", size=24, bold=True)
text(s, 790, 306, 980, 28, "milliseconds, installed system, VirtualBox with software rendering", size=20, color=DIM)
bars9 = [("Photos", 992), ("Lumina Store", 1213), ("Calculator", 1336), ("Settings", 1383),
         ("Notepad", 2054), ("File Explorer", 2617), ("Task Manager", 4054), ("Update Centre", 4617)]
by = 350
for label, val in bars9:
    text(s, 790, by, 190, 30, label, size=22, color=MUTED)
    card(s, 990, by + 4, 660, 18, fill=RGBColor(0x1C, 0x1C, 0x26), line=None, radius=9)
    card(s, 990, by + 4, int(660 * val / 4617), 18, fill=ACCENT, line=None, radius=9)
    text(s, 1670, by, 100, 30, "{:,}".format(val), size=22, bold=True, align=PP_ALIGN.RIGHT)
    by += 54
text(s, 120, 640, 600, 150, "Quiet window 914\u2192983 MiB (\u2248 +37 MiB/h), not proven a leak. Idle RAM 72.8% on 1.1 vs 57.2% on 1.0.", size=24, color=MUTED, line=1.35)
caption(s, 830, "Also passed: low memory (196 MiB left), sleep and resume, and network off.")

# ---------------------------------------------------------------- 10 how it was tested
s = add_slide(prs)
header(s, 110, "Testing", "How it was tested")
tests = [("38", " / 38", "Boot, BIOS", "desktop in about 140 s", True),
         ("38", " / 38", "Boot, UEFI", "desktop in about 130 s", True),
         ("37", " / 37", "Install", "Calamares, offline, 14 min 29 s", True),
         ("1024\u00d7768", "", "First boot", "login screen, desktop, system check ok", True),
         ("7", " / 7", "User experience", "shortcuts, keyboard, themes, HiDPI", True),
         ("12", " checks", "Performance", "benchmarks, idle CPU, frames", True),
         ("2", " h", "Reliability", "endurance, low memory, sleep, network off", True),
         ("58", " / 65", "Deep test, installed", "opened; 28/28 settings pages", False),
         ("53", " / 65", "Deep test, live", "12 slow-start / harness-limit cases, no crashes", False)]
for i, (v, unit, t, d, ok) in enumerate(tests):
    x = 120 + (i % 3) * 560
    y = 250 + (i // 3) * 216
    card(s, x, y, 540, 196)
    text(s, x + 26, y + 18, 480, 60, [(v, {"color": (GOOD if ok else TEXT)}), (unit, {"color": MUTED, "size": 22})], size=44, bold=True)
    text(s, x + 26, y + 86, 480, 34, t, size=24, bold=True)
    text(s, x + 26, y + 124, 480, 56, d, size=21, color=MUTED, line=1.25)
    text(s, x + 460, y + 12, 56, 44, "✓" if ok else "–", size=30, color=(GOOD if ok else WARN), bold=True, align=PP_ALIGN.RIGHT)

# ---------------------------------------------------------------- 11 release gate
s = add_slide(prs)
header(s, 96, "The release gate", "40 closed \u00b7 29 implemented, untested \u00b7 2 pending hardware", "71 checks \u00b7 0 failed \u00b7 69 of 71 have some recorded evidence (97.18%)", title_size=52)
for i, (v, l, col) in enumerate([("40", "closed \u2014 recorded passing result", GOOD), ("29", "implemented, untested \u2014 runtime test pending", WARN),
                                 ("2", "pending hardware \u2014 A\u201108 install \u00b7 C\u201111 battery", ACCENT2), ("97.18", "% have some recorded evidence (69 of 71)", TEXT)]):
    x = 120 + i * 426
    card(s, x, 276, 402, 150)
    text(s, x + 26, 290, 350, 70, v, size=54, bold=True, color=col)
    text(s, x + 26, 356, 350, 64, l, size=21, color=MUTED, line=1.2)
text(s, 120, 438, 1680, 28, "green closed \u00b7 amber implemented, untested \u00b7 red pending hardware", size=19, color=DIM)
bars11 = [("A. Build and installation", 9, 4, 1, 14), ("B. Security", 5, 7, 0, 12), ("C. Performance", 9, 2, 1, 12),
          ("D. Reliability", 4, 8, 0, 12), ("E. Updates and maintenance", 5, 4, 0, 9), ("F. User experience", 8, 4, 0, 12)]
by = 474
for label, cl, un, hw, tot in bars11:
    text(s, 120, by, 400, 30, label, size=24, color=MUTED)
    card(s, 540, by + 4, 960, 20, fill=RGBColor(0x1C, 0x1C, 0x26), line=None, radius=10)
    cum = 0
    for n, col in ((cl, GOOD), (un, WARN), (hw, ACCENT)):
        if n:
            x_start = 540 + int(round(960 * cum / tot))
            cum += n
            x_end = 540 + int(round(960 * cum / tot))
            card(s, x_start, by + 4, x_end - x_start, 20, fill=col, line=None, radius=6)
    text(s, 1530, by, 270, 30, "%d \u00b7 %d \u00b7 %d" % (cl, un, hw), size=24, bold=True, align=PP_ALIGN.RIGHT)
    by += 44
chain = ["ISO sha256 795b7ae8\u2026", "\u2192", "evidence entry", "\u2192", "gate report", "\u2192", "40 closed \u00b7 29 untested \u00b7 2 hardware"]
cx = 120
for i, c in enumerate(chain):
    if c == "\u2192":
        text(s, cx, 760, 40, 34, c, size=22, color=MUTED)
        cx += 44
    else:
        w = 28 + len(c) * 11.5
        card(s, cx, 752, w, 46, fill=PANEL, line=LINE, radius=12)
        text(s, cx, 762, w, 30, c, size=22, color=(ACCENT2 if i in (0, 6) else MUTED), bold=(i in (0, 6)), align=PP_ALIGN.CENTER)
        cx += w + 14

# ---------------------------------------------------------------- 12 deep test findings
s = add_slide(prs)
header(s, 110, "After the gate", "What the deep test found")
findings = [("Task Manager: the Processes page was blank", "Defect \u00b7 fixed 1.1.1", "a3356de"),
            ("About 72 strings were not translated to Urdu", "Localisation \u00b7 fixed 1.1.1", "5e6d425"),
            ("Some failures were silently ignored", "Reliability \u00b7 fixed 1.1.1", "24f6ca4"),
            ("Kali Terminal wrote sudo errors to the log", "Permissions \u00b7 fixed 1.1.1", "07465fc"),
            ("Widget cards looked like one block in light theme", "Visual \u00b7 fixed 1.1.1", "535681f \u00b7 4fd59e6"),
            ("This PC and Trash icons looked plain", "Visual \u00b7 redesigned 1.1.1", "e630481")]
fy = 250
for a, b, c in findings:
    card(s, 120, fy, 1280, 62)
    text(s, 144, fy + 16, 700, 36, a, size=25, bold=True)
    badge(s, 880, fy + 10, b, w=250, h=42)
    text(s, 1146, fy + 18, 240, 30, c, size=20, color=DIM, align=PP_ALIGN.RIGHT)
    fy += 72
s.shapes.add_picture(IMG + "widgets-after.jpg", P(1440), P(250), width=P(200))
card(s, 1440, 250, 200, 368, fill=None, line=RGBColor(0x44, 0x44, 0x55), radius=14)
s.shapes.add_picture(IMG + "icons-disks.png", P(1660), P(262), width=P(76), height=P(76))
s.shapes.add_picture(IMG + "icons-trash.png", P(1750), P(262), width=P(76), height=P(76))
text(s, 1660, 356, 200, 80, "New icons and glass widgets on 1.1.1", size=22, color=MUTED, line=1.25)
caption(s, 720, "One functional defect, plus localisation, reliability and polish fixes \u2014 all on branch 1.1.1, none in the 1.1 ISO yet.")

# ---------------------------------------------------------------- 13 what is still open
s = add_slide(prs)
header(s, 150, "Not done yet", "What is still open")
card(s, 120, 330, 828, 240)
text(s, 150, 352, 760, 30, "Needs real hardware", size=20, color=ACCENT2, bold=True)
text(s, 150, 386, 760, 40, "Two checks cannot run in a VM", size=31, bold=True)
text(s, 150, 434, 760, 120, [("A-08", {"bold": True, "color": TEXT}), (" installation on a physical PC, and ", {}),
                              ("C-11", {"bold": True, "color": TEXT}),
                              (" battery behaviour on a laptop. Real graphics, Wi-Fi and audio were never tested either.", {})],
     size=26, color=MUTED, line=1.3)
card(s, 972, 330, 828, 240)
text(s, 1002, 352, 760, 30, "Not in the 1.1 ISO", size=20, color=ACCENT2, bold=True)
text(s, 1002, 386, 760, 40, "The 1.1.1 fixes live in the source branch", size=31, bold=True)
text(s, 1002, 434, 760, 120, "Shipping them needs a new build and a re-test. The 1.1 ISO still has the blank Task Manager Processes page.",
     size=26, color=MUTED, line=1.3)
tl_y = 650
hline(s, 120, tl_y, 1680, color=RGBColor(0x44, 0x44, 0x55), lw=2)
tl = [("1.0", "the first release", True), ("1.1", "25 Dec - the ISO", True),
      ("1.1.1", "26 Dec - fixes", True), ("Next", "build ~2 h - re-test ~2.5 h", False)]
for i, (b, sub, done) in enumerate(tl):
    x = 120 + i * 420
    circle(s, x + 10, tl_y, 20, (ACCENT if done else RGBColor(0x2A, 0x2A, 0x38)))
    text(s, x, tl_y + 24, 420, 40, b, size=28, bold=True, color=(TEXT if done else DIM))
    text(s, x, tl_y + 66, 400, 30, sub, size=22, color=MUTED)

# ---------------------------------------------------------------- 14 how to use it
s = add_slide(prs)
header(s, 110, "Using it", "How to use it")
steps = [("VirtualBox", "Start the ready VM", "The VM is called LuminaOS 1.1: 4 GB RAM, 2 CPUs, 20 GB disk. User furqan. OpenSky is already installed."),
         ("ISO file", "E:\\LuminaOS\\Artifacts\\LuminaOS-1.1-amd64.iso", "2.65 GB. The .sha256 and .manifest.json files sit next to it. Older builds are in Artifacts\\archive."),
         ("A friend", "Give only the ISO", "In VirtualBox: Linux, Debian 64-bit, 4 GB RAM, 20 GB disk, attach the ISO, then Try or Install. No key or account is needed.")]
sy = 250
for i, (when, t, d) in enumerate(steps):
    card(s, 120, sy, 1680, 130)
    card(s, 148, sy + 38, 52, 52, fill=ACCENT_SOFT, line=ACCENT_LINE, radius=16)
    text(s, 148, sy + 50, 52, 34, str(i + 1), size=26, bold=True, color=ACCENT2, align=PP_ALIGN.CENTER)
    text(s, 224, sy + 14, 1500, 26, when, size=20, color=ACCENT2, bold=True)
    text(s, 224, sy + 40, 1500, 40, t, size=30, bold=True)
    text(s, 224, sy + 82, 1540, 40, d, size=25, color=MUTED)
    sy += 146
folders = [("E:\\LuminaOS\\Source", "the source code"), ("E:\\LuminaOS\\Artifacts", "the ISO, checksum, older builds"),
           ("E:\\LuminaOS\\VMs", "the VirtualBox disk"), ("E:\\LuminaOS\\Docs", "documents and reports"),
           ("E:\\LuminaOS\\Archive", "LuminaOS 1.0 and FURO OS"), ("E:\\LuminaOS\\tmp", "scratch files")]
for i, (p, d) in enumerate(folders):
    x = 120 + (i % 2) * 852
    y = 720 + (i // 2) * 76
    card(s, x, y, 828, 64)
    text(s, x + 22, y + 18, 330, 30, p, size=22, bold=True)
    text(s, x + 360, y + 18, 450, 30, d, size=22, color=MUTED)

# ---------------------------------------------------------------- 15 remember this
s = add_slide(prs)
header(s, 110, "The short version", "Remember this")
take = [[("LuminaOS 1.1", {"bold": True, "color": TEXT}), (" is a complete Linux desktop on Debian 13, shipped as one 2.65 GB ISO.", {})],
        [("40 closed", {"bold": True, "color": TEXT}), (", 29 implemented but untested, 2 pending hardware \u2014 69 of 71 have some recorded evidence (97.18%), ", {}), ("0 failed", {"bold": True, "color": TEXT}), (".", {})],
        [("The deep test found ", {}), ("one functional bug", {"bold": True, "color": TEXT}),
         (" (Task Manager Processes page) \u2014 fixed on branch 1.1.1.", {})],
        [("The 1.1 ISO does ", {}), ("not", {"bold": True, "color": TEXT}),
         (" include the 1.1.1 fixes yet; a new build and re-test is the next step.", {})],
        [("Every number ties back to the ISO's ", {}), ("sha256", {"bold": True, "color": TEXT}), (" \u2014 evidence file \u2192 gate report.", {})]]
ty = 250
for i, runs in enumerate(take):
    card(s, 120, ty, 42, 42, fill=ACCENT_SOFT, line=ACCENT_LINE, radius=12)
    text(s, 120, ty + 8, 42, 30, str(i + 1), size=22, bold=True, color=ACCENT2, align=PP_ALIGN.CENTER)
    text(s, 184, ty + 2, 1600, 44, runs, size=28, color=TEXT)
    ty += 58
gloss = [("ISO", "one file that holds the whole installer disc"), ("Live session", "running from the ISO without installing"),
         ("squashfs", "the compressed, read-only filesystem inside the ISO"), ("Gate", "the 71-point release checklist"),
         ("Evidence", "a real test result tied to the ISO by its sha256"), ("sha256", "a fingerprint of a file"),
         ("VM", "a virtual computer, here made with VirtualBox"), ("Branch 1.1.1", "where fixes made after the 1.1 build are kept")]
gy = 580
for i, (term, meaning) in enumerate(gloss):
    x = 120 + (i % 2) * 852
    y = gy + (i // 2) * 46
    text(s, x, y, 200, 30, term, size=22, color=ACCENT2, bold=True)
    text(s, x + 190, y, 640, 30, meaning, size=22, color=MUTED)

from lxml import etree
for sl in prs.slides:
    sld = sl._element
    trans = etree.SubElement(sld, qn("p:transition"))
    etree.SubElement(trans, qn("p:fade"))


NOTES15 = [
    "LuminaOS 1.1 is a complete Linux desktop, shipped as one 2.65 GB ISO. Gate: 40 closed, 29 implemented but untested, 2 pending hardware; 69 of 71 have some recorded evidence (97.18%), 0 failed. This briefing covers the 1.1 ISO only; fixes on branch 1.1.1 are not inside it.",
    "It is Debian 13 plus its own desktop shell. English and Urdu. Designed for PCs and VMs: BIOS and UEFI are tested in VirtualBox; physical hardware validation is pending.",
    "Five layers: you, the LuminaOS apps, the shell, the Debian base, the hardware or VM. The shell is drawn by WebKitGTK; the apps talk to a local API on port 7700.",
    "Source code to build.sh to root filesystem to squashfs to the ISO. The same ISO can be tried live or installed to a disk. Every check is tied to this ISO by its sha256.",
    "The shell is its own desktop: top bar, icons, widgets, dock, Start menu. Plus control centre, notifications, lock screen and themes.",
    "65 apps: 23 built by LuminaOS, 42 from Debian.",
    "Store installs and removes apps; Update Centre checks and installs updates. The OS installs offline; Store and updates fetch new packages online.",
    "Security Centre, Privacy Centre, accessibility and two languages. Orca screen reader, keyboard navigation, high contrast, UI scale 80-150%.",
    "Idle CPU median 1.01% over a 60 s probe (LuminaBench 60 samples: 0.0% median, 1.3% mean). App process starts in 20-152 ms; window appears in 0.99-4.62 s. Shell startup went 1.55 s to 0.77 s (50.3% faster). Endurance: 241 samples over 2 hours; quiet window 914\u2192983 MiB (\u2248 +37 MiB/h), not proven a leak. Idle RAM 72.8% on 1.1 vs 57.2% on 1.0.",
    "Nine test groups on the final ISO: boot, install, first boot, UX, performance, reliability, deep test.",
    "71 checks: 40 closed, 29 implemented but untested, 2 pending hardware (A-08, C-11), 0 failed. 69 of 71 have some recorded evidence tied to the ISO by sha256 (97.18%) \u2014 not a runtime-pass count.",
    "One functional defect: the Task Manager Processes page was blank, plus localisation, reliability and polish items. All fixed on branch 1.1.1.",
    "Open: 29 implemented checks need runtime tests, real hardware for A-08 and C-11, and a new build to ship the 1.1.1 fixes.",
    "The VM is ready. The ISO is in E:\\LuminaOS\\Artifacts. A friend only needs the ISO.",
    "Five things to remember, plus the words people will use. Every number ties back to the ISO's sha256."
]

for _i, _sl in enumerate(prs.slides):
    _sl.notes_slide.notes_text_frame.text = NOTES15[_i]

prs.save(OUT)
print("saved", OUT, len(prs.slides._sldIdLst), "slides")

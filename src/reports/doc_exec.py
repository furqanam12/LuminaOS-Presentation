# -*- coding: utf-8 -*-
"""LuminaOS-Executive-Summary.html — exactly one A4 page."""
from common import *


def build():
    css = BASE_CSS + """
@page {
  size: A4;
  margin: 10.5mm 13mm 10.5mm 13mm;
  @bottom-left { content: "LuminaOS 1.1 · Executive Summary · 26 December 2026"; font: 500 6.6pt "Segoe UI", sans-serif; color: #8a90a0; vertical-align: top; padding-top: 2.2mm; }
  @bottom-right { content: "ISO sha256 795b7ae8…0993 · Page " counter(page) " of " counter(pages); font: 600 6.6pt "Segoe UI", sans-serif; color: #565c6c; vertical-align: top; padding-top: 2.2mm; }
}
.exec { font-size: 8.6pt; line-height: 1.35; }
.exec .top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.4pt solid #171a22; padding-bottom: 1.8mm; margin-bottom: 3.2mm; }
.exec .top .l { font-size: 7.4pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: #d92b50; }
.exec .top .r { font-size: 7.4pt; color: #565c6c; letter-spacing: .03em; }
.exec .kpis { margin: 0 0 2.8mm; gap: 2.2mm; }
.exec .kpi { padding: 2.0mm 2.6mm 1.9mm; }
.exec .kpi .v { font-size: 19.5pt; }
.exec .kpi .l { font-size: 7.3pt; }
.exec .cols2 { gap: 5.5mm; }
.exec .what { font-size: 8.4pt; line-height: 1.36; margin-bottom: 2mm; }
.exec .next { display: grid; grid-template-columns: 30mm 1fr; gap: 3mm; align-items: center; border: 0.6pt solid #dfe2ea; border-left: 3pt solid #d92b50; background: #fbfbfc; padding: 2.0mm 3mm; margin-top: 2.2mm; }
.exec .next .k { font-size: 7pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: #d92b50; }
.exec .next .b { font-size: 9.2pt; line-height: 1.38; }
.exec .src { margin-top: 1.8mm; padding-top: 1.2mm; border-top: 0.5pt solid #dfe2ea; font-size: 6.9pt; color: #6a7080; line-height: 1.35; }
"""
    body = f"""
<div class="exec">
  <div class="top"><span class="l">LuminaOS 1.1 · Executive Summary</span><span class="r">Release briefing companion · 26 December 2026</span></div>
  <h1>LuminaOS 1.1 — Executive Summary</h1>
  <p class="sub">A complete Linux desktop on Debian 13, shipped as one 2.65 GB ISO — VM-validated, with physical hardware validation still pending.</p>
  <div class="verdict"><span class="vt">Verdict</span><span class="vb"><b>40 of 71 gate checks closed, 29 implemented but untested, 2 pending hardware (69 of 71 have some recorded evidence, 97.18%), 0 failed.</b> The gate labels the release <b>NOT READY FOR STABLE</b>. The 1.1 ISO does not yet include the 1.1.1 fixes.</span></div>
  <div class="kpis">
    <div class="kpi"><div class="v">2.65 <small>GB</small></div><div class="l">one ISO file — 2,653,388,800 bytes · sha256 795b7ae8…0993</div></div>
    <div class="kpi"><div class="v">2,069</div><div class="l">packages inside — Debian 13 base plus LuminaOS</div></div>
    <div class="kpi"><div class="v">65 <small>apps</small></div><div class="l">{N_BUILTIN} built by LuminaOS + {N_DEBIAN} from Debian, in one menu</div></div>
    <div class="kpi"><div class="v">40 <small>/ 71</small></div><div class="l">gate checks closed — 29 implemented, untested · 2 pending hardware · 0 failed</div></div>
    <div class="kpi"><div class="v">1.01<small>%</small></div><div class="l">idle CPU median, 60 s probe · LuminaBench 0.0% median</div></div>
    <div class="kpi"><div class="v">2 <small>h ·</small> 241</div><div class="l">endurance run, samples every 30 s · no sustained upward trend</div></div>
  </div>
  <div class="cols2">
    <div>
      <h3>What it is</h3>
      <p class="what">LuminaOS 1.1 is an operating system you can try from a USB stick or a virtual machine, and install on a disk. Debian 13 supplies the kernel, 2,069 packages, systemd, polkit, APT and the installer base. On top sits LuminaOS’s own desktop — top bar, dock, widgets, Start menu, search, notifications and lock screen — plus 23 built-in entries (20 apps + Android apps, Install System, First-run setup), a local API on port 7700, and English and Urdu with a full right-to-left layout. It is not a new kernel or package manager: it is a desktop experience and a release process built on Debian.</p>
      <h3>What is proven</h3>
      <ul class="tight">
        <li><b>Boots live on BIOS and UEFI:</b> 38/38 checks each; desktop in about 140 s (BIOS) and 130 s (UEFI).</li>
        <li><b>Installs offline to disk:</b> 37/37 Calamares jobs in 14 min 29 s; first boot at 1024×768; media removal verified.</li>
        <li><b>UX 7/7:</b> shortcuts, keyboard navigation, light/dark themes, 1366×768, 1920×1080 and 2560×1600, Store install/remove/restore, Update Centre check/install/history.</li>
        <li><b>Deep test:</b> 58/65 apps opened on the installed system and 28/28 Settings pages; 53/65 apps in the live session — the 12 live misses are slow-start / harness-limit cases on the 2 GB live VM, none a crash.</li>
        <li><b>Performance:</b> idle CPU 1.01% median (60 s probe) and 0.0% median (LuminaBench); app process 20–152 ms; window 0.99–4.62 s cold; shell startup 1.55 → 0.77 s (50.3% faster); memory 72.8% used, PSS 1,136.7 MiB across 23 processes; frames 17.6–35.5 fps combined.</li>
        <li><b>Reliability:</b> survived low memory (196.7 MiB free, API answered, shell alive, no OOM); suspend/resume kept the same boot id and shell pid; network off left the API and shell working and reconnect restored everything.</li>
        <li><b>Endurance:</b> 2 h, 241 samples; quiet-window memory 914.2 → 983.2 MiB (905.7–987.2, median 951.3) — an oscillating band, no monotonic climb.</li>
      </ul>
    </div>
    <div>
      <h3>What is pending</h3>
      <ul class="tight">
        <li><b>Two gate checks are pending hardware:</b> A-08 physical installation, C-11 battery behaviour.</li>
        <li><b>Hardware never tested:</b> physical graphics, Wi-Fi, audio, Bluetooth, multi-display, USB peripherals, battery/AC events, backlight keys, suspend/hibernate on a real laptop, touchpad gestures, printers.</li>
        <li><b>29 checks are implemented but untested:</b> the code or spec exists and the source condition holds, but the runtime test is still pending; 31 runtimePending in total. 69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count.</li>
        <li><b>The 1.1 ISO lacks the 1.1.1 fixes:</b> 8 commits on branch 1.1.1 (head 4fd59e6) — including the blank Task Manager Processes page fix (a3356de), ~72 Urdu strings (5e6d425), swallowed backend errors (24f6ca4), Kali Terminal sudo noise (07465fc), widget cards (535681f, 4fd59e6) and desktop icons (e630481).</li>
        <li><b>Not signed, not reproducible:</b> no GPG-signed ISO; reproducible builds not verified; 8/24/72 h endurance milestones not reached; every performance number is a VM number with software rendering.</li>
        <li><b>Memory footprint grew:</b> 72.8% used on 1.1 vs 57.2% on 1.0, with 315 MiB swapped on the 2 GB VM.</li>
      </ul>
    </div>
  </div>
  <div class="next"><div class="k">Next step</div><div class="b">Rebuild from branch 1.1.1 (<b>~2 h</b>) and re-test (<b>~2.5 h</b>) to ship the 8 fixes as 1.1.1; validate <b>A-08</b> and <b>C-11</b> on physical hardware to close the last two gate checks.</div></div>
  <div class="src">Every number ties to ISO sha256 795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993 · evidence in release/evidence · gate report {E(GATE_GEN)} · full detail in LuminaOS-Technical-Report.pdf</div>
</div>
"""
    return html_doc("LuminaOS 1.1 — Executive Summary", css, body)

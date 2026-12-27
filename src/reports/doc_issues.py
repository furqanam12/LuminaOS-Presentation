# -*- coding: utf-8 -*-
"""LuminaOS-Known-Issues.html — 2–3 A4 pages."""
from common import *


def build():
    css = BASE_CSS + page_css("LuminaOS 1.1 — Known Issues & Limitations", f"ISO {SHA_SHORT} · 2,653,388,800 bytes · 2,069 packages · 65 apps", cover=False,
                              header_right="26 December 2026")
    css += """
.ki-head { border-top: 1.5pt solid #171a22; padding-top: 2mm; margin-bottom: 2.2mm; }
.ki-head .k { font-size: 7.4pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: #d92b50; }
.ki-head h1 { font-size: 23pt; letter-spacing: -0.025em; line-height: 1.08; margin: 1mm 0 1.4mm; }
.ki-head .sub { font-size: 9.6pt; color: #3d4352; max-width: 170mm; }
.verdict { display: flex; gap: 3mm; align-items: center; border: 0.6pt solid #dfe2ea; border-left: 3pt solid #c4860f; background: #fffaf0; padding: 2.0mm 3mm; margin: 0 0 2.4mm; }
.verdict .vt { font-size: 7pt; text-transform: uppercase; letter-spacing: .09em; font-weight: 700; color: #855600; white-space: nowrap; }
.verdict .vb { font-size: 8.6pt; line-height: 1.38; }
.lim { border: 0.6pt solid #dfe2ea; border-left: 2.4pt solid #d92b50; background: #fff; padding: 2.3mm 2.8mm; break-inside: avoid; margin-bottom: 2.4mm; }
.lim h4 { margin: 0 0 1mm; font-size: 8.4pt; text-transform: none; letter-spacing: 0; color: #0f1118; }
.lim p { font-size: 8.2pt; line-height: 1.4; margin: 0; }
.lim.warn { border-left-color: #c4860f; }
.lim.info { border-left-color: #2a6aa8; }
"""
    findings = [
        ("1", "Task Manager → Processes page blank", "Functional defect", "a3356de", "Fixed on branch 1.1.1 — still present in the shipped 1.1 ISO"),
        ("2", "About 72 UI strings not translated to Urdu", "Localisation", "5e6d425", "Fixed on branch 1.1.1 — not in the 1.1 ISO"),
        ("3", "Some failures silently ignored (6 backend sites)", "Reliability", "24f6ca4", "Fixed on branch 1.1.1 — not in the 1.1 ISO"),
        ("4", "Kali Terminal wrote sudo errors to the log (+ greeter CRITICAL line)", "Permissions / logging", "07465fc", "Fixed on branch 1.1.1 — not in the 1.1 ISO"),
        ("5", "Widget cards looked like one block in the light theme", "Visual", "535681f · 4fd59e6", "Fixed on branch 1.1.1 — not in the 1.1 ISO"),
        ("6", "This PC and Trash icons looked plain", "Visual", "e630481", "Redesigned on branch 1.1.1 — not in the 1.1 ISO"),
    ]
    find_html = table([("#", "r"), ("Finding (deep test)", ""), ("Category", ""), ("Commit(s)", ""), ("Status", "")],
                      [[a, f"<b>{E(b)}</b>", E(c), f'<span class="mono">{d}</span>', E(e)] for a, b, c, d, e in findings],
                      cls="compact", widths=["6mm", "56mm", "27mm", "25mm", "66mm"])
    shipped = [
        ("Task Manager → Processes page is blank", "The row renderer inside <span class=\"mono\">R.proc</span> in <span class=\"mono\">src/ui/apps/taskmgr.html</span> was named <span class=\"mono\">tr</span>, shadowing the <span class=\"mono\">tr()</span> translation helper, so every poll threw a TypeError and no process rows rendered.", "a3356de", "Yes — shipped"),
        ("Kali Terminal first-run sudo journal noise", "<span class=\"mono\">lumina-terminal --kali</span> ran sudo without a TTY to install <span class=\"mono\">/usr/local/bin/kali-tools</span>, adding <span class=\"mono\">pam_unix(sudo:auth)</span> error lines to the journal on first launch (6 new err lines).", "07465fc", "Yes — shipped"),
        ("Greeter CRITICAL log line", "A misplaced <span class=\"mono\">lightdm_greeter_set_resettable()</span> call in <span class=\"mono\">system/usr/libexec/lumina/lumina-greeter.py</span> logged a CRITICAL on every greeter start.", "07465fc", "Yes — shipped"),
    ]
    shipped_html = table([("Issue in the shipped 1.1 ISO", ""), ("Detail", ""), ("Fixed on 1.1.1", ""), ("In 1.1 ISO?", "")],
                         [[f"<b>{a}</b>", b, f'<span class="mono">{c}</span>', badge("Yes", "b-iso") if d.startswith("Yes") else E(d)] for a, b, c, d in shipped],
                         cls="compact", widths=["36mm", "86mm", "22mm", "36mm"])
    pending = [
        ("A-08", "Physical installation verified", "Requires physical hardware test — the install has only been exercised in VirtualBox (BIOS, 20 GB VDI).", "Install the ISO on a physical PC and record the log/screenshot with iso_sha256."),
        ("C-11", "Battery behavior tested", "Pending physical laptop test — the VM has no battery; battery/AC events and backlight keys are untested.", "Measure battery drain and AC behaviour on a laptop with evidence."),
    ]
    pend_html = table([("ID", ""), ("Requirement", ""), ("Why it is pending", ""), ("What would close it", "")],
                      [[f'<b class="mono">{a}</b>', f"<b>{b}</b>", E(c), E(d)] for a, b, c, d in pending],
                      cls="compact", widths=["11mm", "36mm", "72mm", "61mm"])
    hw = ["Physical graphics", "Wi-Fi", "Audio", "Bluetooth", "Multi-display", "USB peripherals", "Battery / AC events",
          "Backlight keys", "Suspend / hibernate on a real laptop", "Touchpad gestures", "Printers / scanners", "Secure Boot"]
    hw_html = "".join(f'<span class="pill red">{E(x)}</span>' for x in hw)
    not_ex = ["LUKS", "btrfs snapshots", "Orca screen reader", "Waydroid", "CUPS printing", "Bluetooth pairing",
              "Audio output switching", "User creation", "Wine", "Daily-driver application launch flows"]
    not_ex_html = "".join(f'<span class="pill amber">{E(x)}</span>' for x in not_ex)
    src_only_names = {c["id"]: c["requirement"] for c in gate_checks}
    src_only_html = "".join(f'<span class="pill">{cid} {E(src_only_names[cid])}</span>' for cid in source_only_ids)
    fw_not = "firmware-qcom-soc (~305 MB installed, ARM laptops), firmware-nvidia-tesla-535-gsp (server GPUs), firmware-b43-installer (needs network during install), printer/scanner firmware and TV-capture firmware"

    page1 = f"""
<div class="ki-head">
  <div class="k">LuminaOS 1.1 · Release briefing companion</div>
  <h1>Known Issues &amp; Limitations</h1>
  <div class="sub">The honest register: what is wrong in the shipped 1.1 ISO, what is fixed on branch 1.1.1 but not yet shipped, which checks are pending, and what has never been tested.</div>
</div>
<div class="verdict"><span class="vt">Verdict</span><span class="vb"><b>NOT READY FOR STABLE</b> — 40 of 71 gate checks closed, 29 implemented but untested, 2 pending hardware (69 of 71 have some recorded evidence, 97.18%), 0 failed. The shipped 1.1 ISO has one functional defect (Task Manager Processes page blank) plus two minor log issues; all are fixed on branch 1.1.1, none are in the ISO.</span></div>

<h2 class="sec"><span class="num">01</span>Defect register — 6 findings</h2>
<p class="lede">Findings from the static and runtime deep tests, with the branch-1.1.1 commit that addresses each one. The eighth commit on the branch, <span class="mono">a56ac72</span>, updates release test assertions for the final ISO docs and is not a defect fix.</p>
{find_html}
<div class="callout warn"><span class="t">Status of every fix</span>A fix in the source branch is not a verified release fix. Branch 1.1.1 is at <span class="mono">4fd59e6</span> (8 commits); master is the release state at <span class="mono">09c92d1</span>; docs commit <span class="mono">edaf574</span> lists all 8. None of them are inside ISO 795b7ae8 (git revision 226bf53). Shipping them needs a new build (~2 h) and a re-test (~2.5 h).</div>

<h2 class="sec"><span class="num">02</span>Known issues in the shipped 1.1 ISO</h2>
{shipped_html}

<h2 class="sec"><span class="num">03</span>Observations from the deep test — not defects</h2>
<ul class="tight">
  <li><b>Live Settings → Sound page logged a WebKit internal error (minor).</b> Pass B: the page opened (2.4 s) and rendered, but <span class="mono">app-settings.log</span> gained two “WebKit encountered an internal error” lines, so the harness marked the page FAIL. Not reproduced on the installed system (28/28).</li>
  <li><b>The 2 GB live session is slow and can freeze after a long app sweep.</b> It is 5–10× slower than the installed system (built-in apps 2–46 s vs 0.6–3 s; heavy apps 20–60 s). After 64 apps in one boot (pass A) the shell froze at app 65 (Wireshark); a fresh boot (pass B) works. The live root is a tmpfs overlay with no swap — a live-session limit on 2 GB, not an app crash.</li>
  <li><b>Idle lock starts a new session on unlock — investigated; lock path works.</b> The 20:33:20 UTC event in LUMI-63 was a session exit after a cancelled Calamares polkit prompt, not an idle lock; the suspend/resume lock returned to the existing session 2.</li>
</ul>
"""

    page2 = f"""
<div class="section">
<h2 class="sec"><span class="num">04</span>Pending hardware checks — 2</h2>
<p class="lede">These are the only two checks with no recorded evidence at all. They are not failures: pending hardware means the check needs a physical machine, not a VM.</p>
{pend_html}

<h2 class="sec"><span class="num">05</span>Untested hardware areas</h2>
<p class="lede">Never exercised on real hardware — the VirtualBox VM has no touchpad (only a tablet/mouse), no cpufreq driver and no hardware backlight.</p>
<div style="margin-bottom:2mm">{hw_html}</div>
<p class="small"><b>Firmware not shipped</b> (install from Debian non-free-firmware if a device needs it): {E(fw_not)}. Shipped firmware includes firmware-linux-nonfree, firmware-iwlwifi, firmware-realtek, firmware-atheros, firmware-brcm80211, firmware-sof-signed, firmware-intel-graphics/sound/misc, firmware-mediatek, firmware-cirrus, firmware-nvidia-gsp, intel-microcode and amd64-microcode.</p>

<h2 class="sec"><span class="num">06</span>Implemented, untested — runtime verification pending (29)</h2>
<p class="lede">These checks pass from the repository tree (the code or spec exists and the source condition holds) but have no runtime record on the final ISO. With the 2 pending-hardware checks above, the gate reports 31 runtimePending.</p>
<div style="margin-bottom:2mm">{src_only_html}</div>
<p class="small"><b>LuminaBench families still pending:</b> BootBench, LoginBench, LaunchBench, FrameBench, SearchBench, StoreBench, RecoveryBench, BatteryBench, SuspendBench, StabilityBench — reported Pending until measured on a declared reference machine.</p>

<h2 class="sec"><span class="num">07</span>Not exercised on the final ISO, not signed, not reproducible</h2>
<div style="margin-bottom:1.6mm">{not_ex_html}</div>
<ul class="tight">
  <li><b>No GPG-signed ISO.</b> A-03 records that signing/verification tooling exists but no signed ISO has been built; there is no detached <span class="mono">.iso.asc</span>. Checksums prove file consistency, not who built it.</li>
  <li><b>Reproducible builds are not verified.</b> Manifests record source revision, build time and SBOM for comparison only.</li>
  <li><b>Endurance milestones 8 h / 24 h / 72 h were not reached.</b> Only the 2 h run exists (see §08).</li>
  <li><b>Physical hardware performance is not measured.</b> Every performance number is from VirtualBox with software rendering (llvmpipe).</li>
</ul>
</div>
"""

    page3 = f"""
<div class="section">
<h2 class="sec"><span class="num">08</span>Honest limitations</h2>
<p class="lede">The caveats that matter most when reading the numbers — stated plainly so they are not lost behind the headline figures.</p>
<div class="lim warn">
  <h4>VM numbers, not hardware numbers</h4>
  <p>Every performance figure was measured on the installed 1.1 system in VirtualBox 7.2.22 — 2 vCPU, 2048 MB RAM, VBoxSVGA 128 MB, llvmpipe software rendering, 1024×768 — on an Intel Core i7-7500U host. Physical hardware performance has not been measured. The 1.0 baseline ran live from the ISO (tmpfs overlay) while 1.1 ran from an installed ext4 disk, so FileBench is not like-for-like, and the 1.0 PSS probe under-counted WebKit processes.</p>
</div>
<div class="lim warn">
  <h4>2 h endurance is not proof of no leak</h4>
  <p>The run lasted 2 h with 241 samples every 30 s. The quiet window (18:00–19:14Z, 149 samples) shows memory oscillating in a band — 914.2 → 983.2 MiB, min 905.7, max 987.2, median 951.3 — with no monotonic climb, and processes 140–144, FDs 4,480–4,640. The tool’s verdict is “observed”; it never certifies a pass automatically. The early window included the performance suite and UX probes (memory max 1,681.2 MiB, CPU max 91.44%), background network was 0 bytes per sample except while a leftover Firefox window was open (max 37.9 MB). Two hours shows no leak appeared in this run — not that none exists.</p>
</div>
<div class="lim warn">
  <h4>The 1.1 ISO lacks the 1.1.1 fixes</h4>
  <p>All 8 commits on branch 1.1.1 (head 4fd59e6) are post-ISO: the Task Manager Processes page fix (a3356de), ~72 Urdu strings and accessibility/UI error handling (5e6d425), swallowed backend errors (24f6ca4), Kali Terminal sudo noise and the greeter CRITICAL line (07465fc), widget cards (535681f, 4fd59e6), desktop icons (e630481), and release test assertions (a56ac72). The shipped ISO 795b7ae8 (git revision 226bf53) still has the blank Processes page. Shipping them needs a rebuild (~2 h) and a re-test (~2.5 h).</p>
</div>
<div class="lim info">
  <h4>Offline scope</h4>
  <p>The operating-system install is offline: Calamares completed 37/37 jobs in 14 min 29 s with the VM network adapter removed (only <span class="mono">lo</span>, no route), and the installed system booted with no network. Store and updates need a connection to fetch new packages; the offline case covered is the archived previous release (E-06). Offline, Update Centre returns gracefully (ok true, count 0, 2.79 s) and Store serves the local catalogue — it cannot install new packages.</p>
</div>
<div class="lim info">
  <h4>Memory footprint grew</h4>
  <p>Idle RAM use is 72.8% on 1.1 vs 57.2% on 1.0 (1,436.5 MiB of 1,973.6 MiB; 537.2 MiB available), with 315 MiB swapped on the 2 GB VM. Lumina PSS is 1,136.7 MiB across 23 processes (shell + WebKit). The low-memory test survived with 196.7 MiB free and no OOM lines, but 1.1 keeps a bigger cache and leans on swap on a 2 GB machine.</p>
</div>
<div class="lim info">
  <h4>Evidence coverage is not readiness</h4>
  <p>40 checks are closed (a recorded passing result exists), 29 are implemented but untested (runtime test pending), and 2 are pending hardware — the gate verdict is NOT READY FOR STABLE. 69 of 71 have some recorded evidence (97.18%), 0 failed; that is not a runtime-pass count. 28 checks are runtime-evidenced, 41 source-evidenced (29 still runtimePending), and 2 have no evidence level.</p>
</div>
<div class="lim">
  <h4>Security and architecture limits</h4>
  <p>Native X11/GTK apps are not sandboxed and per-app camera/mic permissions are not enforceable; Wayland is not implemented (X11 + XRender compositing is the supported path); Secure Boot is not claimed as tested; Android (Waydroid) is experimental; Wine is best-effort; AI Assistant needs a user-supplied key; full-screen magnification is partial; native GTK/X11 apps stay English; and the API token bootstrap is not a local-process boundary — any same-user process (or a forged same-origin header) can fetch the session token.</p>
</div>
<div class="lim">
  <h4>Live-session limits</h4>
  <p>The 2 GB live session is 5–10× slower than the installed system and froze after 64 apps in one boot (pass A); a fresh boot (pass B) works. The live Sound page logged a WebKit internal error once (installed: 28/28). The live run needed two passes to cover all 65 apps and the Settings pages.</p>
</div>
<div class="callout good"><span class="t">What would change the verdict</span>Ship 1.1.1 (rebuild ~2 h + re-test ~2.5 h); validate A-08 and C-11 on real hardware; run the 8/24/72 h endurance milestones; sign the ISO; clear the 29 implemented-but-untested checks with runtime evidence.</div>
</div>
"""
    body = page1 + page2 + page3
    return html_doc("LuminaOS 1.1 — Known Issues & Limitations", css, body)

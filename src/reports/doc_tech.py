# -*- coding: utf-8 -*-
"""LuminaOS-Technical-Report.html"""
from common import *

RUNTIME_SHORT = {
    "A-01": "ISO rebuilt from patched 8916ec5 rootfs (git 226bf53); mksquashfs + grub-mkrescue rc=0; sha256sum -c OK",
    "A-04": "VirtualBox BIOS, DVD-only, 2048 MB / 2 vCPU: GRUB → live desktop; validate-guest 38/38; desktop at 140 s",
    "A-05": "VirtualBox EFI, DVD-only, 2048 MB / 2 vCPU: EFI GRUB → live desktop; validate-guest 38/38; desktop at 130 s",
    "A-06": "Live session (BIOS + UEFI): validate-guest 38/38; Calculator opened via API; 65-app catalogue",
    "A-07": "Calamares to blank 20 GB VDI (ext4, MSDOS, /dev/sda): 37/37 jobs, completion succeeded",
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
SOURCE_SHORT = {
    "E-01": "packaging/build-packages.sh defines versioned .deb set; 6 packages built; runtime install evidence pending",
}
SRC_SHORT = {
    "A-02": "Build manifest recorded", "A-03": "Release artifacts authenticated", "A-11": "Live defaults absent", "A-12": "Personal account created",
    "B-02": "Sensitive ops authorized", "B-04": "Session isolation", "B-05": "WebKit security config", "B-06": "Login protection",
    "B-07": "Screen locking", "B-08": "Credentials protected", "B-10": "Security update delivery",
    "C-04": "Independent measurement", "C-09": "Wallpaper memory",
    "D-01": "App failure handling", "D-02": "Shell recovery", "D-03": "Settings recovery", "D-04": "Document recovery",
    "D-05": "Interrupted file ops", "D-06": "Low storage", "D-10": "Safe graphics", "D-11": "Minimal desktop",
    "E-01": "Packages versioned", "E-04": "Failed update recovery", "E-08": "Backup restoration", "E-09": "Software inventory",
    "F-01": "No placeholder features", "F-03": "Files operations", "F-06": "Task Manager stats", "F-07": "Accessibility basics",
}


src_only_names = {c["id"]: c["requirement"] for c in gate_checks}


def build():
    toc_items = [
        ("01", "What LuminaOS is", "Release identity and the one-paragraph answer"),
        ("02", "What we built vs Debian", "Which layers come from Debian 13 and which are LuminaOS"),
        ("03", "Architecture", "Five layers, the shell, the local API and the boundaries"),
        ("04", "Build pipeline", "Source → root filesystem → squashfs → ISO, and the build record"),
        ("05", "Testing methodology", "VM configuration, probes, sample counts and evidence rules"),
        ("06", "Performance results", "Idle CPU, launch times, shell startup, memory, frames, endurance"),
        ("07", "Reliability", "Low memory, sleep and resume, network disconnection"),
        ("08", "Release gate", "All 71 checks with readiness, evidence level and summary"),
        ("09", "Deep test", "65-app summary and the installed / live not-opened lists"),
        ("10", "1.1.1 fixes", "The 8 commits on branch 1.1.1 and the 6 findings they address"),
        ("11", "What remains unverified", "Pending checks, untested hardware and honest limits"),
        ("12", "How to try", "The ready VM, the ISO file and giving it to a friend"),
        ("13", "Evidence manifest summary", "ISO manifest, evidence directory and the evidence chain"),
    ]
    toc_html = ['<div class="toc"><ol>']
    for n, t, d in toc_items:
        pg = PAGES.get(n, "–")
        toc_html.append(f'<li><span class="n">{n}</span><span class="t"><b>{E(t)}</b> <span class="small">— {E(d)}</span></span><span class="p">{pg}</span></li>')
    toc_html.append("</ol></div>")
    toc_html = "\n".join(toc_html)

    # ---------------- cover ----------------
    cover = f"""
<div class="cover">
  <div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div>
  <div class="inner">
    <div class="top"><span><b>LuminaOS</b> · Release briefing companion</span><span>26 December 2026</span></div>
    <div class="mid">
      <div class="kicker">Technical Report</div>
      <h1>LuminaOS <span>1.1</span></h1>
      <div class="sub">A familiar desktop. Built on Debian. In English and Urdu.</div>
      <div class="tag">One installation image, a custom desktop experience and an evidence-driven release process — what was built, how it was tested, what the numbers are, and what is still open.</div>
    </div>
    <div class="meta">
      <div><div class="k">Version</div><div class="v">LuminaOS 1.1 “Aurora” · <span class="mono">LuminaOS-1.1-amd64.iso</span></div></div>
      <div><div class="k">Size</div><div class="v">2,653,388,800 bytes (2.65 GB)</div></div>
      <div><div class="k">Built</div><div class="v">25 Dec 2026, 21:33 PKT · git revision <span class="mono">226bf53</span></div></div>
      <div><div class="k">Contents</div><div class="v">2,069 packages · 65 apps ({N_BUILTIN} built-in + {N_DEBIAN} Debian) · 2,374 keys each (English, Urdu)</div></div>
      <div style="grid-column: 1 / -1"><div class="k">SHA-256</div><div class="v mono">{SHA}</div></div>
      <div><div class="k">Release gate</div><div class="v">71 checks — 40 closed · 29 implemented, untested · 2 pending hardware · 69/71 evidenced (97.18%)</div></div>
      <div><div class="k">Post-ISO branch</div><div class="v">1.1.1 — 8 commits, head <span class="mono">4fd59e6</span> (not in the 1.1 ISO)</div></div>
    </div>
    <div class="foot"><span>Prepared for the LuminaOS project · Evidence: release/evidence · Gate report 2026-12-26</span><span class="chip red">VM-validated · NOT READY FOR STABLE</span></div>
  </div>
</div>
"""

    # ---------------- 01 What LuminaOS is ----------------
    identity_rows = [
        ("Product / version", "LuminaOS 1.1 “Aurora”", "ISO file", f'<span class="mono">LuminaOS-1.1-amd64.iso</span>'),
        ("Size", "2,653,388,800 bytes (2.65 GB)", "Built", "25 Dec 2026, 21:33 PKT (2026-12-25T21:33:18+05:00)"),
        ("Git revision", f'<span class="mono">{GIT}</span> (manifest <span class="mono">{GIT_FULL[:12]}…</span>)', "Packages", "2,069 (Debian 13 base + LuminaOS)"),
        ("Apps", f"65 ({N_BUILTIN} built-in + {N_DEBIAN} Debian)", "Translation keys", "2,374 each — English and Urdu"),
        ("Release gate", "71 checks — 40 closed, 29 implemented, untested, 2 pending hardware (69 of 71 have some recorded evidence, 97.18%)", "Gate verdict", "NOT READY FOR STABLE (29 untested, 2 pending hardware)"),
        ("Branch 1.1.1", "8 commits, head <span class=\"mono\">4fd59e6</span> — not in the 1.1 ISO", "Master / docs", "<span class=\"mono\">09c92d1</span> / <span class=\"mono\">edaf574</span> lists all 8 fixes"),
        ("Next", "Rebuild ~2 h + re-test ~2.5 h ships 1.1.1", "Evidence", "release/evidence — 206 files, tied to the ISO sha256"),
    ]
    ident_html = ['<table class="kv kv4"><tbody>']
    for a, b, c, d in identity_rows:
        ident_html.append(f'<tr><td class="k">{a}</td><td>{b}</td><td class="k">{c}</td><td>{d}</td></tr>')
    ident_html.append("</tbody></table>")
    ident_html = "\n".join(ident_html)

    s01 = f"""
<div class="section">
<h2 class="sec"><span class="num">01</span>What LuminaOS is</h2>
<p class="lede">A complete Linux desktop built on Debian 13, shipped as one 2.65 GB installation image — with its own shell, its own apps, and English and Urdu built in.</p>
<p>LuminaOS 1.1 is an operating system you can try from a USB stick or a virtual machine, and install on a disk. Debian 13 supplies the kernel (6.12), 2,069 packages, systemd, polkit, APT and the Calamares installer base, so normal Linux programs work. On top sits LuminaOS’s own desktop: top bar, dock, widgets, Start menu, search, notifications, control centre and lock screen. It speaks two languages — English and Urdu, with a full right-to-left layout — and adds 23 built-in entries (20 apps plus Android apps, Install System and First-run setup), a Python backend with a local API on port 7700, the build pipeline and the 71-check release gate.</p>
<p>The release is validated in VirtualBox: BIOS and UEFI live sessions, an offline install to a 20 GB disk, first boot, user-experience checks, performance and reliability probes, and a deep test of every app and Settings page. Every runtime check is tied to this exact file by its SHA-256 fingerprint. Physical hardware validation is still pending, and the post-ISO fixes live on branch 1.1.1 — neither is inside the 1.1 image.</p>
<div class="callout info"><span class="t">What it is not</span>LuminaOS is not a new kernel or a new package manager. It is a desktop experience and a release process built on Debian 13.</div>
<h3>Release identity</h3>
{ident_html}
<div class="toc-wrap"><div class="toc-h">Contents</div>{toc_html}</div>
</div>
"""

    # ---------------- 02 What we built vs Debian ----------------
    builtin_names = ", ".join(a["name"] for a in builtin_apps)
    vs_rows = [
        ("Kernel &amp; system", "kernel 6.12, 2,069 packages, systemd, polkit, APT, Calamares installer base", "—"),
        ("Desktop shell", "—", "top bar, dock, widgets, Start menu, search, notifications, lock screen, control centre; drawn by WebKitGTK"),
        ("Backend", "—", "Python backend + local API on 127.0.0.1:7700 (token-protected)"),
        ("Apps", f"{N_DEBIAN} Debian apps in the menu", f"{N_BUILTIN} built-in entries: 20 LuminaOS apps ({E(builtin_names)}) + Android apps, Install System, First-run setup"),
        ("Store &amp; updates", "APT + polkit machinery", "Lumina Store (install, remove, restore) and Update Centre (check, install, history)"),
        ("Language", "—", "English + Urdu, 2,374 keys each, right-to-left layout, Urdu keyboard, localized backend text"),
        ("Security &amp; privacy", "polkit, LightDM, light-locker", "Security Centre, Privacy Centre (Data Saver, token API), polkit rules, backups, snapshots, rescue mode"),
        ("Accessibility", "Orca, AT-SPI", "keyboard navigation with skip links, high contrast, UI scale 80–150%, reduced motion"),
        ("Build &amp; release", "—", "build.sh pipeline (rootfs → squashfs → ISO), manifest + SHA-256, 71-check release gate, evidence system"),
    ]
    vs_html = table([("Layer", ""), ("From Debian 13", ""), ("Built by LuminaOS", "")],
                    [[f"<b>{a}</b>", b, c] for a, b, c in vs_rows], cls="", widths=["27mm", "55mm", "100mm"])
    s02 = f"""
<div class="section">
<h2 class="sec"><span class="num">02</span>What we built vs Debian</h2>
<p class="lede">Debian 13 supplies the base; LuminaOS adds the desktop, the apps, the languages and the release process.</p>
{vs_html}
<div class="kpis">
  <div class="kpi"><div class="v">2,069</div><div class="l">packages in the ISO — Debian 13 base plus the LuminaOS parts</div></div>
  <div class="kpi"><div class="v">65 <small>apps</small></div><div class="l">{N_BUILTIN} built by LuminaOS + {N_DEBIAN} from Debian, in one menu</div></div>
  <div class="kpi"><div class="v">2,374</div><div class="l">translation keys in each language — English and Urdu</div></div>
</div>
<div class="callout info"><span class="t">The short version</span>Debian gives us the kernel, 2,069 packages, systemd, polkit and APT. LuminaOS adds the desktop shell, the Python backend and local API, 23 built-in entries, the English and Urdu interface, the build pipeline and the 71-check release gate.</div>
<div class="cols2 g3">
  <div class="card"><h4>What Debian keeps doing</h4><p>Kernel and drivers, package management (APT), service management (systemd), privilege policy (polkit), the installer base (Calamares), and the 42 Debian applications in the menu — standard machinery, no forks to maintain.</p></div>
  <div class="card"><h4>What LuminaOS owns</h4><p>The shell and its surfaces, the local API, the 23 built-in entries, the bilingual catalogue and RTL layout, the Store and Update Centre experience, the build pipeline, the release gate and the evidence system.</p></div>
</div>
</div>
"""

    # ---------------- 03 Architecture ----------------
    layers = [
        ("l1", "Layer 1", "You", "apps, files, settings, search, notifications · English · اردو"),
        ("l2", "Layer 2", "LuminaOS apps", "23 built-in entries: 20 apps (Store, Files, Settings, Task Manager, …) + Android apps, Install System, First-run setup · 65 apps in the menu"),
        ("l3", "Layer 3", "LuminaOS shell", "top bar, dock, widgets, Start menu, lock screen, notifications · drawn by WebKitGTK · Python backend + local API on :7700"),
        ("l4", "Layer 4", "Debian 13 base", "2,069 packages · kernel 6.12 · systemd · polkit · APT · Calamares installer base"),
        ("l5", "Layer 5", "Hardware or VM", "BIOS / UEFI PC · VirtualBox (2 vCPU, 4 GB RAM) · 1024×768 up to 2560×1600"),
    ]
    stack = "\n".join(f'<div class="layer {c}"><div class="ln">{k}<b>{E(t)}</b></div><div class="ld">{E(d)}</div></div>' for c, k, t, d in layers)
    s03 = f"""
<div class="section">
<h2 class="sec"><span class="num">03</span>Architecture</h2>
<p class="lede">Five layers: you, the LuminaOS apps, the shell, the Debian base, and the hardware or VM.</p>
<div class="stack">{stack}</div>
<div class="cols3">
  <div class="card accent"><h4>Shell &amp; local API</h4><p>The shell is drawn by WebKitGTK and talks to a Python backend over a local API on <span class="mono">127.0.0.1:7700</span>, protected by a token. API latency is <b>5.1 ms median</b> (60 s probe, 30 samples; p95 12.79 ms). Per-session port/token isolation is documented; the two-session runtime test is still pending.</p></div>
  <div class="card info"><h4>Motion &amp; display</h4><p>Motion tiers are fixed at <b>110 / 170 / 240 / 380 / 460 ms</b> — every animation picks one. Screens are tested from <b>1024×768 up to 2560×1600</b>. X11 + XRender compositing is the supported path; Wayland is not implemented.</p></div>
  <div class="card warn"><h4>Boundaries</h4><p>Native X11/GTK apps are not sandboxed and keep their own English interface. Android (Waydroid) is experimental, Wine is best-effort, and AI Assistant needs a user-supplied key. The API token bootstrap is not a local-process boundary.</p></div>
</div>
<div class="callout"><span class="t">Reading the stack</span>The shell is a set of WebKitGTK surfaces (top bar, dock, desktop, overlay, app windows) backed by one Python service. Built-in apps are local pages served by that service; Debian apps are ordinary X11/GTK programs launched through the same API. Nothing in the stack replaces Debian’s kernel, package manager or service manager.</div>
</div>
"""

    # ---------------- 04 Build pipeline ----------------
    build_rows = [
        ("Build type", "Reconstruction build — the rootfs is the 8916ec5 debootstrap/customize tree patched with the 900f37a + 226bf53 files, re-squashed and re-packed with build.sh’s exact flags; not a fresh debootstrap"),
        ("Git revision", f'<span class="mono">{GIT}</span> — build-info.json built 2026-12-25T14:10:11Z'),
        ("Fixes included", "GRUB_GFXMODE=1920x1080,1280x800,1024x768,auto + GRUB_GFXPAYLOAD_LINUX=keep; lumina-live-cleanup removes /home/*/Desktop/Install LuminaOS.desktop; org.luminaos.pkg polkit action allow_gui=true"),
        ("mksquashfs", "14:10:17–16:09:34 UTC · xz, 1M blocks, 4 vCPUs · SQUASH_RC=0 · wall clock 1 h 59 min incl. ~57 min device offline / VM suspended (~62 min effective)"),
        ("grub-mkrescue", "16:17:35–16:18:12 UTC · GRUB_RC=0 · 37 s"),
        ("ISO", f'2,653,388,800 bytes · SHA-256 <span class="mono">{SHA_SHORT}</span> · 2,069 packages · manifest gitRevision <span class="mono">{GIT}</span>'),
        ("Verification", "sha256sum -c OK; manifest gitRevision 226bf53; build record iso-build-2026-12-25 (pass)"),
        ("Artifacts", "LuminaOS-1.1-amd64.iso + .sha256 + .manifest.json next to the ISO; archive holds the previous 2025-11-20 release and earlier 1.1 builds (1fe92a0, 42ed9f86, ea06af85)"),
        ("Why 226bf53", "polkit 126 pkexec strips DISPLAY/XAUTHORITY unless the action has org.freedesktop.policykit.exec.allow_gui, so lumina-pkg’s desktop-session guard refused pkexec calls (exit 13) on ea06af85; fixed in 226bf53 (policy annotation + regression test)"),
    ]
    build_html = ['<table class="kv"><tbody>']
    for k, v in build_rows:
        build_html.append(f'<tr><td class="k">{k}</td><td>{v}</td></tr>')
    build_html.append("</tbody></table>")
    build_html = "\n".join(build_html)
    s04 = f"""
<div class="section">
<h2 class="sec"><span class="num">04</span>Build pipeline</h2>
<p class="lede">Source code becomes a root filesystem, then squashfs, then one ISO file that can be tried live or installed to disk.</p>
<div class="pipe" style="grid-template-columns: 1fr 4mm 1fr 4mm 1fr 4mm 1fr 4mm 1fr">
  <div class="node"><div class="k">Step 1</div><div class="t">Source code</div><div class="d">git repository · build.sh orchestrates the build</div></div>
  <div class="arrow">→</div>
  <div class="node"><div class="k">Step 2</div><div class="t">Root filesystem</div><div class="d">the whole system: Debian 13 base + LuminaOS packages and files</div></div>
  <div class="arrow">→</div>
  <div class="node"><div class="k">Step 3</div><div class="t">squashfs</div><div class="d">compressed, read-only, rebuilt fresh every image · xz, 1M blocks</div></div>
  <div class="arrow">→</div>
  <div class="node"><div class="k">Step 4</div><div class="t">ISO file</div><div class="d">2.65 GB · grub-mkrescue · BIOS + UEFI boot · manifest + SHA-256</div></div>
  <div class="arrow">→</div>
  <div class="node"><div class="k">Step 5</div><div class="t">Try or install</div><div class="d">live session from the ISO, or Calamares install to disk → first boot</div></div>
</div>
<h3>Build record <span class="tag">iso-build-2026-12-25</span></h3>
{build_html}
<div class="cols2 g3">
  <div class="callout info"><span class="t">Replay vs rebuild</span>The deck’s “Run the build” button replays the pipeline; a real rebuild takes about two hours. Shipping the 1.1.1 fixes needs a new build (~2 h) and a re-test (~2.5 h).</div>
  <div class="callout warn"><span class="t">Signing</span>The manifest note says checksums prove file consistency; verify the detached GPG signature (.iso.asc) with the published release key to establish who built it. No .iso.asc is present, and A-03 records that no signed ISO has been built yet.</div>
</div>
</div>
"""

    # ---------------- 05 Testing methodology ----------------
    vm_rows = [
        ("Hypervisor", "VirtualBox 7.2.22", "VirtualBox 7.2.22", "VirtualBox 7.2.22"),
        ("RAM", "2048 MB + 1973 MiB swap file", "2048 MB", "2048 MB"),
        ("vCPU", "2", "2", "2"),
        ("Graphics", "VBoxSVGA 128 MB · llvmpipe (LLVM 19.1.7, 256 bits) · Mesa 25.0.7", "same", "same"),
        ("Display", "1024×768 (UX checks also 1366×768, 1920×1080, 2560×1600)", "1024×768", "1024×768"),
        ("Storage", "20 GB ext4 VDI (installed)", "DVD-only · squashfs + tmpfs overlay", "live ISO"),
        ("User", "furqan", "lumina (auto-login)", "lumina (auto-login)"),
        ("Kernel", "6.12.122+deb13-amd64", "6.12.122+deb13-amd64", "6.12.117+deb13-amd64"),
    ]
    vm_html = table([("", ""), ("Installed test VM", ""), ("Live VM", ""), ("1.0 baseline VM", "")],
                    [[f"<b>{a}</b>", b, c, d] for a, b, c, d in vm_rows], cls="compact", widths=["20mm", "64mm", "50mm", "48mm"])
    probe_rows = [
        ("validate-guest.py", "Live session: local API 127.0.0.1:7700, settings schema, 65-app catalogue, system checks, files, GRUB, shortcuts", "38 checks × 2 boots (BIOS, UEFI)", "A-04, A-05, A-06"),
        ("Calamares install", "Offline install to a blank 20 GB VDI (NIC removed); media removal; post-install boot", "37 jobs · 869 s (14 min 29 s)", "A-07, A-09, A-10, A-13"),
        ("verify-installed-system.py", "Installed-system policy check (live-only paths absent, account, autologin)", "1 run · ok true · 0 violations", "A-11, A-12 (source)"),
        ("UX evidence", "Shortcuts, keyboard navigation, themes, small screen, HiDPI, Store, updates", "7 checks", "F-02, F-05, F-08–F-11, E-02"),
        ("Idle CPU /proc/stat probe", "busy = user+nice+system+irq+softirq+steal; iowait counted idle; 1 s samples", "60 (balanced) · 30 (low-power)", "C-05, C-06"),
        ("LuminaBench", "IdleBench, MemoryBench, FileBench; 10 other families reported pending", "60 samples per profile (balanced, low-power)", "C-02, C-03"),
        ("Launch probe", "POST /api/app/open → mapped X window (poll every 20 ms + IsViewable) and /proc process", "8 apps × 2 rounds = 16 launches", "C-07"),
        ("Frame probe (XDamage)", "Every mapped top-level window + client child; burst = events ≤150 ms apart; >20 ms = dropped", "6 scenarios × 2 profiles", "C-08"),
        ("Endurance", "/proc + API sample every 30 s; 11 signals", "241 samples over 7,200 s (149 quiet)", "C-10, D-12"),
        ("Low memory", "memhog allocates 16 MiB chunks until MemAvailable &lt; 200 MiB, holds, releases", "1 run · 4 phases", "D-07"),
        ("Sleep / resume", "POST /api/power suspend → key press → lock screen → unlock → after-probe", "1 run · before / after", "D-08"),
        ("Network off", "Host toggles the VM NIC link (setlinkstate1 off/on) between three phases", "3 phases", "D-09"),
        ("Deep test", "65 apps via API, 28 Settings pages, notifications, search, shell surfaces, journal + app logs", "65 installed + 65 live (2 passes) · 28 settings", "post-gate deep test"),
        ("Release gate", "71 checks; 30 runtime checks are never inferred from source; evidence entries need iso_sha256 + artifact + timestamp", "71 checks", "all"),
    ]
    probe_html = table([("Probe / tool", ""), ("What it measures", ""), ("Sample count", ""), ("Gate checks", "")],
                       [[f"<b>{a}</b>", b, c, d] for a, b, c, d in probe_rows], cls="compact", widths=["27mm", "80mm", "40mm", "35mm"])
    s05 = f"""
<div class="section">
<h2 class="sec"><span class="num">05</span>Testing methodology</h2>
<p class="lede">Every run is on the final ISO 795b7ae8 — evidence files sit in release/evidence, tied to the SHA-256. The host is an Intel Core i7-7500U (4 host threads visible to the VM as 2 vCPU) with 7.3 GB RAM.</p>
<h3>VM configuration</h3>
{vm_html}
<p class="small">The kept VM “LuminaOS 1.1” is 4096 MB / 2 vCPU, 20 GB disk, user furqan, with OpenSky installed at /opt/opensky. The 1.0 baseline ran from the published 1.0 ISO (sha256 16a8802f…) in a live VM, so its storage (tmpfs overlay) differs from the installed 1.1 ext4 disk.</p>
<h3>Probes and sample counts</h3>
{probe_html}
<div class="cols2 g3">
  <div class="callout good"><span class="t">Evidence rules</span>An entry counts only when status = evidenced, evidence is non-empty, the artifact exists, recorded is an ISO-8601 timestamp, and iso_sha256 matches a found ISO. Runtime checks are never inferred from source code. Pending means the evidence does not exist yet — it is not a failure.</div>
  <div class="callout warn"><span class="t">What the gate counts</span><b>40</b> checks are closed (a recorded passing result exists), <b>29</b> are implemented but untested (runtime test pending), and <b>2</b> are pending hardware. 69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count. Evidence levels: 28 runtime, 41 source, 2 none; 31 checks runtimePending. Verdict NOT READY FOR STABLE.</div>
</div>
</div>
"""

    # ---------------- 06 Performance results ----------------
    idle_rows = [
        ("60 s /proc/stat probe (C-05)", "balanced", "60", "1.01%", "1.77%", "8.12%", "9.69%"),
        ("60 s /proc/stat probe (C-05)", "low-power", "30", "0.98%", "1.24%", "4.12%", "4.12%"),
        ("LuminaBench IdleBench (C-02)", "balanced", "60", "0.0%", "1.3%", "7.1%", "15.3%"),
        ("LuminaBench IdleBench (C-03)", "low-power", "60", "1.0%", "1.6%", "5.2%", "22.3%"),
        ("60 s /proc/stat probe (C-01)", "1.0 default", "60", "0.5%", "3.38%", "30.1%", "39.5%"),
        ("LuminaBench IdleBench (C-01)", "1.0 default", "60", "1.0%", "3.07%", "18.2%", "58.2%"),
    ]
    idle_html = table([("Probe", ""), ("Profile", ""), ("Samples", "r"), ("Median", "r"), ("Mean", "r"), ("p95", "r"), ("Max", "r")],
                      [[a, b, c, d, e, f, g] for a, b, c, d, e, f, g in idle_rows], cls="compact",
                      widths=["54mm", "26mm", "17mm", "21mm", "21mm", "21mm", "22mm"])
    launch_html = table([("Built-in app", ""), ("API response", "r"), ("Process visible", "r"), ("Window mapped — cold", "r"), ("Window mapped — warm", "r")],
                        [[f"<b>{E(t)}</b>", f'{r1["apiMs"]} ms', f'{r1["processVisibleMs"]} ms', f'{r1["windowMappedMs"]:,.1f} ms', f'{r2["windowMappedMs"]:,.1f} ms'] for t, r1, r2 in launch_rows],
                        cls="compact", widths=["48mm", "30mm", "32mm", "36mm", "36mm"])
    mem_rows = [
        ("Memory used (60 s probe)", "57.2% (1,121 MiB)", "72.8% (1,436.5 MiB of 1,973.6 MiB)", "74.0% (1,460.1 MiB)"),
        ("Available", "845.6 MiB (probe) · 880 MB (LuminaBench)", "537.2 MiB", "513.5 MiB"),
        ("lumina PSS total", "159.5 MiB* (6 processes)", "1,136.7 MiB (23 processes)", "1,137.4 MiB (23 processes)"),
        ("Swap used", "0 (no swap)", "315 MiB of 1,973 MiB", "316 MiB of 1,973 MiB"),
        ("LuminaBench MemoryBench", "57.5%", "72.7%", "72.2%"),
        ("API latency median / p95", "4.06 / 5.96 ms", "5.12 / 12.79 ms", "6.25 / 11.3 ms"),
    ]
    mem_html = table([("Metric", ""), ("1.0 default", ""), ("1.1 balanced", ""), ("1.1 low-power", "")],
                     [[f"<b>{a}</b>", b, c, d] for a, b, c, d in mem_rows], cls="compact", widths=["42mm", "42mm", "54mm", "44mm"])
    frame_html = table([("Scenario (XDamage probe)", ""), ("Balanced: shell combined", "r"), ("Balanced: main burst", "r"), ("Low-power: shell combined", "r"), ("Low-power: main burst", "r")],
                       [[E(a), f"{b} fps", f"{c} fps", f"{e} fps", f"{f} fps"] for a, b, c, d, e, f in frame_rows],
                       cls="compact", widths=["50mm", "34mm", "32mm", "34mm", "32mm"])
    end_rows = [
        ("Whole run", "241", "17:14:05–19:14:07", "1,413.3 → 983.2 (850.1–1,681.2, 956.3)", "1.85 / 7.71 / 48.23 / 91.44%", "144 → 141 (max 176)", "4,608 → 4,480 (max 9,248)"),
        ("Early (with perf/probes)", "92", "17:14:07–17:59:38", "1,413.3 → 914.3 (850.1–1,681.2, 1,448.8)", "5.29 / 16.64 / 64.53 / 91.44%", "141–176", "4,480–9,248"),
        ("Quiet window", "149", "18:00:08–19:14:07", "914.2 → 983.2 (905.7–987.2, 951.3)", "1.63 / 2.26 / 4.09 / 30.22%", "140–144", "4,480–4,640"),
    ]
    end_html = table([("Window", ""), ("Samples", "r"), ("Time (UTC)", ""), ("Memory MiB start → end (min–max, median)", ""), ("CPU median / mean / p95 / max", ""), ("Processes", ""), ("Open FDs", "")],
                     [[f"<b>{a}</b>", b, c, d, e, f, g] for a, b, c, d, e, f, g in end_rows], cls="compact",
                     widths=["24mm", "13mm", "24mm", "46mm", "34mm", "22mm", "19mm"])
    s06 = f"""
<div class="section">
<h2 class="sec"><span class="num">06</span>Performance results</h2>
<p class="lede">Measured on the installed 1.1 system from the final ISO 795b7ae8 — VirtualBox 7.2.22, 2 vCPU, 2048 MB RAM, VBoxSVGA 128 MB, llvmpipe software rendering, 1024×768 — unless noted. The 1.0 baseline was measured on the published 1.0 ISO in a live VM.</p>
<h3>6.1 Idle CPU — both probes</h3>
{idle_html}
<ul class="tight">
  <li><b>1.1 balanced:</b> 1.01% median, 1.77% mean, 8.12% p95 over a 60 s /proc/stat probe (60 samples). LuminaBench’s separate 60-sample run agrees: 0.0% median, 1.3% mean, 7.1% p95.</li>
  <li><b>1.0 vs 1.1:</b> the 1.0 desktop showed periodic 30–39% CPU bursts roughly every 15 s (Xorg ~26%); 1.1 raises the median slightly (0.5% → 1.01%) but removes the bursts (p95 30.1% → 8.12%).</li>
  <li><b>Low-power:</b> 0.98% median / 1.24% mean / 4.12% p95 (30 samples); LuminaBench 1.0% median / 5.2% p95.</li>
</ul>
<h3>6.2 Application launch times <span class="tag">8 built-in apps · 16 launches</span></h3>
{launch_html}
<p class="small">Cold = first launch by the probe in this session (the VM had already run UX checks, so the page cache was partly warm); warm = relaunch after close. Ranges across all 16 launches: API response <b>4.3–68.1 ms</b>; process visible <b>20.4–151.7 ms</b> (20–152 ms); window mapped <b>992.1–4,616.6 ms</b> cold (0.99–4.62 s) and <b>11.7–4,217.2 ms</b> warm (0.01–4.22 s). Launch times were measured on the balanced profile only; low-power launch times are not measured.</p>
<h3>6.3 Shell startup</h3>
<div class="callout good"><span class="t">Shell startup</span><b>1.55 s → 0.77 s — 50.3% faster (2.01×)</b> with the zygote launcher (a pre-warmed app process that forks a ready child per launch). Source: release data (data/release.json); the zygote launcher is described in LUMI-47.</div>
<h3>6.4 Memory</h3>
{mem_html}
<p class="small">* The 1.0 probe listed WebKit processes by truncated <span class="mono">comm</span> and under-counted them; the 1.1 probe reads full <span class="mono">cmdline</span> and includes all 23 lumina/WebKit processes. Honest note: 1.1 keeps a bigger cache and leans on swap on the 2 GB VM — idle RAM use is 72.8% on 1.1 vs 57.2% on 1.0, with 315 MiB swapped.</p>
<h3>6.5 Frame consistency <span class="tag">XDamage probe · 6 animations</span></h3>
{frame_html}
<p class="small">Shell combined timeline <b>17.6–35.5 fps</b> balanced / <b>7.8–28.7 fps</b> low-power. Overlay main burst <b>21.6–30.1 fps</b> balanced / 17.7–28.9 fps low-power; dock hover burst 21.0 fps balanced / <b>89.8 fps</b> low-power. Frame rates are software-rendered (llvmpipe) in a 2 vCPU VM; a frame over 20 ms is counted as dropped.</p>
<h3>6.6 Endurance <span class="tag">2 h · 241 samples · every 30 s</span></h3>
{end_html}
<p class="small">Verdict from the tool: <b>observed</b> (it never certifies a pass automatically). Quiet window 18:00–19:14Z (149 samples): memory oscillates in a band (905.7–987.2 MiB, median 951.3) with no monotonic climb; processes 140–144; FDs 4,480–4,640. Background network median 0 bytes per sample; the only large samples (2.8 / 13.2 / 37.9 MB at 17:36–17:37Z) happened while a leftover Firefox window was open. /tmp 22.1 → 30.1 MB; Lumina log volume 31 KB → 462 KB. Milestones 8 h / 24 h / 72 h were not reached.</p>
</div>
"""

    # ---------------- 07 Reliability ----------------
    lm = {s["step"]: s for s in lowmem["steps"]}
    lm_rows = [
        ("Baseline", f'{lm["baseline"]["memAvailableMiB"]} MiB available ({lm["baseline"]["memUsedPercent"]}% used)', "ok (78.2 / 11.3 / 2.0 ms)", "7787", "Calculator 1,256.5 ms"),
        ("Pressure reached", f'{lm["pressure_reached"]["memAvailableMiB"]} MiB available ({lm["pressure_reached"]["memUsedPercent"]}% used) · swap {lm["pressure_reached"]["swapUsedMiB"]} MiB', f'hog allocated {lm["pressure_reached"]["allocatedMiB"]} MiB', "7787", "—"),
        ("Under pressure", f'{lm["under_pressure"]["memAvailableMiB"]} MiB available', "ok (2.1 / 2.0 / 3.5 ms)", "7787 (alive)", "Calculator 880.5 ms; after launch API 117.0 / 193.7 ms; no OOM lines"),
        ("After release", f'{lm["after_release"]["memAvailableMiB"]} MiB available ({lm["after_release"]["memUsedPercent"]}% used) · swap {lm["after_release"]["swapUsedMiB"]} MiB', "ok (16.7 / 3.1 / 1.9 ms)", "7787 (alive)", "Calculator 1,518.2 ms"),
    ]
    lm_html = table([("Phase (D-07)", ""), ("Memory", ""), ("API", ""), ("Shell pid", ""), ("Calculator launch", "")],
                    [[f"<b>{a}</b>", b, c, d, e] for a, b, c, d, e in lm_rows], cls="compact", widths=["24mm", "50mm", "32mm", "20mm", "56mm"])
    sb, sa = sleep["before"], sleep["after"]
    sl_rows = [
        ("Boot id", sb["bootId"][:8] + "…", sa["bootId"][:8] + "…", "same — no reboot"),
        ("Uptime", f'{sb["uptimeSeconds"]} s', f'{sa["uptimeSeconds"]} s', "+96 s"),
        ("Shell pid", ", ".join(map(str, sb["shellPids"])), ", ".join(map(str, sa["shellPids"])), "survived"),
        ("API health / stats / settings", f'{sb["api"]["/api/health"]["latencyMs"]} / {sb["api"]["/api/stats"]["latencyMs"]} / {sb["api"]["/api/settings"]["latencyMs"]} ms', f'{sa["api"]["/api/health"]["latencyMs"]} / {sa["api"]["/api/stats"]["latencyMs"]} / {sa["api"]["/api/settings"]["latencyMs"]} ms', "ok before and after"),
        ("Swap used", "980 MiB", "971 MiB", "—"),
    ]
    sl_html = table([("Check (D-08)", ""), ("Before suspend", ""), ("After resume", ""), ("Result", "")],
                    [[f"<b>{a}</b>", b, c, d] for a, b, c, d in sl_rows], cls="compact", widths=["36mm", "46mm", "46mm", "54mm"])
    net_html = table([("Phase (D-09)", ""), ("enp0s3", ""), ("curl gateway", "c"), ("curl internet", "c"), ("DNS", ""), ("API health", ""), ("Shell pid", "")],
                     [[f"<b>{a}</b>", b, c, d, e, f, g] for a, b, c, d, e, f, g in net_rows], cls="compact",
                     widths=["30mm", "26mm", "24mm", "24mm", "20mm", "30mm", "28mm"])
    s07 = f"""
<div class="section">
<h2 class="sec"><span class="num">07</span>Reliability</h2>
<p class="lede">Three failure-mode probes on the installed 1.1 system from the final ISO 795b7ae8 (2048 MB + 1,973 MiB swap, 2 vCPU): low memory, sleep and resume, and network disconnection.</p>
<h3>7.1 Low memory <span class="tag">D-07</span></h3>
<p>A separate memhog process allocated and touched 16 MiB chunks until MemAvailable fell below 200 MiB, held the pressure, then released it. The probe checked the API, the shell process, a Calculator launch and OOM-kill lines at each phase.</p>
{lm_html}
<div class="callout good"><span class="t">Verdict</span>shellSurvived: true · apiAnsweredUnderPressure: true · recovered: true. At the tightest point MemAvailable was 196.7 MiB (90.0% used, swap 906.9 MiB); the API answered in 2.0–3.5 ms, the shell (pid 7787) stayed alive, Calculator still launched in 880.5 ms, and no OOM-kill lines were logged.</div>
<h3>7.2 Sleep and resume <span class="tag">D-08</span></h3>
<p><span class="mono">POST /api/power {{"action":"suspend"}}</span> returned <span class="mono">{{"ok": true}}</span>; the API locked the session through light-locker and ran <span class="mono">systemctl suspend</span>. The guest screen went black; a key press woke it to the LuminaOS lock screen (“Locked”), the password unlocked it, and the desktop came back with the terminal intact.</p>
{sl_html}
<p class="small">After resume Calculator launched in 739.5 ms; light-locker and xss-lock were still running; no shell crash log was written. VirtualBox kept the VM state “running” (guest S3 suspend does not change the VM state).</p>
<h3>7.3 Network disconnection <span class="tag">D-09</span></h3>
<p>The host toggled the VM NIC link (<span class="mono">VBoxManage controlvm … setlinkstate1 off/on</span>) between three probe phases.</p>
{net_html}
<p class="small">Offline: <span class="mono">ip route get 1.1.1.1</span> returned “Network is unreachable”; <span class="mono">/api/net</span> and <span class="mono">/api/stats</span> still answered; Update Centre check returned gracefully (ok true, count 0, 2.79 s); Store opened (ok true), <span class="mono">/api/store</span> served the local catalogue, the Store window mapped and closed; the shell survived (pid 7787) and no crash log was written. Reconnect: connectivity, DNS and API restored; Update Centre check ok (2.47 s); Store opened and closed again; shell pid unchanged.</p>
</div>
"""

    # ---------------- 08 Release gate ----------------
    sec_names = {
        "A": "A. Build and installation", "B": "B. Security", "C": "C. Performance",
        "D": "D. Reliability", "E": "E. Updates and maintenance", "F": "F. User experience",
    }
    grp = gate_full["groups"]
    sec_rows = []
    for k in ["A", "B", "C", "D", "E", "F"]:
        g = grp[sec_names[k]]
        ev, tot = sections[k]
        if "closed" in g:
            cl, un, hw = g["closed"], g["implementedUntested"], g["pendingHardware"]
        else:
            ids = [c["id"] for c in gate_checks if c["id"][0] == k]
            cl = sum(1 for cid in ids if READINESS_BY_ID.get(cid) == "closed")
            un = sum(1 for cid in ids if READINESS_BY_ID.get(cid) == "implemented_untested")
            hw = sum(1 for cid in ids if READINESS_BY_ID.get(cid) == "pending_hardware")
        sec_rows.append((sec_names[k], str(cl), str(un), str(hw), f"{ev} / {tot}"))
    sec_html = table([("Section", ""), ("Closed", "r"), ("Impl., untested", "r"), ("Pending hw", "r"), ("Evidenced", "r")],
                     [[f"<b>{a}</b>", b, c, d, e] for a, b, c, d, e in sec_rows], cls="compact", widths=["52mm", "18mm", "26mm", "22mm", "24mm"])
    gate_rows = []
    for c in gate_checks:
        cid = c["id"]
        if c["status"] == "pending":
            ev = c["evidence"]
        elif c["evidenceLevel"] == "runtime":
            ev = RUNTIME_SHORT.get(cid, c["evidence"][:150])
        else:
            ev = SOURCE_SHORT.get(cid, c["evidence"])
        gate_rows.append([f'<b class="mono">{cid}</b>', E(c["requirement"]), readiness_badge(readiness_of(c)), level_badge(c["evidenceLevel"]), E(ev)])
    gate_html = table([("ID", ""), ("Requirement", ""), ("Readiness", ""), ("Level", ""), ("Evidence summary", "")],
                      gate_rows, cls="compact gate", widths=["8mm", "36mm", "27mm", "11mm", "100mm"])
    s08 = f"""
<div class="section">
<h2 class="sec"><span class="num">08</span>Release gate</h2>
<p class="lede">71 checks — <b>40 closed</b>, <b>29 implemented but untested</b>, <b>2 pending hardware</b>, 0 failed. 69 of 71 have some recorded evidence (97.18%), tied to ISO 795b7ae8 by its SHA-256 — that is not a runtime-pass count. The gate verdict is <b>NOT READY FOR STABLE</b> because 29 checks still need a runtime test and 2 need real hardware.</p>
<div class="kpis tight">
  <div class="kpi"><div class="v">40 <small>/ 71</small></div><div class="l">closed — a recorded passing result exists</div></div>
  <div class="kpi"><div class="v">29 <small>/ 71</small></div><div class="l">implemented, untested — runtime test pending</div></div>
  <div class="kpi"><div class="v">2 <small>/ 71</small></div><div class="l">pending hardware — A-08 physical install, C-11 battery</div></div>
</div>
<div class="cols2 g3">
  <div>{sec_html}
    <p class="small" style="margin:0">Impl., untested = implemented, untested (runtime test pending); Pending hw = pending hardware. Evidenced = some recorded evidence exists (source-level or runtime).</p>
  </div>
  <div>
    <div class="callout warn" style="margin-top:0"><span class="t">The 2 pending-hardware checks</span><b>A-08 Physical installation verified</b> — requires physical hardware test.<br><b>C-11 Battery behavior tested</b> — pending physical laptop test.</div>
    <div class="callout info"><span class="t">How the evidence is counted</span>Gate report generated {E(GATE_GEN)}. gate-evidence.json: 30 entries, 28 valid, 0 problems, 2 ignored. Evidence records: 1 valid (iso-build-2026-12-25), 0 problems. Readiness: 40 closed, 29 implemented but untested, 2 pending hardware. Evidence levels: 28 runtime, 41 source, 2 none; 31 checks runtimePending.</div>
  </div>
</div>
<p class="small" style="margin-bottom:1.4mm">Evidence coverage is not the same as being 97% ready: 69 of 71 have some recorded evidence (97.18%), but only 40 checks are closed. <b>Closed</b> = a recorded passing result exists (runtime pass, or a source-only check whose requirement is fully satisfied); <b>Implemented, untested</b> = code/spec exists and the source condition holds, but the runtime test is still pending; <b>Pending hardware</b> = requires physical hardware. <b>Runtime</b> = exercised on the final ISO; <b>Source</b> = verified from the repository tree; <b>None</b> = pending.</p>
<h3 style="margin-top:1.6mm">All 71 checks</h3>
{gate_html}
</div>
"""

    # ---------------- 09 Deep test ----------------
    inst_why = {
        "Android apps": ("Waydroid not installed; launcher exits 1 and posts a notification (“Android support is not installed…”).", "Expected / documented"),
        "GParted": ("Root-only app: polkit “Authentication is required” prompt appeared; harness cancels polkit prompts.", "Expected"),
        "Install System": ("Exec=sh -c \"pkexec calamares\" → polkit root auth prompt, cancelled by the harness.", "Expected"),
        "Krita": ("Splash “Loading resources…” still up after 25 s; process alive; skip-tasklist splash not in /api/windows.", "Slow first start"),
        "Onboard": ("On-screen keyboard visible in the screenshot but skip-tasklist → not listed by /api/windows; process alive.", "Harness matching limitation"),
        "Thunderbird": ("Main window opened at 5.9 s; harness matched an early window replaced during settle.", "Timing artifact"),
        "Winetricks": ("First-run Wine prefix update dialog; process alive.", "Expected first-run behaviour"),
    }
    live_why = {
        "Android apps": ("Waydroid not installed (same as installed).", "Expected"),
        "Chromium Web Browser": ("Window found at 52.6 s (installed 4.0 s), then close=False — API close + SIGTERM/SIGKILL did not close it.", "Slow start on live"),
        "GNU Image Manipulation Program": ("No window within 60 s; process alive (installed 20.2 s).", "Slow start on live"),
        "Install System": ("Calamares window at 6.6 s shows “does not satisfy the minimum requirements” (no target disk, 2 GB RAM); root-owned window not closable as lumina.", "Expected on this VM"),
        "Kdenlive": ("No window within 60 s; process alive (installed 10.2 s).", "Slow start on live"),
        "Krita": ("No window within 60 s; process alive (installed >25 s splash).", "Slow start on live"),
        "LibreOffice Draw": ("No window within 60 s; process alive (startcenter 30.5 s, calc 42.1 s, writer 34.1 s passed).", "Slow start on live"),
        "LibreOffice Impress": ("No window within 60 s; process alive.", "Slow start on live"),
        "Onboard": ("Skip-tasklist window not in /api/windows; process alive.", "Harness limitation"),
        "Shotcut": ("No window within 60 s; process alive.", "Slow start on live"),
        "Thunderbird": ("No window within 60 s; process alive.", "Slow start on live"),
        "Winetricks": ("No window within 60 s; process alive — Wine prefix update dialog.", "Expected first-run behaviour"),
    }
    inst_rows = [[f"<b>{E(a['name'])}</b>", E(inst_why[a["name"]][0]), E(inst_why[a["name"]][1])] for a in inst_fail]
    live_rows = [[f"<b>{E(a['name'])}</b>", E(live_why[a["name"]][0]), E(live_why[a["name"]][1])] for a in live_fail]
    inst_html = table([("Installed — not opened (7)", ""), ("Why", ""), ("Classification", "")], inst_rows, cls="compact tight-t", widths=["31mm", "108mm", "43mm"])
    live_html = table([("Live — not opened (12)", ""), ("Why", ""), ("Classification", "")], live_rows, cls="compact tight-t", widths=["31mm", "108mm", "43mm"])
    s09 = f"""
<div class="section">
<h2 class="sec"><span class="num">09</span>Deep test</h2>
<p class="lede">After the gate, the deep test opened every app in the 65-app catalogue, all 28 Settings pages, notifications, search and the shell surfaces — on the installed system and in the live session.</p>
<div class="kpis tight">
  <div class="kpi"><div class="v">58 <small>/ 65</small></div><div class="l">apps opened on the installed system — {builtin_inst}/{N_BUILTIN} built-in, {debian_inst}/{N_DEBIAN} Debian</div></div>
  <div class="kpi"><div class="v">53 <small>/ 65</small></div><div class="l">apps opened in the live session — {builtin_live}/{N_BUILTIN} built-in, {debian_live}/{N_DEBIAN} Debian</div></div>
  <div class="kpi"><div class="v">28 <small>/ 28</small></div><div class="l">Settings pages on installed (27/28 live — Sound page logged a WebKit internal error)</div></div>
</div>
<p><b>Installed run</b> (VM 2048 MB / 2 vCPU, 1920×1080, 2026-12-25 20:56:08 UTC, 726.3 s): 58/65 apps, 28/28 Settings pages, notifications pass, search pass (lens calc 2+2 = 4, lens apps, fs search), Start / Control Centre / command palette pass. Journal: 29 → 35 err lines; the 6 new lines are Kali Terminal sudo auth failures. App log hits: 162, all in <span class="mono">lumina-shell.log</span> (Kdenlive QML TypeErrors, darktable import lines, two soffice GLib-GObject-CRITICALs, one WebKit GPU ContextResult::kTransientFailure); <span class="mono">app-*.log</span> carry only the Gtk deprecation warning and the Task Manager exceptions.</p>
<p><b>Live run</b> (VM 2048 MB / 2 vCPU, 1024×768, two passes): pass A 03:35:06–04:20 UTC tested all 65 apps — 52 pass, 13 fail; the shell froze at app 65 (Wireshark) after 64 apps in one boot. Pass B (fresh boot, 04:23:14–04:27:15 UTC, 229.2 s): Wireshark pass (17.5 s), Settings 27/28 (Sound page WebKit internal error), notifications / search / shell surfaces pass, journal 5 err lines, 0 new, log error hits 0. Combined live: 53/65 apps, 12 fail — all slow-start / harness-limit cases, none a crash. The 2 GB live session is 5–10× slower than installed; its root is a tmpfs overlay with no swap.</p>
<h3>Installed — the 7 apps that did not open</h3>
{inst_html}
<h3>Live — the 12 apps that did not open</h3>
{live_html}
<div class="callout warn"><span class="t">The one real shipped defect</span><b>Task Manager → Processes page is blank</b> in the 1.1 ISO: the row renderer inside <span class="mono">R.proc</span> in <span class="mono">src/ui/apps/taskmgr.html</span> was named <span class="mono">tr</span>, shadowing the <span class="mono">tr()</span> translation helper, so every poll threw a TypeError and no process rows rendered. Fixed on branch 1.1.1 (<span class="mono">a3356de</span>); not in the shipped ISO. See §10.</div>
</div>
"""

    # ---------------- 10 1.1.1 fixes ----------------
    commits = [
        ("24f6ca4", "LUMI-61: surface swallowed backend error-handling failures", "Six sites in api.py + lumina-pkg 7z failure now log and return errors", "Some failures silently ignored", "Reliability"),
        ("a56ac72", "Tests: update release assertions for final ISO docs (795b7ae8)", "Release test assertions for the final ISO docs", "— (not a defect fix)", "Tests"),
        ("5e6d425", "LUMI-60: localize UI strings, fix a11y gaps and surface UI errors", "~72 strings localized (60 new keys → 2,436 each), a11y gaps, UI error handling", "~72 UI strings not translated to Urdu", "Localisation"),
        ("a3356de", "LUMI-66: fix Task Manager Processes page blank (tr shadowing)", "Row renderer renamed tr → row (2 lines in taskmgr.html); verified 4/4 rows", "Task Manager → Processes page blank", "Functional defect"),
        ("07465fc", "LUMI-67: fix Kali Terminal sudo noise; drop misplaced greeter resettable call", "Helper written to ~/.local/bin with no sudo; greeter CRITICAL removed", "Kali Terminal sudo errors in the log (+ greeter CRITICAL)", "Permissions / logging"),
        ("535681f", "LUMI-71: separate desktop widget cards (tighter card shadow, wider gap)", "Gap 14 → 16 px, card-sized shadow; light gap darkening 48.4 → 12.0", "Widget cards looked like one block in light theme", "Visual"),
        ("e630481", "LUMI-72: redesign This PC and Trash desktop icons", "New disks.svg / trash.svg + gen-icons.py; deployed and checked live", "This PC and Trash icons looked plain", "Visual"),
        ("4fd59e6", "LUMI-71: match widget glass to the taskbar (translucent blurred glass)", "Widget glass matches the taskbar’s translucent blurred glass", "Widget cards looked like one block in light theme", "Visual"),
    ]
    commit_html = table([("#", "r"), ("Commit", ""), ("Title", ""), ("What it changes", ""), ("Finding addressed", ""), ("Area", "")],
                        [[str(i + 1), f'<b class="mono">{h}</b>', E(t), E(w), E(f), E(a)] for i, (h, t, w, f, a) in enumerate(commits)],
                        cls="compact tight-t", widths=["5mm", "14mm", "46mm", "50mm", "45mm", "22mm"])
    s10 = f"""
<div class="section">
<h2 class="sec"><span class="num">10</span>1.1.1 fixes — 8 commits</h2>
<p class="lede">Branch 1.1.1 (head <span class="mono">4fd59e6</span>) carries the post-ISO fixes for the next build. Master is the release state (head <span class="mono">09c92d1</span>); docs commit <span class="mono">edaf574</span> lists all 8. None are inside the 1.1 ISO.</p>
{commit_html}
<div class="callout warn"><span class="t">Status</span>A fix in the source branch is not a verified release fix. All 8 commits are on branch 1.1.1 only; the 1.1 ISO (git revision 226bf53) still has the blank Task Manager Processes page. Shipping them needs a new build (~2 h) and a re-test (~2.5 h); branch tests: 653 checks across 23 suites.</div>
</div>
"""

    # ---------------- 11 What remains unverified ----------------
    src_only_html = "".join(f'<div class="si"><b class="mono">{cid}</b> {E(SRC_SHORT.get(cid, src_only_names[cid]))}</div>' for cid in source_only_ids)
    s11 = f"""
<div class="subsec">
<h2 class="sec"><span class="num">11</span>What remains unverified</h2>
<p class="lede">Two checks are pending hardware, 29 more are implemented but untested, and whole hardware areas have never been exercised.</p>
<div class="cols2 g3">
  <div>
    <h3 style="margin-top:0">Pending gate checks</h3>
    <table class="compact tight-t"><tbody>
      <tr><td style="width:12mm"><b class="mono">A-08</b></td><td><b>Physical installation verified</b> — requires physical hardware test</td></tr>
      <tr><td><b class="mono">C-11</b></td><td><b>Battery behavior tested</b> — pending physical laptop test</td></tr>
    </tbody></table>
    <h3>Untested hardware areas</h3>
    <p class="small" style="margin-bottom:1.2mm">Never exercised on real hardware: physical graphics, Wi-Fi, audio, Bluetooth, multi-display, USB peripherals, battery/AC events, backlight keys, laptop suspend/hibernate, touchpad gestures, printers, Secure Boot.</p>
    <h3>Not exercised on the final ISO</h3>
    <p class="small" style="margin-bottom:1.2mm">LUKS, btrfs snapshots, Orca screen reader, Waydroid, CUPS printing, Bluetooth pairing, audio switching, user creation, Wine, daily-driver launch flows.</p>
    <h3>Not signed, not reproducible</h3>
    <p class="small" style="margin-bottom:0">No GPG-signed ISO (A-03) and no detached .iso.asc; reproducible binary builds are not yet verified. Endurance milestones 8/24/72 h were not reached — only the 2 h run exists. firmware-qcom-soc, nvidia-tesla-535-gsp, b43 and printer/TV-capture firmware are not shipped.</p>
  </div>
  <div>
    <h3 style="margin-top:0">Implemented, untested — runtime test pending (29)</h3>
    <div class="srclist">{src_only_html}</div>
    <h3>LuminaBench families still pending</h3>
    <p class="small" style="margin-bottom:1.2mm">BootBench, LoginBench, LaunchBench, FrameBench, SearchBench, StoreBench, RecoveryBench, BatteryBench, SuspendBench, StabilityBench — Pending until measured on a declared reference machine.</p>
    <h3>Architectural limits</h3>
    <ul class="tight small" style="margin-bottom:0">
      <li>Native X11/GTK apps are not sandboxed; per-app camera/mic permissions are not enforceable; native apps stay English.</li>
      <li>Wayland is not implemented; X11 + XRender compositing is the supported path.</li>
      <li>Android (Waydroid) is experimental; Wine is best-effort; AI Assistant needs a user-supplied key; magnification is partial.</li>
      <li>API token bootstrap is not a local-process boundary: same-user processes can fetch the session token.</li>
    </ul>
  </div>
</div>
</div>
"""

    # ---------------- 12 How to try + 13 Evidence manifest summary ----------------
    s12 = f"""
<div class="section">
<h2 class="sec"><span class="num">12</span>How to try</h2>
<p class="lede">Three ways to try LuminaOS: the ready VM, the ISO file, or giving a friend the ISO.</p>
<div class="cols3">
  <div class="card accent"><h4>1 · The ready VM</h4><p><b>“LuminaOS 1.1”</b> — 4 GB RAM, 2 CPUs, 20 GB disk, user <span class="mono">furqan</span>. OpenSky is already installed at <span class="mono">/opt/opensky</span>.</p></div>
  <div class="card info"><h4>2 · The ISO file</h4><p><span class="mono">E:\\LuminaOS\\Artifacts\\LuminaOS-1.1-amd64.iso</span> — 2.65 GB. The <span class="mono">.sha256</span> and <span class="mono">.manifest.json</span> sit next to it; older builds are in <span class="mono">Artifacts\\archive</span>.</p></div>
  <div class="card good"><h4>3 · A friend</h4><p>Only the ISO is needed. In VirtualBox: Linux, Debian 64-bit, 4 GB RAM, 20 GB disk, attach the ISO, then <b>Try or Install</b>. No key or account is needed.</p></div>
</div>
<div class="callout" style="margin-bottom:1.6mm"><span class="t">Verify before you run · owner view vs public version</span>SHA-256 <span class="mono">{SHA}</span> — check with <span class="mono">sha256sum -c LuminaOS-1.1-amd64.iso.sha256</span>. Owner view: a public version should leave out local paths and the VM username. Everything lives under <span class="mono">E:\\LuminaOS</span> — Source, Artifacts, VMs, Docs, Archive and tmp.</div>
<h2 class="sec" style="margin-top:2.4mm"><span class="num">13</span>Evidence manifest summary</h2>
<p class="lede">The ISO manifest records what is inside the image; the evidence directory records what was run against it; the gate report ties both to the SHA-256 — evidence file → SHA-256 → gate report, no gaps.</p>
<div class="cols2 g3">
  <div>
    <h3 style="margin-top:0">ISO manifest <span class="tag">LuminaOS-1.1-amd64.iso.manifest.json</span></h3>
    <table class="kv compact"><tbody>
      <tr><td class="k">Format</td><td>lumina-release-manifest v1 · LuminaOS 1.1 “Aurora”</td></tr>
      <tr><td class="k">Built</td><td>2026-12-25T21:33:18+0500</td></tr>
      <tr><td class="k">Git revision</td><td class="mono" style="word-break:break-all">{GIT_FULL}</td></tr>
      <tr><td class="k">ISO</td><td>LuminaOS-1.1-amd64.iso · 2,653,388,800 bytes</td></tr>
      <tr><td class="k">SHA-256</td><td class="mono" style="word-break:break-all">{SHA}</td></tr>
      <tr><td class="k">SBOM</td><td>2,069 packages (name, version, architecture, source)</td></tr>
      <tr><td class="k">Note</td><td>Checksums prove file consistency; verify the detached GPG signature (.iso.asc) with the published release key to establish who built it — no .iso.asc is present.</td></tr>
    </tbody></table>
  </div>
  <div>
    <h3 style="margin-top:0">Evidence directory <span class="tag">release/evidence</span></h3>
    <table class="kv compact"><tbody>
      <tr><td class="k">Files / size</td><td>{len(ev_files)} files · {fmt_int(ev_bytes)} bytes ({ev_bytes / 1048576:.1f} MiB)</td></tr>
      <tr><td class="k">By type</td><td>{ev_ext.get('.json',0)} JSON · {ev_ext.get('.log',0)} log · {ev_ext.get('.md',0)} md · {ev_ext.get('.txt',0)} txt · {ev_ext.get('.png',0)} PNG · {ev_ext.get('.cfg',0)} cfg</td></tr>
      <tr><td class="k">By folder</td><td>root {ev_top.get('.',0)} · boot {ev_top.get('boot',0)} · install {ev_top.get('install',0)} · install-diagnostic {ev_top.get('install-diagnostic',0)} · perf {ev_top.get('perf',0)} · records {ev_top.get('records',0)} · reliability {ev_top.get('reliability',0)} · schema {ev_top.get('schema',0)} · updates {ev_top.get('updates',0)} · ux {ev_top.get('ux',0)}</td></tr>
      <tr><td class="k">Gate evidence</td><td>30 entries · 28 valid · 2 ignored · 0 problems</td></tr>
      <tr><td class="k">Records</td><td>1 valid — iso-build-2026-12-25 · artifact iso-build.log · sha256 d8fff030… · 3,314 bytes</td></tr>
      <tr><td class="k">Gate report</td><td>release-gate.json · generated {E(GATE_GEN)} · head 8dce1ba</td></tr>
      <tr><td class="k">ISO match</td><td>1 ISO found · sha256 {SHA_SHORT} — matches the manifest</td></tr>
    </tbody></table>
  </div>
</div>
<h3>Key evidence files</h3>
{table([("File", ""), ("What it proves", ""), ("Result", "")], [
    ["boot/bios-validate-guest.json · boot/uefi-validate-guest.json", "BIOS and UEFI live boot: API, settings, 65-app catalogue, system checks", "38/38 each"],
    ["install/install-validation.json", "Offline install, media removal, post-install boot", "37/37 · 869 s"],
    ["ux/795b7ae8/ux-evidence.json · updates/e02-f05-after-policy-fix.json", "UX checks; Update Centre check/install/history; Store install/remove/restore", "7/7 · pass"],
    ["perf/idle_mem_balanced.json · perf/luminabench-balanced.json", "60 s idle CPU + memory + PSS; LuminaBench balanced profile", "1.01% median · 0.0% / 7.1% p95"],
    ["perf/launch.json · perf/frame-summary.json", "8-app launch probe (cold/warm); XDamage frame probe, 6 animations", "0.99–4.62 s cold · 17.6–35.5 fps"],
    ["reliability/endurance-2h.json · endurance-summary.json", "2 h endurance, 241 samples", "observed · no climb"],
    ["reliability/lowmem.json · sleep-resume.json · net-disconnect.json", "Low-memory pressure; suspend → lock → unlock; NIC link off / on", "survived · same boot id · restored"],
    ["records/iso-build-2026-12-25.json · release-gate.json", "Build record for git revision 226bf53; the 71-check gate report", "40 closed · 29 untested · 2 hardware · 69/71 evidenced (97.18%)"],
], cls="compact tight-t", widths=["62mm", "82mm", "38mm"])}
</div>
"""

    body = cover + s01 + s02 + s03 + s04 + s05 + s06 + s07 + s08 + s09 + s10 + s11 + s12
    css = BASE_CSS + page_css("LuminaOS 1.1 — Technical Report", f"ISO {SHA_SHORT} · 2,653,388,800 bytes · 2,069 packages · 65 apps",
                              margins="17mm 14mm 15mm 14mm")
    css += """
.toc-wrap { border-top: 1.2pt solid #171a22; margin-top: 3mm; padding-top: 1.4mm; }
.toc-h { font-size: 7.2pt; text-transform: uppercase; letter-spacing: .09em; color: #6a7080; font-weight: 700; margin-bottom: 0.8mm; }
.toc ol { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 7mm; }
.toc li { display: flex; align-items: baseline; gap: 1.6mm; font-size: 7.9pt; padding: 0.55mm 0; border-bottom: 0.4pt dotted #cfd3dc; break-inside: avoid; }
.toc .n { color: #d92b50; font-weight: 700; font-size: 7pt; width: 5mm; flex: none; }
.toc .t { flex: 1; }
.toc .t b { font-weight: 650; }
.toc .t .small { font-size: 6.9pt; color: #6a7080; }
.toc .p { color: #565c6c; font-weight: 700; font-size: 7.4pt; }
.kpis.tight { margin: 1.6mm 0 2.4mm; gap: 2.2mm; }
.kpis.tight .kpi { padding: 1.8mm 2.4mm 1.7mm; }
.kpis.tight .kpi .v { font-size: 16pt; }
.kpis.tight .kpi .l { font-size: 7.2pt; margin-top: 0.7mm; }
table.gate { font-size: 6.5pt; line-height: 1.18; margin-bottom: 1.6mm; }
table.gate td { padding: 0.3mm 1.1mm; }
table.gate th { padding: 0.75mm 1.1mm; font-size: 5.9pt; }
table.gate .badge { font-size: 5.6pt; padding: 0.15mm 0.9mm; }
table.tight-t td { padding: 0.55mm 1.2mm; }
table.tight-t th { padding: 0.85mm 1.2mm; }
.subsec { margin-top: 4.2mm; }
.subsec h3 { margin-top: 2.2mm; }
.srclist { columns: 2; column-gap: 3mm; margin-bottom: 1.4mm; }
.srclist .si { font-size: 6.5pt; line-height: 1.24; padding: 0.2mm 0; break-inside: avoid; color: #2a2e3a; }
.srclist .si b { color: #1a568f; font-weight: 700; margin-right: 0.8mm; }
"""
    return html_doc("LuminaOS 1.1 — Technical Report", css, body)

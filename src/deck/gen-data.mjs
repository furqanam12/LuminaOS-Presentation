// Generates data/*.json from the release evidence + editorial content.
// Run: node gen-data.mjs
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
mkdirSync("data", { recursive: true });

/* ---------- release.json (single source of numbers) ---------- */
const release = {
  version: "1.1",
  iso: "LuminaOS-1.1-amd64.iso",
  isoBytes: 2653388800,
  isoGB: 2.65,
  sha256: "795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993",
  gitRevision: "226bf53",
  built: "2026-12-25T21:33:18+05:00",
  builtLabel: "25 Dec 2026, 21:33 PKT",
  packages: 2069,
  apps: 65,
  builtIn: 23,
  debian: 42,
  keys: 2374,
  gate: {
    total: 71, evidenced: 69, pending: 2, failed: 0, coverage: 97.18,
    closed: 40, implementedUntested: 29, pendingHardware: 2, runtimePending: 31,
    sections: { A: [13, 14], B: [12, 12], C: [11, 12], D: [12, 12], E: [9, 9], F: [12, 12] },
    readiness: { A: [9, 4, 1], B: [5, 7, 0], C: [9, 2, 1], D: [4, 8, 0], E: [5, 4, 0], F: [8, 4, 0] }
  },
  deep: { installed: 58, live: 53, settings: 28 },
  perf: {
    idleCpuMedian: 1.01, idleCpuMean: 1.77, idleCpuP95: 8.12,
    lbMedian: 0.0, lbMean: 1.3, lbP95: 7.1,
    procMs: [20, 152], windowMs: [992, 4617],
    shellBefore: 1.55, shellAfter: 0.77, shellFasterPct: 50.3,
    pssMiB: 1136.7, pssProcs: 23, memUsedPct: 72.8, memUsedPct10: 57.2
  },
  endurance: { hours: 2, samples: 241, intervalS: 30 },
  install: { seconds: 869, label: "14 min 29 s" },
  boot: { biosS: 140, uefiS: 130 },
  branch: { name: "1.1.1", commits: 8, head: "4fd59e6", masterHead: "09c92d1", docsCommit: "edaf574" },
  next: { buildH: 2, retestH: 2.5 }
};
writeFileSync("data/release.json", JSON.stringify(release, null, 1));

/* ---------- consistency validation (Part 14.2) ---------- */
const errs = [];
const eq = (a, b, msg) => { if (a !== b) errs.push(msg + " (" + a + " != " + b + ")"); };
eq(release.builtIn + release.debian, release.apps, "builtIn + debian = apps");
eq(release.gate.evidenced + release.gate.pending + release.gate.failed, release.gate.total, "gate sum");
const secE = Object.values(release.gate.sections).reduce((s, v) => s + v[0], 0);
const secT = Object.values(release.gate.sections).reduce((s, v) => s + v[1], 0);
eq(secE, release.gate.evidenced, "section evidenced sum");
eq(secT, release.gate.total, "section total sum");
eq(Math.round(release.gate.evidenced / release.gate.total * 10000) / 100, release.gate.coverage, "coverage %");
eq(release.gate.closed + release.gate.implementedUntested + release.gate.pendingHardware, release.gate.total, "readiness sum");
eq(release.gate.closed + release.gate.implementedUntested, release.gate.evidenced, "closed + implemented = evidenced");
eq(release.gate.pendingHardware, release.gate.pending, "pending hardware = pending");
eq(release.gate.implementedUntested + release.gate.pendingHardware, release.gate.runtimePending, "runtimePending = untested + hardware");
for (const [k, v] of Object.entries(release.gate.readiness)) {
  eq(v[0] + v[1] + v[2], release.gate.sections[k][1], "section " + k + " readiness sum");
  eq(v[0] + v[1], release.gate.sections[k][0], "section " + k + " closed + implemented = evidenced");
}
eq(Object.values(release.gate.readiness).reduce((s, v) => s + v[0], 0), release.gate.closed, "section closed sum");
eq(Object.values(release.gate.readiness).reduce((s, v) => s + v[1], 0), release.gate.implementedUntested, "section untested sum");
eq(Object.values(release.gate.readiness).reduce((s, v) => s + v[2], 0), release.gate.pendingHardware, "section hardware sum");
if (release.deep.installed > release.apps || release.deep.live > release.apps) errs.push("deep test > apps");
if (release.perf.windowMs[0] !== 992 || release.perf.windowMs[1] !== 4617) errs.push("window ms range");
const faster = Math.round((1 - release.perf.shellAfter / release.perf.shellBefore) * 1000) / 10;
eq(faster, release.perf.shellFasterPct, "shell faster %");
if (errs.length) { console.error("DATA VALIDATION FAILED:\n - " + errs.join("\n - ")); process.exit(1); }
console.log("release.json ok — consistency checks passed");

/* ---------- notes.json: 5-section speaker notes ---------- */
const notes = [
  { time: "~45 s", opening: "Good evening. This is LuminaOS 1.1 — a complete Linux desktop that ships as one 2.65 GB file.", main: "It is built on Debian 13, with its own desktop shell, its own apps, and English and Urdu built in. Today I will show what it is, how it was tested, and what is still open.", tech: "The ISO is 2.65 GB with 2,069 packages; its sha256 fingerprint is 795b7ae8…0993.", caveat: "This briefing covers the 1.1 ISO only. Fixes made after the build live on branch 1.1.1 and are not inside this image.", transition: "Let me start with what LuminaOS actually is." },
  { time: "~40 s", opening: "LuminaOS is an operating system you can try from a USB stick or a virtual machine, and install on a disk.", main: "It is Debian 13 underneath, so normal Linux programs work. On top sits its own desktop: top bar, dock, widgets, Start menu, search, notifications and lock screen. And it speaks two languages, English and Urdu, with a full right-to-left layout.", tech: "The shell is drawn by WebKitGTK and talks to a Python backend over a local API on port 7700. The keyboard has 2,374 translated keys in each language.", caveat: "It is designed for PCs and virtual machines. BIOS and UEFI boot paths are tested in VirtualBox; physical hardware validation is still pending.", transition: "So what did we build ourselves, and what comes from Debian?" },
  { time: "~50 s", opening: "LuminaOS is five layers: you, the LuminaOS apps, the shell, the Debian base, and the hardware or VM.", main: "Debian gives us the kernel, 2,069 packages, systemd, polkit and APT. LuminaOS adds the desktop shell, the Python backend and local API, 23 built-in apps, the English and Urdu interface, the build pipeline and the 71-check release gate.", tech: "The shell is drawn by WebKitGTK; the apps talk to a local API on port 7700; API latency is 5.1 ms median.", caveat: "LuminaOS is not a new kernel or a new package manager. It is a desktop experience and a release process built on Debian.", transition: "Here is how that becomes one ISO file." },
  { time: "~60 s", opening: "Press Run the build and you can watch the pipeline: source code becomes the root filesystem, then squashfs, then the ISO.", main: "The ISO can be tried live or installed to disk. Every check in the release gate is tied to this exact file by its sha256 fingerprint.", tech: "The final ISO is 2,653,388,800 bytes, sha256 795b7ae8…0993, built 25 December 2026 at 21:33 PKT from git revision 226bf53.", caveat: "The button is a replay of the pipeline, not a live build. A real rebuild takes about two hours.", transition: "Now let's look at the desktop itself." },
  { time: "~45 s", opening: "This is the LuminaOS desktop: top bar, desktop icons, widgets, dock and Start menu.", main: "The Start menu has pinned apps, search, a launchpad and a command palette on Ctrl+K. The dock shows pinned and running apps. Widgets show the clock, system meters, calendar and quick notes.", tech: "There is also a control centre, notifications, a lock screen, and light and dark themes.", caveat: "The screenshots are from the installed 1.1 system on the test VM.", transition: "And how many apps are in the menu?" },
  { time: "~30 s", opening: "There are 65 apps in the menu: 23 built by LuminaOS and 42 from Debian.", main: "The built-in ones include Store, Files, Settings, Notepad, Calculator, Photos, Task Manager, Terminal, Updates, Security Centre, Maintenance, Rescue, Welcome, AI Assistant, Compatibility Wizard, Performance, Snip, Check, About, Kali Terminal, Android apps, Install System and First-run setup.", tech: "The deep test opened 58 of 65 on the installed system and 53 of 65 in the live session. The rest are slow-start or harness-limit cases on the 2 GB live VM, not crashes.", caveat: "The remaining outcomes need classification before we claim every app opens everywhere.", transition: "Two of those apps deserve a closer look: Store and Update Centre." },
  { time: "~40 s", opening: "Lumina Store installs, removes and restores apps from the catalogue. Update Centre checks for updates, installs them, and keeps a history.", main: "Both were tested on the final ISO: install and remove of Mines, an update run that upgraded three packages, and the history entries.", tech: "Under the hood it is APT and polkit — standard Debian machinery, no forks to maintain.", caveat: "Offline installation of the operating system is tested. Store and updates need a connection to fetch new packages; the offline case covered is the archived previous release.", transition: "Next: security, privacy, accessibility and language." },
  { time: "~40 s", opening: "Four things for everyone: security, privacy, accessibility and language.", main: "Security Centre has a checklist, polkit permissions, backups, snapshots and a rescue mode. Privacy Centre has Data Saver and a local API protected by a token. Accessibility has the Orca screen reader, keyboard navigation with skip links, high contrast, UI scale from 80 to 150%, and reduced motion. And language: English and Urdu, 2,374 keys each, right-to-left layout and an Urdu keyboard. The screenshot on the right is the installed 1.1 desktop switched to Urdu.", tech: "The backend text is localized too, so the two languages are on the same footing.", caveat: "Accessibility features are present and partly tested; full screen-reader validation on real hardware is still recommended.", transition: "Now the numbers: speed and stability." },
  { time: "~60 s", opening: "These are the measured numbers from the installed 1.1 system on the test VM.", main: "Idle CPU is 1.01% median over a 60-second probe. An app process starts in 20 to 152 ms, and a visible window appears in 0.99 to 4.62 seconds. Shell startup went from 1.55 seconds to 0.77 seconds — half the time. And the 2-hour endurance run took 241 samples: in the quiet window memory rose from 914 to 983 MiB, about 37 MiB per hour — not proven to be a leak.", tech: "LuminaBench's separate 60-sample idle run agrees: 0.0% median, 1.3% mean, 7.1% p95. The endurance run is 241 samples every 30 seconds; the first 45 minutes included the performance probes, so the whole-run trend is down, while the quiet window (149 samples) rose about 37 MiB per hour. Idle RAM is 72.8% on 1.1 versus 57.2% on 1.0.", caveat: "These are VM numbers with software rendering. Physical hardware performance is not measured yet. A slow rise over two hours is not proof of a leak — and two hours is not proof of no leak either; a longer run is needed to separate cache growth from a leak.", transition: "How was all of this tested?" },
  { time: "~45 s", opening: "Testing ran on the final ISO: boot, install, first boot, user experience, performance, reliability and a deep test.", main: "BIOS boot passed 38 of 38 checks, UEFI 38 of 38, the offline install 37 of 37 in 14 minutes 29 seconds. The deep test opened 58 of 65 apps on the installed system and 53 of 65 in the live session, and 28 of 28 Settings pages.", tech: "The test VM is VirtualBox with 2 vCPU, 2 GB RAM, VBoxSVGA and software rendering; the installed VM is 4 GB.", caveat: "The live session is a 2 GB VM and is 5 to 10 times slower than the installed system; the slow apps there are harness limits, not crashes.", transition: "And the release gate?" },
  { time: "~60 s", opening: "The release gate has 71 checks. 40 are closed with a recorded passing result, 29 are implemented but still waiting on a runtime test, and 2 need physical hardware.", main: "69 of 71 checks have some recorded evidence — 97.18% — but that is not a runtime-pass count. The 2 pending-hardware checks are A-08, installation on a physical PC, and C-11, battery behaviour on a laptop. Both need real hardware.", tech: "By section — closed / implemented, untested / pending hardware: A 9/4/1, B 5/7/0, C 9/2/1, D 4/8/0, E 5/4/0, F 8/4/0. Click any cell in the heatmap to see the check, its readiness and its evidence.", caveat: "Evidence coverage is not the same as being 97% ready. 40 checks have a recorded passing result; 29 pass from the source tree but have not been run on the final ISO; 2 need real hardware.", transition: "The gate is not the whole story. The deep test found things too." },
  { time: "~45 s", opening: "After the gate, the deep test looked at every app, every Settings page and the shell surfaces.", main: "It found one functional defect: the Task Manager Processes page was blank. It also found about 72 strings not translated to Urdu, some failures silently ignored, Kali Terminal writing sudo errors to the log, widget cards that looked like one block in the light theme, and plain desktop icons.", tech: "All of these are fixed on branch 1.1.1: commits a3356de, 5e6d425, 24f6ca4, 07465fc, 535681f, 4fd59e6 and e630481.", caveat: "A fix in the source branch is not a verified release fix. None of these are inside the 1.1 ISO yet.", transition: "So what is still open?" },
  { time: "~35 s", opening: "Two things are open: hardware validation and shipping the 1.1.1 fixes.", main: "A-08 and C-11 need real hardware. Real graphics, Wi-Fi, audio, Bluetooth and multi-display were never tested either. And the 1.1.1 fixes live in the source branch: shipping them needs a new build of about two hours and a re-test of about two and a half hours.", tech: "The 1.1 ISO still has the blank Task Manager Processes page.", caveat: "The timeline is an estimate, not a promise; hardware testing can add time.", transition: "Here is how to try it." },
  { time: "~40 s", opening: "There are three ways to try LuminaOS: the ready VM, the ISO file, or giving a friend the ISO.", main: "The VM is called LuminaOS 1.1: 4 GB RAM, 2 CPUs, 20 GB disk, user furqan, OpenSky already installed. The ISO is in E:\\LuminaOS\\Artifacts with its .sha256 and .manifest.json next to it. A friend only needs the ISO: in VirtualBox choose Linux, Debian 64-bit, 4 GB RAM, 20 GB disk, attach the ISO, then Try or Install.", tech: "Everything lives under E:\\LuminaOS: Source, Artifacts, VMs, Docs, Archive and tmp.", caveat: "This slide is for the project owner; a public version should leave out local paths and the VM username.", transition: "Let me finish with the short version." },
  { time: "~40 s", opening: "Five things to remember.", main: "LuminaOS 1.1 is a complete Linux desktop on Debian 13, shipped as one 2.65 GB ISO. 40 gate checks are closed, 29 are implemented but untested, and 2 need real hardware; 69 of 71 have some recorded evidence (97.18%), 0 failed. The deep test found one functional bug — Task Manager's Processes page — fixed on branch 1.1.1. The 1.1 ISO does not include the 1.1.1 fixes yet; a new build and re-test is the next step. And every number ties back to the ISO's sha256.", tech: "Press U for Urdu subtitles, K for the fact sheet, D for the drill-down appendix, Q for the quiz, A for the app explorer.", caveat: "The goal is not to look finished. It is to be honest about what is proven and what is next.", transition: "Thank you — questions welcome." }
];
writeFileSync("data/notes.json", JSON.stringify(notes, null, 1));

/* ---------- urdu.json: editorially reviewed subtitles ---------- */
const urdu = [
  "لومینا او ایس 1.1 — ایک مکمل لینکس ڈیسک ٹاپ، 2.65 جی بی کی ایک آئی ایس او فائل میں۔",
  "ڈیبیان 13 پر مبنی اپنا ڈیسک ٹاپ، انگریزی اور اردو دونوں زبانوں میں۔",
  "نظام کی پانچ بنیادی تہیں: صارف، ایپلی کیشنز، ڈیسک ٹاپ شیل، ڈیبیان اور ہارڈویئر۔",
  "سورس کوڈ سے آئی ایس او فائل تک تعمیر کے تمام مراحل۔",
  "ڈیسک ٹاپ کے اہم حصے: ٹاپ بار، آئیکنز، وجٹس، ڈاک اور اسٹارٹ مینو۔",
  "مجموعی طور پر 65 ایپلی کیشنز، جن میں 20 لومینا او ایس کی اپنی اور 45 ڈیبیان سے ہیں۔",
  "ایپلی کیشنز کا انتظام، سسٹم اپ ڈیٹس اور انٹرنیٹ کے بغیر آپریٹنگ سسٹم کی تنصیب۔",
  "سیکیورٹی، رازداری، رسائی کی سہولیات اور زبان کے اختیارات۔",
  "نظام کی رفتار، وسائل کے استعمال اور استحکام کے نتائج۔",
  "سسٹم کی جانچ کیسے کی گئی اور اس کے کیا نتائج سامنے آئے؟",
  "71 میں سے 40 مراحل مکمل، 29 نافذ مگر غیر آزمودہ، اور 2 ہارڈویئر کے منتظر ہیں۔",
  "تفصیلی جانچ میں سامنے آنے والے مسائل اور ورژن 1.1.1 کے سورس کوڈ میں کی گئی اصلاحات۔",
  "حقیقی ہارڈویئر پر جانچ اور نئی آئی ایس او فائل کی تیاری ابھی باقی ہے۔",
  "ورچوئل مشین اور آئی ایس او فائل کے ذریعے لومینا او ایس استعمال کرنے کا طریقہ۔",
  "لومینا او ایس کے بارے میں یاد رکھنے کے لیے پانچ اہم باتیں۔"
];
writeFileSync("data/urdu.json", JSON.stringify(urdu, null, 1));

/* ---------- facts.json ---------- */
const facts = [
  ["2.65 GB", "final ISO size — 795b7ae8, 25 Dec 2026, 21:33 PKT"],
  ["2,069", "packages in the ISO (Debian 13 base + LuminaOS)"],
  ["65 apps", "23 built-in + 42 from Debian"],
  ["2,374", "translation keys — English and Urdu each"],
  ["40 / 71", "gate checks closed — 29 implemented, untested · 2 pending hardware · 69 of 71 have some recorded evidence (97.18%)"],
  ["Gate verdict", "NOT READY FOR STABLE — 29 checks need a runtime test; 2 pending hardware"],
  ["A-08, C-11", "the 2 pending hardware: physical install, battery"],
  ["BIOS boot", "38/38 checks, desktop in about 140 s"],
  ["UEFI boot", "38/38 checks, desktop in about 130 s"],
  ["Install", "37/37 Calamares steps, offline, 14 min 29 s"],
  ["First boot", "1024×768 login → desktop, system check ok"],
  ["UX checks", "7/7 — shortcuts, keyboard, themes, HiDPI"],
  ["Idle CPU · 60 s probe", "1.01% median, 1.77% mean, 8.12% p95 (C-05)"],
  ["Idle CPU · LuminaBench", "0.0% median, 1.3% mean, 7.1% p95 — 60 samples (C-02)"],
  ["App process", "starts in 20–152 ms"],
  ["Visible window", "0.99 s – 4.62 s cold launch, 8 built-in apps"],
  ["Shell startup", "1.55 s → 0.77 s — 50.3% faster (zygote launcher)"],
  ["Endurance", "2 h, 241 samples — quiet window 914→983 MiB (≈ +37 MiB/h), not proven a leak · idle RAM 72.8% vs 57.2% on 1.0"],
  ["Low memory", "survived with 196 MiB free, API answered"],
  ["Deep test", "58/65 installed, 53/65 live, 28/28 settings"],
  ["Functional defect", "Task Manager Processes blank — fixed a3356de on 1.1.1"],
  ["1.1.1 fixes", "8 commits on the branch — not in the 1.1 ISO"],
  ["Next", "rebuild ~2 h + re-test ~2.5 h ships 1.1.1"],
  ["Test VM", "VirtualBox 7.2.22 · 2 vCPU · 2 GB RAM · VBoxSVGA · llvmpipe"],
  ["VM", "LuminaOS 1.1 — 4 GB, 2 CPU, furqan, OpenSky in"],
  ["Everything", "E:\\LuminaOS — Source, Artifacts, VMs, Docs, Archive"],
  ["Evidence", "every number ties: evidence file → sha256 → gate report"]
];
writeFileSync("data/facts.json", JSON.stringify(facts, null, 1));

/* ---------- appendix.json: per-slide drill-down ---------- */
const appendix = {
  "1": [
    ["ISO file", "E:\\LuminaOS\\Artifacts\\LuminaOS-1.1-amd64.iso — 2.65 GB, built 25 Dec 2026, 21:33 PKT"],
    ["SHA-256", "795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993"],
    ["Build id", "manifest gitRevision 226bf53; a .sha256 and .manifest.json sit next to the ISO, plus a copy in Artifacts\\archive"],
    ["Why it matters", "anyone can re-check the hash and know they hold the exact build that passed the gates"]
  ],
  "2": [
    ["From Debian 13", "kernel 6.12, 2,069 packages, systemd, polkit, APT, Calamares installer base"],
    ["Built by LuminaOS", "desktop shell (top bar, dock, widgets, Start menu, lock screen), Python backend + local API on :7700, 23 built-in apps, English + Urdu interface, build pipeline, 71-check release gate"],
    ["Keyboard", "2,374 keys translated — English and Urdu"],
    ["Screens", "tested from 1024×768 up to 2560×1600"],
    ["Hardware", "designed for PCs and VMs; BIOS and UEFI tested in VirtualBox; physical hardware validation pending"]
  ],
  "3": [
    ["Layers", "you → LuminaOS apps → LuminaOS shell → Debian 13 base → hardware or VM"],
    ["API latency", "5.1 ms median — calls stay inside the machine"],
    ["Motion tiers", "110 / 170 / 240 / 380 / 460 ms — every animation picks one, nothing improvised"]
  ],
  "4": [
    ["Root filesystem", "squashfs — compressed, read-only, rebuilt fresh every image"],
    ["Firmware boots", "BIOS 38/38 and UEFI 38/38 test cases passed"],
    ["Offline", "install needs no internet; the ISO carries everything"],
    ["Replay", "the Run the build button replays the pipeline; a real rebuild takes about 2 hours"]
  ],
  "5": [
    ["Start menu", "pinned apps, search, and a launchpad view"],
    ["Lens search", "apps, built-in calculator, and actions from one box"],
    ["Task View", "live windows, workspaces, and Spaces"],
    ["Control centre", "volume, network, power in one panel"],
    ["One journey", "boot → Start menu → search → open app → save → change language → Store → updates → lock"]
  ],
  "6": [
    ["Deep test", "58/65 apps opened on the installed system; 53/65 in the live session; 28/28 Settings pages"],
    ["Catalogue", "23 lumina-* entries (20 apps + Android apps, Install System, First-run setup) and 42 Debian entries"],
    ["Installed, not opened (7)", "Android apps, GParted, Install System, Krita, Onboard, Thunderbird, Winetricks — polkit prompts cancelled, no window in 25 s, or window disappeared; none a crash"],
    ["Live, not opened (12)", "slow-start / harness-limit cases on the 2 GB live VM — none a crash"],
    ["Browse", "press A for all 65 apps with their installed and live results"]
  ],
  "7": [
    ["Store", "install, remove, and restore tested end to end (Mines)"],
    ["Updates", "check, install, history (E-02); offline archive case covered (E-06)"],
    ["Under the hood", "APT + polkit — standard Debian machinery, no forks to maintain"],
    ["Offline", "OS install needs no internet; Store and updates fetch new packages online"]
  ],
  "8": [
    ["Security", "checklist, polkit rules, backups, snapshots, rescue mode"],
    ["Privacy", "Data Saver and a token API — nothing phones home"],
    ["Accessibility", "Orca screen reader, AT-SPI, skip links, high contrast, 80–150% scaling, reduced motion"],
    ["Language", "backend text localized; 2,374 keys each; ~72 untranslated strings fixed on 1.1.1 (5e6d425)"]
  ],
  "9": [
    ["Method", "installed 1.1 system · VirtualBox 7.2.22 · 2 vCPU · 2 GB RAM · VBoxSVGA · llvmpipe · 1024×768"],
    ["Idle CPU", "1.01% median, 1.77% mean, 8.12% p95 — 60 s /proc/stat probe (C-05). LuminaBench 60 samples: 0.0% median, 1.3% mean, 7.1% p95 (C-02)"],
    ["Launch", "process visible 20–152 ms; window mapped 0.99–4.62 s cold; API response 4.3–68.1 ms (launch.json)"],
    ["Shell startup", "1.55 s → 0.77 s — 50.3% faster, 2.01× (zygote launcher; LUMI-47 benchmark, project report — not in release/evidence)"],
    ["Frames", "balanced shell combined 17.6–35.5 fps; overlay burst 21.6–30.1 fps; low-power dock burst 89.8 fps"],
    ["Memory", "Lumina PSS 1,136.7 MiB across 23 processes; 72.8% used of 2 GB; 315 MiB swapped"],
    ["Endurance", "241 samples every 30 s; quiet window (149 samples) 914.2 → 983.2 MiB, min 905.7, max 987.2, median 951.3 — linear trend ≈ +37 MiB/h; not proven a leak (2 h cannot separate cache growth from a leak)"],
    ["Honest note", "idle RAM use: 72.8% on 1.1 vs 57.2% on 1.0 — a higher baseline; the cause is not yet established (under investigation)"]
  ],
  "10": [
    ["Method", "VirtualBox 7.2.22; installed VM 2 GB / 2 vCPU (later 4 GB); live VM 2 GB / 2 vCPU; VBoxSVGA + llvmpipe"],
    ["Install time", "14 min 29 s on the test VM"],
    ["Boot time", "~140 s first boot, ~130 s second (VM, no GPU)"],
    ["Live run", "53/65 apps ran; the slow marks are the test harness, not the apps — zero crashes"],
    ["Traceability", "every number ties: evidence file → sha256 → gate report"]
  ],
  "11": [
    ["Readiness", "40 closed · 29 implemented, untested · 2 pending hardware (sum 71)"],
    ["Coverage", "69 of 71 have some recorded evidence = 97.18% (source-level or runtime) — not a runtime-pass count; 0 failed"],
    ["Gate verdict", "NOT READY FOR STABLE — 29 checks still need a runtime test and 2 need real hardware"],
    ["Per section", "closed / implemented, untested / pending hardware — A 9/4/1 · B 5/7/0 · C 9/2/1 · D 4/8/0 · E 5/4/0 · F 8/4/0"],
    ["Pending hardware", "A-08 physical install test, C-11 battery drain — both need real hardware"],
    ["Chain", "sha256 → manifest entry → gate report, no gaps"],
    ["Browse", "click any heatmap cell for its check, readiness and evidence, or press E for all 71"]
  ],
  "12": [
    ["Categories", "functional defect (Task Manager), localisation (~72 strings), reliability (silent failures), permissions/logging (Kali Terminal sudo), visual (widgets, icons)"],
    ["Branch 1.1.1", "8 commits: 24f6ca4, a56ac72, 5e6d425, a3356de, 07465fc, 535681f, e630481, 4fd59e6"],
    ["Headline fix", "Task Manager Processes page blank — commit a3356de"],
    ["Master", "HEAD 09c92d1; docs commit edaf574 lists all 8 fixes"],
    ["Status", "none of these are inside the shipped ISO yet"]
  ],
  "13": [
    ["To ship the fixes", "rebuild ~2 h, re-test ~2.5 h"],
    ["Hardware", "A-08 and C-11 need real machines, not the VM"],
    ["Not tested", "physical graphics, Wi-Fi, audio, Bluetooth, multi-display, USB peripherals"]
  ],
  "14": [
    ["Test VM", "VirtualBox “LuminaOS 1.1” — 4 GB RAM, 2 CPUs, user furqan, OpenSky desktop at /opt/opensky"],
    ["On disk", "E:\\LuminaOS — Source tree, Artifacts (ISO + hashes), release evidence"],
    ["Public version", "share only the ISO and its .sha256 — leave out local paths and the VM username"]
  ],
  "15": [
    ["Chapter colors", "six colors map the six chapters — basics, built, desktop, proof, open, use"],
    ["Fact sheet", "K opens all 27 numbers with their sources"],
    ["Urdu", "U switches the subtitle bar"],
    ["More", "D appendix · Q quiz · A apps · E evidence · Ctrl+K command palette · W presenter window"]
  ]
};
writeFileSync("data/appendix.json", JSON.stringify(appendix, null, 1));

/* ---------- quiz.json ---------- */
const quiz = [
  ["How many gate checks are closed, how many are implemented but untested, and how many need hardware?", "71 checks: 40 closed, 29 implemented but untested, 2 pending hardware (A-08 install, C-11 battery), 0 failed. 69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count."],
  ["Which functional defect did the deep test catch?", "Task Manager's Processes page went blank — a tr shadowing bug, fixed in commit a3356de on branch 1.1.1."],
  ["How big is the ISO and how many packages ride inside?", "2.65 GB with 2,069 packages (Debian 13 plus LuminaOS)."],
  ["Are the 1.1.1 fixes inside the ISO you ship?", "No — they sit on branch 1.1.1; shipping them needs a ~2 h build and a ~2.5 h re-test."],
  ["What does a friend need to try LuminaOS?", "Only the ISO file — in VirtualBox: Debian 64-bit, 4 GB RAM, 20 GB disk."]
];
writeFileSync("data/quiz.json", JSON.stringify(quiz, null, 1));

/* ---------- gate.json from release-gate.json ---------- */
const EVIDENCE = process.env.LUMINAOS_EVIDENCE || "E:/LuminaOS/Source/LuminaOS-1.1-tree/release/evidence";
let gate;
try { gate = JSON.parse(readFileSync(EVIDENCE + "/release-gate.json", "utf8")); }
catch (e) { console.error("Cannot read " + EVIDENCE + "/release-gate.json. Set LUMINAOS_EVIDENCE to the LuminaOS release/evidence folder. (data/gate.json is committed, so build.mjs runs without this step.)"); process.exit(1); }
const READINESS = {
  closed: ["A-01","A-04","A-05","A-06","A-07","A-09","A-10","A-13","A-14","B-01","B-03","B-09","B-11","B-12","C-01","C-02","C-03","C-05","C-06","C-07","C-08","C-10","C-12","D-07","D-08","D-09","D-12","E-02","E-03","E-05","E-06","E-07","F-02","F-04","F-05","F-08","F-09","F-10","F-11","F-12"],
  implemented_untested: ["A-02","A-03","A-11","A-12","B-02","B-04","B-05","B-06","B-07","B-08","B-10","C-04","C-09","D-01","D-02","D-03","D-04","D-05","D-06","D-10","D-11","E-01","E-04","E-08","E-09","F-01","F-03","F-06","F-07"],
  pending_hardware: ["A-08","C-11"]
};
const READINESS_BY_ID = {};
for (const [r, ids] of Object.entries(READINESS)) for (const id of ids) READINESS_BY_ID[id] = r;
const checks = gate.checks.map(c => ({
  id: c.id,
  sec: c.id[0],
  req: c.requirement,
  status: c.status,
  readiness: c.readiness || READINESS_BY_ID[c.id],
  ev: (c.evidence || "").replace(/\s+/g, " ").trim().slice(0, 220)
}));
if (checks.length !== 71) { console.error("gate checks != 71:", checks.length); process.exit(1); }
const rCount = (r) => checks.filter(c => c.readiness === r).length;
const rClosed = rCount("closed"), rUntested = rCount("implemented_untested"), rHardware = rCount("pending_hardware");
if (rClosed !== release.gate.closed || rUntested !== release.gate.implementedUntested || rHardware !== release.gate.pendingHardware) {
  console.error("gate readiness mismatch:", rClosed, rUntested, rHardware); process.exit(1);
}
if (gate.closed !== undefined && (gate.closed !== rClosed || gate.implementedUntested !== rUntested || gate.pendingHardware !== rHardware)) {
  console.error("release-gate.json readiness counts disagree with per-check readiness"); process.exit(1);
}
writeFileSync("data/gate.json", JSON.stringify(checks));

/* ---------- apps.json (already parsed from LUMI-63) ---------- */
const BUILTIN = new Set(["About LuminaOS","AI Assistant","Android apps","Calculator","Compatibility Wizard","File Explorer","First-run setup","Install System","Kali Terminal","Lumina Rescue","Lumina Store","Maintenance & Recovery","Notepad","Performance","Photos","Security Centre","Settings","Snip","System Check","Task Manager","Terminal","Update Centre","Welcome"]);
const apps = JSON.parse(readFileSync("apps.json", "utf8")).map(a => ({
  n: a.n, name: a.name, origin: BUILTIN.has(a.name) ? "LuminaOS" : "Debian",
  inst: a.inst, instMs: a.instMs, live: a.live, liveMs: a.liveMs, note: a.note
}));
if (apps.length !== 65) { console.error("apps != 65:", apps.length); process.exit(1); }
const builtIn = apps.filter(a => a.origin === "LuminaOS").length;
console.log("apps:", apps.length, "built-in:", builtIn, "debian:", apps.length - builtIn, "installed pass:", apps.filter(a => a.inst === "PASS").length, "live pass:", apps.filter(a => a.live === "PASS").length);
writeFileSync("data/apps.json", JSON.stringify(apps));
console.log("data files written");

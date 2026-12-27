// Generates data/notes.json (40), data/urdu.json (40), data/facts.json, data/appendix.json (1..40)
// for the 40-slide master deck. Grounded in the flagship deck + release-gate.json + LUMI-63.md.
// Run: node gen-master-data.mjs
import { readFileSync, writeFileSync } from "node:fs";

const flagshipNotes = JSON.parse(readFileSync("data/notes.json", "utf8"));
const flagshipUrdu = JSON.parse(readFileSync("data/urdu.json", "utf8"));
const flagshipFacts = JSON.parse(readFileSync("data/facts.json", "utf8"));
const flagshipAppendix = JSON.parse(readFileSync("data/appendix.json", "utf8"));

/* ---------- notes: 40 entries ---------- */
const N = (time, opening, main, tech, caveat, transition) => ({ time, opening, main, tech, caveat, transition });
const notes = [
  // 1 cover (flagship 1)
  N("~45 s", "Good evening. This is LuminaOS 1.1 — a complete Linux desktop that ships as one 2.65 GB file.",
    "This is the master briefing: the whole story, from why the project exists to the desktop, the engineering, the evidence and what comes next.",
    "The ISO is 2.65 GB with 2,069 packages; its sha256 fingerprint is 795b7ae8…0993.",
    "This briefing covers the 1.1 ISO only. Fixes made after the build live on branch 1.1.1 and are not inside this image.",
    "Let me start with why we built another Linux desktop."),
  // 2 motivation
  N("~40 s", "Why build another Linux desktop?",
    "Five practical goals: a familiar desktop, English and Urdu on the same footing, control over the desktop experience, an offline install, and an evidence-driven release.",
    "The project is not a new kernel or a new package manager — it is a desktop experience and a release process built on Debian 13.",
    "These are the project's own motivations. No market research or external audience data was collected.",
    "So who is it for?"),
  // 3 who it is for
  N("~35 s", "LuminaOS is designed for six groups of people.",
    "Students, home users, developers, Urdu-speaking users, Linux learners, and people with limited connectivity. Each one maps to something concrete in the system: the app set, the familiar layout, Debian underneath, the two languages, and the offline installer.",
    "The installer needs no internet; Store and updates fetch new packages when a connection is available.",
    "These are intended audiences, not market segments — no audience data was collected.",
    "Here is the solution those goals add up to."),
  // 4 the solution
  N("~45 s", "The solution is one system with one connected desktop experience.",
    "One 2.65 GB ISO boots live or installs to disk. One desktop shell, one menu of 65 apps, one Python backend on port 7700, and two languages across all of it.",
    "The terminal shows the benchmark commands and the ISO's sha256 fingerprint — the same fingerprint every gate check is tied to.",
    "The terminal is a replay of real evidence output, not a live shell.",
    "Let me put the whole product on one slide."),
  // 5 product overview
  N("~35 s", "At a glance: 2.65 GB, 2,069 packages, 65 apps, two languages.",
    "65 apps is 23 built by LuminaOS plus 42 from Debian. There are 2,374 translation keys in each language. The release gate has 71 checks: 40 are closed, 29 are implemented but untested, and 2 need real hardware.",
    "The ISO was built on 25 December 2026 at 21:33 PKT from git revision 226bf53; sha256 795b7ae8…0993.",
    "69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count and not the same as being 97% ready. The two pending-hardware checks need real hardware.",
    "Now let me show you the desktop itself."),
  // 6 desktop reveal (flagship 5)
  flagshipNotes[4],
  // 7 desktop anatomy
  N("~40 s", "The desktop is five parts working as one system.",
    "The launcher covers the Start menu, pinned apps, dock, Lens search and the Ctrl+K palette. Window management covers opening, switching, resizing and moving windows, plus Task View, workspaces and Spaces. Notifications, Settings and the session complete the picture.",
    "Super opens Start, Super+E opens Files, Super+I opens Settings, Super+Tab opens Task View and Alt+Tab switches windows (F-08). Settings has 28 pages; 28/28 opened in the deep test.",
    "This is a conceptual view, grounded in the shell features and the deep test results.",
    "Let me start with search and navigation."),
  // 8 search and navigation
  N("~35 s", "Search and navigation run through one box.",
    "The Start menu holds pinned apps, search and a launchpad view. Lens search finds apps, does calculator maths and runs actions. Ctrl+K opens the command palette. The dock keeps pinned and running apps.",
    "In the deep test, Lens calculator returned 2+2 = 4, Lens apps for 'firefox' returned 2 results, and file search returned 4 results.",
    "Search and shell surfaces passed on the installed 1.1 system; the live session is much slower.",
    "Next: managing windows and workspaces."),
  // 9 window management
  N("~35 s", "Window management covers the everyday actions and the overview.",
    "Open, switch, minimise, maximise, resize, move and close windows. Alt+Tab switches the active window; Super+Tab opens Task View, which shows live windows, workspaces and Spaces. The control centre adds Spaces alongside four desktops.",
    "Keyboard navigation passed on the installed 1.1 system: Super+Tab opened Task View and Alt+Tab switched the active window (F-08).",
    "The screenshot shows Task View with four desktops and no open windows.",
    "Next: making the desktop your own."),
  // 10 personalisation
  N("~40 s", "Personalisation lives in Settings.",
    "Light and dark themes, wallpaper, widgets, UI scaling from 80% to 150%, dock settings, high contrast and reduced motion. The light theme screenshot shows the same desktop with the light palette.",
    "Theme switching was verified light → dark through the settings API (F-09); 150% interface scale was applied and captured (F-11); 1366×768 and 2560×1600 were also captured (F-10, F-11).",
    "High contrast and reduced motion are present in the shell; the gate marks full accessibility validation as partly pending.",
    "Now the application ecosystem."),
  // 11 apps (flagship 6)
  flagshipNotes[5],
  // 12 built-in showcase
  N("~40 s", "Six built-in apps cover the everyday jobs.",
    "Store installs, removes and restores apps. Files browses folders and files. Settings has 28 pages. Task Manager shows processes, performance and system stats. Update Centre checks, installs and keeps history. Security Centre holds the checklist, permissions, backups, snapshots and rescue mode.",
    "All six opened in the deep test on the installed 1.1 system; 28/28 Settings pages opened. File Explorer opened in 2.6 s cold in the launch probe (C-07).",
    "Task Manager's Processes page was blank in 1.1 — fixed on branch 1.1.1 (a3356de), not in the 1.1 ISO.",
    "Here is what a real daily task looks like."),
  // 13 productivity workflow
  N("~40 s", "Here is one connected daily workflow, step by step.",
    "Open Files, create a folder, open Notepad, write a note and save it, find it with search, reopen it, change a setting in Settings, and see it apply across the desktop.",
    "Super+E opens Files, Super+I opens Settings, Super opens Start, and typing 'calc' + Down + Enter launches the first result (F-08). Files, Notepad, search, Settings and themes all passed on the installed 1.1 system.",
    "The workflow is a representative task; the shortcuts and app launches are the tested parts.",
    "Two apps deserve a closer look — Store first."),
  // 14 Lumina Store
  N("~35 s", "Lumina Store installs, removes and restores apps from the catalogue.",
    "On the final ISO, Mines was removed, installed, removed again and restored. The Store recorded 2 history entries and the polkit authentication dialog was answered.",
    "The catalogue has 65 entries: 23 built by LuminaOS and 42 from Debian. Under the hood it is APT and polkit — standard Debian machinery.",
    "Store and updates need a connection to fetch new packages; with the network off, Store still opened and served the local catalogue (D-09).",
    "Next: Update Centre."),
  // 15 Update Centre
  N("~35 s", "Update Centre checks for updates, installs them and keeps a history.",
    "On the final ISO it found 3 updates — login.defs, passwd and libzstd1 — upgraded all 3, and recorded 3 history entries: checked, started and done.",
    "The previous release and earlier 1.1 builds are archived with matching sha256 checksums (E-06). Daily security updates are enabled through lumina-auto-updates.timer.",
    "With the network off, the check returned gracefully with zero updates (D-09).",
    "Next: one desktop, two languages."),
  // 16 English and Urdu
  N("~40 s", "One desktop, two languages.",
    "English and Urdu each have 2,374 keys, with 0 missing in the catalogue. The interface flips to a right-to-left layout for Urdu, with an Urdu keyboard, and the backend text is localized too.",
    "Real labels from the desktop: Settings ترتیبات, Files فائلز, Store لومینا اسٹور, Updates اپ ڈیٹس, Security سیکیورٹی سینٹر, Language زبان.",
    "About 72 untranslated strings were found in the deep test and fixed on branch 1.1.1 (5e6d425) — not in the 1.1 ISO yet.",
    "Next: accessibility."),
  // 17 accessibility
  N("~40 s", "Accessibility is built into the shell and Settings — and the deck separates what is tested from what is present.",
    "Tested: keyboard-only navigation, UI scale at 150%, and the 1366×768, 1920×1080 and 2560×1600 display modes. Present: the Orca screen reader with AT-SPI, high contrast, reduced motion and skip links.",
    "Keyboard-only traversal passed (F-08); 150% scale applied with uiScale 150 and GTK text-scaling-factor 1.5 (F-11); Orca focus bridge and backend checks are in place (F-07).",
    "Full screen-reader validation on real hardware is still recommended; the runtime screen-reader test is pending.",
    "Now: what makes LuminaOS its own project?"),
  // 18 own project
  N("~40 s", "What makes LuminaOS its own project?",
    "From Debian 13 comes the kernel 6.12, 2,069 packages, systemd, polkit, APT and the Calamares installer. Built by LuminaOS: the desktop shell, the Python backend and local API on :7700, 23 built-in apps, the English and Urdu interface, the build pipeline and the 71-check release gate.",
    "LuminaOS is not a new kernel or a new package manager. It is a desktop experience and a release process built on Debian.",
    "Debian is doing a lot of the heavy lifting — and that is the point: a well-known base, so normal Linux programs work.",
    "Here is how the layers fit together."),
  // 19 architecture (flagship 3)
  flagshipNotes[2],
  // 20 how the shell works
  N("~40 s", "The shell is a WebKitGTK front-end talking to a Python backend over a local API on port 7700.",
    "API latency is 5.1 ms median with a p95 of 12.79 ms. Every animation picks one of five motion tiers: 110, 170, 240, 380 or 460 ms. Shell startup went from 1.55 s to 0.77 s — 50.3% faster, 2.01× — with the zygote launcher.",
    "Motion tiers: 110 / 170 / 240 / 380 / 460 ms. API latency from the 60 s idle probe (C-05); shell startup from the LUMI-47 benchmark, project report — not in release/evidence.",
    "The shell startup figure is a project benchmark, not a release-gate evidence entry.",
    "So what happens when you open an app?"),
  // 21 how an app launches
  N("~35 s", "An app launch is four steps: request, API, process, window.",
    "The shell asks the local API to open the app. The Python backend starts it and answers in 4.3–68.1 ms. The process is visible in /proc within 20–152 ms. The X window is mapped and viewable in 0.99–4.62 s cold for the 8 built-in apps.",
    "The launch probe polled the API window list every 20 ms and checked XGetWindowAttributes IsViewable (C-07).",
    "Cold launch means the first launch by the probe in that session; the page cache was partly warm from the UX run.",
    "Here is how the ISO itself is built."),
  // 22 ISO build pipeline (flagship 4)
  flagshipNotes[3],
  // 23 boot and installation
  N("~40 s", "The same ISO boots on BIOS and UEFI, installs offline, and boots again from disk.",
    "BIOS boot passed 38 of 38 checks with the desktop in about 140 s; UEFI passed 38 of 38 in about 130 s. The offline Calamares install completed 37 of 37 jobs in 14 min 29 s. First boot reached the greeter at 1024×768, and the system booted from disk after the ISO was removed.",
    "The offline install ran with the VM network adapter removed (A-09); the installed system booted with the ISO detached (A-10, A-13).",
    "All of this was in VirtualBox 7.2.22; installation on a physical PC (A-08) is still pending.",
    "Next: the security model."),
  // 24 security model
  N("~40 s", "The security model has four parts.",
    "Security Centre holds the checklist, backups, snapshots and rescue mode. Sensitive operations use polkit auth_admin. The local API is protected by a token, and passwords never go on the command line.",
    "Tested on the final ISO: polkit prompts were answered for Store (F-05) and updates (E-02), and suspend locked the session with the password unlocking it (D-08).",
    "Pending runtime verification: polkit rules (B-02), two-session isolation (B-04), WebKit audit (B-05), PAM login (B-06), lock crash/VT-switch (B-07) and the token permission audit (B-08).",
    "Next: privacy and user control."),
  // 25 privacy
  N("~35 s", "Privacy and user control are local by design.",
    "Data Saver is in Privacy Centre, and security updates stay visible even in Data Saver mode. The local API is protected by a token. Nothing phones home: the API stays on the machine, and Store and updates fetch packages only when you ask. Settings, app data and logs live locally; diagnostics omit audit and shell logs by default.",
    "Privacy Centre is one of the 28 Settings pages opened in the deep test; diagnostics omit audit and shell logs by default (B-12).",
    "With the network off, the API answered, Update Centre returned gracefully and Store served the local catalogue (D-09).",
    "Next: recovery and maintenance."),
  // 26 recovery
  N("~40 s", "Recovery and maintenance are built in — and the stress cases passed.",
    "Maintenance & Recovery and Lumina Rescue are built-in apps. Backups and snapshots are part of Security Centre, and Update Centre can create a personal backup first. Rescue mode is part of the security model. Under pressure: 196 MiB free, API answered in 2.0–3.5 ms, no OOM-kill. Sleep and resume returned with the terminal intact. With the network off, the API answered in 30.1 ms.",
    "Low memory (D-07), sleep/resume (D-08) and network disconnect (D-09) all ran on the installed 1.1 system from the final ISO.",
    "Backup restoration is unit-tested; a full restore on the built ISO is still pending (E-08).",
    "Now: how all of this was tested."),
  // 27 testing methodology
  N("~40 s", "Testing ran on one VM recipe with five kinds of probe.",
    "VirtualBox 7.2.22, 2 vCPU, 2 GB RAM for the test runs — the installed VM was later raised to 4 GB — VBoxSVGA with llvmpipe at 1024×768. The probes: a 60 s /proc/stat idle probe, LuminaBench with 60 samples, a launch probe polling every 20 ms, an XDamage frame probe, and a 2-hour endurance run with 241 samples every 30 s.",
    "Every number ties: evidence file → sha256 → gate report. The live session is a 2 GB VM and is 5–10× slower than the installed system.",
    "These are VM numbers with software rendering; physical hardware performance is not measured yet.",
    "Let me start with startup performance."),
  // 28 startup performance
  N("~35 s", "Shell startup was cut in half.",
    "Shell startup went from 1.55 s to 0.77 s — 50.3% faster, 2.01× — with the zygote launcher. BIOS boot reaches the desktop in about 140 s and UEFI in about 130 s. The offline install takes 14 min 29 s for 37 of 37 jobs.",
    "Shell startup is from the LUMI-47 benchmark, project report — not in release/evidence. Boot and install are from A-04, A-05, A-07 and A-09.",
    "Boot times are VM times with no GPU; real hardware will differ.",
    "Next: application performance."),
  // 29 application performance
  N("~40 s", "Application performance is measured from request to visible window.",
    "Cold launch for 8 built-in apps ranges from 992 ms for Photos to 4,617 ms for Update Centre. The process is visible in 20–152 ms, and the API answers in 4.3–68.1 ms. Idle CPU is 1.01% median over the 60 s probe.",
    "Cold launch: Photos 992, Lumina Store 1,213, Calculator 1,336, Settings 1,383, Notepad 2,054, File Explorer 2,617, Task Manager 4,054, Update Centre 4,617 ms (C-07).",
    "Cold means the first launch by the probe in that session; warm relaunch times are in the evidence.",
    "Next: memory and resources."),
  // 30 memory and resources
  N("~45 s", "The 2-hour endurance run took 241 samples every 30 seconds.",
    "In the quiet window — 18:00 to 19:14Z, 149 samples — memory moved from 914.2 to 983.2 MiB, with a minimum of 905.7, a median of 951.3 and a maximum of 987.2. The first ~45 minutes included the performance probes, so the whole-run trend is down; the quiet window rose about 37 MiB per hour — not proven to be a leak. Lumina's PSS is 1,136.7 MiB across 23 processes.",
    "Idle RAM use is 72.8% on 1.1 versus 57.2% on 1.0 — a higher baseline; the cause is not yet established (under investigation). 315 MiB swapped on the 2 GB VM.",
    "A slow rise over two hours is not proof of a leak — and two hours is not proof of no leak either; a longer run is needed to separate cache growth from a leak.",
    "Next: reliability testing."),
  // 31 reliability testing
  N("~40 s", "Reliability testing covered endurance, low memory, sleep and resume, network off, three power presets and frame consistency.",
    "The 2-hour endurance run took 241 samples: in the quiet window memory rose from 914 to 983 MiB, about 37 MiB per hour — not proven to be a leak. Low memory survived with 196 MiB free and the API answered. Sleep locked the session and resume returned the desktop intact. With the network off, the API answered and Store served the local catalogue. Frame rates: balanced shell combined 17.6–35.5 fps, overlay burst 21.6–30.1 fps, low-power dock burst 89.8 fps.",
    "C-10, D-07, D-08, D-09, C-02, C-03 and C-08 all ran on the installed 1.1 system from the final ISO.",
    "Frame rates are from llvmpipe software rendering in VirtualBox, not from a GPU.",
    "Here is the full test results dashboard."),
  // 32 test results dashboard (flagship 10)
  flagshipNotes[9],
  // 33 release gate (flagship 11)
  flagshipNotes[10],
  // 34 deep test findings (flagship 12)
  flagshipNotes[11],
  // 35 version 1.1.1 improvements
  N("~40 s", "Version 1.1.1 is eight commits on a branch — none of them are in the 1.1 ISO yet.",
    "The fixes cover the Task Manager Processes page, about 72 untranslated Urdu strings, silently ignored failures, Kali Terminal sudo log noise, widget cards in the light theme, the This PC and Trash icons, and the test-release assertions.",
    "Branch 1.1.1 commits: 24f6ca4, a56ac72, 5e6d425, a3356de, 07465fc, 535681f, e630481, 4fd59e6. Master HEAD 09c92d1; docs commit edaf574 lists all 8 fixes.",
    "A fix in the source branch is not a verified release fix. Shipping them needs a new build (~2 h) and a re-test (~2.5 h).",
    "So what remains unverified?"),
  // 36 what remains unverified
  N("~35 s", "Two checks need real hardware, and several things were never tested.",
    "A-08, installation on a physical PC, and C-11, battery behaviour on a laptop, cannot run in a VM. Physical graphics, Wi-Fi, audio, Bluetooth, multi-display and USB peripherals were never tested. 7 installed and 12 live app outcomes need classification — none were crashes. And the 1.1.1 fixes have not been regression-tested in a build.",
    "The 1.1 ISO still has the blank Task Manager Processes page. Gate verdict: NOT READY FOR STABLE.",
    "Pending is not a failure: it means the evidence does not exist yet.",
    "Here is the roadmap to close it."),
  // 37 release roadmap
  N("~35 s", "The roadmap runs from 1.0 to a release decision.",
    "1.0 was the first release; 1.1 is the ISO from 25 December; 1.1.1 is the source fixes from 26 December. Next comes a new candidate build of about 2 hours, a regression re-test of about 2.5 hours, hardware validation for A-08, C-11 and physical devices, and then the release decision.",
    "The timeline is an estimate, not a promise; hardware testing can add time.",
    "The 1.1 ISO still has the blank Task Manager Processes page until the new build lands.",
    "Here is how to try it."),
  // 38 how to try (flagship 14)
  flagshipNotes[13],
  // 39 project summary
  N("~40 s", "Six things to remember about LuminaOS 1.1.",
    "A complete Linux desktop on Debian 13 in one 2.65 GB ISO. Its own shell, backend and 23 built-in apps — 65 entries in the menu. English and Urdu, 2,374 keys each. Store and updates tested on the final ISO. Documented performance: 1.01% idle CPU, 1.55 → 0.77 s shell startup, 2 h endurance. And 40 gate checks closed, 29 implemented but untested, 2 pending hardware — 69 of 71 have some recorded evidence (97.18%), 0 failed — with the open items and the 1.1.1 fixes clearly listed.",
    "Press U for Urdu subtitles, K for the fact sheet, D for the drill-down appendix, Q for the quiz, A for the app explorer.",
    "The goal is not to look finished. It is to be honest about what is proven and what is next.",
    "One last thought."),
  // 40 cinematic conclusion
  N("~30 s", "LuminaOS: a desktop built around familiarity, language and control.",
    "Built on Debian. Developed with purpose. Tested with evidence. The current release is the 1.1 ISO — 2.65 GB, sha256 795b7ae8… — and the 1.1.1 fixes sit on a branch, not in the ISO yet.",
    "40 gate checks closed; 29 implemented, untested; 2 pending hardware; 69 of 71 have some recorded evidence (97.18%); 0 failed.",
    "The next step is a new build from branch 1.1.1, a regression re-test, and hardware validation.",
    "Thank you — questions welcome."),
];

/* ---------- urdu: 40 entries ---------- */
const urdu = [
  flagshipUrdu[0],
  "ہم نے ایک اور لینکس ڈیسک ٹاپ کیوں بنایا؟ آسانی، اردو اور انگریزی، مکمل کنٹرول، آف لائن تنصیب اور شواہد پر مبنی ریلیز۔",
  "یہ ڈیسک ٹاپ کن کے لیے ہے: طلبہ، گھریلو صارفین، ڈویلپرز، اردو بولنے والے، لینکس سیکھنے والے اور محدود انٹرنیٹ والے لوگ۔",
  "ایک نظام، ایک جڑا ہوا ڈیسک ٹاپ تجربہ — ایک آئی ایس او، ایک شیل، ایک ایپ مینو اور دو زبانیں۔",
  "ایک نظر میں: 2.65 جی بی، 2,069 پیکجز، 65 ایپس، دو زبانیں، 2,374 ترجمے کے کلید ہر زبان میں، اور 71 میں سے 40 مراحل مکمل، 29 نافذ مگر غیر آزمودہ، 2 ہارڈویئر کے منتظر۔",
  flagshipUrdu[4],
  "ڈیسک ٹاپ پانچ حصوں سے مل کر ایک نظام بناتا ہے: لانچر، ونڈو مینجمنٹ، اطلاعات، سیٹنگز اور سیشن۔",
  "تلاش اور نیویگیشن: اسٹارٹ مینو، لینس سرچ، Ctrl+K کمانڈ پیلیٹ اور پن شدہ ایپس۔",
  "ونڈو مینجمنٹ: کھولیں، سوئچ کریں، چھوٹا یا بڑا کریں، اور ٹاسک ویو میں ورک اسپیسز کے درمیان جائیں۔",
  "ذاتی بنائیں: لائٹ اور ڈارک تھیمز، وال پیپر، 80 سے 150 فیصد اسکیلنگ، ڈاک، وجٹس، ہائی کنٹراسٹ اور کم حرکت۔",
  "مجموعی طور پر 65 ایپلی کیشنز، جن میں 23 لومینا او ایس کی اپنی اور 42 ڈیبیان سے ہیں۔",
  "چھ اہم بلٹ اِن ایپس: اسٹور، فائلز، سیٹنگز، ٹاسک مینیجر، اپ ڈیٹ سینٹر اور سیکیورٹی سینٹر۔",
  "روزمرہ کا کام: فائلز کھولیں، فولڈر بنائیں، نوٹ لکھیں اور محفوظ کریں، ڈھونڈیں، دوبارہ کھولیں اور سیٹنگ بدلیں۔",
  "لومینا اسٹور: ایپس انسٹال، ہٹائیں اور بحال کریں — آخری آئی ایس او پر مائنز کے ساتھ آزمایا گیا۔",
  "اپ ڈیٹ سینٹر: اپ ڈیٹس چیک کریں، انسٹال کریں اور تاریخ دیکھیں — آزمائش میں 3 پیکجز اپ گریڈ ہوئے۔",
  "ایک ڈیسک ٹاپ، دو زبانیں: انگریزی اور اردو، ہر ایک میں 2,374 کلید، دائیں سے بائیں ترتیب اور اردو کی بورڈ۔",
  "رسائی کی سہولیات: کی بورڈ نیویگیشن، 80 سے 150 فیصد اسکیلنگ، اورکا اسکرین ریڈر، ہائی کنٹراسٹ اور کم حرکت — کیا آزمایا گیا اور کیا موجود ہے۔",
  "ڈیبیان 13 بنیاد ہے؛ ڈیسک ٹاپ شیل، بیک اینڈ، 23 ایپس، دو زبانیں، بلڈ پائپ لائن اور 71 مراحل کا گیٹ لومینا او ایس نے بنایا ہے۔",
  flagshipUrdu[2],
  "شیل کیسے کام کرتا ہے: WebKitGTK فرنٹ اینڈ، پائتھون بیک اینڈ، پورٹ 7700 پر لوکل API، 5.1 ملی سیکنڈ کی اوسط تاخیر اور پانچ موشن ٹائرز۔",
  "ایپ کیسے کھلتی ہے: درخواست، API، پروسیس اور ونڈو — پروسیس 20 سے 152 ملی سیکنڈ میں نظر آتا ہے۔",
  flagshipUrdu[3],
  "بوٹ اور تنصیب: BIOS 38/38، UEFI 38/38، آف لائن تنصیب 37/37 صرف 14 منٹ 29 سیکنڈ میں، پہلا بوٹ 1024×768 پر۔",
  "سیکیورٹی ماڈل: سیکیورٹی سینٹر، polkit اجازت، ٹوکن سے محفوظ لوکل API، اور پاس ورڈ کبھی کمانڈ لائن پر نہیں — کیا آزمایا گیا اور کیا باقی ہے۔",
  "رازداری اور کنٹرول: ڈیٹا سیور، لوکل API ٹوکن، کوئی ڈیٹا باہر نہیں جاتا، اور ڈیٹا آپ کی مشین پر رہتا ہے۔",
  "بحالی اور مرمت: مینٹیننس اور ریسکیو، لومینا ریسکیو، بیک اپ، اسنیپ شاٹس، کم میموری، سلیپ اور نیٹ ورک بند۔",
  "جانچ کا طریقہ: VirtualBox 7.2.22، 2 vCPU، 2 جی بی ریم، سافٹ ویئر رینڈرنگ، اور پانچ قسم کے ٹیسٹ۔",
  "اسٹارٹ اپ کی رفتار: شیل اسٹارٹ اپ 1.55 سے 0.77 سیکنڈ — 50.3 فیصد تیز۔",
  "ایپلی کیشن کی رفتار: کولڈ لانچ 992 سے 4,617 ملی سیکنڈ، پروسیس 20 سے 152 ملی سیکنڈ، API 4.3 سے 68.1 ملی سیکنڈ۔",
  "میموری اور وسائل: دو گھنٹے کے ٹیسٹ میں 241 نمونے — میموری ایک حد میں رہی، مسلسل اوپر نہیں بڑھی۔",
  "استحکام کی جانچ: دو گھنٹے کا ٹیسٹ، 196 میبی کم میموری، سلیپ اور ریزیوم، نیٹ ورک بند، تین پاور پریسیٹس اور فریم ریٹ۔",
  flagshipUrdu[9],
  flagshipUrdu[10],
  flagshipUrdu[11],
  "ورژن 1.1.1 کی اصلاحات: برانچ 1.1.1 پر آٹھ کمیٹس — ابھی 1.1 آئی ایس او میں شامل نہیں۔",
  "جو ابھی غیر تصدیق شدہ ہے: حقیقی ہارڈویئر پر تنصیب اور بیٹری، فزیکل ڈیوائسز، 7 انسٹالڈ اور 12 لائیو ایپ نتائج، اور 1.1.1 کی دوبارہ جانچ۔",
  "ریلیز روڈ میپ: 1.0، پھر 1.1، پھر 1.1.1 کے سورس فکسز، نیا بلڈ، دوبارہ جانچ، ہارڈویئر تصدیق اور ریلیز کا فیصلہ۔",
  flagshipUrdu[13],
  "لومینا او ایس کے بارے میں یاد رکھنے کے لیے چھ اہم باتیں۔",
  "لومینا او ایس: آسانی، زبان اور کنٹرول کے گرد بنایا گیا ڈیسک ٹاپ — ڈیبیان پر مبنی، مقصد کے ساتھ تیار، شواہد کے ساتھ آزمایا گیا۔",
];

/* ---------- facts: flagship 26 + master additions ---------- */
const facts = flagshipFacts.concat([
  ["API latency", "5.1 ms median, p95 12.79 ms — local API on :7700 (C-05)"],
  ["Motion tiers", "110 / 170 / 240 / 380 / 460 ms — every animation picks one"],
  ["Memory · endurance", "quiet window 914.2 → 983.2 MiB (149 samples); PSS 1,136.7 MiB across 23 processes"],
  ["Idle RAM", "57.2% on 1.0 vs 72.8% on 1.1 — 315 MiB swapped on the 2 GB VM"],
  ["Frames", "balanced shell combined 17.6–35.5 fps; overlay burst 21.6–30.1 fps; low-power dock burst 89.8 fps"],
  ["Low memory", "196 MiB free — API answered in 2.0–3.5 ms; no OOM-kill (D-07)"],
  ["Sleep / resume", "suspend locked the session; password unlocked it; terminal intact (D-08)"],
  ["Network off", "API answered 30.1 ms; Update Centre returned gracefully; Store served the catalogue (D-09)"],
  ["Store", "Mines remove → install → remove → restore; 2 history entries (F-05)"],
  ["Updates", "3 updates found, 3 packages upgraded, 3 history entries (E-02)"],
  ["1.1.1 branch", "8 commits — 24f6ca4, a56ac72, 5e6d425, a3356de, 07465fc, 535681f, e630481, 4fd59e6"],
  ["Master / docs", "master HEAD 09c92d1; docs commit edaf574 lists all 8 fixes"],
  ["Translations", "2,374 keys in English and 2,374 in Urdu — 0 missing; ~72 strings fixed on 1.1.1"],
  ["Test VM", "VirtualBox 7.2.22 · 2 vCPU · 2 GB RAM (installed VM later 4 GB) · VBoxSVGA + llvmpipe · 1024×768"],
]);

/* ---------- appendix: 40 slides ---------- */
const appendix = {
  "1": flagshipAppendix["1"],
  "2": [
    ["Motivations", "familiarity · English + Urdu · control over the desktop experience · offline install · evidence-driven release"],
    ["Not a new base", "LuminaOS is not a new kernel or a new package manager — it is a desktop experience and a release process built on Debian 13"],
    ["Honesty", "the goal is not to look finished — it is to be honest about what is proven and what is next"],
    ["No market research", "these are the project's own motivations; no audience data was collected"],
  ],
  "3": [
    ["Intended audiences", "students · home users · developers · Urdu-speaking users · Linux learners · people with limited connectivity"],
    ["Not market research", "the slide labels these as intended audiences; no audience data was collected"],
    ["Offline scope", "the installer needs no internet; Store and updates fetch new packages when a connection is available"],
    ["Hardware", "designed for PCs and VMs; BIOS and UEFI tested in VirtualBox; physical hardware validation pending"],
  ],
  "4": [
    ["One file", "2.65 GB ISO — try it live from the ISO or install it to disk with Calamares"],
    ["One desktop", "top bar, dock, widgets, Start menu, search, notifications and lock screen"],
    ["One menu", "65 apps: 23 built by LuminaOS + 42 from Debian"],
    ["One backend", "Python backend + local API on :7700; API latency 5.1 ms median"],
    ["Two languages", "English and Urdu, 2,374 keys each, right-to-left layout"],
  ],
  "5": [
    ["ISO", "2.65 GB, built 25 Dec 2026 at 21:33 PKT from git revision 226bf53; sha256 795b7ae8…0993"],
    ["Packages", "2,069 — Debian 13 base plus the LuminaOS parts"],
    ["Apps", "65 in the menu: 23 built-in + 42 from Debian"],
    ["Languages", "English and Urdu — 2,374 keys each"],
    ["Gate", "71 checks: 40 closed, 29 implemented, untested, 2 pending hardware (A-08, C-11), 0 failed — 69 of 71 have some recorded evidence (97.18%)"],
  ],
  "6": flagshipAppendix["5"],
  "7": [
    ["Launcher", "Start menu, pinned apps, dock, Lens search, command palette (Ctrl+K); Super opens Start (F-08)"],
    ["Window management", "open, switch, minimise, maximise, resize, move, close; Task View, workspaces, Spaces; Alt+Tab, Super+Tab (F-08)"],
    ["Notifications", "toast overlay, notification centre, clear — notifications passed the deep test"],
    ["Settings", "28 pages; 28/28 opened in the deep test"],
    ["Session", "login greeter, lock screen, idle lock, suspend/resume, power — lock + resume tested (D-08)"],
  ],
  "8": [
    ["Start menu", "pinned apps, search, launchpad view; Super opens the Start overlay (F-08)"],
    ["Lens search", "apps, built-in calculator, actions; deep test: 2+2 = 4, 'firefox' 2 results, file search 4 results"],
    ["Command palette", "Ctrl+K opens the command palette from the Start menu"],
    ["Dock", "pinned and running apps, plus a hidden-apps chevron"],
    ["Deep test", "search overlay and shell surfaces passed on the installed 1.1 system"],
  ],
  "9": [
    ["Window actions", "open, switch, minimise, maximise, resize, move and close"],
    ["Switch", "Alt+Tab switches the active window; Super+Tab opens Task View (F-08)"],
    ["Task View", "live windows, workspaces and Spaces; screenshot shows four desktops"],
    ["Control centre", "Spaces alongside four desktops; volume, network, power in one panel"],
    ["Evidence", "keyboard navigation passed on the installed 1.1 system (F-08)"],
  ],
  "10": [
    ["Themes", "light → dark verified through the settings API; native GTK/xfwm4 followed (F-09)"],
    ["Wallpaper and widgets", "wallpaper, clock, system meters, calendar, quick notes"],
    ["UI scaling", "80–150%; 150% applied with uiScale 150 and GTK text-scaling-factor 1.5 (F-11)"],
    ["Displays", "1366×768, 1920×1080 and 2560×1600 captured (F-10, F-11)"],
    ["Accessibility options", "high contrast and reduced motion are built into the shell"],
    ["Settings pages", "28 pages, including personalisation, walls, dock, accessibility and spaces"],
  ],
  "11": flagshipAppendix["6"],
  "12": [
    ["Store", "install, remove and restore apps from the catalogue (F-05)"],
    ["Files", "File Explorer opened in 2,617 ms cold in the launch probe (C-07); deep test PASS"],
    ["Settings", "28 pages; 28/28 opened in the deep test"],
    ["Task Manager", "Processes page blank in 1.1 — fixed on branch 1.1.1 (a3356de)"],
    ["Update Centre", "check, install, history (E-02); deep test PASS"],
    ["Security Centre", "checklist, polkit permissions, backups, snapshots, rescue mode; deep test PASS"],
  ],
  "13": [
    ["Workflow", "open Files → create folder → Notepad → write → save → find it → reopen → change a setting"],
    ["Tested shortcuts", "Super+E opens Files, Super+I opens Settings, Super opens Start, typing 'calc' + Down + Enter launches the first result (F-08)"],
    ["Tested apps", "Files, Notepad, search, Settings and themes passed on the installed 1.1 system"],
    ["Settings state", "Settings reflect the actual system state — requested, saved and effective (F-04)"],
    ["Caveat", "the workflow is a representative task; the shortcuts and app launches are the tested parts"],
  ],
  "14": [
    ["Store", "install, remove and restore tested end to end on the final ISO (F-05)"],
    ["Mines", "remove preinstalled → install → remove → restore install; dpkg states confirmed"],
    ["History", "store history recorded 2 entries; polkit authentication dialog answered"],
    ["Catalogue", "65 entries: 23 built by LuminaOS + 42 from Debian"],
    ["Under the hood", "APT + polkit — standard Debian machinery, no forks to maintain"],
    ["Offline", "with the network off, Store opened and served the local catalogue (D-09)"],
  ],
  "15": [
    ["Updates", "check job found 3 updates: login.defs, passwd, libzstd1; install job upgraded all 3 (E-02)"],
    ["History", "3 entries: checked, started, done; journal state done"],
    ["Offline archive", "previous 2025-11-20 release + earlier 1fe92a0, 42ed9f86, ea06af85 builds archived with matching sha256 (E-06)"],
    ["Offline behaviour", "with the network off, the check returned gracefully (ok, count 0, 2.79 s) (D-09)"],
    ["Daily security updates", "enabled — lumina-auto-updates.timer"],
  ],
  "16": [
    ["Keys", "2,374 in English and 2,374 in Urdu — 0 missing in the catalogue"],
    ["Real labels", "Settings ترتیبات · Files فائلز · Store لومینا اسٹور · Updates اپ ڈیٹس · Security سیکیورٹی سینٹر · Language زبان"],
    ["Layout", "right-to-left layout and an Urdu keyboard"],
    ["Backend", "backend text is localized too"],
    ["1.1.1 fix", "~72 untranslated strings fixed on branch 1.1.1 (5e6d425) — not in the 1.1 ISO yet"],
  ],
  "17": [
    ["Tested", "keyboard-only navigation (F-08); UI scale 150% (F-11); 1366×768, 1920×1080, 2560×1600 (F-10, F-11)"],
    ["Present", "Orca screen reader + AT-SPI focus bridge (F-07); high contrast; reduced motion; skip links"],
    ["Pending", "runtime screen-reader test; full validation on real hardware is still recommended"],
    ["Settings page", "accessibility page opened in the deep test (28/28 Settings pages)"],
  ],
  "18": [
    ["From Debian 13", "kernel 6.12 · 2,069 packages · systemd · polkit · APT · Calamares installer"],
    ["Built by LuminaOS", "desktop shell · Python backend + local API on :7700 · 23 built-in apps · English + Urdu interface · build pipeline · 71-check release gate"],
    ["Not a new base", "LuminaOS is not a new kernel or a new package manager"],
    ["Numbers", "23 built-in apps · 2,374 keys each · :7700 local API · 71 gate checks"],
  ],
  "19": flagshipAppendix["3"],
  "20": [
    ["Front-end", "the shell is drawn by WebKitGTK"],
    ["Backend", "Python backend + local API on :7700; API latency median 5.12 ms, p95 12.79 ms (C-05)"],
    ["Motion tiers", "110 / 170 / 240 / 380 / 460 ms — every animation picks one"],
    ["Shell startup", "1.55 s → 0.77 s — 50.3% faster, 2.01× (zygote launcher; LUMI-47 benchmark, project report — not in release/evidence)"],
    ["Caveat", "shell startup is a project benchmark, not a release-gate evidence entry"],
  ],
  "21": [
    ["Request", "POST /api/app/open through the local API"],
    ["API", "response 4.3–68.1 ms"],
    ["Process", "lumina-app process visible in /proc within 20–152 ms"],
    ["Window", "X window mapped and viewable in 0.99–4.62 s cold (8 built-in apps)"],
    ["Method", "window list polled every 20 ms + XGetWindowAttributes IsViewable (C-07)"],
  ],
  "22": flagshipAppendix["4"],
  "23": [
    ["BIOS boot", "38/38 checks; desktop fully painted in about 140 s (A-04)"],
    ["UEFI boot", "38/38 checks; desktop fully painted in about 130 s (A-05)"],
    ["Install", "Calamares offline 37/37 jobs in 14 min 29 s at 2048 MB RAM (A-07, A-09)"],
    ["First boot", "Aurora greeter at 1024×768 → login → desktop; system check ok (A-10)"],
    ["Media removal", "ISO ejected; booted from the 20 GB disk with no ISO attached (A-13)"],
    ["Pending", "A-08 installation on a physical PC"],
  ],
  "24": [
    ["Security Centre", "checklist, polkit permissions, backups, snapshots, rescue mode"],
    ["polkit", "auth_admin for sensitive operations; manage-units removed (B-02 — runtime verification pending)"],
    ["Local API", "token-protected on :7700; token file 0600 (B-08 — runtime permission audit pending)"],
    ["Passwords", "never on the command line"],
    ["Tested", "polkit prompts answered for Store (F-05) and updates (E-02); suspend locked the session (D-08)"],
    ["Pending", "B-02 polkit rules · B-04 two-session isolation · B-05 WebKit audit · B-06 PAM login · B-07 lock crash/VT-switch · B-08 token audit"],
  ],
  "25": [
    ["Data Saver", "Privacy Centre mode; security updates stay visible even in Data Saver mode"],
    ["Local API token", "token-protected on :7700; token file 0600"],
    ["No telemetry", "nothing phones home — the local API stays on the machine; Store and updates fetch packages only when you ask"],
    ["Stored locally", "settings, app data and logs live locally; diagnostics omit audit and shell logs by default (B-12)"],
    ["Offline", "with the network off, the API answered, Update Centre returned gracefully and Store served the local catalogue (D-09)"],
  ],
  "26": [
    ["Maintenance & Recovery", "built-in app; opened in the deep test"],
    ["Lumina Rescue", "built-in rescue app; opened in the deep test"],
    ["Backups and snapshots", "part of Security Centre; Update Centre can create a personal backup first"],
    ["Rescue mode", "part of the security model"],
    ["Low memory", "196 MiB free; API answered in 2.0–3.5 ms; Calculator launched in 880.5 ms; no OOM-kill (D-07)"],
    ["Sleep / resume", "suspend locked the session; password unlocked it; terminal intact (D-08)"],
    ["Network off", "API answered (30.1 ms); Update Centre returned gracefully; Store served the catalogue (D-09)"],
  ],
  "27": [
    ["Test VM", "VirtualBox 7.2.22 · 2 vCPU · 2 GB RAM (installed VM later 4 GB) · VBoxSVGA + llvmpipe · 1024×768"],
    ["Idle CPU", "60 s /proc/stat probe (C-05) + LuminaBench 60 samples (C-02)"],
    ["Launch probe", "8 built-in apps; window list polled every 20 ms + XGetWindowAttributes IsViewable (C-07)"],
    ["Frame probe", "XDamage frame probe on every top-level window during 6 real UI animations (C-08)"],
    ["Endurance", "2 h, 241 samples every 30 s (C-10)"],
    ["Live session", "2 GB VM, 5–10× slower than the installed system"],
  ],
  "28": [
    ["Shell startup", "1.55 s → 0.77 s — 50.3% faster, 2.01× (zygote launcher; LUMI-47 benchmark, project report — not in release/evidence)"],
    ["BIOS boot", "~140 s to desktop (A-04)"],
    ["UEFI boot", "~130 s to desktop (A-05)"],
    ["Install", "14 min 29 s, 37/37 Calamares jobs, offline (A-07, A-09)"],
    ["Caveat", "VM times with no GPU; real hardware will differ"],
  ],
  "29": [
    ["Cold launch", "Photos 992 · Lumina Store 1,213 · Calculator 1,336 · Settings 1,383 · Notepad 2,054 · File Explorer 2,617 · Task Manager 4,054 · Update Centre 4,617 ms (C-07)"],
    ["Process", "visible in /proc within 20–152 ms (C-07)"],
    ["API", "response 4.3–68.1 ms (C-07 / launch.json)"],
    ["Idle CPU", "1.01% median, 1.77% mean, 8.12% p95 over 60 s (C-05)"],
    ["Method", "cold = first launch by the probe in this session; page cache partly warm from the UX run"],
  ],
  "30": [
    ["Endurance", "2 h, 241 samples every 30 s, 17:14:05Z–19:14:07Z (C-10)"],
    ["Quiet window", "18:00–19:14Z, 149 samples: 914.2 → 983.2 MiB; min 905.7, median 951.3, max 987.2"],
    ["Whole run", "1,413.3 → 983.2 MiB; max 1,681.2 during app launches"],
    ["PSS", "Lumina PSS 1,136.7 MiB across 23 processes (C-06)"],
    ["Idle RAM", "57.2% on 1.0 vs 72.8% on 1.1; 315 MiB swapped on the 2 GB VM"],
    ["Processes / FDs", "140–144 processes; 4,480–4,640 open FDs; /tmp flat at 30.1 MB"],
  ],
  "31": [
    ["Endurance", "2 h, 241 samples — quiet window 914→983 MiB (≈ +37 MiB/h), not proven a leak (C-10, D-12)"],
    ["Low memory", "196 MiB free; API answered in 2.0–3.5 ms; Calculator 880.5 ms; no OOM-kill (D-07)"],
    ["Sleep / resume", "suspend locked the session; password unlocked it; terminal intact (D-08)"],
    ["Network off", "API answered (30.1 ms); Update Centre returned gracefully; Store served the catalogue (D-09)"],
    ["Power presets", "3 presets passed; balanced and low-power benchmarked (C-02, C-03)"],
    ["Frames", "balanced shell combined 17.6–35.5 fps; overlay burst 21.6–30.1 fps; low-power dock burst 89.8 fps (C-08)"],
  ],
  "32": flagshipAppendix["10"],
  "33": flagshipAppendix["11"],
  "34": flagshipAppendix["12"],
  "35": [
    ["Branch 1.1.1", "8 commits: 24f6ca4, a56ac72, 5e6d425, a3356de, 07465fc, 535681f, e630481, 4fd59e6"],
    ["Headline fix", "Task Manager Processes page blank — commit a3356de"],
    ["Other fixes", "~72 Urdu strings (5e6d425) · silent failures (24f6ca4) · Kali Terminal sudo noise (07465fc) · widgets (535681f, 4fd59e6) · icons (e630481) · test-release assertions (a56ac72)"],
    ["Master", "HEAD 09c92d1; docs commit edaf574 lists all 8 fixes"],
    ["Status", "none of these are inside the 1.1 ISO yet"],
    ["Next", "rebuild ~2 h + re-test ~2.5 h"],
  ],
  "36": [
    ["Pending", "A-08 physical installation · C-11 battery behaviour — both need real hardware"],
    ["Not tested", "physical graphics, Wi-Fi, audio, Bluetooth, multi-display, USB peripherals"],
    ["App outcomes", "7 installed + 12 live outcomes need classification — none were crashes"],
    ["1.1.1 fixes", "on branch 1.1.1; not regression-tested in a build yet"],
    ["Gate verdict", "NOT READY FOR STABLE — 29 checks still need a runtime test; 2 need real hardware"],
  ],
  "37": [
    ["Timeline", "1.0 → 1.1 (25 Dec) → 1.1.1 source fixes (26 Dec) → new candidate build (~2 h) → regression re-test (~2.5 h) → hardware validation → release decision"],
    ["To ship the fixes", "rebuild ~2 h, re-test ~2.5 h"],
    ["To close the gate", "A-08 and C-11 need real machines, not the VM; 29 implemented checks need runtime tests"],
    ["Caveat", "the timeline is an estimate, not a promise; hardware testing can add time"],
  ],
  "38": flagshipAppendix["14"],
  "39": [
    ["Achieved", "Debian 13 desktop · custom shell · Python backend + local API :7700 · 23 built-in apps · 65 entries · English + Urdu · offline install · Store and updates · documented performance · 71-check gate"],
    ["Gate", "40 closed, 29 implemented, untested, 2 pending hardware; 69 of 71 have some recorded evidence (97.18%); 0 failed"],
    ["Open", "A-08, C-11, physical devices, app outcome classification, 1.1.1 regression test"],
    ["Next", "new build from branch 1.1.1 (~2 h) + re-test (~2.5 h) + hardware validation"],
    ["More", "D appendix · Q quiz · A apps · E evidence · K fact sheet · Ctrl+K command palette"],
  ],
  "40": [
    ["Release status", "1.1 ISO — 2.65 GB, sha256 795b7ae8…0993, built 25 Dec 2026"],
    ["Fixes on branch", "1.1.1 — 8 commits, not in the 1.1 ISO yet"],
    ["Gate", "40 closed; 29 implemented, untested; 2 pending hardware; 69 of 71 have some recorded evidence (97.18%); 0 failed"],
    ["Next step", "new build from branch 1.1.1 (~2 h), regression re-test (~2.5 h), hardware validation"],
  ],
};

/* ---------- validation ---------- */
const errs = [];
if (notes.length !== 40) errs.push("notes length " + notes.length);
if (urdu.length !== 40) errs.push("urdu length " + urdu.length);
for (let i = 1; i <= 40; i++) if (!appendix[String(i)]) errs.push("appendix missing " + i);
for (const [i, n] of notes.entries()) {
  for (const k of ["time", "opening", "main", "tech", "caveat", "transition"]) {
    if (!n[k] || typeof n[k] !== "string") errs.push(`notes[${i + 1}].${k} missing`);
  }
}
if (errs.length) { console.error("DATA VALIDATION FAILED:\n - " + errs.join("\n - ")); process.exit(1); }

writeFileSync("data/notes.json", JSON.stringify(notes, null, 1));
writeFileSync("data/urdu.json", JSON.stringify(urdu, null, 1));
writeFileSync("data/facts.json", JSON.stringify(facts, null, 1));
writeFileSync("data/appendix.json", JSON.stringify(appendix, null, 1));
console.log("master data written — notes:", notes.length, "urdu:", urdu.length, "facts:", facts.length, "appendix:", Object.keys(appendix).length);

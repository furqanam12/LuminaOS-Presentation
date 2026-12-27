<div align="center">

# LuminaOS 1.1 — Presentation

**A familiar desktop. Built on Debian. In English and Urdu.**

An interactive, self-contained briefing deck for **LuminaOS 1.1** — a complete Linux desktop built on Debian 13, shipped as one 2.65 GB ISO.

[![Deck](https://img.shields.io/badge/deck-15%20slides-FF375F?style=flat-square)](presentation/luminaos-1.1-briefing.html)
[![Master deck](https://img.shields.io/badge/master%20deck-40%20slides-A78BFA?style=flat-square)](presentation/luminaos-1.1-master-40.html)
[![Formats](https://img.shields.io/badge/formats-HTML%20%C2%B7%20PPTX%20%C2%B7%20PDF-22D3EE?style=flat-square)](#whats-inside)
[![Release gate](https://img.shields.io/badge/gate-40%20closed%20%C2%B7%2029%20untested%20%C2%B7%202%20hardware-34D399?style=flat-square)](presentation/evidence-pack/release-gate.csv)
[![License](https://img.shields.io/badge/license-all%20rights%20reserved-6E6E80?style=flat-square)](LICENSE)

</div>

![LuminaOS 1.1 — cover slide](screenshots/slide-01-cover.webp)

## What's inside

`presentation/` is the ready-to-use package — open it and present. Everything is self-contained: no internet connection, no external files.

| File | What it is |
|---|---|
| [`luminaos-1.1-briefing.html`](presentation/luminaos-1.1-briefing.html) | **The main deck** — 15 slides, interactive, keyboard-driven. Open it in Chrome or Edge. |
| [`luminaos-1.1-briefing.pdf`](presentation/luminaos-1.1-briefing.pdf) | The same 15 slides as a full-bleed PDF with selectable text. |
| [`luminaos-1.1-briefing.pptx`](presentation/luminaos-1.1-briefing.pptx) | PowerPoint version — 15 slides, speaker notes in the notes field. |
| [`luminaos-1.1-presenter.html`](presentation/luminaos-1.1-presenter.html) | **Presenter window** — current and next slide, notes, timer and controls. Press `W` in the deck. |
| [`luminaos-1.1-reading.html`](presentation/luminaos-1.1-reading.html) | **Reading edition** — vertical, mobile-friendly, table of contents, light/dark toggle. |
| [`luminaos-1.1-master-40.html`](presentation/luminaos-1.1-master-40.html) | **Master deck** — the full 40-slide story: vision → product → engineering → validation → next step. |
| [`reports/`](presentation/reports) | Technical report (14 pages), executive summary (1 page), speaker notes (5 pages), known issues (3 pages). |
| [`evidence-pack/`](presentation/evidence-pack) | The raw evidence behind every number: 57 evidence records, 241 endurance samples, 200 benchmark rows, the 65-app inventory, the 71-check release gate, known issues and a SHA-256 manifest. |

## The deck at a glance

| # | Slide | Chapter |
|---|---|---|
| 1 | Cover | — |
| 2 | What LuminaOS is | Basics |
| 3 | How LuminaOS is put together | Built |
| 4 | How the ISO is built | Built |
| 5 | The desktop | Desktop |
| 6 | 65 apps in the menu | Desktop |
| 7 | Store and updates | Desktop |
| 8 | Security, privacy, accessibility and language | Desktop |
| 9 | Performance and reliability | Proof |
| 10 | How it was tested | Proof |
| 11 | 40 closed · 29 implemented, untested · 2 pending hardware | Proof |
| 12 | What the deep test found | Proof |
| 13 | What is still open | Open |
| 14 | How to use it | Use |
| 15 | Remember this | Use |

## Keys in the main deck

| Key | Action |
|---|---|
| `→` / `Space` / `PgDn` | next reveal or slide |
| `←` / `Shift+Space` / `PgUp` | previous reveal or slide |
| `Home` / `End` | first / last slide |
| `N` | speaker notes (5 sections) |
| `U` | Urdu subtitles |
| `K` | fact sheet (27 numbers and their sources) |
| `D` | drill-down appendix for the current slide |
| `Q` | quiz mode (5 questions) |
| `A` | all 65 apps with installed / live test results |
| `E` | evidence register — all 71 gate checks |
| `Ctrl+K` | command palette (jump to a slide or run a command) |
| `W` | presenter window |
| `H` | high contrast |
| `R` | reading mode (vertical scroll) |
| `B` | black screen |
| `P` | autoplay (uses the speaker-note timings) |
| `F` | fullscreen |
| `?` | key help |
| `Esc` | close the open overlay |

Click the left half of a slide to go back, the right half to go forward. Click any cell in the release-gate heatmap (slide 11) to read that check's evidence.

URL parameters: `?embed=1` (clean embed without the HUD), `?print=1` (one slide per page, used for the PDF), `?read=1` (reading mode), `?hc=1` (high contrast).

## Screenshots

| | |
|---|---|
| ![The desktop](screenshots/slide-05-the-desktop.webp) | ![Release gate](screenshots/slide-11-release-gate.webp) |
| ![Security, privacy, accessibility and language](screenshots/slide-08-security-language.webp) | ![What is still open](screenshots/slide-13-what-is-open.webp) |
| ![Presenter window](screenshots/presenter-window.webp) | ![Reading edition](screenshots/reading-edition.webp) |

## Repository layout

```
LuminaOS-Presentation/
├── presentation/              ready-to-use deliverables
│   ├── luminaos-1.1-briefing.html / .pdf / .pptx
│   ├── luminaos-1.1-presenter.html
│   ├── luminaos-1.1-reading.html
│   ├── luminaos-1.1-master-40.html
│   ├── reports/               four PDF reports
│   └── evidence-pack/         raw evidence + manifest.sha256
├── screenshots/               preview images used in this README
├── src/
│   ├── deck/                  the 15-slide deck: deck.src.html, build.mjs, gen-data.mjs,
│   │                          data/*.json, img/*.webp, fonts/, endurance.js, apps.json
│   ├── master/                the 40-slide master deck: deck.flagship.src.html, slides.html,
│   │                          make-master.mjs, gen-master-data.mjs, build.mjs, data/, img/
│   └── reports/               report generators (doc_*.py) and HTML sources
├── tools/
│   ├── verify-deck.mjs        renders every slide at 1920x1080 and checks layout, fonts, keys, notes
│   ├── shot.mjs               slide screenshots
│   ├── pdf.mjs                deck → PDF (Chrome print)
│   ├── build_pptx.py          deck → PowerPoint (python-pptx)
│   ├── export.ps1             PowerPoint COM export of the PPTX to PNG (Windows)
│   ├── browser.mjs            shared Playwright / Chrome launcher
│   └── tests/                 Playwright interaction tests (t6, t7, t8)
├── docs/
│   ├── SPEAKER-GUIDE.md       how to present: presenter window, notes, autoplay, shortcuts
│   ├── EVIDENCE.md            where every number comes from
│   └── BUILD.md               how to rebuild everything from source
├── CHANGELOG.md
├── LICENSE
└── package.json
```

## Rebuild from source

Requirements: Node 20+, Chrome or Edge, and Python 3 with `python-pptx` (PPTX only). The verify, PDF and screenshot tools use `playwright-core` (`npm install`).

```bash
npm install                                  # playwright-core

# 1. Regenerate the data files (optional — data/*.json are committed)
cd src/deck && node gen-data.mjs && cd ../..

# 2. Build the 15-slide deck -> src/deck/deck.html
npm run build
cp src/deck/deck.html presentation/luminaos-1.1-briefing.html

# 3. Verify: renders all 15 slides at 1920x1080 and checks layout, fonts, navigation, notes
npm run verify

# 4. Export PDF and PowerPoint
npm run pdf
npm run pptx

# 5. Build the 40-slide master deck
npm run master
cp src/master/luminaos-master-40.html presentation/luminaos-1.1-master-40.html

# 6. Rebuild the four report PDFs (needs the LuminaOS evidence tree — see docs/BUILD.md)
npm run reports
```

The committed files in `presentation/` are byte-identical to what these commands produce from `src/` — the deck rebuilds to the same SHA-256 (`1c9cd5c8…46da`, 745,744 bytes) and the master deck to `f24c8a45…5d1e` (947,310 bytes).

## Evidence and methodology

Every number in the deck ties back to the release evidence of the 1.1 ISO (`LuminaOS-1.1-amd64.iso`, 2.65 GB, SHA-256 `795b7ae8…0993`, git revision `226bf53`, built 25 Dec 2026 21:33 PKT, 2,069 packages).

- **Release gate** — 71 checks across six sections: **40 closed**, **29 implemented but untested**, **2 pending hardware** (A-08 physical install, C-11 battery behaviour), 0 failed. 69 of 71 have some recorded evidence (97.18%) — that is not a runtime-pass count. The gate verdict is **NOT READY FOR STABLE** because 29 checks still need a runtime test and two need real hardware.
- **Deep test** — all 65 apps (23 built-in + 42 Debian): 58 installed cleanly, 53 passed the live launch test, 28 settings pages exercised. One functional defect found (Task Manager's Processes page), fixed on branch `1.1.1`.
- **Performance** — idle CPU median 1.01% (p95 8.12%), app launch 20–152 ms to process and 992–4617 ms to window, shell startup 1.55 s → 0.77 s (50.3% faster, from the LUMI-47 benchmark report).
- **Reliability** — 2-hour endurance run, 241 samples every 30 s: quiet window 914→983 MiB (≈ +37 MiB/h), not proven a leak; idle RAM 72.8% vs 57.2% on 1.0.
- **Install and boot** — install 14 min 29 s; BIOS boot 140 s, UEFI boot 130 s (VirtualBox).
- **Languages** — 2,374 translated keys in English and 2,374 in Urdu, with a full right-to-left layout.

The full breakdown, with the source file for each figure, is in [`docs/EVIDENCE.md`](docs/EVIDENCE.md) and in [`presentation/evidence-pack/`](presentation/evidence-pack).

## Scope and honest notes

- **This is the 1.1 ISO briefing.** Fixes made after the build live on branch `1.1.1` and are **not** inside the 1.1 ISO. Shipping them needs a new build (~2 h) and a re-test (~2.5 h).
- **The gate verdict is NOT READY FOR STABLE.** 40 checks are closed, 29 are implemented but untested, and 2 are pending hardware (physical install, battery); none failed. 69 of 71 have some recorded evidence (97.18%), but that is not a runtime-pass count and not the same as being 97% ready.
- **Validation is VM-based.** BIOS and UEFI boot paths are tested in VirtualBox; physical hardware validation is pending.
- **Shell startup** (1.55 → 0.77 s) comes from the LUMI-47 benchmark report, not from `release/evidence`; this is noted in the deck's appendix.
- **Slide 14 is the owner view.** It shows where the ISO lives on the project owner's machine and the VM account name. The slide is labelled "Using it · owner view" and its speaker notes say a public edition would omit those details.
- **The deck is a single HTML file.** Fonts (Inter) and images are embedded; Urdu text uses the system's Urdu Typesetting / Noto Nastaliq Urdu font when available.

## License

All rights reserved. See [`LICENSE`](LICENSE).

Inter is used under the SIL Open Font License 1.1. LuminaOS is built on Debian 13; Debian is a trademark of Software in the Public Interest, Inc.

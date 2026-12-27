# Build guide

How the presentation is put together and how to rebuild every deliverable from source.

## Requirements

| Tool | Used for |
|---|---|
| Node 20+ | deck build, master build, verify, PDF, screenshots, tests |
| Chrome or Edge | rendering, PDF export, verification (Playwright drives it) |
| `playwright-core` | `npm install` in the repository root (or set `PLAYWRIGHT_CORE`) |
| Python 3 + `python-pptx` | `tools/build_pptx.py` |
| PowerPoint (Windows, optional) | `tools/export.ps1` — exports the PPTX to PNG for a visual check |
| LuminaOS evidence tree (optional) | `src/deck/gen-data.mjs` and `src/reports/` only |

## Pipeline

```mermaid
flowchart LR
  A[src/deck/gen-data.mjs] --> B[src/deck/data/*.json]
  B --> C[src/deck/build.mjs]
  F[src/deck/fonts] --> C
  I[src/deck/img/*.webp] --> C
  E[src/deck/endurance.js] --> C
  C --> D[src/deck/deck.html]
  D --> P1[presentation/luminaos-1.1-briefing.html]
  D --> T1[tools/pdf.mjs] --> P2[presentation/luminaos-1.1-briefing.pdf]
  D --> T2[tools/build_pptx.py] --> P3[presentation/luminaos-1.1-briefing.pptx]
  M1[src/master/make-master.mjs] --> M2[src/master/deck.src.html]
  M2 --> M3[src/master/build.mjs] --> P4[presentation/luminaos-1.1-master-40.html]
  R1[src/reports/build_reports.py] --> R2[src/reports/*.html]
  R2 --> R3[src/reports/render.mjs] --> P5[presentation/reports/*.pdf]
```

## Environment variables

| Variable | Default | Used by |
|---|---|---|
| `INTER_FONTS` | `fonts/` (inside `src/deck` or `src/master`) | `build.mjs` — the five Inter woff2 files |
| `LUMINAOS_EVIDENCE` | `E:/LuminaOS/Source/LuminaOS-1.1-tree/release/evidence` | `gen-data.mjs`, `src/reports/common.py` |
| `LUMINAOS_ARTIFACTS` | `E:/LuminaOS/Artifacts` | `src/reports/common.py` (ISO manifest) |
| `CHROME_PATH` | auto-detected | `tools/browser.mjs` |
| `PLAYWRIGHT_CORE` | `playwright-core` from `node_modules` | `tools/browser.mjs` |

## 1. Data files

```bash
cd src/deck
node gen-data.mjs
```

`gen-data.mjs` is the single source of truth for the deck's numbers. It writes `data/*.json`:

| File | Contents |
|---|---|
| `release.json` | release identity and headline numbers |
| `notes.json` | speaker notes — 15 slides × 5 sections |
| `urdu.json` | Urdu subtitles |
| `facts.json` | the 27-row fact sheet (`K`) |
| `appendix.json` | drill-down appendix (`D`) |
| `quiz.json` | quiz mode (`Q`) |
| `gate.json` | the 71 release-gate checks (from `release-gate.json`) |
| `apps.json` | the 65 apps with installed / live results |

It also validates consistency and exits non-zero on a mismatch: 23 + 42 = 65 apps, 40 + 29 + 2 = 71 readiness, 69 + 2 + 0 = 71 evidenced/pending/failed, the six section sums, 97.18% evidenced and 50.3% faster shell startup.

`data/*.json` are committed, so `build.mjs` runs without the evidence tree. Only `gen-data.mjs` needs `LUMINAOS_EVIDENCE`.

## 2. Build the 15-slide deck

```bash
cd src/deck
node build.mjs
```

`build.mjs` reads `deck.src.html` and replaces:

- `/*FONTS*/` — the five Inter weights, base64-embedded from `fonts/`;
- `/*ENDURANCE-DATA*/` — `endurance.js` (the 241 endurance samples);
- `/*DATA:<name>*/` — each `data/<name>.json` as an inline JS variable;
- `{{IMG:<name>}}` — `img/<name>.webp` as a base64 data URI.

Output: `src/deck/deck.html` — **608,401 bytes**, SHA-256 `7309ed5e2bb757aa17ce49a9ad0a5373097abac0804de3614b8a02d024ea651c`, identical to `presentation/luminaos-1.1-briefing.html`.

```bash
cp src/deck/deck.html presentation/luminaos-1.1-briefing.html
```

## 3. Verify

```bash
node tools/verify-deck.mjs src/deck/deck.html build/renders --notes 3
```

Renders all 15 slides at 1920×1080 into `build/renders/` and checks:

- every element stays inside the 1920×1080 stage,
- fonts loaded (Inter embedded, no system-font fallback),
- navigation keys (`→`, `←`, `PageDown`, `PageUp`, `Home`, `End`),
- the notes overlay on slide 3.

It prints `[dark] rendered 15 slides to build/renders (1920x1080, custom fonts: Inter, system fonts: none)` and exits 0 when clean; warnings and failures are printed to stderr and the exit code is 1.

## 4. PDF

```bash
node tools/pdf.mjs
```

Opens `src/deck/deck.html?print=1#15` in Chrome and prints it to `presentation/luminaos-1.1-briefing.pdf` — 1920×1080 pages, full-bleed, selectable text, 15 pages.

## 5. PowerPoint

```bash
python tools/build_pptx.py
```

Builds `presentation/luminaos-1.1-briefing.pptx` with `python-pptx`: 16:9, 15 slides, native text and shapes, images from `tools/pptx-img/`, speaker notes in the notes field.

On Windows with PowerPoint installed, `tools/export.ps1` exports every slide to PNG in `build/pptx-shots/` for a visual check:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools/export.ps1
```

## 6. Master 40-slide deck

```bash
cd src/master
node make-master.mjs     # deck.flagship.src.html + slides.html -> deck.src.html
node build.mjs           # deck.src.html -> luminaos-master-40.html
```

Output: `src/master/luminaos-master-40.html` — **939,584 bytes**, SHA-256 `f686cee25c46194d3865f98838de09c6874e5279e80d5786471db3af68993e86`, identical to `presentation/luminaos-1.1-master-40.html`.

```bash
cp src/master/luminaos-master-40.html presentation/luminaos-1.1-master-40.html
```

`gen-master-data.mjs` extends the flagship data (`data/notes.json`, `urdu.json`, `facts.json`, `appendix.json`) with the extra slides' notes and facts; its output is committed.

## 7. Reports

```bash
cd src/reports
python build_reports.py   # doc_*.py -> technical-report.html, executive-summary.html, speaker-notes.html, known-issues.html
node render.mjs           # HTML -> presentation/reports/*.pdf
```

`common.py` reads the deck data from `../deck/data` and the full evidence from `LUMINAOS_EVIDENCE` / `LUMINAOS_ARTIFACTS`, so this step needs the LuminaOS evidence tree.

## 8. Interaction tests

```bash
node tools/tests/t6.mjs   # fragments, navigation buttons, endurance chart draw, terminal lines
node tools/tests/t7.mjs   # presenter window sync through localStorage
node tools/tests/t8.mjs   # overlays, quiz, fact sheet, Urdu, slider, autoplay, embed, print, reduced motion
```

Each script prints a JSON report to stdout and exits non-zero on a page error.

## Reproducibility

The committed deliverables are byte-identical to what the commands above produce:

| File | Bytes | SHA-256 |
|---|---|---|
| `presentation/luminaos-1.1-briefing.html` | 608,401 | `7309ed5e2bb757aa17ce49a9ad0a5373097abac0804de3614b8a02d024ea651c` |
| `presentation/luminaos-1.1-master-40.html` | 939,584 | `f686cee25c46194d3865f98838de09c6874e5279e80d5786471db3af68993e86` |

## Troubleshooting

| Symptom | Fix |
|---|---|
| `playwright-core not found` | run `npm install` in the repository root, or set `PLAYWRIGHT_CORE` to `playwright-core/index.mjs` |
| `Chrome not found` | set `CHROME_PATH` to the Chrome or Chromium executable |
| `gen-data.mjs` stops at `release-gate.json` | set `LUMINAOS_EVIDENCE` to the LuminaOS `release/evidence` folder — or skip it, `data/*.json` are committed |
| `ModuleNotFoundError: pptx` | `pip install python-pptx` |
| Reports fail reading `LuminaOS-1.1-amd64.iso.manifest.json` | set `LUMINAOS_ARTIFACTS` to the folder that holds the ISO and its manifest |

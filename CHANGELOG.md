# Changelog

## 1.0.0 — 2026-12-26

First public release of the LuminaOS 1.1 presentation project.

### Presentation

- **15-slide interactive briefing deck** (`presentation/luminaos-1.1-briefing.html`) — one self-contained HTML file, 608 KB, fonts and images embedded, works offline.
  - Five-section speaker notes on every slide (`N`), Urdu subtitles (`U`), 27-row fact sheet (`K`), per-slide appendix (`D`), quiz (`Q`), app explorer for all 65 apps (`A`), evidence register for all 71 gate checks (`E`), command palette (`Ctrl+K`), presenter window (`W`), high contrast (`H`), reading mode (`R`), black screen (`B`), autoplay from the note timings (`P`), fullscreen (`F`), key help (`?`).
  - Clickable release-gate heatmap on slide 11 — click a cell to read that check's evidence.
  - Animated endurance chart, odometer counters, before/after slider, terminal typing.
  - URL modes: `?embed=1`, `?print=1`, `?read=1`, `?hc=1`.
  - Reduced-motion support, screen-reader text and a no-JavaScript fallback.
- **PDF export** — 15 full-bleed pages, selectable text.
- **PowerPoint export** — 15 slides, native text and shapes, speaker notes in the notes field.
- **Presenter window** (`presentation/luminaos-1.1-presenter.html`) — current and next slide, notes, timer, controls, synced with the deck.
- **Reading edition** (`presentation/luminaos-1.1-reading.html`) — vertical, mobile-friendly, table of contents, light/dark toggle.
- **Master deck** (`presentation/luminaos-1.1-master-40.html`) — 40 slides, the full story from vision to next step.

### Reports

- Technical report (14 pages), executive summary (1 page), speaker notes (5 pages), known issues (3 pages).

### Evidence

- Evidence pack: 54 evidence records, 241 endurance samples, 200 benchmark rows, 65-app inventory, 71-check release gate, known-issues register and a SHA-256 manifest.

### Sources and tools

- Deck sources (`src/deck`), master deck sources (`src/master`), report generators (`src/reports`).
- Build, verify, PDF, PPTX, screenshot and interaction-test tools (`tools/`).
- Build guide, speaker guide and evidence notes (`docs/`).

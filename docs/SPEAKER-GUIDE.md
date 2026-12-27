# Speaker guide

How to present the LuminaOS 1.1 briefing without surprises.

## Before you start

1. Open `presentation/luminaos-1.1-briefing.html` in **Chrome or Edge** (double-click it — no server, no internet).
2. Press `F` for fullscreen.
3. Press `W` to open the **presenter window** in a second window. Put it on your laptop screen and the deck on the projector.
4. Press `?` once to see the key map on screen.

The deck is one self-contained HTML file: fonts and images are embedded, so it works offline and from a USB stick.

## The presenter window

`presentation/luminaos-1.1-presenter.html` (or press `W` in the deck) shows:

- the current slide and the next slide,
- the speaker notes for the current slide,
- a timer and slide counter,
- **Next / Prev** buttons that drive the deck.

The deck and the presenter window talk to each other through `localStorage`, so they must be open in the **same browser profile** on the same machine. If the presenter window does not follow the deck, check that both are open in the same browser (not one in Chrome and one in Edge).

## Speaker notes

Every slide has five note sections, opened with `N`:

| Section | What it is for |
|---|---|
| Opening | the first sentence out of your mouth |
| Main | the point of the slide in plain words |
| Tech | the precise number or mechanism, if someone asks |
| Caveat | the honest limit of what the slide claims |
| Transition | the bridge to the next slide |

The notes are written to be said, not read. The **autoplay** mode (`P`) uses the note timings to advance the deck on its own — useful for a kiosk or a recorded run.

## Keys

| Key | Action |
|---|---|
| `→` / `Space` / `PgDn` | next reveal or slide |
| `←` / `Shift+Space` / `PgUp` | previous reveal or slide |
| `Home` / `End` | first / last slide |
| `N` | speaker notes |
| `U` | Urdu subtitles |
| `K` | fact sheet — 27 numbers and their sources |
| `D` | drill-down appendix for the current slide |
| `Q` | quiz mode — 5 questions |
| `A` | app explorer — all 65 apps with installed / live results |
| `E` | evidence register — all 71 gate checks |
| `Ctrl+K` | command palette — jump to a slide or run a command |
| `W` | presenter window |
| `H` | high contrast |
| `R` | reading mode (vertical scroll) |
| `B` | black screen |
| `P` | autoplay |
| `F` | fullscreen |
| `?` | key help |
| `Esc` | close the open overlay |

Mouse: click the **left half** of a slide to go back, the **right half** to go forward. On slide 11, click any cell of the release-gate heatmap to read that check's evidence.

## The 15 slides

| # | Slide | Chapter | Say this |
|---|---|---|---|
| 1 | Cover | — | What this is: the 1.1 release briefing, 26 December 2026. |
| 2 | What LuminaOS is | Basics | Debian 13 underneath, its own desktop on top, English and Urdu. |
| 3 | How LuminaOS is put together | Built | Five layers: you, the apps, the shell, the Debian base, the hardware. |
| 4 | How the ISO is built | Built | One pipeline turns the source tree into one 2.65 GB file. |
| 5 | The desktop | Desktop | Top bar, icons, widgets, dock, Start menu, search, lock screen. |
| 6 | 65 apps in the menu | Desktop | 23 built-in + 42 from Debian; 58 installed, 53 passed the live test. |
| 7 | Store and updates | Desktop | Lumina Store and Update Centre, with real package operations. |
| 8 | Security, privacy, accessibility and language | Desktop | Security Centre, privacy defaults, accessibility, 2,374 keys in each language. |
| 9 | Performance and reliability | Proof | Idle CPU, launch times, memory, the 2-hour endurance run. |
| 10 | How it was tested | Proof | The 71-check release gate and the 65-app deep test. |
| 11 | 40 closed · 29 implemented, untested · 2 pending hardware | Proof | 69 of 71 have some recorded evidence (97.18%), 0 failed — click a cell for its evidence. |
| 12 | What the deep test found | Proof | One functional bug (Task Manager's Processes page), fixed on 1.1.1. |
| 13 | What is still open | Open | The 1.1.1 fixes are not in the ISO; two checks need real hardware. |
| 14 | How to use it | Use | The ready VM, the ISO file, or giving a friend only the ISO. |
| 15 | Remember this | Use | Five things to take away. |

## If someone asks the hard questions

- **"Is it ready?"** The gate verdict is **NOT READY FOR STABLE**: 40 checks are closed, 29 are implemented but untested, and 2 need real hardware (physical install, battery); none failed. 69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count.
- **"Are the fixes in the ISO?"** No. The 1.1.1 fixes live on branch `1.1.1`; shipping them needs a new build (~2 h) and a re-test (~2.5 h).
- **"Is it tested on real hardware?"** Validation is VM-based (VirtualBox 7.2.22, BIOS and UEFI). Physical hardware validation is pending.
- **"Where do the numbers come from?"** Press `K` for the fact sheet, `E` for the evidence register, or open `presentation/evidence-pack/` — every figure names its source file.

## URL parameters

| Parameter | Effect |
|---|---|
| `?embed=1` | clean embed: no HUD, no progress bar, no overlays |
| `?print=1` | one slide per page, all reveals shown (used to make the PDF) |
| `?read=1` | reading mode (vertical scroll) |
| `?hc=1` | high contrast |

## Accessibility and reduced motion

- `H` switches to high contrast.
- With the operating system's "reduce motion" setting on, the deck skips animations and shows the final state of every reveal.
- The odometer numbers carry screen-reader text, and the deck works without JavaScript as a plain scrollable document.

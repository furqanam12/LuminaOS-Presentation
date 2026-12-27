# Known issues — LuminaOS 1.1 (ISO `795b7ae8`)

Scope: the shipped ISO `LuminaOS-1.1-amd64.iso` — 2,653,388,800 bytes, sha256 `795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993`, gitRevision `226bf53` (`226bf531f3c5fbeed9d32e916b1178b696ef0e1c`), built 2026-12-25T21:33:18+05:00.

Release gate: 71 checks — **40 closed, 29 implemented but untested, 2 pending hardware** (69 of 71 have some recorded evidence, 97.18% — not a runtime-pass count), 0 failed, verdict **NOT READY FOR STABLE**; 31 checks are runtimePending (`release-gate.json`).

Branch `1.1.1` carries the post-ISO fixes for the next build (8 commits, HEAD `4fd59e6`; master HEAD `09c92d1`, docs commit `edaf574`). **None of the 1.1.1 fixes are in the shipped 1.1 ISO** (`KNOWN-ISSUES.md`, `release/RELEASE_STATUS.md`, `data/release.json`).

## Deep-test findings (6)

| # | Finding | Category | Severity | Status | Fixed on branch 1.1.1 |
|---|---|---|---|---|---|
| 1 | Task Manager → Processes page is blank | Functional defect | Real shipped defect (LUMI-63: "One real shipped defect") | Fixed on branch 1.1.1; not in the 1.1 ISO | `a3356de` (LUMI-66) |
| 2 | ~72 user-visible strings not translated to Urdu | Localisation (i18n) | Should-fix (LUMI-59) | Fixed on branch 1.1.1; not in the 1.1 ISO | `5e6d425` (LUMI-60) |
| 3 | Swallowed backend/UI error-handling failures | Reliability (error handling) | Should-fix (LUMI-59) | Fixed on branch 1.1.1; not in the 1.1 ISO | `24f6ca4` (LUMI-61) |
| 4 | Kali Terminal first-run sudo journal noise | Permissions / logging | Minor (LUMI-63: "Minor"; "cosmetic log noise only") | Fixed on branch 1.1.1; not in the 1.1 ISO | `07465fc` (LUMI-67) |
| 5 | Widget cards read as one block in the light theme | Visual | Design change (LUMI-73: LUMI-71/72 are design changes, not shipped defects) | Fixed on branch 1.1.1; not in the 1.1 ISO | `535681f` + follow-up `4fd59e6` (LUMI-71) |
| 6 | Plain desktop icons (This PC, Trash) | Visual | Design change (LUMI-73: LUMI-71/72 are design changes, not shipped defects) | Fixed on branch 1.1.1; not in the 1.1 ISO | `e630481` (LUMI-72) |

### Details

1. **Task Manager → Processes page is blank (real defect, shipped).** `src/ui/apps/taskmgr.html` defines the translation helper `const tr = (k, en, vars) => L.tr(k, en, vars);`, but inside `R.proc` the row renderer was also named `tr` (`const tr = p => "<tr data-pid=...>"`). Calls to `tr('tm.efficiency', ...)` / `tr('tm.suspended', ...)` invoked the row renderer with a string and threw a `TypeError` on every poll (`[taskmgr] Unhandled: tr@...:80:219 / proc@...:83:71 / poll@...:213:112`); the Processes pane rendered empty (sidebar and search box only). Fixed on branch 1.1.1 in `a3356de` (rename `tr` → `row`); not in the shipped ISO. Note: gate check F-06 "Task Manager accurately reports supported statistics" is implemented but untested (runtime comparison pending) — the shipped ISO still has the blank Processes page.
2. **~72 untranslated user-visible strings across 19 UI files.** Static labels, `aria-label`s, `title`s, placeholders, status text, error messages and JS-generated labels bypassed `tr()`/`data-i18n` (LUMI-59 §2). Fixed on branch 1.1.1 in `5e6d425`: 60 new keys added to both catalogues (2,436 keys each on 1.1.1), ~72 strings localized, plus accessibility fixes (calculator history rows, dock bell, topbar search, JS icon `alt`, skip link) and UI error handling. Not in the shipped ISO.
3. **Swallowed backend/UI error-handling failures (6 should-fix/nit sites).** Pointer speed and keyboard layout persistence failures, APT sources scan failure, notifications clear/action failures, update history/journal write failures, `OPS.load()` startup failure, and `lumina-pkg` `7z x ... || true` macOS archive extraction (LUMI-59 §8). Fixed on branch 1.1.1 in `24f6ca4`; not in the shipped ISO.
4. **Kali Terminal first-run sudo journal noise (minor).** `lumina-terminal --kali` ran `sudo mkdir -p /usr/local/bin`, `sudo tee /usr/local/bin/kali-tools`, `sudo chmod +x` without a TTY/password, adding 6 new `journalctl -p err` lines (`pam_unix(sudo:auth): auth could not identify password for [furqan]` / `conversation failed`). The terminal still opens and works; cosmetic log noise only. Fixed on branch 1.1.1 in `07465fc`: the helper is written to `~/.local/bin/kali-tools` with no sudo (verified 0 sudo calls; journal count 70 → 70 live). Not in the shipped ISO. The same commit fixed a greeter CRITICAL log line from a misplaced `lightdm_greeter_set_resettable()` call in `system/usr/libexec/lumina/lumina-greeter.py` (logged on every greeter start; fixed on 1.1.1 `07465fc`; not in the shipped ISO).
5. **Widget cards read as one block in the light theme.** The `.glass` 50px-blur shadow bled across the 14px `#widgets` gap and darkened it into a visible dark band. Fixed on branch 1.1.1 in `535681f` (gap 14px → 16px, tighter card shadow) plus follow-up `4fd59e6` (taskbar-style translucent blurred glass). Design change, not a shipped defect (LUMI-73). Not in the shipped ISO.
6. **Plain desktop icons (This PC, Trash).** Redesigned `src/ui/img/apps/disks.svg` and `trash.svg` (plus `tools/gen-icons.py`). Fixed on branch 1.1.1 in `e630481`. Design change, not a shipped defect (LUMI-73). Not in the shipped ISO.

Other branch `1.1.1` commit: `a56ac72` (release test assertions for the final ISO docs). Branch `1.1.1` commits: `24f6ca4`, `a56ac72`, `5e6d425`, `a3356de`, `07465fc`, `535681f`, `e630481`, `4fd59e6`.

## Other observations from the runtime deep test (LUMI-63)

- **Idle lock starts a new session on unlock — investigated; lock path works.** LUMI-63 observed the idle lock stop X `:0` and unlocking start a new session 6. LUMI-67 found the 20:33:20 UTC event was a session exit (session pid 1833 exited with return value 1 the same second a pending Calamares polkit prompt was cancelled), not an idle lock; the lock path was re-tested live (`lumina-ctl lock` → unlock returned to the existing session 3). No lock-path change needed; the greeter CRITICAL was fixed in `07465fc`.
- **2 GB live session is slow and can freeze after a long app sweep.** The live session on 2048 MB is 5–10× slower than the installed system (built-in apps 2–46 s vs 0.6–3 s installed; heavy apps 20–60 s). After 64 apps in one boot (pass A) the shell froze at app 65 (Wireshark); a fresh boot (pass B) works normally. The live root is a tmpfs overlay with no swap — a live-session limit on 2 GB, not an app crash.
- **Live Settings → Sound page logs a WebKit internal error (minor).** Pass B: the page opened (2.4 s) and rendered, but `app-settings.log` gained two `ERROR: WebKit encountered an internal error. This is a WebKit bug.` lines, so the harness marked the page FAIL. Not reproduced on installed (28/28). Not fixed (WebKit bug, transient; LUMI-67 noted only).
- **Journal errors.** Installed: baseline 29 err lines → end 35; the 6 new lines are the Kali Terminal sudo auth failures. Live: baseline 5 err lines, 0 new during pass B.

## Pending hardware checks (2)

| ID | Requirement | Readiness | Evidence text (`release-gate.json`) | What is needed |
|---|---|---|---|---|
| A-08 | Physical installation verified | pending_hardware | "Requires physical hardware test" | Physical hardware install log/screenshot (release/evidence/README.md: "Physical hardware install log/screenshot", Hardware validation) |
| C-11 | Battery behavior tested | pending_hardware | "Pending physical laptop test" | Battery test log/screenshot on a laptop (release/evidence/README.md: "Battery test log/screenshot on laptop", Hardware validation) |

Pending hardware is not a failure: it means the check needs a physical machine and the release must be labelled honestly (`release-gate.json` note). The gate verdict is **NOT READY FOR STABLE**; 31 checks are runtimePending (29 implemented but untested + 2 pending hardware).

## Untested areas

- **Physical graphics, Wi-Fi, audio, Bluetooth, multi-display, USB peripherals** — deck data (`data/appendix.json` §13, `data/notes.json` slide 13: "Not tested: physical graphics, Wi-Fi, audio, Bluetooth, multi-display, USB peripherals").
- `KNOWN-ISSUES.md`: "Wi-Fi, Bluetooth, suspend/resume, battery/AC events, backlight keys and printers have not been exercised on real laptops; the hardware certification DB has no verified records yet. No physical hardware or battery testing has been performed."
- `KNOWN-ISSUES.md` also lists as not exercised in the final ISO validation: LUKS, btrfs snapshots, Orca, Waydroid, CUPS printing, Bluetooth pairing, audio output switching, user creation, Wine and the daily-driver application launch flows. Also pending: GPG-signed release artifact (no signed ISO published), runtime security validation (polkit prompts, light-locker crash/VT-switch, live/install cleanup, API token/session isolation), Debian guest test re-run (last full run 389 checks before the final fix rounds), reproducible binary builds, 8/24/72 h endurance milestones, and the remaining LuminaBench families (BootBench, LoginBench, LaunchBench, FrameBench, SearchBench, StoreBench, RecoveryBench, BatteryBench, SuspendBench, StabilityBench).
- All performance numbers are VM numbers with software rendering (VirtualBox 7.2.22, 2048 MB / 2 vCPU, VBoxSVGA, llvmpipe, 1024x768); physical hardware performance is not measured (`perf/README.md`, `perf/comparison-1.0-vs-1.1.md`).

## Shipped ISO vs branch 1.1.1

- The shipped 1.1 ISO (`795b7ae8`, gitRevision `226bf53`) does not include any of the branch `1.1.1` fixes. Shipping them needs a rebuild (~2 h) and a re-test (~2.5 h) — an estimate, not a promise (`data/release.json`, `data/appendix.json`, `NOTES.md`).

## Sources

- `release/evidence/release-gate.json`, `release/evidence/gate-evidence.json`, `release/evidence/README.md`
- `~/.capy/artifacts/captain-captain/reports/LUMI-63.md`, `LUMI-59.md`, `LUMI-60.md`, `LUMI-61.md`, `LUMI-66.md`, `LUMI-67.md`, `LUMI-71.md`, `LUMI-72.md`, `LUMI-73.md`
- `E:\LuminaOS\Source\LuminaOS-1.1-tree\KNOWN-ISSUES.md`, `release\RELEASE_STATUS.md`
- `data/notes.json`, `data/appendix.json`, `data/release.json`

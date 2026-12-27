# Evidence and methodology

Every number in the deck ties back to the release evidence of the 1.1 ISO. This page lists the headline figures, where each one comes from, and what it does not claim.

## Release identity

| Field | Value |
|---|---|
| ISO | `LuminaOS-1.1-amd64.iso` |
| Size | 2,653,388,800 bytes (2.65 GB) |
| SHA-256 | `795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993` |
| gitRevision | `226bf53` (`226bf531f3c5fbeed9d32e916b1178b696ef0e1c`) |
| Built | 2026-12-25T21:33:18+05:00 (25 Dec 2026, 21:33 PKT) |
| Packages | 2,069 |
| Codename | Aurora (from the ISO manifest) |
| Release gate | 71 checks — 40 closed, 29 implemented but untested, 2 pending hardware; 69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count; 0 failed; verdict **NOT READY FOR STABLE** |

## The release gate

71 checks in six sections. The honest headline is three readiness numbers: **40 closed** (a recorded passing result exists — a runtime pass, or a source-only check whose requirement is fully satisfied), **29 implemented but untested** (code/spec exists and the source condition holds, but the runtime test is still pending), and **2 pending hardware** (requires physical hardware).

| Section | Closed | Implemented, untested | Pending hardware | Evidenced | Total |
|---|---:|---:|---:|---:|---:|
| A. Build and installation | 9 | 4 | 1 | 13 | 14 |
| B. Security | 5 | 7 | 0 | 12 | 12 |
| C. Performance | 9 | 2 | 1 | 11 | 12 |
| D. Reliability | 4 | 8 | 0 | 12 | 12 |
| E. Updates and maintenance | 5 | 4 | 0 | 9 | 9 |
| F. User experience | 8 | 4 | 0 | 12 | 12 |
| **Total** | **40** | **29** | **2** | **69** | **71** |

- **Pending hardware (2):** A-08 installation on a physical PC, C-11 battery behaviour on a laptop. Both need real hardware.
- **Failed (0).**
- **Some recorded evidence:** 69 of 71 = **97.18%** — source-level or runtime; this is not a runtime-pass count.
- **Verdict:** **NOT READY FOR STABLE** — 29 checks still need a runtime test and 2 need real hardware. Evidence coverage is not the same as being 97% ready: it means 69 of the 71 defined checks have some recorded evidence on this build, but only 40 are closed.

The full text of all 71 checks is in [`presentation/evidence-pack/release-gate.csv`](../presentation/evidence-pack/release-gate.csv); the deck's evidence register (`E`) and the heatmap on slide 11 show the same data.

## The deep test

All 65 apps in the menu were exercised in the VM:

| Metric | Result |
|---|---|
| Apps in the menu | 65 — 23 built-in + 42 from Debian |
| Installed cleanly | 58 of 65 |
| Passed the live launch test | 53 of 65 |
| Settings pages exercised | 28 of 28 |

The failures are documented, not hidden: Android apps (Waydroid is not installed), Install System (Calamares needs a target disk and root authorisation), Winetricks (first-run Wine prefix dialog) and a few others behave as expected in a 2 GB VM. One **functional defect** was found — Task Manager's Processes page went blank (a `tr` shadowing bug) — and fixed in commit `a3356de` on branch `1.1.1`.

Per-app results are in [`presentation/evidence-pack/apps-inventory.csv`](../presentation/evidence-pack/apps-inventory.csv); the defect register is in [`known-issues.md`](../presentation/evidence-pack/known-issues.md).

## Performance

All performance numbers come from VirtualBox 7.2.22 VMs (2048 MB RAM, 2 vCPU, VBoxSVGA, llvmpipe software rendering, 1024×768) — not from physical hardware.

| Metric | Value |
|---|---|
| Idle CPU (balanced) | median 1.01%, mean 1.77%, p95 8.12% |
| Idle CPU (LuminaBench, 60 samples) | median 0.0%, mean 1.3%, p95 7.1% |
| App launch — process visible | 20–152 ms |
| App launch — window mapped | 992–4617 ms (cold, 8 built-in apps) |
| Shell startup | 1.55 s → 0.77 s (50.3% faster) |
| Memory (PSS) | 1,136.7 MiB across 23 processes; 315 MiB swapped |
| Idle RAM use | 72.8% on 1.1 vs 57.2% on 1.0 — a higher baseline; the cause is not yet established |

The shell-startup figure (1.55 → 0.77 s) comes from the LUMI-47 benchmark report, not from `release/evidence`; the deck's appendix says so.

## Reliability

A 2-hour endurance run with 241 samples every 30 seconds: the first ~45 minutes included the performance probes, so the whole-run trend is down; in the quiet window (149 samples, 18:00–19:14Z) memory rose from 914.2 to 983.2 MiB — a linear trend of about **+37 MiB/h**, not proven to be a leak. No timer duplication, no service restarts. The raw samples are in [`presentation/evidence-pack/endurance.csv`](../presentation/evidence-pack/endurance.csv).

## Install and boot

| Metric | Value |
|---|---|
| Install time | 869 s (14 min 29 s) |
| BIOS boot | 140 s |
| UEFI boot | 130 s |

## Languages

2,374 translated keys in English and 2,374 in Urdu, with a full right-to-left layout. The deck's Urdu subtitles (`U`) and the bilingual term strip on slide 8 use the real labels from `src/data/i18n/ur.json`.

## What is still open

- **The 1.1.1 fixes are not in the 1.1 ISO.** Branch `1.1.1` (8 commits, head `4fd59e6`) carries the Task Manager fix, ~72 newly translated strings and accessibility fixes. Shipping them needs a new build (~2 h) and a re-test (~2.5 h).
- **Two gate checks need real hardware** (A-08 physical install, C-11 battery).
- **Validation is VM-based.** BIOS and UEFI boot paths are tested in VirtualBox; physical hardware validation is pending.
- **Untested areas** are listed in [`known-issues.md`](../presentation/evidence-pack/known-issues.md).

## The evidence pack

| File | What it is |
|---|---|
| `evidence.json` | 54 headline statistics. Each record has `id`, `title`, `value`, `unit`, `baseline`, `sourceFile`, `verificationStatus` (`evidenced` / `pending` / `reported`) and `limitations`. 40 evidenced, 2 pending, 12 reported. |
| `endurance.csv` | All 241 samples from the 2-hour endurance run (30 s interval). |
| `benchmarks.csv` | 200 benchmark rows: launch times for 8 built-in apps, LuminaBench metrics, frame summaries. |
| `apps-inventory.csv` | All 65 apps with origin, installed result, live result and notes. |
| `release-gate.csv` | All 71 gate checks with status and evidence text. |
| `known-issues.md` | The 6 deep-test findings with category, severity, status and branch 1.1.1 commit; the 2 pending checks; untested areas. |
| `manifest.sha256` | SHA-256 of every other file in the pack. |
| `README.md` | The pack's own guide and verification steps. |

### Verification statuses

- **evidenced** — a recorded result in `release/evidence` tied to this ISO.
- **pending** — a check that needs physical hardware.
- **reported** — a figure that comes from the deep-test report, the deck data or repo docs rather than `release/evidence`; each names its source in `sourceNote`.

### Verify it yourself

```bash
cd presentation/evidence-pack
sha256sum -c manifest.sha256          # pack integrity (Git Bash / WSL)
python -c "import json; d=json.load(open('evidence.json', encoding='utf-8')); print(len(d['records']))"   # 54
```

Then compare the ISO's own hash with `795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993`.

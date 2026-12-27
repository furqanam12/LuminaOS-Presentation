# LuminaOS 1.1 evidence pack

Every number in this pack ties to `E:\LuminaOS\Source\LuminaOS-1.1-tree\release\evidence\`; records that come from deck data, the deep-test report or repo docs instead are marked `reported` with their source named in `evidence.json`.

## Release identity

| Field | Value |
|---|---|
| ISO | `LuminaOS-1.1-amd64.iso` |
| Size | 2,653,388,800 bytes (2.65 GB) |
| SHA-256 | `795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993` |
| gitRevision | `226bf53` (`226bf531f3c5fbeed9d32e916b1178b696ef0e1c`) |
| Built | 2026-12-25T21:33:18+05:00 (25 Dec 2026, 21:33 PKT) |
| Packages | 2,069 |
| Release gate | 71 checks — 40 closed, 29 implemented but untested, 2 pending hardware (A-08, C-11); 69 of 71 have some recorded evidence (97.18%) — not a runtime-pass count; 0 failed; verdict NOT READY FOR STABLE |

## Files

| File | What it is | Size |
|---|---|---|
| `evidence.json` | Manifest of 57 headline statistics. Each record has `id`, `title`, `value`, `unit`, `baseline`, `sourceFile` (relative to `release/evidence/`), `verificationStatus` (`evidenced` / `pending` / `reported`) and `limitations`; optional `displayValue`, `relatedFiles`, `gateCheck`, `sourceNote`. 43 evidenced, 2 pending, 12 reported. | 57 records |
| `endurance.csv` | All 241 samples from `reliability/endurance-2h.json`: `index` (0-based, 0–240), `t_seconds` (relative to first sample, 0.0–7200.0), `t_epoch`, `memory_bytes`, `memory_mib`, plus per-sample `cpu_percent`, `process_count`, `fd_count`, `tmp_storage_bytes`, `log_volume_bytes`, `background_network_bps`, `rendering_responsiveness`, `application_recovery`, `timer_duplication`, `service_restart_frequency` (empty where the source is `null`). | 241 data rows |
| `benchmarks.csv` | Long-format benchmark values (`section,item,label,profile,kind,metric,value,unit,source_file`): `launch.json` cold/warm `windowMappedMs`, `processVisibleMs`, `apiMs` for the 8 built-in apps (48 rows); `luminabench-balanced.json` IdleBench/MemoryBench/FileBench metrics and wallpaper buffers (32 rows); `frame-summary.json` balanced/low-power `shellCombined` and `keyWindowMainBurst` fps and intervals (120 rows). | 200 data rows |
| `apps-inventory.csv` | All 65 apps: `n`, `name`, `origin` (LuminaOS/Debian), `installed_result`, `installed_window_ms`, `live_result`, `live_window_ms`, `note` — from `data/apps.json` + LUMI-63.md failure analysis. Missing window times are written `not measured`. | 65 data rows |
| `release-gate.csv` | All 71 gate checks: `id`, `section`, `requirement`, `status`, `readiness` (`closed` / `implemented_untested` / `pending_hardware`), `evidence` (full text from `release-gate.json`). | 71 data rows |
| `known-issues.md` | Defect register: the 6 deep-test findings with category, severity, status and branch 1.1.1 commit; the 2 pending gate checks (A-08, C-11); untested areas. | — |
| `manifest.sha256` | SHA-256 of every other file in this folder (`<hash>  <filename>`, sha256sum-compatible). Does not list itself. | 7 entries |
| `README.md` | This file. | — |

## How to verify

1. **ISO hash.** Run `sha256sum LuminaOS-1.1-amd64.iso` (or PowerShell `Get-FileHash -Algorithm SHA256 LuminaOS-1.1-amd64.iso`) and compare with `795b7ae8a3d0d2522d0d298500c66be047e2dddc68dc1acc414f4c3bf8160993`.
2. **Pack integrity.** From this folder run `sha256sum -c manifest.sha256` (Git Bash / WSL), or hash each file with `Get-FileHash -Algorithm SHA256` and compare with `manifest.sha256`.
3. **JSON parses.** `python -c "import json; d=json.load(open('evidence.json', encoding='utf-8')); print(len(d['records']))"` prints `57`.
4. **CSV row counts** (excluding the header row): `endurance.csv` 241, `apps-inventory.csv` 65, `release-gate.csv` 71, `benchmarks.csv` 200.
5. **Cross-check any value.** Open `evidence.json`, take `sourceFile` (relative to `E:\LuminaOS\Source\LuminaOS-1.1-tree\release\evidence\`) and read that file; `relatedFiles` lists secondary evidence. `reported` records name their source in `sourceNote`.

## Notes and gaps

- **12 `reported` records** are not in `release/evidence`: apps 23 built-in / 42 Debian split, translation keys 2,374, deep test 58/65 installed + 53/65 live + 28/28 Settings, shell startup 1.55 s → 0.77 s (50.3%), untested hardware areas, branch 1.1.1 commits, rebuild/re-test estimate, deep-test findings count, and the derived idle-memory delta. Each names its source in `sourceNote`.
- **Readiness is the honest gate headline**: **40 closed**, **29 implemented but untested**, **2 pending hardware** (sum 71). `evidenced` (69 of 71, 97.18%) only means some recorded evidence exists (source-level or runtime) — it is not a runtime-pass count. `release-gate.csv` carries the per-check `readiness` column; `evidence.json` has records `gate-closed`, `gate-implemented-untested` and `gate-pending-hardware`.
- **2 `pending` records**: gate checks A-08 (physical installation) and C-11 (battery behavior) — both are `pending_hardware` and need physical hardware.
- **`origin` in `apps-inventory.csv`** follows `data/apps.json` (23 LuminaOS / 42 Debian). The three `lumina-*` integration apps — Android apps (`lumina-android`), Install System (`lumina-install`) and First-run setup (`lumina-setup`) — are counted as built-in; the affected rows say so in `note`.
- **`not measured`** appears in `apps-inventory.csv` where a launch produced no window (the source uses `-`).
- **All performance numbers** are from VirtualBox 7.2.22 VMs (2048 MB / 2 vCPU, VBoxSVGA, llvmpipe software rendering, 1024x768) — not physical hardware.
- **The 1.1.1 fixes are not in the 1.1 ISO**; see `known-issues.md`.
- **`index` in `endurance.csv`** is 0-based (0–240); `t_seconds` is relative to the first sample (0.0–7200.0).

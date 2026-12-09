# Implemented

What has been built, where it lives, and what has actually checked it. "On main" means
the commit is reachable from `main`. Current `main` ends at `863f277` (PR #3). Everything
after that is on `claude/handoff-2026-10-29` and reaches `main` through PR #6.

Verification columns mean:
- **CI** — GitHub Actions result on the PR (lint, `ubuntu-latest`, `windows-latest`).
- **Real data** — a `RUN-` row that exercised it on a real install. Blank means none.

| ID | Item | Milestone | Commits / PR | On main | CI | Real data | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IMPL-001 | M0 workspace skeleton, `smd-core` contracts, lint gates | M0 | PR #1 | Yes | Not re-checked here | — | Gates `file-length`, `dep-direction`, `game-name`, `doc-link`, `profile-audit` |
| IMPL-002 | M0.5 prior-art ground truth (documents only) | M0.5 | PR #2 | Yes | — | — | `docs/GROUND-TRUTH-PRIOR-ART.md`, `docs/VERIFY.md`. Observed records are still empty (TKT-005, TKT-006, TKT-007) |
| IMPL-003 | Design remediation: H-gates, four-stage resolution pipeline, M1 path-level slice, Windows launcher | M0.6 / M1 | PR #3, `863f277` | Yes | Lint, ubuntu, windows: pass (run 40971911020) | — | Design-review register in `docs/REVIEW-2026-10.md` |
| IMPL-004 | Handoff document | — | PR #4 | No | — | — | Superseded by this tracker (BUG-006, TKT-032) |
| IMPL-005 | `smd locate`: game, user and workshop directories, Steam libraries, GOG and Xbox probes | M1 | `8e915e3`, `20f19bb` | No | Pass in PR #5 (run 43933133696) | RUN-008 (native Windows, no flags) | Registry, OneDrive Documents and Steam library discovery work natively |
| IMPL-006 | Discovery of unregistered `mod/` folders, loose `.zip` files and launcher-DB-only mods, each with an `origin` | M1 | `b543a51`, `fdf7ef7` | No | Pass in PR #5 | RUN-003, RUN-004 (WSL) | Real `launcher-v2.sqlite` column meanings unverified (TKT-006) |
| IMPL-007 | Launcher playset join on `gameRegistryId`, `pdxId`, `archivePath`. Unmatched entries make other mods `Unknown`, not `Inactive` | M1 | `fdf7ef7` | No | Pass in PR #5 | RUN-004: 71 active mods matched | `pdxId` and `dirPath` meaning for Paradox Mods downloads still open |
| IMPL-008 | Platform-namespaced mod keys (`steam:`, `pdx:`, `h-`) and one launcher DB read per scan | M1 | `4133b30`, `2bff246` | No | Pass in PR #5 | RUN-004 | Duplicate-key case open (BUG-004) |
| IMPL-009 | Lazy content hashing: hash only files that two or more sources ship | M1 | `ecc2dc0`, `a4ed4b6` | No | Pass in PR #5 | RUN-004: 83,266 files walked | Performance not yet measured against budget (TKT-018) |
| IMPL-010 | `dev.bat` one-click runner, safe with `( ) &` in paths | M1 | `4ed9071`, `41e874c` | No | Pass in PR #5 | — | Not run on a real Windows machine |
| IMPL-011 | Stub crates removed. Scan warns when the game version is outside `verified_range` | M1 | `c29625a`, `fe61e9c` | No | Pass in PR #5 | RUN-004: no warning for 4.4.6 | The range is a guess (BUG-007) |
| IMPL-012 | Round-2 review fixes: attribute-based Windows reparse reads, offline directories, PDX dedup, version certainty, directory-open cache | M1 | `25ebec8`, `a05d819` | No | Pass in PR #5 | RUN-009: native walk of 84,492 files | Ordinary files verified natively. Junctions, offline placeholders and network drives still untested (TKT-008) |
| IMPL-013 | Strip the Windows verbatim prefix from the launcher DB URI | M1 | `1c1f337`, `d0d2b98` | Yes | — | — | |
| IMPL-014 | Locate fixtures and tests written the way Steam writes Windows paths; OS temp dir in tests | M1 | `fbf4173`, `0b87e4c`, `7f1d8c2` | No | Pass in PR #5 | — | Tests run on both platforms in CI |
| IMPL-015 | Project tracker (`docs/tracker/`) and consistency check | — | commit on this branch (see git log) | No | — | — | Checked by `tools/tracker/check.py` |
| IMPL-016 | Line-ending policy: `* text=auto` in `.gitattributes` (DEC-008) | — | commit on this branch (see git log) | No | — | — | Restored the 109 affected files (BUG-001); `git status` clean |
| IMPL-017 | Windows paths built with one separator style (`smd_fs::native_separators`), applied to registry values, profile templates, vdf libraries, GOG and Xbox paths | M1 | commit on this branch (see git log) | No | Not run on this branch | RUN-011 | Fixes BUG-009. User-given flags are kept as typed |

## Not implemented yet

Everything in the roadmap after M1 is open. See [TICKETS.md](TICKETS.md) for the gates
and [../architecture/15-roadmap.md](../architecture/15-roadmap.md) for the milestones.

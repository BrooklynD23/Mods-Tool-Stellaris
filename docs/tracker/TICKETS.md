# Tickets

Planned and open work. Grouped by what unblocks it. `Source` points at the design doc or
gate the work comes from. Milestones follow `docs/architecture/15-roadmap.md`.

## Ready now (no owner action needed)

| ID | Status | Milestone | Title | Source | Closed by |
| --- | --- | --- | --- | --- | --- |
| TKT-008 | Open | M1 | H22, Windows half of the secure walk: final-path check on the opened handle; decide the reviewed `unsafe` exception for reparse tags and `GetDriveTypeW` (mapped drives are treated as local today) | handoff step 1; `crates/smd-fs/src/sys_other.rs`, `winattrs.rs` | — |
| TKT-009 | Open | M1 | Port the `smd-fs` walk tests off `cfg(unix)` so they run on Windows CI | handoff step 1 | — |
| TKT-010 | Open | M1 | H50: `stage_a` never reads `content_incomplete`, so a refused directory link cannot stop a `Deleted` verdict | handoff step 2; `crates/smd-index/src/stage_a.rs` | — |
| TKT-011 | Open | M1 | H6: strict profile loader. Reject unknown keys; reject overlapping globs of equal specificity (doc 10) | handoff step 3; `crates/smd-profiles/src/profile.rs` | — |
| TKT-012 | Open | M1 | Fuzz target for `libraryfolders.vdf` | handoff step 4 | — |
| TKT-014 | Open | M1 | Reconcile code with docs: seven drifts listed in handoff step 6 (doc 03, doc 05 codes, `PlaysetEntry.enabled` bool, discovery via `std::fs`, certainty ceilings, exit code 3, Markdown and redaction rules) | handoff step 6 | — |
| TKT-015 | Open | M1 | H12: print the per-axis qualifier sentence in reports (doc 09) | handoff step 7 | — |
| TKT-016 | Open | M1/M2 | Lint gates H35–H39 (wildcard ban, struct-literal ban, rule ↔ `explain/*`, placeholders, `[[dir]]` goldens, `--selftest`, `dir-audit`) | `REVIEW-2026-10.md` H35–H39; `architecture/13-testing.md` | — |
| TKT-017 | Open | M1 | H24: `cargo-fuzz` targets and a nightly CI job | `architecture/13-testing.md`; RUNS.md "not done" | — |
| TKT-026 | Open | M1 | Replace the `truncated` reason for missing or unread mods (BUG-003) with a reason that says what happened | BUG-003 | — |
| TKT-028 | Open | M1 | Explain or fix the `losers_match_winner` agreement label on a same-path finding whose bytes differ (BUG-005) | BUG-005 | — |
| TKT-033 | Open | M1 | Scan banner: "scan incomplete" should only fire for unread mods that are active. Today an inactive unread mod sets it | BUG-008; RUN-004 | — |
| TKT-013 | Open | M1 | Triage real-playset noise: is the 32 MB cap right for `gfx/` assets; should asset folders be inventory-only; recheck same-path findings for file types the game never loads. Use RUN-009 (2,432 findings) as the baseline | handoff step 5; RUN-009 | — |
| TKT-018 | Open | M0.5 | H32: performance reference measurement. First number: a full native scan of 84,492 files took 45.7 s (RUN-009). The 1.5 s resolve budget is still unmeasured on its own | `architecture/12-performance.md`; RUN-009 | — |
| TKT-035 | Open | M1 | Make `cli_rejects_bad_args` independent of the host: stop discovery from reaching the real registry and Steam install in that test (BUG-010) | BUG-010 | — |
| TKT-029 | Open | M0.5 | VERIFY § Version: resolve the `supported_version` wildcard shapes by reading the 229 local workshop `descriptor.mod` files (read-only). Local data is available now, so this does not need the owner | `VERIFY.md` § Version; `profiles/stellaris.toml` version comment | — |

## Blocked on the owner

| ID | Status | Milestone | Title | Blocked by | Source | Closed by |
| --- | --- | --- | --- | --- | --- | --- |
| TKT-005 | Blocked | M0.5 | Run the probe mods in game (`tools/probe-mods/README.md`), one isolated playset per probe. Record each in `VERIFY.md` with game version, checksum, launcher version, OS, date. The game is now v4.6.1, so this is unblocked except for the owner's hands | Owner: in-game runs. Probes installed and P4 prepared on 2026-12-08 (DEC-011). P4 needs a non-nomadic empire | handoff blocker 2 | Every probe row in VERIFY.md has an Observed record |
| TKT-006 | Blocked | M0.5 | H43: dump the `launcher-v2.sqlite` schema, including `knex_migrations`, stamped with the launcher version | Owner, live install | handoff blocker 3 | VERIFY.md H43 Observed record |
| TKT-007 | Blocked | M0.5 | H48: observe whether `-wal` and `-shm` exist with the launcher open and closed | Owner, live install | handoff blocker 3 | VERIFY.md H48 Observed record |
| TKT-019 | Blocked | M1 exit | Three real playsets for the M1 exit: one scanned with the launcher open, each with ≥ 20 same-path conflicts checked by hand under `tests/release/` | Owner: two more playsets and the hand checks | handoff blocker 5 | Three RUN rows on real playsets, with the hand checks |
| TKT-020 | Blocked | M5 | H33: release prerequisites. Windows code-signing certificate and release-pipeline choice | DEC-007 (owner) | handoff blocker 6; `REVIEW-2026-10.md` H33 | — |
| TKT-021 | Blocked | M3 | Decide whether D1 ships a GUI or a report | DEC-006 | handoff blocker 7 | DEC-006 made |
| TKT-022 | Blocked | — | Decide PR #6 (`work`, open): merge it to bring `main` up to date | DEC-010 | this tracker | DEC-010 made, then merged |
| TKT-024 | Blocked | M0.5 | Set the supported Stellaris version range on evidence. Today `verified_range = ["4.*"]` is a guess (BUG-007) | DEC-009; TKT-005 | BUG-007; `profiles/stellaris.toml` | DEC-009 made, profile updated with a citation |

## Done

| ID | Status | Milestone | Title | Closed by |
| --- | --- | --- | --- | --- |
| TKT-034 | Done | M1 | Print paths with one separator style (BUG-009) | Paths built with native separators on Windows (IMPL-017); RUN-011. 2026-12-08 |
| TKT-003 | Done | M1 | Native Windows build and run | Owner ran the setup. Native release build, then `locate` and `scan` with no path flags: RUN-008, RUN-009. 2026-12-08 |
| TKT-004 | Done | M0.5 | Update Stellaris to ≥ 4.5.2 | Owner updated to v4.6.1 (RUN-007). 2026-12-08 |
| TKT-025 | Done | M1 | Re-run the real playset scan natively | RUN-009: 2,432 findings on v4.6.1 (RUN-004 had 2,430 on v4.4.6; the game changed in between, so the counts are not directly comparable). 2026-12-08 |
| TKT-027 | Done | M1 | Investigate the `.mod` vs `mod/` double registration (BUG-004) | Does not reproduce natively (RUN-009). It was a side effect of BUG-002. 2026-12-08 |
| TKT-002 | Done | — | Set the repo line-ending policy (DEC-008) | `* text=auto` added to `.gitattributes` (IMPL-016). Git status is clean on both sides. The `.bat`/`.cmd` and golden-file rules are kept. 2026-12-05 |
| TKT-030 | Done | — | The four playset mods that are not on disk (3726233615, 3489645595, 3490934431, 3701747681) | RUN-006. None of the four is in the active playset "New Nomad". Three are `unsubscribed` in the inactive "Initial playset". `3726233615` (Zeph's Better Borders) is subscribed and `ready_to_play` but not on disk, and it is not active. No effect on the New Nomad scan. The owner may still want it downloaded. 2026-12-05 |
| TKT-001 | Done | — | Restore working-tree line endings to HEAD (BUG-001) | `git checkout --` on the 109 files. `git status` now shows 0 changes. 2026-12-05 |
| TKT-023 | Done | — | Close superseded PRs #1 and #2 (handoff question) | Both are merged (2026-08-06). No action left. 2026-12-05 |
| TKT-031 | Done | — | Build the master tracker (`docs/tracker/`) and its consistency check | This folder and `tools/tracker/check.py`. 2026-12-05 |
| TKT-032 | Done | — | Replace `docs/HANDOFF.md` with a pointer to the tracker (BUG-006) | `docs/HANDOFF.md` now a pointer. 2026-12-05 |

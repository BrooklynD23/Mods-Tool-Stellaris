# Decisions

Owner decisions, in order. A decision is recorded here once it is made; an open question
lives in the second table until it is.

## Made

| ID | Decision | Date | Source | Consequence |
| --- | --- | --- | --- | --- |
| DEC-001 | Windows is the target platform. macOS is deferred until the owner approves it. No macOS CI, fixes, or packaging. | 2026-10-29 | REVIEW-2026-10, decision 2a; handoff | Windows evidence is the bar for "verified" |
| DEC-002 | The tool never writes to the game, the launcher, mods, or saves. Real-data checks are read-only. | 2026-10-29 | handoff, ground rules | Dry runs use copies for anything that needs path changes (see RUN-003) |
| DEC-003 | No severity ranking in M1. Ranking arrives at M5. | 2026-10-29 | handoff, ground rules | Bugs in this tracker use `Impact`, not severity |
| DEC-004 | Model routing: Opus orchestrates and reviews, Sonnet implements, Haiku (medium) runs test scripts, Haiku does read-only exploration. | 2026-10-29 | `../../../CLAUDE.md` (owner instruction) | Set `model` explicitly on every agent |
| DEC-005 | The repository is public, so Actions minutes are free. | 2026-10 | handoff, repo visibility | Do not commit secrets or the owner's real playset data. Personal account names and paths are redacted in tracker files |
| DEC-008 | Line-ending policy: `* text=auto`. Files are stored with LF and checked out with the platform's own line endings. | 2026-12-05 | Owner approved (session) | Git status is clean on Windows and WSL. The `.bat`/`.cmd` and golden-file rules still apply |
| DEC-011 | Exception to DEC-002: the twelve probe mods in `tools/probe-mods/` may be written into the owner's Stellaris mod folder. Nothing else may be written, and the game install stays read-only. | 2026-12-08 | Owner approved (session) | Probes installed into the user dir's `mod/`. P4's vanilla blocks live only in that installed copy, never in the repo (Paradox content, public repo) |

## Open

| ID | Question | Why it matters | Blocks | Ticket |
| --- | --- | --- | --- | --- |
| DEC-006 | Does D1 ship a GUI or a report? | Decides how much of M3–M5 UI work is in scope | M3+ planning | TKT-021 |
| DEC-007 | Release code signing (certificate) and release-pipeline choice | No release without it (H33) | M5 release | TKT-020 |
| DEC-009 | Which Stellaris versions the tool claims to support, and on what evidence | Profile says `verified_range = ["4.*"]`, which is a guess (RUN-002) | Any compatibility claim | TKT-024 |
| DEC-010 | Whether to close PR #6 (`work`, open) or merge it | It brings `main` up to date and is still open | Base for the next branch | TKT-022 |

Open decisions are answered by the owner. An agent may propose an answer, but records it
in the "Made" table only after the owner says so. Answering moves the row up with its date.

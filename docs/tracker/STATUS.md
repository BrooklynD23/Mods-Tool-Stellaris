# Status

Updated 2026-12-08. This is the first page to read.

## Answers in brief

| Question | Answer | Evidence |
| --- | --- | --- |
| Compatible with all Stellaris versions? | **No, and it cannot be claimed.** The tool has run on 4.4.6 and 4.6.1 without errors, but no version has been checked in game. The profile's `verified_range = ["4.*"]` is a guess that accepts every 4.x release. | RUN-001, RUN-007, BUG-007, DEC-009 |
| Does it run natively on Windows? | **Yes.** A native release build ran `locate` and `scan` with no path flags. It found Steam via the registry, the OneDrive-redirected Documents folder, and the workshop. It read all 71 active mods' files except one mod that is missing from disk. | RUN-008, RUN-009 |
| Dry run against the game? | **Done read-only, not in game.** Native scan on v4.6.1: 227 mods (71 active), 84,492 files, 2,432 same-path findings, 45.7 s. One finding was checked by hand against the files and matches. | RUN-009, RUN-010 |
| Does the tool's output match what the game does? | **Not yet known.** That needs the probe mods run in game (TKT-005). | VERIFY.md |
| Is `main` current? | **No.** `main` ends at PR #3. The working branch carries PRs #4 and #5 plus the tracker. PR #6 is open to bring `main` up to date. | IMPLEMENTED.md, TKT-022, DEC-010 |

## Where things stand

| Area | State |
| --- | --- |
| Milestones | M0 done. M0.5 open: the game is now ≥ 4.5.2, so the probes can run, but they need the owner in game. M1 partly built, not at exit. |
| Platform | Windows-first (DEC-001). Native Windows runs now exist (RUN-008, RUN-009). Junctions, cloud placeholders and network drives are still untested. |
| Game | Stellaris v4.6.1 (mods-compatibility 4.6). |
| Branch | `claude/handoff-2026-10-29`. |
| Open PRs | #6 (`work`, base `main`). |
| CI | Lint, `ubuntu-latest` and `windows-latest` passed on PR #3 and PR #5. Not re-run on this branch since. |
| Test count | The handoff's "275 pass" was not re-run. |

## Blockers on the owner

1. **Run the probe mods in game** (TKT-005), plus the launcher observations (TKT-006,
   TKT-007). This is the only route to an evidence-based version range (TKT-024).
2. **Two more real playsets and hand checks** for the M1 exit (TKT-019).
3. **Decisions still open**: GUI or report (DEC-006), signing (DEC-007), the version claim
   (DEC-009), PR #6 (DEC-010).

Missing mods on disk (for example the active `3723865830`, Archaeology Story Pack 4.5) are
set aside on the owner's instruction; the tool reports them as unread.

## Next actions the team can take without the owner

Ordered by value. Each has a ticket.

1. **Fix the misleading `truncated` reason** (TKT-026, BUG-003).
2. **Scan banner should count only active mods** (TKT-033, BUG-008).
3. **Triage the agreement label** (TKT-028, BUG-005).
4. **Scrape the local workshop descriptors** for `supported_version` shapes (TKT-029).
5. **Real-playset noise triage** against the RUN-009 baseline (TKT-013).
6. **H50 and H6** (TKT-010, TKT-011).
7. **H22 and the Windows walk tests** (TKT-008, TKT-009). These can now be checked on the
   owner's machine as well as in CI.
8. **Make the CLI argument test independent of the host** (TKT-035, BUG-010). It fails on
   any Windows machine with Steam installed.

## Working rules

Owner decisions are recorded in [DECISIONS.md](DECISIONS.md).

- **Model routing** is set in `../../../CLAUDE.md` (the parent "Github Repo" folder).
  Opus orchestrates and reviews, Sonnet implements, Haiku (medium effort) runs test
  scripts only, and Haiku handles read-only exploration. Set `model` explicitly on every
  agent.
- **Windows is the target platform. macOS is deferred** (DEC-001).
- **No severity in M1** (DEC-003).
- **Never write to the game, launcher, mods, or saves.** Real-data checks are read-only
  (DEC-002).
- **Worktree caveat.** `isolation: worktree` agents start from `main`'s initial commit,
  not the current branch. Every implementer brief must begin with
  `git reset --hard <branch tip>`.
- **Evidence before status.** A ticket or bug closes only with a link (see
  [README.md](README.md)).

Build, native Windows run, and cross-check commands are in
[ENVIRONMENT.md](ENVIRONMENT.md).

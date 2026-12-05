# Status

Updated 2026-12-05. This is the first page to read. It replaces the state table in
`docs/HANDOFF.md`.

## Answers in brief

| Question | Answer | Evidence |
| --- | --- | --- |
| Compatible with all Stellaris versions? | **No, and it cannot be claimed.** One game version (4.4.6) has been read. Nothing has been run on 4.5.x, the version the M0.5 probes are written for. The profile's `verified_range = ["4.*"]` is a guess that accepts every 4.x release. | RUN-001, BUG-007, TKT-004, DEC-009 |
| Dry run against the game? | **Partly.** Read-only `locate` and `scan` ran against the owner's real install (v4.4.6). On a scratch copy of the user dir, every **active** mod was read (71 active, New Nomad playset) and the scan found 2,430 same-path findings. The scan still prints "incomplete" because of 5 **inactive** mods (BUG-008). The as-is WSL run reads only vanilla. Nothing was checked in game. | RUN-002 to RUN-006 |
| Does the tool's output match the game? | **Not yet known.** The one finding checked by hand matches the files on disk. In-game checks are blocked on the owner (TKT-004, TKT-005). | RUN-005 |
| Is `main` current? | **No.** `main` ends at PR #3. The working branch is 24 commits ahead, including PR #4 and PR #5 (locate, discovery, lazy hashing, dev.bat). PR #6 is open to bring `main` up to date. | IMPLEMENTED.md, TICKETS TKT-022, DEC-010 |

## Where things stand

| Area | State |
| --- | --- |
| Milestones | M0 done. M0.5 open: blocked on the owner's game update and probe runs, and it blocks M1's exit. M1 partly built (locate, discovery, lazy hashing) but not at exit. |
| Platform | Windows-first (DEC-001). Everything verified so far ran on WSL or in CI, not on a Windows machine with the real game. |
| Branch | `claude/handoff-2026-10-29`, commit `9548416`, plus the uncommitted tracker changes and the line-ending restore. |
| Open PRs | #6 (`work`, base `main`). |
| CI | Lint, `ubuntu-latest` and `windows-latest` passing on PR #3 and PR #5. Not re-run on this branch since. |
| Test count | The handoff's "275 pass" was not re-run this session. |
| Working tree | Clean after the line-ending restore (BUG-001). |

## Blockers, in the order they unlock work

1. **Owner: update Stellaris to ≥ 4.5.2** (TKT-004). Unlocks the probes.
2. **Owner: run the probe mods in game** (TKT-005), and the launcher observations
   (TKT-006, TKT-007). These settle the M0.5 items and let `verified_range` be set on
   evidence (TKT-024).
3. **Owner: run the Windows setup** (TKT-003). Approved on 2026-12-05. Rust and VS are not
   yet installed, so `tools\windows\ModDoctor.cmd -Action Setup` (admin rights) is still
   needed. It is the only way to get a native Windows run. BUG-002 and BUG-004 need it.

Done since the last update: the line-ending policy (TKT-002) and the four missing mods
(TKT-030, not in the active playset).

## Next actions the team can take without the owner

Ordered by value. Each has a ticket.

1. **Fix the misleading `truncated` reason** (TKT-026, BUG-003). Small, and it stops a
   wrong reason showing in every incomplete scan.
2. **Triage the agreement label** (TKT-028, BUG-005) and the double registration
   (TKT-027, BUG-004).
3. **Scrape the 229 local workshop descriptors** for `supported_version` shapes
   (TKT-029). Read-only, and it gives the compatibility question real data instead of a
   guess.
4. **H50 and H6** (TKT-010, TKT-011): both are real correctness gaps in code that is
   already built.
5. **Scan banner** (TKT-033, BUG-008). Stop an inactive unread mod from setting "incomplete".
6. **H22 and the Windows walk tests** (TKT-008, TKT-009). These cannot be verified here,
   but the code and tests can be written.

## Working rules

These carry over from the handoff. Owner decisions are recorded in
[DECISIONS.md](DECISIONS.md).

- **Model routing** is set in `../../../CLAUDE.md` (the parent "Github Repo" folder).
  Opus orchestrates and reviews, Sonnet implements, Haiku (medium effort) runs test
  scripts only, and Haiku handles read-only exploration. Set `model` explicitly on every
  agent.
- **Windows is the target platform. macOS is deferred** (DEC-001). Do not add macOS CI,
  fixes, or packaging.
- **No severity in M1** (DEC-003).
- **Never write to the game, launcher, mods, or saves.** Real-data checks are read-only
  (DEC-002). A scratch copy is fine. Editing the owner's files is not.
- **Worktree caveat.** `isolation: worktree` agents start from `main`'s initial commit,
  not the current branch. Every implementer brief must begin with
  `git reset --hard <branch tip>`.
- **Evidence before status.** A ticket or bug closes only with a link (see
  [README.md](README.md)).

Build and check commands, and how to type-check for Windows from Linux, are in
[ENVIRONMENT.md](ENVIRONMENT.md).

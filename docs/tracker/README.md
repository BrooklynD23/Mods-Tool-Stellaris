# Project tracker — start here

This folder is the single place to answer four questions: **what is built, what is broken,
what is next, and what has actually been run against a real game.** It replaces
`docs/HANDOFF.md` (now a pointer). The design documents in `docs/architecture/` and the
finding register in `docs/REVIEW-2026-10.md` stay where they are; the tracker links to
them and does not copy them.

## Read in this order

| File | Answers | Changes when |
| --- | --- | --- |
| [STATUS.md](STATUS.md) | Where the project is right now, what blocks it, what to do next | Every session that changes state |
| [TICKETS.md](TICKETS.md) | Open work: features, gates, checks, owner actions | A ticket is opened, started, blocked, closed |
| [BUGS.md](BUGS.md) | Defects found in the tool, its tests, or its claims | A defect is found, fixed, or verified fixed |
| [IMPLEMENTED.md](IMPLEMENTED.md) | What has been built, and the evidence for each piece | Something merges |
| [RUNS.md](RUNS.md) | Every run against real data or a real game install, with its result | Any real-data or game run |
| [DECISIONS.md](DECISIONS.md) | Owner decisions and their date | The owner decides something |
| [ENVIRONMENT.md](ENVIRONMENT.md) | How to build, check, cross-check for Windows, and set up a dry run | The toolchain or the dry-run method changes |
| `../VERIFY.md` | Game-behaviour assumptions and their observed answers (the M0.5 exit) | An item is observed in-game |
| `../REVIEW-2026-10.md` | The H-gates the tickets point at | Gates are re-reviewed |

Check the tracker's internal consistency with `python3 tools/tracker/check.py`.

## Records and IDs

Each record type has its own prefix, so an ID is never ambiguous. Existing design IDs
(H-gates, V-items, B1–B8 for the review verifier) are not reused.

| Prefix | Record | Lives in |
| --- | --- | --- |
| `TKT-` | Ticket: planned or open work | TICKETS.md |
| `BUG-` | Bug: a defect or a wrong claim | BUGS.md |
| `IMPL-` | Implemented item | IMPLEMENTED.md |
| `RUN-` | A real-data or game run | RUNS.md |
| `DEC-` | Owner decision | DECISIONS.md |

IDs are sequential and never reused. A dropped ticket keeps its row with status `Dropped`.

## Status vocabulary

| Record | Allowed statuses |
| --- | --- |
| Ticket | `Open`, `In progress`, `Blocked`, `Done`, `Dropped` |
| Bug | `Open`, `Fixed`, `Verified`, `Wont fix`, `Duplicate` |
| Run | `Pass`, `Fail`, `Incomplete` (ran, but the result cannot support a verdict) |

- **Fixed** means a merged change addresses the bug. **Verified** means a run on the
  relevant platform or game shows the fix. Do not mark a bug Verified on evidence that
  does not reach the platform where it occurred.
- **Blocked** means the next step needs something only the owner can supply. Name the
  blocker in the row's `Blocked by` column.
- `Incomplete` is a valid run result. A scan that prints "scan incomplete" is `Incomplete`,
  not `Pass`, even when it reports zero findings.

## Rules

1. **Evidence on every close.** A ticket goes to `Done` with a link to a commit, PR, run,
   or doc section. A bug goes to `Fixed` or `Verified` the same way.
2. **Impact, not severity.** Bugs carry an `Impact` column that says what goes wrong for the
   user. Severity is not used for tool findings in M1 (owner decision, DEC-003).
3. **Real data goes in RUNS.md first.** Any statement about how the tool behaves on a game
   install needs a `RUN-` row with the game version, the command, and the result.
4. **Do not overwrite history.** Change a status and add to the note; do not delete a row.
5. **Keep it short.** A row is one line. Detail goes in the linked doc or a run's notes.
6. **Git is the source of truth for dates and authors.** Dates in rows are the day the
   state changed.

## Adding a record

Append a row to the right table with the next free ID. Fill every column; write `—` when
a column does not apply. Then run `python3 tools/tracker/check.py`. It fails on duplicate
IDs, unknown statuses, broken links between records, and rows with missing columns.

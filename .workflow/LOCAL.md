# Local settings for this repo

<!-- kit-map (read by install.py; one "key: path" per line, paths from the repo root)
agent-file: CLAUDE.md
status: docs/HANDOFF.md
parking: .workflow/PARKING_LOT.md
moves: .workflow/MOVES.md
ledger: .workflow/LEDGER.md
-->

## Where things live

- Status: `docs/HANDOFF.md` (where work stopped and why) and `KANBAN.md` (the board). The kit adds no second status file.
- Parking lot: `.workflow/PARKING_LOT.md`
- Moves log: `.workflow/MOVES.md`
- Ledger: `.workflow/LEDGER.md`

## Local exceptions

- The end-of-session status update is the short section `CLAUDE.md` already asks for in
  `docs/HANDOFF.md`, plus the board update. Add the one next step and the date to that section.
- The read-only invariant (the tool and its checks only read the game, launcher, mods and saves) wins
  over everything in the kit.

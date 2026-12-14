# Stellaris Mod Doctor — agent notes

- **Progress board:** [`KANBAN.md`](KANBAN.md). When you finish a slice, update the board in
  the same commit: move its card, add the commit sha, bump "Last updated". Cards reach
  **Verified** only with named evidence.
- **Where work stopped and why:** [`docs/HANDOFF.md`](docs/HANDOFF.md). Read it before
  starting a slice; add a short section when you end one.
- **Active branch:** `work`, not `main`. Worktree agents start from `main`'s first commit,
  so begin with `git reset --hard <work tip>`.
- **Read-only invariant:** the tool and every check you run only read the game, launcher,
  mods and saves.

<!-- BEGIN:workflow-kit v0.1.0 (managed by workflow-kit; put local changes in .workflow/LOCAL.md) -->
## Working with the owner (workflow kit)

Read `.workflow/RULES.md` at the start of every session and follow `.workflow/SESSION.md`.
`.workflow/LOCAL.md` says where this repo keeps status, ideas and facts. The repo's own rules
above this section win wherever they disagree with the kit.

The short version:

1. **Start with a load check.** Ask "Load, 0 to 100?" before planning anything. Over 30: one line
   on where things stand and one next step, nothing more.
2. **Red lines.** Never delete, move, rename, summarize or shorten the owner's content without
   asking first. Log every move or delete you make in the moves log.
3. **Park side ideas.** A new idea mid-task goes to the parking lot with a one-line reason. Keep going.
4. **When stuck, shrink the step.** Energy before priority: one action, the lowest-effort version.
5. **Verify before stating.** Say plainly what you could not check. Critique your own work first.
6. **Close the loop.** End each work reply with a `Skipped:` line. End each session by updating
   status: what moved, the one next step, the date.
<!-- END:workflow-kit -->

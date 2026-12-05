# Runs

Every run of the tool against real data or a real game install. A run is evidence only
for what it actually exercised, so each row states the game version, the platform, and
the result. `Incomplete` means the run finished but cannot support a verdict.

Code under test: branch `claude/handoff-2026-10-29`, commit `9548416`, with the working
tree clean after BUG-001 was fixed. Binary built with `cargo build -p smd-cli --bin smd`
on WSL2 (Linux 6.6.114.1-microsoft-standard-WSL2), `CARGO_TARGET_DIR=~/.cache/smd-target`.

## Environment under test

| Item | Value | Source |
| --- | --- | --- |
| Game | Stellaris, Steam app 281990 | `launcher-settings.json` |
| Game version | `v4.4.6` (`rawVersion`), `version` = "Pegasus v4.4.6 (fdde)" | RUN-001 |
| Mods-compatibility version | `4.4` | `launcher-settings.json` `modsCompatibilityVersion` |
| Distribution | `steam` | `launcher-settings.json` |
| Game dir (as seen from WSL) | `/mnt/d/Steam/steamapps/common/Stellaris` | |
| User dir (OneDrive-redirected Documents) | `/mnt/c/Users/<account>/OneDrive/Documents/Paradox Interactive/Stellaris` (account name redacted) | |
| Workshop dir | `/mnt/d/Steam/steamapps/workshop/content/281990` (220 folders) | |
| Launcher DB | `launcher-v2.sqlite` in the user dir (264 KB) | |
| Playset | The active playset is **"New Nomad"** (70 enabled mods, plus vanilla = 71 active). The other playset, "Initial playset", is inactive. 158 mods are inactive. | RUN-006 |
| Platform | WSL2, not native Windows. Windows checkout and Windows Steam paths are not exercised as Windows paths | |

The installed `checksum_manifest.txt` exists in the game dir and has not been hashed.
VERIFY.md asks for a checksum on every observed record; it is not recorded yet (TKT-005).

## Runs

| ID | Date | Command | Platform | Result | Summary |
| --- | --- | --- | --- | --- | --- |
| RUN-001 | 2026-12-05 | Read `launcher-settings.json` (read-only) | WSL | Pass | Game is v4.4.6. The only game version observed. |
| RUN-002 | 2026-12-05 | `smd locate --game-dir … --user-dir … --workshop-dir … --format md` | WSL | Incomplete | Exit 0. Finds the three directories and lists 228 mods. Most mods show "(content not readable)" (see BUG-002). |
| RUN-003 | 2026-12-05 | `smd scan` with the same flags, against the real user dir (as-is) | WSL | Incomplete | Exit 0, 56 s. **0 findings**, but the report says "scan incomplete". 225 of 229 mods unread: their `.mod` and launcher-DB paths are Windows paths (`D:/…`, `D:\…`) that WSL cannot resolve (BUG-002). Only vanilla was walked (`[1/1] vanilla`). |
| RUN-004 | 2026-12-05 | `smd scan` against a scratch copy of the user dir (`launcher-v2.sqlite`, `*.mod`, `mod/` copied; `C:` and `D:` symlinks to `/mnt/c` and `/mnt/d`) | WSL | Pass | Exit 0. 229 mods (71 active), 83,266 files, **2,430 same-path findings**. **Every active mod was read.** The banner still says "scan incomplete", but the 5 mods it names are all inactive (BUG-008). No finding names an unread mod. No `ingest.game_version_unverified` warning for v4.4.6 (see BUG-007). WSL result, not native. |
| RUN-005 | 2026-12-05 | Spot check of one RUN-004 finding: `common/ai_espionage/spynetworks/00_base_strategies.txt` | WSL | Pass | Both files exist. Sizes match the report (2,800 vanilla, 4,261 winner). The same-path claim holds. The bytes differ at byte 1562, so the finding's `losers_match_winner` label needs explaining (BUG-005). |
| RUN-006 | 2026-12-05 | Read `launcher-v2.sqlite` (read-only, `immutable=1`): playset membership and status of the four launcher-listed mods that are not on disk | WSL | Pass | The four are not in the active playset "New Nomad". Three are `unsubscribed` and sit in the inactive "Initial playset". `3726233615` is subscribed and `ready_to_play` but not on disk. Details in TKT-030. |

### Reproduce RUN-004

```bash
S="${SCRATCH:-/tmp/scratch}"   # any scratch directory
U="/mnt/c/Users/<account>/OneDrive/Documents/Paradox Interactive/Stellaris"
R="$S/userdir"; mkdir -p "$R"
cp "$U/launcher-v2.sqlite" "$R/"; cp "$U"/*.mod "$R/"; cp -r "$U/mod" "$R/mod"
ln -s /mnt/d "$R/D:"; ln -s /mnt/c "$R/C:"
$HOME/.cache/smd-target/debug/smd scan \
  --game-dir /mnt/d/Steam/steamapps/common/Stellaris \
  --user-dir "$R" \
  --workshop-dir /mnt/d/Steam/steamapps/workshop/content/281990 --format md
```

The scratch copy exists only so the paths resolve on WSL. It is not a substitute for a
native run. The original user dir is only read.

## What these runs do not show

- **No in-game check.** Nothing here was loaded by Stellaris. The findings are the tool's
  model of the game, not observed game behaviour. The VERIFY.md boxes stay unticked.
- **No native Windows run.** RUN-002 to RUN-004 are WSL runs. The Windows code path
  (`sys_other.rs`, reparse handling, `D:\` paths) is what the owner's machine needs, and it
  has not been exercised with real data (TKT-003).
- **No compatibility evidence beyond 4.4.6.** One version has been read. Nothing has been
  tested on 4.5.x, which the probe specs require (TKT-004).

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
| Game version | `v4.4.6` ("Pegasus v4.4.6 (fdde)") for RUN-001 to RUN-006. **`v4.6.1`** ("Corona Borealis v4.6.1 (25d2)") from RUN-007 on | RUN-001, RUN-007 |
| Mods-compatibility version | `4.4`, then `4.6` after the update | `launcher-settings.json` `modsCompatibilityVersion` |
| Distribution | `steam` | `launcher-settings.json` |
| Game dir (as seen from WSL) | `/mnt/d/Steam/steamapps/common/Stellaris` | |
| User dir (OneDrive-redirected Documents) | `/mnt/c/Users/<account>/OneDrive/Documents/Paradox Interactive/Stellaris` (account name redacted) | |
| Workshop dir | `/mnt/d/Steam/steamapps/workshop/content/281990` (220 folders) | |
| Launcher DB | `launcher-v2.sqlite` in the user dir (264 KB) | |
| Playset | The active playset is **"New Nomad"** (70 enabled mods, plus vanilla = 71 active). The other playset, "Initial playset", is inactive. 158 mods are inactive. | RUN-006 |
| Platform | RUN-001 to RUN-007: WSL2. RUN-008 on: native Windows (10.0.26300), release build with `CARGO_TARGET_DIR=%LOCALAPPDATA%\smd-target`, cargo 1.100.1 | |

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
| RUN-007 | 2026-12-08 | Read `launcher-settings.json` after the owner's game update (read-only) | WSL | Pass | Game is now v4.6.1, mods-compatibility 4.6. That meets the probes' ≥ 4.5.2 requirement (TKT-004). |
| RUN-008 | 2026-12-08 | `smd.exe locate --format md`, **no path flags** | Windows | Pass | Exit 0. Found Steam through the registry (`D:\Steam`), the game dir, the OneDrive-redirected user dir, the workshop dir, and v4.6.1. 226 mods. Paths display with mixed separators (BUG-009). |
| RUN-009 | 2026-12-08 | `smd.exe scan --format md`, **no path flags** | Windows | Pass | Exit 0, 45.7 s. 227 mods (71 active), 84,492 files, **2,432 same-path findings**. Every Windows path resolves, so BUG-002 is WSL-only. No duplicate keys, so BUG-004 does not reproduce. 7 mods unread: 6 are inactive; 1 is **active** and missing from disk (`3723865830`, Archaeology Story Pack 4.5), so this run's "incomplete" banner is correct. No version warning for 4.6.1 (BUG-007). |
| RUN-010 | 2026-12-08 | Spot check of the first RUN-009 finding (`common/ai_espionage/spynetworks/00_base_strategies.txt`) | Windows | Pass | Same participants and spans as RUN-005 (2,800 vanilla, 4,261 winner). |
| RUN-011 | 2026-12-08 | Native `smd.exe locate` and `scan` after the BUG-009 fix, no path flags | Windows | Pass | Both exit 0. Every located path uses `\` only. Scan unchanged: 84,492 files, 2,432 findings (7.2 s with a warm file cache). |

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
- **Native Windows covers discovery and the walk, not the edge cases.** RUN-008 and RUN-009
  exercise the registry, OneDrive Documents, and the Windows walk on ordinary files. Junctions,
  offline cloud placeholders and network drives are still untested (TKT-008, TKT-009).
- **Two game versions read, none checked in game.** 4.4.6 (WSL scans) and 4.6.1 (native
  scan). That is not evidence the tool's model matches either version (TKT-005, TKT-024).

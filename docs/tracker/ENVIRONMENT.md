# Environment

How to build, check and cross-check the tool. Carried over from `docs/HANDOFF.md` on
2026-12-05, with the paths made generic.

## Build and check (Linux or WSL)

Rust stable via rustup, into `~/.cargo`. Remove with `rustup self uninstall`.

```bash
export PATH=$HOME/.cargo/bin:$PATH CARGO_TARGET_DIR=$HOME/.cache/smd-target
cargo fmt --all --check && cargo test --workspace && \
  cargo clippy --workspace --all-targets --all-features -- -D warnings && cargo xtask lint
```

Build only the CLI:

```bash
cargo build -p smd-cli --bin smd    # binary: $CARGO_TARGET_DIR/debug/smd
```

## Type-check for Windows from Linux

No MinGW C compiler is needed if you provide no-op `cc` and `ar` stubs. Keep the stubs
outside the repo.

```bash
mkdir -p ~/fakecc
printf '#!/bin/sh\nout=""; prev=""; for a in "$@"; do [ "$prev" = "-o" ] && out="$a"; prev="$a"; done\n[ -n "$out" ] && : > "$out"; exit 0\n' > ~/fakecc/cc
printf '#!/bin/sh\nfor a in "$@"; do case "$a" in *.a) : > "$a";; esac; done; exit 0\n' > ~/fakecc/ar
chmod +x ~/fakecc/cc ~/fakecc/ar
rustup target add x86_64-pc-windows-gnu
CC_x86_64_pc_windows_gnu=~/fakecc/cc AR_x86_64_pc_windows_gnu=~/fakecc/ar \
  cargo clippy --workspace --all-targets --all-features --target x86_64-pc-windows-gnu -- -D warnings
```

This checks that the code compiles for Windows. It does not run anything on Windows.

## Real Windows evidence comes from CI

`.github/workflows/ci.yml` has `workflow_dispatch`. To run it on a branch:

```bash
git push origin HEAD:refs/heads/<throwaway-branch>
gh workflow run CI --ref <throwaway-branch>
# after the run, delete the branch
git push origin --delete <throwaway-branch>
```

CI runs on `windows-latest` and `ubuntu-latest`. A CI pass is evidence that the tests pass
there. It is not a run against a real Stellaris install (see RUNS.md).

## Native Windows build and run

Rust and the VS 2022 Build Tools are installed on the owner's machine (TKT-003). From WSL,
drive the Windows toolchain through PowerShell, with the script on stdin so the space in
the repo path needs no quoting. Use a Windows-side target folder so it does not mix with
the Linux build.

```bash
cd /mnt/c && powershell.exe -NoProfile -NonInteractive -Command - <<'PS'
Set-Location 'E:\Programming\Github Repo\Mods-Tool-Stellaris'
$env:CARGO_TARGET_DIR = Join-Path $env:LOCALAPPDATA 'smd-target'
& "$env:USERPROFILE\.cargo\bin\cargo.exe" build --release -p smd-cli --bin smd
$smd = Join-Path $env:CARGO_TARGET_DIR 'release\smd.exe'
& $smd locate --format md
& $smd scan --format md
PS
```

With no path flags, `smd` finds everything itself; that is the run to record. PowerShell
5.1's `>` re-encodes the tool's UTF-8 output as UTF-16 and mangles non-ASCII names. Convert
with `iconv -f UTF-16 -t UTF-8`, or use `tools/windows/ModDoctor.ps1`, which sets a UTF-8
console.

## Dry-run scratch copy

To run the tool on WSL against a real install, the `.mod` and launcher-DB paths must
resolve. A scratch copy of the user dir with `C:` and `D:` symlinks does that. Copy only
`launcher-v2.sqlite`, `*.mod` and `mod/`. Never write into the owner's user dir. See the
reproduce section of RUNS.md (RUN-004).

## Implementation workflow

The M1 slice was built with a workflow that plans, then works in waves: Sonnet implements,
Opus reviews, Sonnet fixes, then the result is integrated. The script is saved outside the
repo under `~/.claude/projects/…/workflows/scripts/`. Reuse its shape for the next wave,
with the model routing in STATUS.md.

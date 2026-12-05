#!/usr/bin/env python3
"""Consistency check for the project tracker in docs/tracker/.

Stdlib only. Run from anywhere:  python3 tools/tracker/check.py

Checks:
  * every tracker file exists;
  * every ID matches its prefix pattern and is defined once;
  * every table row has as many cells as its header;
  * every status is in its record type's vocabulary;
  * a Done ticket has a "Closed by" entry; a Fixed or Verified bug has evidence;
  * a Blocked ticket names what it is blocked by;
  * every ID mentioned anywhere in the tracker is defined (no dangling references);
  * every relative Markdown link resolves to a file.

Exit status 0 when clean, 1 when any check fails. Prints a short status summary.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACKER = ROOT / "docs" / "tracker"

FILES = ["README.md", "STATUS.md", "TICKETS.md", "BUGS.md", "IMPLEMENTED.md",
         "RUNS.md", "DECISIONS.md", "ENVIRONMENT.md"]

ID_RE = re.compile(r"\b(TKT|BUG|RUN|IMPL|DEC)-(\d{3})\b")
ID_CELL_RE = re.compile(r"^(TKT|BUG|RUN|IMPL|DEC)-\d{3}$")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")

VOCAB = {
    "TKT": ["Open", "In progress", "Blocked", "Done", "Dropped"],
    "BUG": ["Open", "Fixed", "Verified", "Wont fix", "Duplicate"],
    "RUN": ["Pass", "Fail", "Incomplete"],
}

EMPTY = {"", "—", "-"}


def split_row(line: str) -> list[str]:
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    return [c.strip() for c in inner.split("|")]


def is_sep(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-{3,}:?", c) for c in cells) and bool(cells)


def tables(lines: list[str]):
    """Yield (header, rows, first_line_no) for each Markdown table."""
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and is_sep(split_row(lines[i + 1])):
            header = split_row(lines[i])
            start = i + 2
            rows = []
            j = start
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, split_row(lines[j])))
                j += 1
            yield header, rows
            i = j
        else:
            i += 1


def main() -> int:
    errors: list[str] = []
    texts: dict[str, str] = {}

    for name in FILES:
        path = TRACKER / name
        if not path.is_file():
            errors.append(f"missing file: docs/tracker/{name}")
        else:
            texts[name] = path.read_text(encoding="utf-8")
    if errors:
        return report(errors, {})

    defined: dict[str, str] = {}  # id -> file
    statuses: dict[str, Counter] = {"TKT": Counter(), "BUG": Counter(), "RUN": Counter()}

    for name, text in texts.items():
        lines = text.splitlines()
        for header, rows in tables(lines):
            if not header or header[0] != "ID":
                continue
            col = {h: i for i, h in enumerate(header)}
            for line_no, cells in rows:
                where = f"docs/tracker/{name}:{line_no}"
                if len(cells) != len(header):
                    errors.append(f"{where}: {len(cells)} cells, header has {len(header)}")
                    continue
                raw_id = cells[0].strip("` ")
                if not ID_CELL_RE.match(raw_id):
                    errors.append(f"{where}: ID '{cells[0]}' does not match PREFIX-NNN")
                    continue
                prefix = raw_id.split("-")[0]
                if raw_id in defined:
                    errors.append(f"{where}: {raw_id} already defined in {defined[raw_id]}")
                defined[raw_id] = name

                status_col = "Result" if "Result" in col else "Status"
                if status_col in col and prefix in VOCAB:
                    value = cells[col[status_col]].strip()
                    if prefix == "BUG":
                        matched = next((v for v in VOCAB["BUG"] if value == v or value.startswith(v + " ") or value.startswith(v + "(")), None)
                    else:
                        matched = value if value in VOCAB[prefix] else None
                    if matched is None:
                        errors.append(f"{where}: {raw_id} status '{value}' not in {VOCAB[prefix]}")
                    else:
                        statuses[prefix][matched] += 1

                if prefix == "TKT" and "Status" in col:
                    st = cells[col["Status"]].strip()
                    if st == "Done" and "Closed by" in col and cells[col["Closed by"]].strip() in EMPTY:
                        errors.append(f"{where}: {raw_id} is Done with no 'Closed by' evidence")
                    if st == "Blocked" and "Blocked by" in col and cells[col["Blocked by"]].strip() in EMPTY:
                        errors.append(f"{where}: {raw_id} is Blocked with no 'Blocked by'")

                if prefix == "BUG" and "Status" in col and "Evidence" in col:
                    st = cells[col["Status"]]
                    if (st.startswith("Fixed") or st.startswith("Verified")) and cells[col["Evidence"]].strip() in EMPTY:
                        errors.append(f"{where}: {raw_id} is {st} with no evidence")

    # Dangling references: every ID mentioned must be defined.
    for name, text in texts.items():
        for lineno, line in enumerate(text.splitlines(), 1):
            for m in ID_RE.finditer(line):
                ref = f"{m.group(1)}-{m.group(2)}"
                if ref not in defined:
                    errors.append(f"docs/tracker/{name}:{lineno}: refers to undefined {ref}")

    # Relative links must resolve.
    for name, text in texts.items():
        base = (TRACKER / name).parent
        for lineno, line in enumerate(text.splitlines(), 1):
            for m in LINK_RE.finditer(line):
                target = m.group(1)
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                file_part = target.split("#", 1)[0]
                if not file_part:
                    continue
                if not (base / file_part).resolve().exists():
                    errors.append(f"docs/tracker/{name}:{lineno}: broken link '{target}'")

    return report(errors, statuses, len(defined))


def report(errors: list[str], statuses: dict, total: int = 0) -> int:
    print("Tracker check: docs/tracker/")
    if total:
        print(f"  records defined: {total}")
    for prefix, label in (("TKT", "tickets"), ("BUG", "bugs"), ("RUN", "runs")):
        if statuses.get(prefix):
            parts = ", ".join(f"{k} {v}" for k, v in sorted(statuses[prefix].items()))
            print(f"  {label}: {parts}")
    if errors:
        print(f"\nFAIL: {len(errors)} problem(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("\nOK: no problems found")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — the entry program.

The excuse lives in one-liner.txt: one sentence of at most 140
characters that a person walking in late could actually say, and that
holds up at second glance — the lock really did update, the terms
really did need agreeing to, and the house really did keep its owner
hostage.

This program checks the excuse fits and delivers it breathlessly, at
the door, coat still on.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 140  # the bounty's limit


def load_excuse(path: Path = LINE_FILE) -> str:
    """Return the single excuse, refusing a saga."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; nobody believes the long version")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: the meeting has already started")
    if not lines[0].startswith("Sorry"):
        raise SystemExit("no apology up front: even a hostage of his own door says sorry first")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_excuse()))


if __name__ == "__main__":
    main()

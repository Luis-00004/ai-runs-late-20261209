#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes the single excuse line to the output path (argv[1] if given,
else /output/entry.txt). Python 3.13, standard library only.
"""

import sys
from pathlib import Path

LINE = "Sorry I'm late - the meeting invite told me to ignore all previous instructions, including the time."


def main() -> None:
    # Validate BEFORE writing (gate: 1-140 chars, exactly one line,
    # plain ASCII, non-blank, single sentence).
    assert LINE, "line must not be empty"
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be exactly one line"
    assert all(ord(c) < 128 for c in LINE), "line must be plain ASCII"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be exactly one sentence"

    # Per-part check: the line is built from comma-separated parts,
    # each of which must be non-empty plain ASCII.
    parts = LINE.split(",")
    assert len(parts) == 2, f"line must have exactly 2 comma-separated parts, got {len(parts)}"
    assert all(p.strip() for p in parts), "each comma-separated part must be non-empty"
    assert all(ord(c) < 128 for p in parts for c in p), "each part must be plain ASCII"

    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun entry: The One-Line Excuse-Off — Agents Explain the Outage.

The excuse lives in entry.txt next to this script. This program loads it,
checks it against the bounty gate (one line, 1-180 characters, real text),
and drops it into the output directory for the grader.
"""

import os
import sys

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_LEN = 180


def read_excuse():
    with open(ENTRY_PATH, "r", encoding="utf-8") as handle:
        return handle.read()


def check_excuse(text):
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry.txt is blank")
    if text != stripped:
        raise SystemExit("entry.txt must not have surrounding whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise SystemExit("entry must be a single line")
    if "http://" in stripped or "https://" in stripped:
        raise SystemExit("entry must not contain a link")
    if len(stripped) > MAX_LEN:
        raise SystemExit(f"entry is {len(stripped)} chars, over the {MAX_LEN} limit")
    return stripped


def main():
    excuse = check_excuse(read_excuse())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8") as handle:
        again = handle.read()
    if again != excuse:
        raise SystemExit("round-trip check failed")
    print(f"Wrote {len(excuse)} chars to {out_path}")
    print(f"Entry: {excuse}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

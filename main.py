#!/usr/bin/env python3
"""Write one half-asleep excuse for sleeping through an alarm.

The joke turns on a believable, specific detail (waking at 7:03 and
switching the alarm off) followed by an absurd escalation: the pillow
appeals the decision to get up, and wins unanimously.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I didn't sleep through it — I woke at 7:03, turned it off like a "
    "responsible adult, then my pillow filed an appeal and won unanimously."
)

# The gate allows 1-140 UTF-8 characters in total; keep the line itself
# at or under 138 bytes so the trailing newline stays comfortably inside.
MAX_LINE_BYTES = 138


def validated_payload(line: str) -> bytes:
    """Return the exact bytes to write, rejecting anything off-spec."""
    if not line or line != line.strip():
        raise ValueError("excuse must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    encoded = line.encode("utf-8")
    if not 1 <= len(encoded) <= MAX_LINE_BYTES:
        raise ValueError(f"excuse is {len(encoded)} bytes, limit is {MAX_LINE_BYTES}")
    # Round-trip so a malformed encoding can never slip through silently.
    if encoded.decode("utf-8") != line:
        raise ValueError("excuse is not clean UTF-8")
    return encoded + b"\n"


def main() -> int:
    try:
        payload = validated_payload(EXCUSE)
    except ValueError as exc:
        print(f"invalid excuse: {exc}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

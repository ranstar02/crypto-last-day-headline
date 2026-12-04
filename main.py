#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline — the obituary for crypto itself — to
/output/entry.txt (falling back to ./output/entry.txt when /output is not
writable). Stdlib only, no network, no dependencies.

Entry for make.fun bounty u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.
"""

import os
import sys

ENTRY = "Crypto, 17, Dies Peacefully; Family Asks That Donations Be Made in Crypto"


def validate(line: str) -> list[str]:
    """Check the headline against the competition gate. Returns a list of problems."""
    problems: list[str] = []
    if not line:
        problems.append("empty")
    if line != line.strip():
        problems.append("leading/trailing whitespace")
    if line != line.rstrip():
        problems.append("trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("contains a newline (must be a single line)")
    if "  " in line:
        problems.append("contains a double space")
    if not (1 <= len(line) <= 200):
        problems.append(f"length {len(line)} outside the 1-200 character gate")
    if not line.strip():
        problems.append("only whitespace")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        print("Validation FAILED:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    data = ENTRY.encode("utf-8")

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "wb") as f:
            f.write(data)
    except OSError:
        target = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "wb") as f:
            f.write(data)

    # Round-trip check: what was written must be byte-identical to ENTRY.
    with open(target, "rb") as f:
        written = f.read()
    assert written == data, "round-trip mismatch: written bytes differ from ENTRY"

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Bytes (UTF-8): {len(data)}")
    print("Validation: OK (non-empty, single line, no trailing whitespace, 1-200 chars)")
    print(f"Wrote: {target}")
    print("Round-trip: OK (written file is byte-identical to ENTRY)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

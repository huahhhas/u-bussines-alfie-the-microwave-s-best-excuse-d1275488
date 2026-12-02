#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes one excuse line from a microwave that stopped heating food
but keeps spinning, and prints it. Stdlib only, deterministic.
"""
import os

LINE = "My magnetron quit without notice, so I kept spinning your soup and hoping the turning would distract you from the cold."

# The gate allows 1-280 characters, one line, no second sentence.
assert 1 <= len(LINE) <= 280, "line out of gate"
assert "\n" not in LINE, "line out of gate"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

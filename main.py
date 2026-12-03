#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a neglected houseplant to
<output_dir>/entry.txt (defaults to /output, the grader's directory;
override with MAKEFUN_OUTPUT_DIR for local runs).
"""

import os
import sys

LINE = (
    "You watered the fake plant on the shelf twice this week. "
    "The fake one. I am real, I am dying, and I am taking notes."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        print(f"entry line is {len(LINE)} chars; must be 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {os.path.join(out_dir, 'entry.txt')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

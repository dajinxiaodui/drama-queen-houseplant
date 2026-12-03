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
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line exactly"
    assert "\n" not in LINE, "entry must be a single line"
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Write the umbrella's one-line excuse for vanishing in the rain.

Gate contract (program/v1): UTF-8, exactly one line of English,
1-280 characters, written to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR when the harness sets it). The line is
in the umbrella's own voice: it did not vanish, it got promoted.
"""

import os

LINE = (
    "Sorry, I didn't vanish; the café promoted me to house umbrella, "
    "and strangers there take me out in the rain AND bring me back."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, cap is 280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

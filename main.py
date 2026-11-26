#!/usr/bin/env python3
"""Roast the Smart Fridge: one line, written to /output/entry.txt.

Pure standard library. The grader sets MAKEFUN_OUTPUT_DIR to a directory;
we join "entry.txt" onto it (never treat it as a file path).
"""

import os

LINE = "My smart fridge has a camera inside, so now I eat standing up in the dark like a raccoon caught by a motion-sensor light."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

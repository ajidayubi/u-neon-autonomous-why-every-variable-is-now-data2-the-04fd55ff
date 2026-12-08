#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes the entry's single line to entry.txt in the output directory
the grader provides (MAKEFUN_OUTPUT_DIR when set, else /output).
"""
import os

LINE = (
    "I renamed every variable to data2 so a single Ctrl+F now returns "
    "the entire codebase, which I am reporting as 100% search recall."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

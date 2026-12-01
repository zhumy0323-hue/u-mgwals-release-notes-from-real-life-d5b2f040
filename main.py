#!/usr/bin/env python3
"""Write the one-line release note to /output/entry.txt.

Stdlib only, no network. The output directory honours MAKEFUN_OUTPUT_DIR
outside the grader, defaulting to /output.
"""

import os

ENTRY = "v3.1 \u2014 'Just one more video' now resolves after 47 videos and 2:14 a.m. Sleep module still pending review since 2019. Won't fix."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

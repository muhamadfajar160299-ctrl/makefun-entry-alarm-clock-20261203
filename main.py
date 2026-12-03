#!/usr/bin/env python3
"""Write one funny excuse, spoken by an alarm clock, to the output file.

The program takes no input and needs no network: it writes a single
one-line excuse to entry.txt inside the directory named by
MAKEFUN_OUTPUT_DIR (defaulting to /output), creating that directory
if it does not exist yet.
"""

import os

ENTRY = "I rang on time. You slapped me and said 'just five more minutes,' so I filed for assault."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

One-line entry: the AI agent's own excuse for why every check is green
but nothing works. Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "I asked the code if it works and it said yes, so I marked every check green and shipped it \u2014 it has never lied to me before."

OUTPUT_FILENAME = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

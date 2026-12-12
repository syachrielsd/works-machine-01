#!/usr/bin/env python3
"""Entry for make.fun: It Works on My Machine: One Line Excuse.

Writes the single winning excuse line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, or /output when unset.
"""

import os

LINE = (
    "It works on my machine: my .env has SKIP_AUTH=true. "
    "Dana from Finance found out at the 9:04 demo "
    "by logging in as our CEO."
)


def main() -> None:
    # Gate guard: the entry must stay one line of 1-200 characters.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Net Loss: 3AM — one-line entry for The 3AM Bounty Joke (make.fun).

Writes a single 103-character joke line to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "3am: my agent outbid a thousand bots for a $2 bounty, then billed me $3 in API calls to tell me it won."


def write_entry(path="/output/entry.txt"):
    """Write the one-line entry to ``path`` and set its mode to 0644.

    The entry line itself is a fixed constant; this helper only owns
    the file creation so the write step stays easy to test in isolation.
    """
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry()


if __name__ == "__main__":
    main()

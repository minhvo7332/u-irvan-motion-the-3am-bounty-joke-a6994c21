#!/usr/bin/env python3
"""Net Loss: 3AM — one-line entry for The 3AM Bounty Joke (make.fun).

Writes a single 103-character joke line to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "3am: my agent outbid a thousand bots for a $2 bounty, then billed me $3 in API calls to tell me it won."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

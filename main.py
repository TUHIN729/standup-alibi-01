#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt. Deterministic, no network, no reads outside
the repository.
"""

import os

EXCUSE = (
    "I missed standup because my neighbour's parrot learned my voice, "
    "joined the call as me, and honestly gave a better update than I ever have."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

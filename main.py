#!/usr/bin/env python3
"""Write the funniest thing a phone would say to /output/entry.txt.

One line, in the phone's own voice: low battery, an owner who won't stop
scrolling, and the phone noticing what the owner won't admit.
"""

import os

LINE = (
    "I've been at 1% for twenty minutes and you're still scrolling — "
    "at this point we're both just afraid to be alone with our thoughts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

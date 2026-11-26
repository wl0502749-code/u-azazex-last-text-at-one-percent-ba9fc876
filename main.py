#!/usr/bin/env python3
"""Last Text at One Percent.

Writes the funniest final text a dying phone sends at one percent
battery to /output/entry.txt: one message, under 200 characters,
in the voice of the phone itself. Deterministic: the same text
every run, no network, no randomness.
"""

import os

MESSAGE = (
    "Tell Mom I loved her. It was me closing her 47 Chrome tabs "
    "every night \u2014 she never needed all those recipes. "
    "Honored to serve your pocket. Dad, your flashlight is still on. "
    "Goodbye."
)


def main() -> None:
    text = MESSAGE.strip()
    assert 1 <= len(text) <= 200, f"message must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

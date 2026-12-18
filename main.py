# SPDX-License-Identifier: MIT
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line to /output/entry.txt. The reporter
is, beyond any doubt, the bug.
"""

import os

LINE = (
    "BUG: Login rejects my password every time I type it with Caps Lock "
    "on, one finger, staring straight at the glowing Caps Lock light"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()

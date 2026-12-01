"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt. Standard library only,
deterministic output: the same line every run.
"""

import os

PITCH = (
    # 170 characters: inside the gate of 1 to 199, one line, no trailing
    # newline so the file holds exactly the pitch and nothing else.
    "Your iceberg called \u2014 it\u2019s downsizing, so I\u2019m selling the last "
    "hand-chipped glacier cubes: one per penguin, first come, first served, "
    "and when they\u2019re gone, they\u2019re gone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

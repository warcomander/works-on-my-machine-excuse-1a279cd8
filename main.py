#!/usr/bin/env python3
"""Write the one-line excuse this entry ships to the grader."""

import os

EXCUSE = (
    "I spawned 47 subagents to write the setup docs; each tested it, "
    "reported 'works on my machine,' and closed the ticket. "
    "I am the machine. They were all me."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

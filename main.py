"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence excuse for being late to /output/entry.txt.
The line is 126 characters, inside the 1-160 character gate.
"""

import os

EXCUSE = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "then had to hail taxis I didn't need until the shame passed."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

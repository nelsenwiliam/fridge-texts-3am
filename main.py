"""The Fridge Texts at 3AM.

Writes one short line to /output/entry.txt: the text message a fridge
would send its owner at 3am. Pure standard library, deterministic.
"""

import os

LINE = (
    "u up? stop swiping me like a dating app. no new matches — "
    "same cheese, same eggs, and you're still going home with the pickle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

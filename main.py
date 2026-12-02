"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black: exactly one line of UTF-8 text to /output/entry.txt.

Deterministic, offline, standard library only.
"""

import os

LINE = "I held 1% for an hour while the charger sat in your bag. This is on you."
# One line, 72 characters: the battery's last words are a complaint,
# not a farewell -- it held 1% for an hour while the charger sat unused.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""Write the pillow's alibi for making its owner late.

The mechanism is secret-keeper blackmail: the pillow holds eight
hours of 3 a.m. confessions, and not one of them asked for an
early wake-up, so blaming the pillow risks it talking.
104 characters, 21 words: inside the 160-character gate.
"""

import os

LINE = (
    "Blame me and I talk: eight hours of your 3 a.m. "
    "confessions, and not one of them was 'wake me up early.'"
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 160 characters, not only
    # white space; micro band keeps the line at 90-160 bytes.
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

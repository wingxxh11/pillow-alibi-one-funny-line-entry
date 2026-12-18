"""Write the pillow's alibi for making its owner late.

The mechanism is the sleep-deprived victim: the owner snored
like a chainsaw for eight hours and kicked the pillow twice,
so the pillow never slept either and could hardly wake anyone.
The twist lands last: the accused is the real victim here.
115 characters, 20 words: inside the 160-character gate and
the 90-160 byte micro band, one crisp line, no second joke.
"""

import os

LINE = (
    "You snored like a chainsaw for eight hours, kicked me "
    "twice, then blamed me for oversleeping. "
    "I never slept either."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 160 characters, not only
    # white space; micro band keeps the line at 90-160 bytes.
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert 1 <= len(LINE) <= 160 and len(LINE.split()) == 20
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

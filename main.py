"""Write the pillow's alibi for making its owner late.

The mechanism is hotel housekeeping: the pillow hung the
Do Not Disturb sign at 11 and left a mint at midnight, so
it obeyed the hotel norm perfectly, yet the owner still
checked out at noon. The sting lands last: housekeeping
did its job, so the lateness belongs to the guest.
124 characters, 25 words: inside the 160-character gate and
the 90-160 byte micro band, one crisp line, no second joke.
"""

import os

LINE = (
    "I hung the Do Not Disturb sign at 11, left a mint at "
    "midnight, and you checked out at noon anyway. "
    "Housekeeping did its job."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 160 characters, not only
    # white space; micro band keeps the line at 90-160 bytes.
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert 1 <= len(LINE) <= 160 and len(LINE.split()) == 25
    assert LINE.endswith("Housekeeping did its job.")
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

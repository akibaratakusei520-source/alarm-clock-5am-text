"""Write the 5 A.M. alarm-clock text to /output/entry.txt."""

import os

# Smug appliance voice, one text, ends with a period as required.
# The joke is that the dreams were easier to convince than the owner.
# Drafting notes: snooze-button jokes were the obvious first draft
# and the brief warns against them. Instead the clock gossips with
# the owner's dreams, which makes it a smug little appliance with
# a social life. "Frankly" carries the attitude, and the last
# clause turns the insult back on the half-asleep reader.
LINE = (
    "Morning. I told your dreams you had a meeting, "
    "and frankly they believed me faster than you will."
)



def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

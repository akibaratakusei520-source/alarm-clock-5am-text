"""Write the 5 A.M. alarm-clock text to /output/entry.txt."""

import os

# Smug appliance voice, one text, ends with a period as required.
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

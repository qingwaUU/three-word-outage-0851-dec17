#!/usr/bin/env python3
"""Write the three-word production outage alert entry to /output/entry.txt.

The asserts guard the format: three headline words, a parenthetical, 140 chars max.
"""

import os

LINE = "Microwave Killed Checkout (someone reheated fish; revenue left the building)"


def main():
    assert len(LINE) <= 140
    assert LINE.endswith(")")
    head = LINE.split("(", 1)[0].strip()
    assert len(head.split()) == 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

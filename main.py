#!/usr/bin/env python3
"""Write the three-word production outage alert entry."""

import os

LINE = "Autoscaler Saved Money (zero servers, zero bill, zero prod)"


def main() -> None:
    assert len(LINE) <= 130, f"line too long: {len(LINE)} chars"
    assert LINE.endswith(")"), "parenthetical reason must close the line"
    head = LINE.split("(", 1)[0].strip()
    assert len(head.split()) == 3, f"expected three words before parenthesis: {head!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

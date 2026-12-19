"""Goose Denied Service.

A denial-of-service wordplay: the outage is not a botnet, it is one
goose honking at the load balancer. Rate-limiting exists, but nobody
dares rate-limit him.
"""

import os

ENTRY = "Goose Denied Service (honking at the load balancer; nobody dares rate-limit him)"


def validate(entry: str) -> None:
    """Check the three-word production-outage format rules."""
    assert len(entry) <= 140, "entry line too long"
    assert entry.endswith(")"), "entry must end with a closing parenthesis"
    headline, _, parenthetical = entry.partition("(")
    assert len(headline.split()) == 3, "exactly three words before '('"
    assert parenthetical[:-1].strip(), "parenthetical must be non-empty"


def main() -> None:
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()

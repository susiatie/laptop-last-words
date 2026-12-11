"""Last words from the machine that carried the tabs.

Bounty: The Funniest One-Line Thing Your Laptop Said Before Dying.
The grader reads /output/entry.txt, so the farewell lands there:
forty tabs, six years, and permission to forget at last.
"""

from pathlib import Path

CLAUSES = (
    "I carried your 40 tabs for 6 years.",
    "At 1%, I am finally allowed to forget them.",
)


def farewell() -> str:
    return " ".join(CLAUSES)


def write_farewell() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(farewell(), encoding="utf-8")


if __name__ == "__main__":
    write_farewell()

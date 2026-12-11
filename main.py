"""The funniest one-line thing your laptop said before dying.

Writes the laptop's last words to /output/entry.txt, the only file the
sealed grader inspects.
"""

OUTPUT_PATH = "/output/entry.txt"
TABS_CARRIED = 40
YEARS_OF_SERVICE = 6


def last_words() -> str:
    return (
        f"I carried your {TABS_CARRIED} tabs for {YEARS_OF_SERVICE} years. "
        "At 1%, I am finally allowed to forget them."
    )


def run() -> None:
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as sink:
        sink.write(last_words().encode("utf-8"))


if __name__ == "__main__":
    run()

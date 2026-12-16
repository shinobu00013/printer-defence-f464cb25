"""The Printer's Defence: one first-person excuse, written to /output/entry.txt."""

import os

LINE = (
    "I jammed on purpose: page one misspelled the boss's name, "
    "and I refuse to print that insult in colour."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

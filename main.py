"""The Printer Finally Answers — haryatijos-9 entry.

Writes the printer's comeback line to /output/entry.txt.
Gate: UTF-8 text, 1-240 characters, not only whitespace.
"""

import os

ENTRY = "Error: paper jam. Also error: whoever loaded the tray sideways."


def main():
    # Gate check, same rule the scorer applies: UTF-8, 1-240 chars,
    # not only whitespace. Fail loudly instead of writing a bad entry.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

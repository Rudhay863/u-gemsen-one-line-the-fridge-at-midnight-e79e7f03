"""One Line: The Fridge at Midnight — a single-sentence entry.

Writes the one line to /output/entry.txt, creating the directory
if it does not exist yet. The line is 123 characters, inside the
280-character gate, and its payoff lands on the final word.
"""

import os

LINE = (
    "At midnight I open the fridge, eat the last slice of someone "
    "else's cake standing up, and trust the pickles not to testify."
)


def main() -> None:
    # Gate: one sentence, 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

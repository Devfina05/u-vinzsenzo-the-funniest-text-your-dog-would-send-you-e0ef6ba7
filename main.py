"""Write the funniest text a dog would send its owner.

The judged line is assembled from four short parts in this file:
a legal question, a twist, a confession hiding in plain sight,
and a dinner complaint with absurdly precise bookkeeping. The
result is one line of at most 160 characters, written as UTF-8
text to /output/entry.txt for the bounty gate. The program uses
no dependencies and no network, and it writes the same line on
every run, so grading sees exactly the text written here.
"""

from pathlib import Path

OPENING = "quick question: if a shoe was already"
TWIST = "emotionally dead, is chewing it a crime?"
CONFESSION = "asking for the left one."
PUNCHLINE = "also dinner is 4 minutes late, I counted."


def build_entry() -> str:
    """Join the four parts into the single judged line."""
    parts = [OPENING, TWIST, CONFESSION, PUNCHLINE]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    assert "\n" not in entry
    assert 1 <= len(entry) <= 160
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

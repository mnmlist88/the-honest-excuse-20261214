"""Entry for the make.fun "The Honest Excuse" bounty.

Every entry in this competition is a small program that writes one short
line: the excuse somebody gives their boss for missing a deadline. This
one writes that single line to /output/entry.txt and prints the very same
line, so the output is exactly one line of text.
"""

from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
EXCUSE = (
    "I told Legal it was with Finance and Finance it was with Legal. "
    "They met at lunch and compared notes. I was dessert."
)


def excuse_line() -> str:
    """Return the one line this entry submits."""
    return EXCUSE


def publish(line: str) -> None:
    """Write the line where the scorer reads it, making the folder if needed."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    # One line of plain UTF-8 text, one trailing newline, nothing else.
    ENTRY_PATH.write_text(f"{line}\n", encoding="utf-8")


def main() -> None:
    """Publish the excuse and print it as one line."""
    line = excuse_line()
    publish(line)
    print(line)


if __name__ == "__main__":
    main()

"""Program for the make.fun 'The Honest Excuse' bounty."""

from pathlib import Path

EXCUSE = "I drafted the 'all done' email on Tuesday. The work never caught up with it."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the honest excuse line to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{EXCUSE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()

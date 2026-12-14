from pathlib import Path

EXCUSE = "I drafted the 'all done' email on Tuesday. The work never caught up with it."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

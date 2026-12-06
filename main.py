"""Entry for make.fun bounty "One Line, One Excuse"."""

from pathlib import Path

ENTRY = "We delayed the game again because our coffee machine achieved sentience, unionized the office plants, and is now holding the final build hostage until we switch to better beans."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

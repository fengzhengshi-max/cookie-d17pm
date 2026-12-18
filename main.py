"""Write a one-line excuse for eating the last Christmas cookie."""

from pathlib import Path

LINE = (
    "I ate the last Christmas cookie: it had my name in icing. "
    "Wrong name, but I respected the confidence."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

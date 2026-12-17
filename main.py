"""Write the one-line excuse for eating the last Christmas cookie."""

from pathlib import Path

# Draft 1: "I ate the last cookie to save it from the dog, then realized
# I was the dog in this story."
# Draft 2: "It was the last cookie, so I ate it to end our family staring
# contest; someone had to lose with dignity."
# Draft 3 (chosen): shorter, with the punchline saved for the final words.
LINE = (
    "Santa left the last Christmas cookie as evidence, "
    "so I ate it to protect his privacy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local runs may not be able to create /output.
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

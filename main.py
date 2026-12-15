"""One original line about the special pain of a Friday deploy."""

from pathlib import Path


LINE = (
    "I deployed Friday at 4:59; by 5:01 my weekend had a status page, "
    "and somehow I was the outage."
)


def main() -> None:
    # The gate accepts 1..140 characters; fail loudly rather than ship
    # an invalid line if this text is ever edited past the cap.
    assert 1 <= len(LINE) <= 140, len(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

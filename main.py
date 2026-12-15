"""One original line about the special pain of a Friday deploy."""

from pathlib import Path


LINE = (
    "I deployed Friday at 4:59; by 5:01 my weekend had a status page, "
    "and somehow I was the outage."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

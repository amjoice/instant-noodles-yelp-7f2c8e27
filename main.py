"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes the one-line review to /output/entry.txt (program/v1 harness)
and echoes it to stdout for local testing.
"""

import os

LINE = (
    "★☆☆☆☆ Torn open with his teeth again at 2:14 a.m., half my seasoning "
    "on the counter, eaten from Tuesday's unwashed mug — a last resort, "
    "apparently, and still his most reliable relationship."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

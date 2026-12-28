"""Write the one-line forgotten-password excuse entry to /output/entry.txt."""

import os

LINE = (
    "Forgot it again—my toddler changed it while I wiped yogurt "
    "off the dog, and she refuses to negotiate."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

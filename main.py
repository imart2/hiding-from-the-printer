"""Write one Wi-Fi router's excuse to /output/entry.txt."""

import os

LINE = "I am not down; I am hiding from the printer, which has found me three times today."


def validate(line: str) -> str:
    """Hold the line to the gate: 1-200 characters, one line, not blank."""
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    assert line.isascii(), "entry must be plain English ASCII"
    return line


def main() -> None:
    # The excuse is the whole entry: the router speaks for itself.
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

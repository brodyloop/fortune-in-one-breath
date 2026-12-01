"""Fortune in One Breath — entry 3.

Writes one fortune-cookie line for a human living in 2026 to
/output/entry.txt: a single sentence, 1-80 characters.
"""

LINE = "Your fastest download is the walk where nothing needs an answer."


def check_line(line):
    """The sealed gate: UTF-8 text, 1-80 chars, one sentence, not blank."""
    assert 1 <= len(line) <= 80, f"line is {len(line)} chars, gate is 1-80"
    assert line == line.strip(), "line must not carry leading/trailing space"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    return line


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check_line(LINE))


if __name__ == "__main__":
    main()

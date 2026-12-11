#!/usr/bin/env python3
"""Write one excuse line to /output/entry.txt (stdlib only).

The entry is a single line, at most 200 characters: the excuse that
comes right after "it works on my machine" when it clearly does not
work anywhere else. Three exact things differed (a warm cache, a clock
stuck in 2019, a double-click), one exact person watched (the CEO),
at one exact hour (4:47 p.m.). The program writes the line, then reads
it back to confirm the file holds exactly that line.
"""
import os

LINE = "It works on my machine - the cache was warm, the clock read 2019, and the CEO double-clicked at 4:47 p.m."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert "\n" not in text and text.strip(), "entry must be one non-empty line"
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (text + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    # Self-check: read back what was written and confirm it is the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()

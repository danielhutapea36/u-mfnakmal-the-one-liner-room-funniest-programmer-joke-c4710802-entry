"""The One-Liner Room: Funniest Programmer Joke.

A deterministic program (Python standard library only, no network,
no randomness, no wall-clock) that writes one original programmer
one-liner to /output/entry.txt and verifies the write by reading
the file back and comparing it byte for byte. The line is 83
characters, inside the competition's 1-140 character gate: a merge
conflict resolved by accepting both changes, with a punchline that
lands in one reading.
"""

import os

LINE = (
    "I resolved the merge conflict by accepting both changes. "
    "Now the code does neither."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the line against the competition gate (1-140 chars)."""
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > 140:
        raise ValueError("line is %d characters, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no newline characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("line must not contain control characters")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("line must end with a full stop: one finished sentence")
    return text


def main():
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the line")
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()

"""Funniest error message for real life — make.fun entry.

The joke: your washing machine reports a perfectly finished job, and
the error is not in the machine at all — it is in you. The laundry is
done; the only thing still stuck in the hamper is the motivation to
fold it. A dry, plausible-looking error code frames an everyday
defeat as a system fault.

This program writes the entry line to the output file the competition
expects (``/output/entry.txt`` by default, overridable with the
``ENTRY_OUTPUT`` environment variable for local testing) and validates
it before writing: a single clean line, 1-180 characters, at most 25
words, exactly as authored.
"""

import os
import sys

# The entry, exactly as submitted (17 words, 96 characters). Do not
# edit the wording — the line is the entry.
ENTRY_LINE = "Error 0x000000ADULT: Your laundry has finished, but your will to fold it is still in the hamper."

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 180
MAX_WORDS = 25


def output_path() -> str:
    """Resolve where the entry file goes."""
    return os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT_PATH


def validate_line(line: str) -> None:
    """Reject anything that is not a single clean entry line."""
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} chars, got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    word_count = len(line.split())
    if word_count > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {word_count}"
        )


def write_entry(path: str, line: str) -> None:
    """Write the validated line to ``path`` with no extra bytes."""
    validate_line(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


def main() -> int:
    path = output_path()
    write_entry(path, ENTRY_LINE)
    print(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

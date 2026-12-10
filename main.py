#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the expired-session notice, rewritten to hurt funny, to
/output/entry.txt: exactly one line, at most 199 characters, with no
trailing newline — the file is the line and nothing else.

Edit notes (second pass, copywriter 5-pass edit):
- Structure: compose -> validate -> write, in that order.
- The joke's timing is the whole entry: the setup ("Please log in
  again") sounds like the stock notice and does not telegraph the
  punchline; the sting lands on the final words ("your progress
  doesn't"), which is what anyone who just lost work to a login
  screen recognises. Nothing after the punchline explains it.
- Cut: no "please try again", no apology, no second sentence.
  Every word earns its place; the line is 96 of the 199 characters.

Restructure notes (second pass, reviser):
- The gate checks that used to live as inline asserts in main()
  are now a real validate_line() function, so the entry contract
  (1-199 chars, one line, not only whitespace) is testable on its
  own and fails loudly with a ValueError instead of an AssertionError.
- main() reports a validation failure to stderr and exits 1, so a
  bad line can never ship quietly as a valid-looking entry.
- The write step is its own write_entry() function and writes the
  line with no trailing newline: the sealed scorer counts the file
  as the entry, and a stray newline would be a 97th character.
"""

import os
import sys

LINE = "Your session has expired. Please log in again: your password still works, your progress doesn't."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 199


def entry_line() -> str:
    """The one line: the notice, with the loss as the punchline."""
    return LINE


def validate_line(line: str) -> str:
    """Check the entry against the sealed scorer's gate.

    The line must be 1-199 characters, exactly one line (no newline
    inside it), and not only whitespace. Returns the line unchanged
    so it can be chained into the write step. Raises ValueError with
    a specific message on the first failing check.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line to path with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> int:
    try:
        line = validate_line(entry_line())
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    write_entry(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

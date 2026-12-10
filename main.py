#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the expired-session notice, rewritten to hurt funny, to
/output/entry.txt: exactly one line, at most 199 characters.

Edit notes (second pass, copywriter 5-pass edit):
- Structure: compose -> validate -> write, in that order.
- The joke's timing is the whole entry: the setup ("Please log in
  again") sounds like the stock notice and does not telegraph the
  punchline; the sting lands on the final words ("your progress
  doesn't"), which is what anyone who just lost work to a login
  screen recognises. Nothing after the punchline explains it.
- Cut: no "please try again", no apology, no second sentence.
  Every word earns its place; the line is 96 of the 199 characters.
"""

import os

LINE = "Your session has expired. Please log in again: your password still works, your progress doesn't."


def entry_line() -> str:
    """The one line: the notice, with the loss as the punchline."""
    return LINE


def main() -> None:
    line = entry_line()
    # Gate guard: the sealed scorer only accepts 1-199 characters,
    # one line, not only white space. Fail loudly here, never ship
    # an invalid entry quietly.
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, must be 1-199"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

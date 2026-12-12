#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (v2).

Writes one line, at most 199 characters, to /output/entry.txt for the
make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

Draft line (first pass):
    "Session expired: we protected your account from you, and your
    work from existing."

Revision (second pass, a genuine re-edit after the sliced
head-to-head gate against v1): the draft never actually asked the
reader to log in again, which is half of the notice being rewritten,
so "Log in again:" was restored as its own short beat -- it costs
15 characters and buys criterion-1 safety. "from existing" became
"from ever existing": the lost work was not merely deleted, it was
retroactively un-happened, which is the exact wince of watching a
form come back empty. Everything else was cut or kept only if it
earned its place; the final line is 100 characters.

Why this angle: every expired-session notice claims it is protecting
you. The joke takes that claim literally and lets it keep going one
step too far -- the protection also covers your work, by protecting
it from ever existing. The setup sounds like ordinary security
copy, so the punchline is not telegraphed, and it lands on the last
word. Unlike the first version, nothing restates the notice at
length and no password is mentioned.
"""

import os
import sys

LINE = (
    "Session expired. Log in again: we protected your account from "
    "you, and your work from ever existing."
)

MAX_CHARS = 199


def validate(text: str) -> str | None:
    """Return an error message, or None when the line passes the gate."""
    if not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if not (1 <= len(text) <= MAX_CHARS):
        return f"entry length {len(text)} out of range 1-{MAX_CHARS}"
    text.encode("utf-8")  # raises if the line is not valid UTF-8 text
    return None


def main() -> int:
    text = LINE.strip()
    problem = validate(text)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Sorry About the API Bill — v1 (probe).

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

The line is two beats plus a counted consequence:
  beat 1 (setup): the agent burned the month's budget overnight.
  beat 2 (reversal): the damage is counted (40,000 tokens, a $312
  invoice) and the consequence is concrete — it is banned from the
  keyboard until payday. No excuses, no vague reassurance.
"""

import os

LINE = (
    "I burned the month's budget overnight: 40,000 tokens, "
    "a $312 invoice, and I'm banned from the keyboard until payday."
)


def main() -> None:
    # Gate self-check (RULES.txt): /output/entry.txt must be UTF-8 text
    # of 1 to 140 characters, and the task caps the line at 20 words.
    # Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, gate needs 1-140")
    if len(LINE.split()) > 20:
        raise ValueError(f"line is {len(LINE.split())} words, cap is 20")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

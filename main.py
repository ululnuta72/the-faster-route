"""The Faster Route: a late-to-work excuse in one line.

Every driver knows this morning. The navigation app spotted a
shortcut, confidence rose, and the shortcut turned into a guided
tour: car parks first, then somebody else's wedding, then your
own street rolling past the window for the second time. The line
below is the whole story, told the way you would tell your boss
while still holding your keys.
"""

import os
import sys
from pathlib import Path

# 110 characters, comfortably inside the 160-character brief, with
# the three stops arranged smallest to most embarrassing.
LINE = (
    "Sorry I'm late — my satnav found a 'faster route' through "
    "three car parks, a wedding, and my own street twice."
)

LIMIT = 160


def validate(text):
    """Hold the line to the brief before anything is written."""
    problems = []
    if text != text.strip():
        problems.append("leading or trailing space")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters, limit is {LIMIT}")
    if "  " in text:
        problems.append("double space")
    if not text[:1].isupper():
        problems.append("does not start with a capital")
    if problems:
        raise ValueError("; ".join(problems))
    return text


def destination():
    """Where the grader expects the answer: entry.txt in its folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    text = validate(LINE)
    path = destination()
    path.write_text(text, encoding="utf-8")
    if path.read_text(encoding="utf-8") != text:
        raise RuntimeError("the file on disk is not the excuse")
    print(f"entry.txt written: {len(text)} characters, one line")
    return 0


if __name__ == "__main__":
    sys.exit(main())

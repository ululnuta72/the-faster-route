"""Write the excuse this entry is staking its reputation on.

The gag is the modern commute in miniature: the navigation app
promised a faster route, and the faster route turned out to be a
tour. The list escalates from car parks to a wedding to passing
your own street, which is the moment every driver recognises.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my satnav found a 'faster route' through "
    "three car parks, a wedding, and my own street twice."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Refuse anything the brief would refuse."""
    if not line or line != line.strip():
        raise ValueError("the excuse must be present and trimmed")
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} characters exceeds {MAX_CHARS}")
    if "  " in line:
        raise ValueError("single spaces only, so it reads clean aloud")
    if not line[0].isupper():
        raise ValueError("a boss-facing excuse starts with a capital")
    return line


def output_path() -> Path:
    """entry.txt inside the grader's output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    line = check(EXCUSE)
    target = output_path()
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise RuntimeError("what landed on disk is not the excuse")
    print(f"wrote {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Cat Hotel Review: One Line, No Mercy.

Entry for the make.fun bounty
``u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6``.

The whole entry is a single review line: a five-star stay ruined by
exactly one complaint. The hotel is perfect -- heated bed, worshipful
staff -- except the chef serves a single dish and checkout is,
apparently, impossible. The joke lands because the reviewer still
hands out five stars for the bed and the staff while docking one for
the menu and the eternal stay. The five-star/one-star split is the
whole joke: the cat loved the hotel so much it can never leave, and
still blames the chef for it.

Running this module writes that line to ``/output/entry.txt`` (one
trailing newline, nothing else) after validating it against the
bounty gate: UTF-8 text, 1 to 159 characters, a single line.
"""

from __future__ import annotations

import os
from pathlib import Path

LINE = (
    "Five stars for the heated bed and the worshipful staff. "
    "One star: the chef serves one dish, and checkout is "
    "apparently impossible."
)

MIN_LENGTH = 1
MAX_LENGTH = 159
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Check *line* against the bounty gate and return it unchanged.

    Rules enforced:

    * length between 1 and 159 characters inclusive;
    * exactly one line -- no ``\\n`` or ``\\r`` anywhere;
    * no leading or trailing whitespace (the entry is the line itself,
      not the line plus padding).

    Raises ``ValueError`` with a plain explanation on the first rule
    that fails, so a bad line never reaches the output file.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return line


def write_entry(line: str = LINE, path: Path = OUTPUT_PATH) -> Path:
    """Validate *line* and write it to *path* with one trailing newline.

    Creates the parent directory when it is missing. The output
    directory itself is never deleted or recreated -- only the entry
    file inside it is written.
    """
    checked = validate(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked + "\n", encoding="utf-8")
    return path


def main() -> None:
    """Write the review line and report where it landed."""
    written = write_entry()
    print(f"Wrote {len(LINE)}-character entry to {written}")


if __name__ == "__main__":
    main()

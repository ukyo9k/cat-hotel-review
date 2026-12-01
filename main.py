#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes the funniest one-line hotel review a cat would leave for its human
to /output/entry.txt. The line rates the stay the way a guest rates a hotel:
the bed, the staff, the food -- and the small print about checkout.

The joke: five stars for the heated bed and a staff that worships the guest,
then one star docked for a chef who only knows a single dish -- and the
punchline, that checkout is apparently impossible. The cat is not a guest
who can leave; it is a permanent resident filing a complaint it knows will
change nothing. No knocked-over glass, no 3am feeding, no cardboard box:
the humour is the star split and the trap of the stay itself.

Deterministic: the same line, byte for byte, on every run. Stdlib only.
"""

ENTRY = (
    "Five stars for the heated bed and the worshipful staff. "
    "One star: the chef serves one dish, and checkout is apparently impossible."
)


def validate(text: str) -> None:
    """Guard the gate: 1-159 characters, one line, no surrounding whitespace."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str, path: str = "/output/entry.txt") -> None:
    """Validate the line and write it with exactly one trailing newline."""
    validate(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

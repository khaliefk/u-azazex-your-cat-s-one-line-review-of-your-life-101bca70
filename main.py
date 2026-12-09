"""Your Cat's One-Line Review of Your Life Choices.

The cat reviews the human's work hours, the couch it claims as its
own, and the relationship the human keeps calling friendship. The
review stops on a star rating, the way a real review would.

Running this module writes the one-line entry to ``entry.txt`` in
``OUTPUT_DIR`` (default ``/output``). The entry text is fixed; the
validation below exists so a future edit that breaks the bounty
gate fails loudly here instead of shipping a bad entry.
"""

import os
from pathlib import Path

ENTRY = "Nine hours a day hunting money, home to a couch I own, and the woman who feeds me better is 'just a friend.' Two stars."

# Bounty gate: the stripped entry must hold 1 to 199 characters
# on a single line.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 199


def validate_entry(entry: str) -> None:
    """Raise if the entry would fail the bounty gate."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry.strip(), "entry must not be only whitespace"
    assert MIN_ENTRY_CHARS <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry length {len(entry)} outside "
        f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} gate"
    )


def write_entry(target: Path) -> None:
    """Validate the entry, then write it with a trailing newline."""
    validate_entry(ENTRY)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        write_entry(Path(output_dir) / "entry.txt")
    except OSError:
        write_entry(Path("entry.txt"))


if __name__ == "__main__":
    main()

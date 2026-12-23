#!/usr/bin/env python3
"""Write one line spoken by a suitcase right after the trip."""

import sys
from pathlib import Path

LINE = (
    "I hauled four just-in-case outfits through two airports "
    "so you could wear the same shirt six days straight."
)

DEFAULT_DESTINATION = Path("/output/entry.txt")
MAX_ENTRY_CHARS = 160


def checked_payload():
    """Return the entry bytes, refusing anything the gate would reject."""
    spoken = LINE.strip()
    if not spoken:
        raise ValueError("entry line must not be blank")
    if "\n" in spoken or "\r" in spoken:
        raise ValueError("entry line must stay on a single line")
    rendered = spoken + "\n"
    if len(rendered) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(rendered)} characters; limit is {MAX_ENTRY_CHARS}"
        )
    return rendered.encode("utf-8")


def write_entry(destination):
    """Create parent folders as needed, then persist the checked entry."""
    target = Path(destination).expanduser()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(checked_payload())
    try:
        target.chmod(0o644)
    except OSError:
        # A chmod refusal should not discard an otherwise valid entry.
        pass
    return target


def main(argv):
    arguments = argv[1:]
    if len(arguments) > 1:
        print("usage: main.py [output-path]", file=sys.stderr)
        return 2
    write_entry(arguments[0] if arguments else DEFAULT_DESTINATION)
    print(LINE.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

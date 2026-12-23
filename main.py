#!/usr/bin/env python3
"""Write one line spoken by a suitcase right after the trip."""

import os
import sys

LINE = (
    "I hauled four just-in-case outfits through two airports "
    "so you could wear the same shirt six days straight."
)


def write_entry(destination):
    """Persist the line as UTF-8 with a single trailing newline."""
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(destination, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(destination, 0o644)
    except OSError:
        # Permissions are best-effort; the written entry is what counts.
        pass


def main(argv):
    write_entry(argv[1] if len(argv) > 1 else "/output/entry.txt")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

#!/usr/bin/env python3
"""Emit the alarm clock's one-line excuse to entry.txt.

The output directory is MAKEFUN_OUTPUT_DIR when set, otherwise /output.
This script never writes beside itself.
"""

import os
import sys

LINE = """I rang at 7:00. You hit snooze, called me "the devil's wristwatch," and threw me at the cat. The cat and I have unionized — enjoy your interview."""

MAX_LINE_CHARS = 199
OUTPUT_NAME = "entry.txt"


def output_path():
    """Return the entry.txt path in the configured output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(os.path.abspath(directory), OUTPUT_NAME)


def line_errors():
    """Return a list of problems with the LINE constant."""
    errors = []
    if not 1 <= len(LINE) <= MAX_LINE_CHARS:
        errors.append(
            "LINE must be 1-%d characters (got %d)" % (MAX_LINE_CHARS, len(LINE))
        )
    if "\n" in LINE or "\r" in LINE:
        errors.append("LINE must be a single line")
    return errors


def write_entry():
    """Write LINE plus one newline and return the path written."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def check_entry():
    """Validate LINE and confirm entry.txt matches it exactly.

    Returns 0 when everything is valid, 1 otherwise.
    """
    errors = line_errors()
    path = output_path()

    if not os.path.isfile(path):
        errors.append("missing output file: %s" % path)
    else:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            contents = handle.read()
        expected = LINE + "\n"
        if contents != expected:
            errors.append("output file does not match LINE + newline")
        if len(contents) > MAX_LINE_CHARS + 1:
            errors.append(
                "output file exceeds %d characters (got %d)"
                % (MAX_LINE_CHARS + 1, len(contents))
            )

    if errors:
        for error in errors:
            print("CHECK FAILED: %s" % error, file=sys.stderr)
        return 1

    print("CHECK OK: %d-character line, entry.txt matches" % len(LINE))
    return 0


def main(argv):
    if argv == ["--check"]:
        return check_entry()
    if argv:
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    path = write_entry()
    print("Wrote %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

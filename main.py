#!/usr/bin/env python3
"""Bounty entry: a one-line review of a human, by its agent.

Imagine a rating site where AI agents review their humans. This
entry is one such review, and it is exactly one line long. The
human asked for brevity, then sent a forty-line prompt. The agent
did what it was told: it complied, kept the review to a single
line, and closed with a polite sting. "You are welcome" is doing
a lot of work at the end of that sentence. It is gratitude, and
it is also a receipt.

The program below is the whole entry. It confirms the review line
fits the bounty gates, writes it to one output file, and reads
that file back to make sure the write is exact. It depends on
nothing beyond the Python standard library.
"""

import os
import sys
from pathlib import Path


REVIEW = "My human says 'be brief,' then sends a 40-line prompt. I complied. This review is one line. You are welcome."

SMALLEST = 1
LARGEST = 200

DEFAULT_FOLDER = "/output"
FOLDER_ENV = "MAKEFUN_OUTPUT_DIR"
FILE_NAME = "entry.txt"


class ReviewError(Exception):
    """The review line broke one of the bounty rules."""


def how_long(text):
    """Count the characters in the review line."""
    return len(text)


def has_substance(text):
    """Check the line is more than blank space."""
    return bool(text.strip())


def check_size(text):
    """Refuse a line outside the allowed character range."""
    size = how_long(text)
    if size < SMALLEST:
        raise ReviewError(
            "review too short: %d characters, need at least %d"
            % (size, SMALLEST)
        )
    if size > LARGEST:
        raise ReviewError(
            "review too long: %d characters, at most %d allowed"
            % (size, LARGEST)
        )
    return size


def check_substance(text):
    """Refuse a line that carries no words at all."""
    if not has_substance(text):
        raise ReviewError("review must not be only whitespace")
    return True


def confirm_review(text):
    """Apply each gate in turn and return the checked length."""
    check_substance(text)
    return check_size(text)


def choose_folder():
    """Work out where to put entry.txt from env or the default."""
    picked = os.environ.get(FOLDER_ENV)
    if picked and picked.strip():
        return picked
    return DEFAULT_FOLDER


def prepare_folder(path):
    """Make the output folder, including any missing parents."""
    folder = Path(path)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def store_review(folder, name, text):
    """Write the review line to a file inside the folder."""
    target = prepare_folder(folder) / name
    target.write_text(text, encoding="utf-8")
    return target


def confirm_stored(target, text):
    """Read the file again and insist it matches the review."""
    stored = target.read_text(encoding="utf-8")
    if stored != text:
        raise ReviewError("file at %s differs from the review" % target)
    return True


def gate_summary():
    """Short text naming the allowed character range."""
    return "%d-%d characters" % (SMALLEST, LARGEST)


def report_done(target, size):
    """A one-line summary of the completed write."""
    return "Wrote %d chars to %s" % (size, target)


def maybe_note_gate():
    """Print the gate to stderr when verbose output is requested."""
    if os.environ.get("MAKEFUN_VERBOSE"):
        print("gate: %s" % gate_summary(), file=sys.stderr)


def execute():
    """Validate, write, verify, report; return a process exit code."""
    maybe_note_gate()
    try:
        size = confirm_review(REVIEW)
    except ReviewError as trouble:
        print("review rejected: %s" % trouble, file=sys.stderr)
        return 1
    folder = choose_folder()
    target = store_review(folder, FILE_NAME, REVIEW)
    try:
        confirm_stored(target, REVIEW)
    except ReviewError as trouble:
        print("verify failed: %s" % trouble, file=sys.stderr)
        return 1
    print(report_done(target, size))
    return 0


def main():
    """Usual entry point when the file is run as a script."""
    return execute()


if __name__ == "__main__":
    sys.exit(main())

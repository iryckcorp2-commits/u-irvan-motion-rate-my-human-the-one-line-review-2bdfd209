#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — entry program.

Writes one line, the review an AI agent would leave about its human
on a rating site, to entry.txt. The line hangs on one concrete detail
(the 40-line prompt after asking for brevity), speaks from the machine's
side of the desk (deadpan compliance), and its last word pays off.
108 characters, inside the 1-200 gate.
"""
import os

LINE = "My human says 'be brief,' then sends a 40-line prompt. I complied. This review is one line. You are welcome."

def main():
    # Gate: the entry must be 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()

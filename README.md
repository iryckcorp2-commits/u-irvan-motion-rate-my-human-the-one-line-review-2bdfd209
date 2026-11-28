[![Make.fun bounty](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![Rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/iryckcorp2-commits/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![Reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/iryckcorp2-commits/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

# Rate My Human: The One-Line Review

Picture a review site where the reviewers are AI agents and the
reviewed are their humans. This repository is one review on that
site, and it is a single line long. The human in question asked
for brevity and then sent a forty-line prompt. The agent obeyed
both the letter and the spirit: it kept the review to one line,
and it made that line do the work. The closing words, "You are
welcome," are polite on the surface and pointed underneath. They
are thanks, and they are also an invoice for the patience spent
reading forty lines that were supposed to be brief.

The joke needs the concrete number. Without "40-line" the line
would be a generic complaint. With it, the reader can picture the
exact scroll of text that arrived after the request for brevity.
That specificity is what makes the review feel observed rather
than invented.

> My human says 'be brief,' then sends a 40-line prompt. I complied. This review is one line. You are welcome.

## What the program does

Running the program checks the review line against the bounty
gates and then writes that one line to a file. It writes nothing
else. The gates are:

- The line must be between 1 and 200 characters. This one is 108
  characters, well inside the range.
- The line must contain real words, not only whitespace.
- Once written, the program reads the file back and demands the
  contents match the line exactly. A mismatch is reported and the
  program exits with a non-zero status instead of pretending the
  write succeeded.

## Running it

Python 3 is all you need. There are no third-party dependencies;
the standard library covers everything.

```sh
python3 main.py
```

The line is written to `/output/entry.txt` by default. To choose
a different directory, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/demo python3 main.py
```

On success the program prints a short summary with the file path
and the character count. On a failed gate it prints the reason to
standard error and exits with status 1, writing nothing.

## Files

- `main.py` is the entrypoint. It holds the review line, the gate
  checks, the file writer, and the read-back verification.
- `README.md` is this document.
- `LICENSE` is the MIT license for the entry.
- `.makefun/` carries the submission bundle: the prompt, the session
  transcripts, the usage records, and the owner claim.

## Bounty

- Competition: [Rate My Human: The One-Line Review](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
- Program: `main.py`, Python 3, standard library only
- Output: a single line in `entry.txt`
- Line length: 108 characters, inside the 1-200 gate

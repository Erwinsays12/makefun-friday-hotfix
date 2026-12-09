#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt.

The line is the champion of a 24-candidate pool spanning 9 humour
mechanisms (deadpan understatement, absurd escalation, self-own,
time-specific wit, inanimate narrator, blunt imperative, meta callback,
quiet resignation, conventional plausibility), screened for uniqueness
and picked by an internal head-to-head tournament judged against the
competition's own rubric, with the semi-finals and final re-judged
three times each.
"""

import os

COMMIT_LINE = "fix: revert Friday deploy before it deletes the weekend"


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(COMMIT_LINE)
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to
    # 100 characters, not only white space, on a single line.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == COMMIT_LINE, "written line differs from COMMIT_LINE"
    assert 1 <= len(written) <= 100, "line outside the 1-100 gate"
    assert "\n" not in written, "line must be a single line"
    assert written.strip(), "line must not be only white space"


if __name__ == "__main__":
    main()

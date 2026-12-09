#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message — Sirius entry.

Writes one line, a real git commit subject, to /output/entry.txt.

The joke, in one idea: the Friday 5 PM hotfix is honest about itself. Search
results came back empty, the patch went out at 5 PM on a Friday, and nobody
pretends it was tested — it just has to hold until Monday. The wit comes from
the hour itself, not from a pun: Friday, 5 PM, untested, till Monday.
"""

LINE = (
    "fix(search): empty results patched Friday 5 PM, untested till Monday"
)


def check_gate(line):
    """Mirror the sealed gate: 1-100 chars, one line, not only whitespace."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() != ""
    assert line.encode("utf-8") == line.encode("utf-8")
    return len(line.encode("utf-8"))


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-100 chars, one line.
    check_gate(LINE)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))

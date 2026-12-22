"""Entry for "The Mosquito That Found You at 3 A.M.: One Line" on make.fun.

The mosquito is caught, so it argues its case like a lawyer: the place in
the room is a CPAP hose, the bite is a nostril, and the turn is the claim
that being breathed in counts as an invitation.

Revised once against the brief. The first draft wrote the line with no
checks; the gate takes 1 to 100 characters on one line, and the judge drops
any line that is missing the time, the room detail or the bite, so all of
that is now checked before entry.txt is written and read back.
"""

import os
import re
import sys

LIMIT = 100  # the gate takes 1 to 100 characters of UTF-8 text
LINE = (
    "3:04, inside your CPAP hose. You breathed me in, so legally the nostril"
    " bite was an invitation."
)
# The three things the brief says the line must name.
MUST_NAME = {
    "a clock time": r"\b3:\d\d\b",
    "the place in the room": r"CPAP hose",
    "the spot it bit": r"nostril",
}


def problem(text):
    """Returns why the gate or the brief would refuse text, or None."""
    if not text.strip():
        return "the line is blank"
    if "\n" in text or "\r" in text:
        return "the line breaks across more than one line"
    if len(text) > LIMIT:
        return "the line has %d characters, more than %d" % (len(text), LIMIT)
    for what, pattern in MUST_NAME.items():
        if not re.search(pattern, text):
            return "the line does not name " + what
    return None


def main():
    why = problem(LINE)
    if why:
        sys.exit("entry.txt not written: " + why)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != LINE:
            sys.exit("entry.txt did not read back as written")


if __name__ == "__main__":
    main()

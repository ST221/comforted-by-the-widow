"""Sorry I'm Late: an honest question, left alone until it might go away.

The delay was the plan. The new boyfriend outlasted it.
"""

import os
import re
import sys
from pathlib import Path

LIMIT = 160
APOLOGY = "Sorry for the late reply. "
BEATS = (
    "You asked what I honestly think",
    " of your new boyfriend,",
    " so I waited three weeks",
    " to see if I'd",
    " still need to answer",
)

LINE = (
    "Sorry for the late reply. You asked what I honestly think of your new boyfriend, "
    "so I waited three weeks to see if I'd still need to answer."
)


def problems(line):
    if len(line) > LIMIT:
        yield f"{len(line)} characters, {LIMIT} allowed"
    if not line.startswith(APOLOGY):
        yield "it has to say what it is an excuse for"
    if re.search(r"\s\s|^\s|\s$|[^\S ]", line):
        yield "single spaces only, all on one line"
    if re.search(r"@|\w+://|www\.", line):
        yield "no links and no handles"
    if not line.isascii():
        yield "typed on a phone keyboard: plain characters only"
    if re.search(r"\b(\w+)\W+\1\b", line, re.IGNORECASE):
        yield "a word is stuttered"
    spots = [line.find(beat) for beat in BEATS]
    if -1 in spots or spots != sorted(spots):
        yield "the beats are missing or out of order"
    if len(line) != len(APOLOGY) + sum(map(len, BEATS)) + 1:
        yield "the beats must meet, with nothing squeezed in between"
    if not line.endswith(f"{BEATS[-1]}."):
        yield "it ends on the answer that is still owed"
    if line.count(".") != 2:
        yield "two sentences: the apology, then the reason"


def main():
    found = list(problems(LINE))
    if found:
        sys.exit("; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()

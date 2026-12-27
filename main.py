"""Sorry I'm Late: a laugh in the wrong place, and the kindness it cost.

The text arrived at a funeral. The cover story worked, which is the problem.
"""

import os
import re
import sys
from pathlib import Path

LIMIT = 160
APOLOGY = "Sorry for the late reply, "
BEATS = ("laughed at your text", "funeral", "sobbing", "the widow", "since Tuesday")

LINE = (
    "Sorry for the late reply, I laughed at your text during a funeral, passed it off as "
    "sobbing, and the widow has been comforting me since Tuesday."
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
    if any(line.count(beat) > 1 for beat in BEATS):
        yield "each beat happens once"
    if not line.endswith(f"{BEATS[-1]}."):
        yield "nothing may follow the widow's patience"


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

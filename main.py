#!/usr/bin/env python3
"""Hand in one line defending a strange food pairing.

The pairing is hot sauce on vanilla ice cream. The defence argues from
temperature and flavour contrast, the way the judge brief asks: the cold
carries the heat, the sweet forgives the burn, and the spoon keeps coming
back for the argument. One tight sentence, no ingredient list, no shock
for its own sake.

The program writes exactly that sentence to ``/output/entry.txt``. It
checks the gate itself first -- UTF-8 text of 1 to 199 characters -- and
publishes through a temporary neighbouring file renamed into place, so a
reader never sees a half-written line. No network, no clock, no
randomness: the same repository always hands in the same sentence.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Cold vanilla ice cream needs hot sauce the way a plot twist needs "
    "a quiet scene: the heat wakes up the sweet, the sweet forgives the "
    "heat, and the spoon keeps going back for the argument."
)
MAX_CHARS = 199
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.txt"


def main() -> int:
    text = LINE.strip()
    if not text:
        raise ValueError("the line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"the line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    encoded = text.encode("utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_bytes(encoded)
    os.replace(tmp, TARGET)
    if TARGET.read_bytes() != encoded:
        raise ValueError("the written line does not match the checked line")
    print(f"wrote {TARGET} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""GPS one-liner entry: the funniest single line a GPS could say to a lost driver.

Writes exactly one line of GPS dialogue to /output/entry.txt.
Stdlib only, no network.

The joke: the GPS stays in its calm, helpful register while confidently
sending the driver into a lake -- and doubles down on the lake twice,
so the machine's cheerful certainty is the punchline, not a generic
"recalculating" gag.
"""

import os

LINE = (
    "In 200 metres, turn left into the lake. I checked twice \u2014 "
    "the lake is the fastest route, and I am very confident about the lake."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

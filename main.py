#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe.

Writes one line, at most 160 characters, to /output/entry.txt:
a McDonald's-style cheeseburger recipe with the classic build in
order, the authentic amounts, and the wrapped minute at the end
that steams the bun soft around the melted cheese.
"""

import os

LINE = (
    "Toast soft plain bun, 2tsp ketchup, 1tsp mustard, rehydrated "
    "diced onion, 2 pickles; sear thin 1.6oz beef patty, salt, flip, "
    "melt American cheese; wrap 1 min."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

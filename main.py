#!/usr/bin/env python3
"""One cookable line for perfect pancakes, written to /output/entry.txt.

The line carries, in cooking order: the flour-to-liquid ratio with real
amounts, both leaveners (baking powder plus soda against buttermilk's
acid), salt and sugar, egg and brown butter, a 10-minute rest, pan heat,
the bubble flip cue, one flip only, and the memorable trick -- brown the
butter and leave the batter lumpy, because overmixing is what makes
pancakes tough. Gate: UTF-8 text, 1 to 200 characters.
"""

import os
import sys

LINE = (
    "200g flour + 300ml buttermilk (2:3), 2 tsp baking powder, 1/2 tsp "
    "soda, 1 tbsp sugar, 1 tsp salt, 1 egg, 40g brown butter; rest 10 "
    "min lumpy, medium-low till bubbles pop, flip once, never press."
)
DEST = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise SystemExit(f"line is {len(LINE)} chars, outside the gate")
    folder = os.path.dirname(os.path.abspath(DEST))
    os.makedirs(folder, exist_ok=True)
    staging = os.path.join(folder, ".entry.tmp")
    with open(staging, "w", encoding="utf-8") as fh:
        fh.write(LINE)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(staging, 0o644)
    os.replace(staging, DEST)
    os.chmod(DEST, 0o644)
    print(f"entry.txt written: {len(LINE)} chars, mode 0644")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

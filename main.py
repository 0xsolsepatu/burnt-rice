#!/usr/bin/env python3
"""Write the three-step burnt-rice rescue to /output/entry.txt.

The rescue, in order: stop the scorch without stirring the burnt layer
up into the good rice, lift only the clean top layer into a wide bowl
while sacrificing a buffer layer above the crust, then fluff and vent
so steam carries the burnt smell away before a dry towel keeps the
grains separate instead of steaming them mushy.
"""

import os

ENTRY = (
    "1. Off the heat now; don't stir or scrape. Rest the pot on a wet towel to stop the scorch.\n"
    "2. Spoon top rice in shallow layers into a clean wide bowl; leave a buffer above the crust.\n"
    "3. Fluff gently, spread wide, vent 3 minutes to shed burnt smell; cover with dry towel."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

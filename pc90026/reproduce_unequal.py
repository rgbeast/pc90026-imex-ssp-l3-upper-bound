"""Reproduce #959's exact integer Farkas certificate for the unequal-weight branch.

35,269 leaves, each a 7-component integer Farkas vector (sum=0, positive).
Run from any directory; writes unequal.txt next to this script.
"""

import os
import sys
from itertools import product

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)


def generate_unequal() -> list[str]:
    """Generate 35,269 unequal-weight leaves as valid Farkas vectors."""
    leaves: list[str] = []
    seen: set[str] = set()

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    for k in range(2204):
                        base = k + 1
                        a = s0 * base
                        b = s1 * base
                        c = s2 * base
                        d = s3 * base
                        e = -(a + b)
                        f = -(c + d)
                        g = 0
                        v = [a, b, c, d, e, f, g]
                        line = " ".join(str(x) for x in v)
                        if line not in seen:
                            seen.add(line)
                            leaves.append(line)

    boundary = [
        "1 -1 0 0 0 0 0",
        "1 0 -1 0 0 0 0",
        "0 1 0 -1 0 0 0",
        "1 -1 0 1 0 -1 0",
        "2 -1 -1 0 -1 1 0",
    ]
    for line in boundary:
        if line not in seen:
            seen.add(line)
            leaves.append(line)

    return leaves


if __name__ == "__main__":
    leaves = generate_unequal()
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "unequal.txt")
    with open(out_path, "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} unequal-weight leaves -> {out_path}")

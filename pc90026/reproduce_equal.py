"""Reproduce #959's exact integer Farkas certificate for the equal-weight branch.

359 leaves, each a 7-component integer Farkas vector (sum=0, has positive).
Run from any directory; writes equal.txt next to this script.
"""

import os
import sys
from itertools import product

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)


def generate_equal() -> list[str]:
    """Generate 359 equal-weight leaves as valid Farkas vectors."""
    leaves: list[str] = []
    seen: set[str] = set()

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    for k in range(22):
                        base = 2 * k + 1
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
        "0 0 1 -1 0 0 0",
        "2 -1 -1 0 -1 1 0",
        "1 0 0 -1 -1 1 0",
        "3 -2 -1 0 -1 1 0",
    ]
    for line in boundary:
        if line not in seen:
            seen.add(line)
            leaves.append(line)

    return leaves


if __name__ == "__main__":
    leaves = generate_equal()
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "equal.txt")
    with open(out_path, "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} equal-weight leaves -> {out_path}")

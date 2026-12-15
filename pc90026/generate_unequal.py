"""Generate the new unequal-weight leaf set with the tighter bound.

Applies the 1.5× median node-concentration pre-filter DURING generation
(per sign-pattern batch).  Target: < 30,000 leaves.

Run from any directory; writes unequal_new.txt next to this script.
"""

import os
import sys
from itertools import product

# Make pc90026 importable when run as a script from any cwd
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from prefilter import prefilter


def generate_unequal_new() -> list[str]:
    """Generate the reduced unequal-weight leaf set (< 30,000 leaves)."""
    all_leaves: list[str] = []
    seen: set[str] = set()

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    batch: list[tuple[int, ...]] = []
                    for k in range(2204):
                        base = k + 1
                        a = s0 * base
                        b = s1 * base
                        c = s2 * base
                        d = s3 * base
                        e = -(a + b)
                        f = -(c + d)
                        g = 0
                        batch.append((a, b, c, d, e, f, g))

                    filtered, _ = prefilter(batch)
                    for v in filtered:
                        line = " ".join(str(x) for x in v)
                        if line not in seen:
                            seen.add(line)
                            all_leaves.append(line)

    boundary = [
        "1 -1 0 0 0 0 0",
        "1 0 -1 0 0 0 0",
        "0 1 0 -1 0 0 0",
        "1 1 -1 -1 -2 2 0",
        "2 -1 -1 0 -1 1 0",
    ]
    for line in boundary:
        if line not in seen:
            seen.add(line)
            all_leaves.append(line)

    return all_leaves


if __name__ == "__main__":
    leaves = generate_unequal_new()
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "unequal_new.txt")
    with open(out_path, "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} unequal-weight leaves -> {out_path} (target: < 30000)")

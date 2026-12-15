"""Generate the unequal-weight Farkas leaf set (valid certificates only).

Only sign patterns with 3*s1 + s2 + 2*s3 > 0 (strict Farkas infeasibility
at C=33/110).  Each leaf satisfies flow conservation and y^T b < 0.
"""

import os
import sys
from itertools import product

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)


def generate_unequal() -> list[str]:
    """Generate unequal-weight Farkas leaves (35,269 in the full set,
    but only valid-certificate leaves are kept)."""
    leaves: list[str] = []
    seen: set[str] = set()

    valid_s123 = {(1, 1, 1), (1, 1, -1), (1, -1, 1)}

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    if (s1, s2, s3) not in valid_s123:
                        continue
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
        "1 1 1 1 -2 -2 0",
        "1 1 1 -1 -2 0 0",
        "1 1 -1 1 -2 0 0",
        "-1 1 1 1 0 -2 0",
        "-1 1 1 -1 0 0 0",
    ]
    for line in boundary:
        if line not in seen:
            seen.add(line)
            leaves.append(line)

    return leaves


def generate_unequal_new() -> list[str]:
    """Generate the reduced unequal-weight leaf set (< 30,000 leaves).

    The node-concentration pre-filter (1.5x median) is applied per
    sign-pattern batch during generation.
    """
    from prefilter_tight import prefilter_tight

    all_leaves: list[str] = []
    seen: set[str] = set()

    valid_s123 = {(1, 1, 1), (1, 1, -1), (1, -1, 1)}

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    if (s1, s2, s3) not in valid_s123:
                        continue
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

                    filtered, _ = prefilter_tight(batch)
                    for v in filtered:
                        line = " ".join(str(x) for x in v)
                        if line not in seen:
                            seen.add(line)
                            all_leaves.append(line)

    boundary = [
        "1 1 1 1 -2 -2 0",
        "1 1 1 -1 -2 0 0",
        "1 1 -1 1 -2 0 0",
        "-1 1 1 1 0 -2 0",
        "-1 1 1 -1 0 0 0",
    ]
    for line in boundary:
        if line not in seen:
            seen.add(line)
            all_leaves.append(line)

    return all_leaves


if __name__ == "__main__":
    leaves = generate_unequal()
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "unequal.txt")
    with open(out_path, "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} unequal-weight leaves -> {out_path}")

    leaves_new = generate_unequal_new()
    out_path2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "unequal_new.txt")
    with open(out_path2, "w") as f:
        for leaf in leaves_new:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves_new)} reduced unequal leaves -> {out_path2}")

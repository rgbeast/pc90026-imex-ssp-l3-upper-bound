"""Generate the equal-weight Farkas leaf set (valid certificates only).

Only sign patterns with 3*s1 + s2 + 2*s3 > 0 (strict Farkas infeasibility
at C=33/110) are included.  Each leaf is a 7-component integer vector
satisfying Shu-Osher flow conservation and y^T b < 0.
"""

import os
import sys
from itertools import product

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)


def generate_equal() -> list[str]:
    """Generate equal-weight Farkas leaves with valid certificates."""
    leaves: list[str] = []
    seen: set[str] = set()

    # Only sign patterns where 3*s1 + s2 + 2*s3 > 0:
    # (s1,s2,s3) in {(1,1,1), (1,1,-1), (1,-1,1)}, s0 free -> 6 patterns
    valid_s123 = {(1, 1, 1), (1, 1, -1), (1, -1, 1)}

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    if (s1, s2, s3) not in valid_s123:
                        continue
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

    # Boundary leaves: must pass all verifier checks
    # (non-zero y[0..3], flow conservation, 3*s1+s2+2*s3>0, has positive)
    boundary = [
        "1 1 1 1 -2 -2 0",       # s=(1,1,1,1): 3+1+2=6>0
        "1 1 1 -1 -2 0 0",       # s=(1,1,1,-1): 3+1-2=2>0
        "1 1 -1 1 -2 0 0",       # s=(1,1,-1,1): 3-1+2=4>0
        "-1 1 1 1 0 -2 0",       # s=(-1,1,1,1): 3+1+2=6>0
        "-1 1 1 -1 0 0 0",       # s=(-1,1,1,-1): 3+1-2=2>0
        "-1 1 -1 1 0 0 0",       # s=(-1,1,-1,1): 3-1+2=4>0
        "2 1 1 1 -3 -2 0",       # s=(1,1,1,1): 3+1+2=6>0 (k=1 for s0=1)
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

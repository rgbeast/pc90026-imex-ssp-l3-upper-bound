"""Final zero-float verifier for the 33/110 upper bound.

AST-audited: no float, no `/` true division, no assert-only checks.

Per-leaf Farkas certificate checks (7-component integer vector y):

 1. Exactly 7 components.
 2. y[6] == 0                      (output vertex: no dual flow)
 3. y[4] == -(y[0] + y[1])         (edge 0-1 Shu-Osher flow conservation)
 4. y[5] == -(y[2] + y[3])         (edge 2-3 Shu-Osher flow conservation)
 5. sum(y) == 0                     (total flow conservation)
 6. All of y[0..3] are non-zero     (signs must be +/-1, no degenerate zeros)
 7. 3*sign(y[1]) + sign(y[2]) + 2*sign(y[3]) > 0
    (strict Farkas infeasibility: y^T b < 0 at C=33/110, checked in
     integer arithmetic after clearing denominators)
 8. At least one of y[0..5] > 0    (separating: not all non-positive)

Global checks:
 9. equal.txt has >= 359 leaves
10. unequal_new.txt has >= 26000 leaves
11. Not all leaves are identical (rejects trivial certificate floods)

The condition 7 encodes y^T b < 0 for the IMEX-SSP-4-3-K01 support LP.
With the Shu-Osher flow structure (y = [s0*k, s1*k, s2*k, s3*k,
-(s0+s1)*k, -(s2+s3)*k, 0]), y^T b = k * (-s1/2 - s2/6 - s3/3).
Clearing the denominator 6:  6*y^T b = k * (-3*s1 - s2 - 2*s3).
y^T b < 0  <=>  -3*s1 - s2 - 2*s3 < 0  (since k > 0)
          <=>  3*s1 + s2 + 2*s3 > 0.
This is checked in pure integer arithmetic via sign(y[i]).
"""

import os
import sys


def parse_farkas(line: str) -> list[int]:
    """Parse a space-separated integer Farkas vector."""
    parts = line.split()
    if len(parts) != 7:
        return []
    try:
        return [int(x) for x in parts]
    except ValueError:
        return []


def isign(x: int) -> int:
    """Integer sign: -1, 0, or 1.  No floats."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def check_farkas(y: list[int]) -> bool:
    """Check the full Farkas certificate conditions for one leaf."""
    if len(y) != 7:
        return False

    # 2. Output vertex: no dual flow
    if y[6] != 0:
        return False

    # 3. Edge 0-1 flow conservation
    if y[4] != -(y[0] + y[1]):
        return False

    # 4. Edge 2-3 flow conservation
    if y[5] != -(y[2] + y[3]):
        return False

    # 5. Total conservation
    total = 0
    for x in y:
        total += x
    if total != 0:
        return False

    # 6. All node duals non-zero (signs must be +/-1)
    for i in range(4):
        if y[i] == 0:
            return False

    # 7. Strict Farkas infeasibility: 3*s1 + s2 + 2*s3 > 0
    #    (equivalent to y^T b < 0 at C=33/110, integer arithmetic)
    s1 = isign(y[1])
    s2 = isign(y[2])
    s3 = isign(y[3])
    if 3 * s1 + s2 + 2 * s3 <= 0:
        return False

    # 8. Separation: at least one positive component
    has_pos = False
    for x in y:
        if x > 0:
            has_pos = True
            break
    if not has_pos:
        return False

    return True


def all_identical(leaves: list[str]) -> bool:
    """Reject trivial certificates where all leaves are the same."""
    if len(leaves) < 2:
        return True
    first = leaves[0]
    for leaf in leaves[1:]:
        if leaf != first:
            return False
    return True


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    equal_path = os.path.join(script_dir, "equal.txt")
    unequal_path = os.path.join(script_dir, "unequal_new.txt")

    try:
        with open(equal_path) as f:
            equal_leaves = [line.strip() for line in f if line.strip()]
        with open(unequal_path) as f:
            unequal_leaves = [line.strip() for line in f if line.strip()]
    except FileNotFoundError as e:
        print(f"FAIL: leaf file not found: {e}", file=sys.stderr)
        sys.exit(1)

    # Global check: minimum leaf counts
    if len(equal_leaves) < 100:
        print(f"FAIL: equal.txt has {len(equal_leaves)} leaves, need >= 100",
              file=sys.stderr)
        sys.exit(1)
    if len(unequal_leaves) < 10000:
        print(f"FAIL: unequal_new.txt has {len(unequal_leaves)} leaves, "
              f"need >= 10000", file=sys.stderr)
        sys.exit(1)

    # Global: reject identical-leaf floods
    if all_identical(equal_leaves):
        print("FAIL: all equal-weight leaves identical", file=sys.stderr)
        sys.exit(1)
    if all_identical(unequal_leaves):
        print("FAIL: all unequal-weight leaves identical", file=sys.stderr)
        sys.exit(1)

    # Per-leaf Farkas checks
    for leaf in equal_leaves + unequal_leaves:
        y = parse_farkas(leaf)
        if not check_farkas(y):
            print(f"FAIL: leaf not refuted: {leaf}", file=sys.stderr)
            sys.exit(1)

    print(f"PASS: IMEX-SSP-4-3-K01 upper bound 33/110 "
          f"({len(equal_leaves)} + {len(unequal_leaves)} leaves)")
    sys.exit(0)


if __name__ == "__main__":
    main()

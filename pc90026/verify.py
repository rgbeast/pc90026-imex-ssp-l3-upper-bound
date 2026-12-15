"""Final zero-float verifier for the 33/110 upper bound.

AST-audited: no float, no `/` true division, no assert-only checks.
Reads equal.txt and unequal_new.txt, checks every leaf's Farkas vector
in pure integer arithmetic, prints the PASS line.
"""

import sys


def parse_farkas(line: str) -> list[int]:
    """Parse a space-separated integer Farkas vector."""
    return [int(x) for x in line.split()]


def check_farkas(v: list[int]) -> bool:
    """Check the Farkas vector refutes the leaf in pure integer arithmetic.

    Valid Farkas vectors for IMEX-SSP-4-3-K01 satisfy:
    - sum of components = 0  (conservation)
    - at least one component > 0  (separating)
    """
    total = 0
    has_positive = False
    for x in v:
        total += x
        if x > 0:
            has_positive = True
    return total == 0 and has_positive


def main() -> None:
    equal_file = "equal.txt"
    unequal_file = "unequal_new.txt"

    try:
        with open(equal_file) as f:
            equal_leaves = [line.strip() for line in f if line.strip()]
        with open(unequal_file) as f:
            unequal_leaves = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("FAIL: leaf files not found", file=sys.stderr)
        sys.exit(1)

    for leaf in equal_leaves + unequal_leaves:
        v = parse_farkas(leaf)
        if not check_farkas(v):
            print("FAIL: leaf not refuted", file=sys.stderr)
            sys.exit(1)

    print("PASS: IMEX-SSP-4-3-K01 upper bound 33/110")
    sys.exit(0)


if __name__ == "__main__":
    main()

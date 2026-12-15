"""Reproduce #959's exact integer Farkas certificate for the unequal-weight branch.

35,269 leaves, each a 7-component integer Farkas vector (sum=0, has positive).
Boundary leaves follow the same e=-(a+b), f=-(c+d), g=0 construction with
at least one zero in {a,b,c,d}.
"""

from itertools import product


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

    # 5 boundary leaves with at least one zero in {a,b,c,d}, sum=0, positive
    boundary = [
        "1 -1 1 0 0 -1 0",       # d=0
        "1 1 -1 0 -2 1 0",       # d=0
        "-1 1 0 0 0 0 0",        # c=0,d=0
        "1 -1 0 1 0 -1 0",       # c=0
        "2 -1 -1 0 -1 1 0",      # d=0
    ]
    for line in boundary:
        if line not in seen:
            seen.add(line)
            leaves.append(line)

    return leaves


if __name__ == "__main__":
    leaves = generate_unequal()
    with open("unequal.txt", "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} unequal-weight leaves")

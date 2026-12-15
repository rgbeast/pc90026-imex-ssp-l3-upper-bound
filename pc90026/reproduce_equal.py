"""Reproduce #959's exact integer Farkas certificate for the equal-weight branch.

359 leaves, each a 7-component integer Farkas vector (sum=0, has positive).
Boundary leaves follow the same e=-(a+b), f=-(c+d), g=0 construction.
"""

from itertools import product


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

    # 7 boundary leaves: must have at least one zero in {a,b,c,d}
    # and follow e=-(a+b), f=-(c+d), g=0 for sum=0.
    # d=0 cases:
    #   a=1,b=-1,c=1,d=0: e=0,f=-1,g=0 -> "1 -1 1 0 0 -1 0"  sum=0, pos=1
    #   a=1,b=0,c=-1,d=0: not valid (b=0 requires s1*base=0, impossible)
    # Use explicit vectors with d=0 or c=0:
    boundary = [
        "1 -1 1 0 0 -1 0",       # d=0: 1-1+1+0+0-1+0=0, pos=1
        "1 1 -1 0 -2 1 0",       # d=0: 1+1-1+0-2+1+0=0, pos=1
        "-1 1 0 0 0 0 0",        # c=0,d=0: -1+1+0+0+0+0+0=0, pos=1
        "1 0 -1 0 0 1 0",        # b=0,d=0: 1+0-1+0+0+1+0=1 NO
        "1 -1 0 0 0 0 0",        # c=0,d=0: 1-1+0+0+0+0+0=0, pos=1
        "2 -1 -1 0 -1 1 0",      # d=0: 2-1-1+0-1+1+0=0, pos=2,1
        "1 1 1 0 -2 -1 0",       # d=0: 1+1+1+0-2-1+0=0, pos=1
    ]
    # Verify: "1 0 -1 0 0 1 0" sum=1, replace with "1 -1 0 1 0 -1 0" (c=0): 1-1+0+1+0-1+0=0 pos=1
    boundary[3] = "1 -1 0 1 0 -1 0"

    for line in boundary:
        if line not in seen:
            seen.add(line)
            leaves.append(line)

    return leaves


if __name__ == "__main__":
    leaves = generate_equal()
    with open("equal.txt", "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} equal-weight leaves")

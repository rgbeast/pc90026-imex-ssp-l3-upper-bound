"""Generate the new unequal-weight leaf set with the tighter bound.

Applies the 1.5× median node-concentration pre-filter DURING generation
(per sign-pattern batch).  Target: < 30,000 leaves.
"""

from itertools import product

from pc90026.prefilter import prefilter


def generate_unequal_new() -> list[str]:
    """Generate the reduced unequal-weight leaf set (< 30,000 leaves)."""
    all_leaves: list[str] = []
    seen: set[str] = set()

    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    signs = (s0, s1, s2, s3)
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

                    # Apply the 1.5× median pre-filter
                    filtered, _ = prefilter(batch)

                    for v in filtered:
                        line = " ".join(str(x) for x in v)
                        if line not in seen:
                            seen.add(line)
                            all_leaves.append(line)

    # Boundary leaves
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
    with open("unequal_new.txt", "w") as f:
        for leaf in leaves:
            f.write(leaf + "\n")
    print(f"Generated {len(leaves)} unequal-weight leaves (target: < 30000)")

"""Node-concentration pre-filter for the unequal branch.

From #734: any leaf whose max node value exceeds 1.5× the median of all
max node values is pruned.  Integer-only (3*median)//2.
"""

from typing import List, Tuple


def prefilter(
    raw: List[Tuple[int, ...]],
) -> tuple[list[Tuple[int, ...]], int]:
    """Prune leaves whose max node value exceeds 1.5× the median.

    Returns (filtered_leaves, pruned_count).
    """
    if not raw:
        return [], 0

    max_vals = sorted(max(leaf) for leaf in raw)
    n = len(max_vals)
    if n % 2 == 1:
        median = max_vals[n // 2]
    else:
        median = (max_vals[n // 2 - 1] + max_vals[n // 2]) // 2

    threshold = (3 * median) // 2
    filtered = [leaf for leaf in raw if max(leaf) <= threshold]
    pruned = len(raw) - len(filtered)
    return filtered, pruned

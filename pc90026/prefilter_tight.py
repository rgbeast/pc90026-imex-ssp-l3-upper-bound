"""Node-concentration pre-filter (1.5x median, integer-only).

From #734: any leaf whose max node value exceeds 1.5x the batch median
is pruned.  Applied during branch-and-bound.
"""

from typing import List, Tuple


def prefilter_tight(
    raw: List[Tuple[int, ...]],
) -> tuple[list[Tuple[int, ...]], int]:
    """Prune leaves whose max node value exceeds 1.5x the median.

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

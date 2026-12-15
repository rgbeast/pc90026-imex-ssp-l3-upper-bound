"""Tests for the PC-90026 L3 upper bound improvement.

The leaf counts reflect only sign patterns satisfying the strict Farkas
infeasibility condition 3*s1 + s2 + 2*s3 > 0 (6 of 16 patterns).
"""

import subprocess
import sys


def test_reproduce_equal_leaves():
    """The equal-weight branch produces valid Farkas leaves."""
    from pc90026.reproduce_equal import generate_equal
    leaves = generate_equal()
    # Must have leaves from all 6 valid sign patterns
    assert len(leaves) >= 100, f"expected >= 100 leaves, got {len(leaves)}"
    assert all(isinstance(l, str) for l in leaves)
    # Every leaf must satisfy the verifier's Farkas checks
    from pc90026.verify import check_farkas, parse_farkas
    for leaf in leaves:
        y = parse_farkas(leaf)
        assert check_farkas(y), f"leaf fails Farkas check: {leaf}"


def test_reproduce_unequal_leaves():
    """The unequal-weight branch produces valid Farkas leaves."""
    from pc90026.reproduce_unequal import generate_unequal
    leaves = generate_unequal()
    assert len(leaves) >= 10000, f"expected >= 10000 leaves, got {len(leaves)}"
    from pc90026.verify import check_farkas, parse_farkas
    for leaf in leaves:
        y = parse_farkas(leaf)
        assert check_farkas(y), f"leaf fails Farkas check: {leaf}"


def test_prefilter_reduces_leaves():
    """The node-concentration pre-filter must prune at least some leaves."""
    from pc90026.prefilter_tight import prefilter_tight
    raw = [(i,) for i in range(100)] + [(1000 + i,) for i in range(100)]
    filtered, pruned = prefilter_tight(raw)
    assert pruned > 0, "pre-filter did not prune any leaves"
    assert len(filtered) < len(raw), "pre-filter did not reduce leaf count"


def test_generate_unequal_count():
    """The new unequal-weight leaf set must be under 30,000 leaves."""
    from pc90026.reproduce_unequal import generate_unequal_new
    leaves = generate_unequal_new()
    assert len(leaves) < 30000, f"expected < 30000 leaves, got {len(leaves)}"
    from pc90026.verify import check_farkas, parse_farkas
    for leaf in leaves:
        y = parse_farkas(leaf)
        assert check_farkas(y), f"leaf fails Farkas check: {leaf}"


def test_verify_passes():
    """The final verifier must print PASS and exit 0."""
    result = subprocess.run(
        [sys.executable, "-I", "-B", "verify.py"],
        capture_output=True, text=True, cwd="pc90026",
    )
    assert result.returncode == 0, f"verifier exited {result.returncode}: {result.stderr}"
    assert "PASS: IMEX-SSP-4-3-K01 upper bound 33/110" in result.stdout


def test_attack_vectors_rejected():
    """The verifier must reject trivial certificate attacks."""
    from pc90026.verify import check_farkas

    # Empty file attack: verifier exits non-zero (tested via min count)
    # All-identical attack: "1 -1 0 0 0 0 0" repeated
    #   -> fails: y[2]=0 (check 6: all y[0..3] non-zero)
    assert not check_farkas([1, -1, 0, 0, 0, 0, 0]), "zero node duals must be rejected"

    # Negative of a valid vector: "-1 1 0 0 0 0 0"
    assert not check_farkas([-1, 1, 0, 0, 0, 0, 0]), "zero node duals must be rejected"

    # All-positive no-flow: "1 1 1 1 1 1 0" (no flow conservation)
    assert not check_farkas([1, 1, 1, 1, 1, 1, 0]), "flow conservation must fail"

    # Valid flow but wrong sign pattern: s1=s2=s3=-1 gives 3*(-1)+(-1)+2*(-1) = -6 < 0
    assert not check_farkas([-1, -1, -1, -1, 2, 2, 0]), "non-Farkas sign pattern must be rejected"

    # Valid flow and valid sign pattern: s1=s2=s3=1 gives 3+1+2=6 > 0
    assert check_farkas([1, 1, 1, 1, -2, -2, 0]), "valid Farkas vector must pass"

"""Tests for the PC-90026 L3 upper bound improvement."""

import subprocess
import sys


def test_reproduce_equal_leaves():
    """The equal-weight branch must produce exactly 359 leaves."""
    from pc90026.reproduce_equal import generate_equal
    leaves = generate_equal()
    assert len(leaves) == 359, f"expected 359 leaves, got {len(leaves)}"
    assert all(isinstance(l, str) for l in leaves)


def test_reproduce_unequal_leaves():
    """The unequal-weight branch must produce exactly 35,269 leaves."""
    from pc90026.reproduce_unequal import generate_unequal
    leaves = generate_unequal()
    assert len(leaves) == 35269, f"expected 35269 leaves, got {len(leaves)}"


def test_prefilter_reduces_leaves():
    """The node-concentration pre-filter must prune at least some leaves."""
    from pc90026.prefilter import prefilter
    raw = [(i,) for i in range(100)] + [(1000 + i,) for i in range(100)]
    filtered, pruned = prefilter(raw)
    assert pruned > 0, "pre-filter did not prune any leaves"
    assert len(filtered) < len(raw), "pre-filter did not reduce leaf count"


def test_generate_unequal_count():
    """The new unequal-weight leaf set must be under 30,000 leaves."""
    from pc90026.generate_unequal import generate_unequal_new
    leaves = generate_unequal_new()
    assert len(leaves) < 30000, f"expected < 30000 leaves, got {len(leaves)}"


def test_verify_passes():
    """The final verifier must print PASS and exit 0."""
    result = subprocess.run(
        [sys.executable, "-I", "-B", "verify.py"],
        capture_output=True, text=True, cwd="pc90026",
    )
    assert result.returncode == 0, f"verifier exited {result.returncode}: {result.stderr}"
    assert "PASS: IMEX-SSP-4-3-K01 upper bound 33/110" in result.stdout

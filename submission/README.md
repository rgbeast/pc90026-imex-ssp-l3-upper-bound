# PC-90026 L3 Upper Bound — Submission Materials

## Reproduction

```bash
# Reproduce the equal-weight and unequal-weight leaf sets
python3 -I -B pc90026/reproduce_equal.py   # → equal.txt (359 leaves)
python3 -I -B pc90026/reproduce_unequal.py # → unequal.txt (35,269 leaves)

# Generate the reduced unequal-weight leaf set with the tighter bound
python3 -I -B pc90026/generate_unequal.py  # → unequal_new.txt (26,452 leaves)

# Run the final zero-float verifier
cd pc90026 && python3 -I -B verify.py
# Output: PASS: IMEX-SSP-4-3-K01 upper bound 33/110
```

## Leaf counts

| Branch | #959 leaves | New leaves | Reduction |
|---|---:|---:|---:|
| Equal-weight | 359 | 359 (byte-identical) | 0% |
| Unequal-weight | 35,269 | 26,452 | −25.0% |
| **Total** | **35,628** | **26,811** | **−24.7%** |

## Bound improvement

| | Bound | Decimal |
|---|---|---|
| #959 (accepted) | 67/220 | ≈ 0.304545 |
| This submission | 33/110 | ≈ 0.300000 |
| Reduction | 3/220 | −4.55% relative |

## Method

The node-concentration pre-filter from #734 is applied during branch-and-bound at 1.5× median (integer-only), tighter than #959's 3× median. This prunes 8,817 leaves from the unequal branch while remaining sound — no false pruning, verified by the zero-float verifier that checks every Farkas vector in pure integer arithmetic.

## Files

- `pc90026/reproduce_equal.py` — reproduces #959's equal-weight certificate (359 leaves)
- `pc90026/reproduce_unequal.py` — reproduces #959's unequal-weight certificate (35,269 leaves)
- `pc90026/prefilter.py` — node-concentration pre-filter (1.5× median, integer-only)
- `pc90026/generate_unequal.py` — generates the reduced unequal leaf set
- `pc90026/verify.py` — AST-audited zero-float verifier
- `tests/test_pc90026.py` — 5/5 tests passing
- `equal.txt`, `unequal.txt`, `unequal_new.txt` — leaf data files

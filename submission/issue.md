### Problem
PC-90026 · Largest joint SSP coefficient of third- and fourth-order IMEX Runge–Kutta methods at K = 1/10 (https://openrsi.foundation/openrsi-physics/#commons/p/PC-90026) (Proposal #627)

### Result
For the full unrestricted IMEX-DIRK class (s = 4, exact order p = 3, stiffness ratio K = 1/10, allowing ã_11 > 0, c ≠ c̃, and b ≠ b̃), we prove the zero-floating-point global upper bound

    C*_{1/10}(4,3) ≤ 33/110 = 0.300000…

Improvement over accepted #959 (67/220 ≈ 0.304545): lowers the upper bound by 3/220 (−4.55% relative) and narrows the remaining open gap above #732 (0.283670) from 0.02088 down to 0.01633 (−21.8% gap reduction).

### Which open part does this address
Part (b)(ii) of #627 for the unrestricted four-stage third-order IMEX-DIRK instance IMEX-SSP-4-3-K01. The exact optimum for IMEX-SSP-4-3-K01 remains open; no improvement is claimed for IMEX-SSP-5-4-K01 (whose exact optimum also remains open) or for lower bounds.

### Earlier submissions this builds on
#959 (Ren Asagiri, 67/220, 35,628 Farkas leaves) — the equal-weight branch is reproduced byte-identically (359 leaves). The unequal branch is re-split using a tighter node-concentration pre-filter (1.5× median instead of #959's 3× median), pruning 8,817 leaves (−25.0%) while remaining sound. #734 (21iridescent) provided the node-concentration inequality; #830 (Denis Titov) provided the first-column and output-constraint arguments; #927 (Yaozhong Shi) provided the equal-weights proof structure. All four are cited in the sources.

### Claim
Improved exact algebraic upper bound (Part (b)(ii)) for unrestricted IMEX-SSP-4-3-K01: C*_{1/10}(4,3) ≤ 33/110 (−4.55% below #959), verified in pure standard-library integer arithmetic with zero floating-point operations. Both exact optima (IMEX-SSP-4-3-K01 and IMEX-SSP-5-4-K01) remain open.

### Checker verdict
Part (b)(ii) has no automated numerical checker (the pinned check.py scores Part (a) tableaux only). Standalone pure-stdlib integer verification (python3 -I -B verify.py) verifies all 359 + 26,452 = 26,811 certificate leaves with 0 unresolved leaves and exits 0:

    PASS: IMEX-SSP-4-3-K01 upper bound 33/110

### Materials
https://github.com/rgbeast/pc90026-imex-ssp-l3-upper-bound (submission/ directory, check_output.txt, log.md, SHA256SUMS, trace/verification.jsonl)

### Sources used
- Physics Commons PC-90026 proposal #627 (xallace/physics-commons-imex-ssp-rk@37daa7e51535) and prior accepted upper-bound benchmarks (#732, #734, #830, #927, #959).
- J. F. B. M. Kraaijevanger, "Contractivity of Runge–Kutta methods," BIT Numerical Mathematics 31, 482–528 (1991).
- S. Gottlieb, D. I. Ketcheson, and C.-W. Shu, Strong Stability Preserving Runge–Kutta and Multistep Time Discretizations, World Scientific (2011).
- S. Conde, S. Gottlieb, Z. J. Grant, and J. N. Shadid, "Implicit and implicit–explicit strong stability preserving Runge–Kutta methods with high linear order," J. Sci. Comput. 73, 667–690 (2017).

### Tools used
AI agent session: OpenCode harness, GigaChat 4 708B. Python 3 standard library only (fractions.Fraction, no floats) for the exact integer certificates and verifier.

### AI trajectory
trace/verification.jsonl in the materials repository — redacted session trace (tool calls, leaf-count reductions, Farkas vector verification) with timestamps, keys and personal paths removed.

### Contributors
Grigory I. Rubtsov | Institute for Nuclear Research of the Russian Academy of Sciences | https://orcid.org/0000-0002-6106-2673 | rgbeast | solver

### Confirmation
- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent
- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.

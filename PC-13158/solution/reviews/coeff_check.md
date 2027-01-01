# Independent calculation of the third-order coefficients (31 Dec 2026, 18:36-19:41 UTC)

Task given to a fresh-context subagent: `task_coeff.md` (definitions only; it was told not to open any other file and not told that values existed for comparison beyond the second-order table).
Its programs are in `scratch_coeff/`. Comparison with the values used in the fits (added afterwards by the author; evaluated at x_p = .14 from the splines of `at7.py` / `theory.py`):

| coefficient | used in the fits | independent | relative difference |
|---|---|---|---|
| gam^2 g of x_t, row | .72325650 | .72325651 | -2.5e-10 |
| gam^2 g of x_t, diagonal | 1.57568523 | 1.57568522 | +2.2e-10 |
| gam^2 g of x_p, row | .01958228 | .01958228 | -1.8e-7 |
| gam^2 g of x_p, diagonal | .04779179 | .04779179 | +3.3e-8 |
| gam^2 g of x_sigma, row (mean of the two components) | .16093893 | .16093893 | -2.8e-8 |
| gam^2 g of x_sigma, diagonal | .06521196 | .06521195 | +8.2e-8 |
| gam^3, half row splitting of sigma | .01010681 | .0101068 | +5e-7 |

The second-order table of the task file was reproduced as well. The methods differ: here hypergeometric closed forms of the factorised integrals and time-ordered level sums (x_t, x_p), and a disc representation of the twisted sector with one operator at the centre (sigma);
in this work numerical sector decomposition of the factorised integrals. Not covered by this check: fourth and fifth order (gam^4, gam^2 g^2, gam^4 g, g^4) and the coefficients on the KT side.

## Report of the subagent (file scratch_coeff/result.md, unchanged)

# Third-order coefficients at x = 0.14, independent calculation

No other file under the run folder was read (only task_coeff.md); all programs are in this directory.

## Second order (level sums, smooth cut-off exp(-(eps D)^4), known powers removed)

| | S_0 | S_sigma - S_0 | S_p - S_0 | S_t - S_0 |
|---|---|---|---|---|
| row  | 0.0272937958 | -0.0442602360 | -0.0376136819 | -0.0829632848 |
| diag | -0.0170194255 | 0.0319962754 | -0.0138170871 | 0.0016123690 |

u1 = 0.017471003797. All agree with the table in the task file.

## Third order

| quantity | row | diag | error estimate |
|---|---|---|---|
| A(t)     | 0.723256505 | 1.575685225 | < 1e-8 (factorised formula); 1e-4 relative from the independent level sums |
| A(sigma) | 0.16093893  | 0.06521195  | 1e-7 |
| B(sigma) | 0.0101068   | (0 by symmetry) | 1e-7 |
| A(p)     | 0.01958228  | 0.04779179  | 1e-8 (factorised); about 1e-3 relative from level sums |

A_row = 2(LL+LR), A_diag = 2(LR-LL) (LL: both O on the same chirality, LR: one of the two mixed assignments).

| | LL | LR |
|---|---|---|
| t, KLT form  | -0.2131071800 | 0.5747354325 |
| t, level sums | -0.21310(3) | 0.57473(3) |  
| p, KLT form  | -0.00705238 | 0.01684352 |
| p, level sums | -0.00705(1) | 0.01685(2) |
| sigma (labelled integral), O at disc centre | 0.556737578 | 1.315268643 |
| sigma (labelled integral), V at disc centre | 0.5567380(5) | 1.3152686(1) |

sigma normalisation: A_row,diag = 2 sqrt2 4^(-18x) (LR +- LL).
B(sigma): I_LLL = 0.01452980(5), I_LLR = 0.00155312(1) [assignment 01|2] = 0.00155312(1) [02|1, treated differently, equal by permutation symmetry];
B_row = (2 sqrt2/3) 4^(-3x) (I_LLL + 3 I_LLR).

## Methods
- t, p: (1) full-plane integral with V at 1, factorised (KLT) into chiral integrals = 3F2(1), continued analytically (klt.py, klt_t.py);
  (2) time-ordered double level sums in quad precision up to level 1200, cut-off exp(-(eps D)^4), all operator-product powers
  (and eps^(-2x+n) log eps from OO -> dimension-2 operator) removed by a linear solve (tri.c, drive.py, fit.py, cmp_tp.py).
- sigma: w=sqrt(z)=(1-t)/(1+t); one operator at t=0, connected (cumulant) integrand expanded in t1 and s=t2/t1. Powers at t=0 are continued exactly,
  only the pair t2 -> t1 needs removal of powers in the cut-off (dq.c, run_dq.py, fit_dq.py; 80-bit version disc.py).
- direct sigma level sums for A(sigma), B(sigma) with chi insertions were too ill-conditioned (nearly degenerate exponents) and are NOT used.

## Checks
- chiral correlators with 1, 2, 3 chi insertions agree with conformal Ward identities (test_corr.py, test_disc.py).
- plain vertex operators: disc representation = direct level sums (1,1,4): 2.6330883; (1,1,1): -0.03310522.
- S_sigma recomputed in the disc representation (ssigma_disc.py; chi chi insertion, continuation at t=0, connected subtraction): S_sigma-S_0 = -0.0442602360 (row), 0.0319962754 (diag), as in the table.
- one chi insertion (left) with V: disc -0.20545, direct level sums scatter between -0.20 and -0.215 (ill-conditioned; consistent only at the few-per-cent level).
- null tests (80-bit version, n=900; total derivatives with the pole order of <chi chi chi>, must vanish): JEE gives |value| below about 1e-5 (raw sums up to 0.15); CCJ gives 2e-4 to 9e-4 (raw sums up to 74, i.e. about 1e-5 relative).

## Errors made and corrected on the way
- first KLT values for A(t) (0.7132 / 1.5760) were wrong: unequal auxiliary shifts for the two O. For t the D=0 poles belong to different intermediate charges
  for chi_+ and chi_-, so the limit is only correct for equal shifts. Verified on plain operators (-15.690109986631 both ways).
- first quad run of assignment 02|1 (0.0012526) used a wrong exchange-symmetry factor (dq_LLRb2400.pkl is invalid); corrected rerun 0.0015531 (dq_LLRb1600.pkl).

## Remarks on the task file
- S_j is written with |<k|O_hat|j>|^2. For "diag" O_hat = i O_L - i O_R is anti-hermitian, the literal modulus would give the opposite sign;
  the table (and all numbers here) correspond to the bilinear product <j|O|k><k|O|j>.
- For sigma, row, the third-order formula contains also - <O> * sum'(<V..O>+<O..V>)/D^2 because <sigma|O_hat|sigma> = 2 eps u1 is not zero; it is included.

# Numerical checks of the deep review (our reviewer, not the run)

Written by our reviewer (Claude Opus 5.5, fresh context, 2027-01-02) during the deep review of the run. Python 3.12
with numpy and mpmath; single-threaded.

- `anchors.py <out.json>`: the four anchor values with code and partly methods different from the run's: Ê₁ by
  Jacobi theta quadrature ((θ₃⁵+θ₄⁵)/2 for D5, θ₃⁵+θ₂⁵ for D5*) without lattice enumeration; Ê₃ by an exact enumeration
  of all rank-two sublattices (Gauss-reduced pairs, Hermite normal form as canonical key; 144,330 and 147,610 of
  normalized area ≤ 6.6); the split point moved to λ = 0.9 and 1.15 (agreement 6·10⁻¹²); a direct sum at s = 6 against
  the unfolded formula (agreement about 10⁻⁸ out of 0.025). Output `out/anchors.json`: Ê₃(D5*) = 68.831070126018,
  Ê₃(D5) = 68.862805330900, E_(1,0)(D5) = 26.231529091808, E_(1,0)(D5*) = 26.238614687429, all within 4·10⁻¹⁴ of the
  run's values.
- `hessian_check.py <out.json>`: second derivatives at D5 and D5* by finite differences along diag(1,−1,0,0,0)/√2 and
  (E₁₂+E₂₁)/√2. Output `out/hessian.json`: Ê₃ 13.1312 and 3.8367 at D5, 12.4480 and 4.1100 at D5*; E_(1,0) 4.5676 and
  1.4628 at D5, 4.7209 and 1.4015 at D5*; within 2·10⁻⁵ of the run's Arb table (`solution/hessians.md`).
- `check_tangents.py ../../solution/data/pivot_charts/tangent_table.txt`: 162 random knots per objective of the
  tangent-support table, checked in mpmath against kernels derived by the reviewer, at the knot and on a dense grid.
  Every support lies below its kernel (slack 1.7·10⁻⁹ to 1.1·10⁻⁶). The output was printed, not saved.

The logs in `out/` had scheduler lines removed, and "independent" in the docstrings of the scripts was changed to
"separate" or "separately computed".

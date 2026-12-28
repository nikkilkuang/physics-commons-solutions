# Second program for the inequalities (C1)-(C8) of Part 5 (N = 4096)

Written by another agent (report: ../../reviews/second_code_E.md) from the text of Part 5 and section 0.1, the metric of hep-th/0612005,
the list of constants DATA.md and the two data files ../arb/ring_finite_basis.txt and ../arb/ring_packets_4096.txt.  The programs in ../arb were not opened.
This folder is a copy of that agent's folder; only absolute paths were replaced by relative ones, and the logs in out/ are from a new run in this place.

**Rerun everything:** `bash run_all.sh` in this folder
(at most 8 processes; 7 to 9 minutes on the loaded machine; `run_all.sh certificates` runs only the proofs, about 4 minutes).
Logs: `out/<name>.txt`, one line per run in `out/SUMMARY.txt`.  A certificate ends with status 0 only if all its inequalities are proved.
The working precision can be changed with the environment variable `SC_PREC` (bits).

Library (no output of their own)

* `rig.py` - helpers for ball arithmetic: exact lower/upper bounds, stop on nan or infinity, tight squares, outward rounded decimals, positive definiteness by LDL^T pivots.
* `tay.py` - truncated multivariate Taylor arithmetic with any coefficient type, and Taylor's theorem with Lagrange remainder (`recenter`).
* `psmetric.py` - the Pomeransky-Sen'kov metric typed in from paper.tex, sign changed to mostly plus.
* `data.py` - the constants of DATA.md, t_*, and the readers of the two data files.
* `geom.py` - brute force 5x5 Christoffel symbols and curvature (reference for the tests).
* `frame_d.py` - metric in the frame e_a on D, and P_t without the apparent pole.
* `slots.py` - the 15 slots, the phases i_ab, the matrix L, the operators M and D_i as matrices on amplitudes.
* `ops_d.py` - all coefficients of (5.6): X, Y_i, V^i, d_i log mu, curvature, Z_0, and Q = g^{-1}+2nn.
* `box_d.py` - enclosures of the base functions on a box of D for t in a ball.
* `adm_frame.py` - r^2, K_0^2, |Riem|_+^2 on D from the frame data.
* `adm_point.py` - the same quantities at a point by brute force from the raw metric (reference; run alone it prints five points).
* `exact_poly.py` - exact division in Z[x,y,u,sqrt t]: removes the apparent pole 1/H(y,x) and the trivial factors.
* `ext.py` - the scaled quantities of (C1), regular on the closed (x,j) rectangle, and the author's S and B in the same scaling.

Tests (status 0 only if the deviations are below fixed thresholds)

* `test_metric.py` - Ricci flatness of the typed metric, det G = -rho^2.
* `test_ops.py` - block formulas for curvature, X, Y_i, V^i, P_t against brute force.
* `test_operator.py` - (5.6) against -Box h - 2 Riem h and -Box v on random tensor fields, |v|_+^2 mu against J_2, and the gauge identity that fixes the curvature sign.
* `test_residual.py` - the vector e of (C7) against the operator applied to the real trial field.
* `test_ext.py` - the scaled quantities of (C1) against brute force, also very near the edges, corners and infinity.
* `test_text_formulas.py` - formulas (5.2), (5.4), (5.7) and the contact point of 5.8 as printed in the text.
* `test_tderiv.py` - all t-derivatives used in the proofs against difference quotients.
* `test_boxes.py` - sampling in every accepted box of (C1): the certified bounds hold at random points.
* `test_interior.py` - sampling on D: enclosures contain the true values, extrema respect the certified constants, quadrature of ||phi e||.

Certificates (rigorous)

* `dtp_sign.py` - d_t P_t < 0 on closed D x [t_*-0.57/4096, t_*]; used in (C2).
* `c2c3.py` - (C2) and (C3).  Arguments: grid n1 n2, processes, optional `controlP`, `controlXi`.
* `c468.py` - (C4), (C6), (C8), and the constants m_1, m_2, m_3.  Optional argument `control`.
* `c5.py` - (C5).  Arguments: grid n, processes, optional `sharp`, `controlC`, `controlJ`.
* `c7.py` - (C7).  Arguments: grid n, processes, side (-1: sigma=0.54, 1: sigma=0.57, 0: both), optional `swap`.
* `exterior.py` - (C1).  Arguments: number of t pieces, processes, tolerance p q (= p/q), optional `literal` (with sqrt(17S^2+4B^2)), `shift` (sharper polynomial enclosures).

Negative controls (started by run_all.sh): the arguments `controlP`, `controlXi`, `controlC`, `controlJ`, `control`, `swap` and the tolerance 33/100
of exterior.py replace a constant by a false one.  These runs must end with status 1 ("wanted fail" in the summary).

Exploration (floating point, no proof)

* `explore_d.py` - extrema of the quantities of (C2), (C3), (C5) on a 25x25 grid.
* `explore_C.py` - several norms of C_1 and C_2.
* `literal_c1.py` - the left side of (C1) exactly as printed, and |Riem|_+ against sqrt(17S^2+4B^2), at 13244 points.
* `readings.py` - what happens to (C3) and (C5) if two undetermined definitions of the text are read differently.

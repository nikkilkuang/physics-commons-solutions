Finite-element test of Proposition 7.2 and of the balancing formula (Proposition 8.2) of solution.md.
This is numerical support only. Nothing in the proof uses it.

What is solved. The full nonlinear projected problem of Proposition 7.2,
    F(gt + u) = Ein(g) + 3 g - (1/2) Lie_W g = sum_a lambda_a Theta_a,   <u, Theta_a> = 0,
for the seven functions u_tautau, u_ij on one octant of {|x| <= 2} minus the balls (mirror symmetry in the three coordinate
planes). The glued metric gt is (5.4) with the same constants A, B, mu, mu_+-, but with other cut-offs, all of the form
(1/2) erfc(c log(t/t0)):
  between inner and outer metric: t = distance to the hole, t0 = rho0 = sqrt(1.35 mu d), d = distance of neighbouring holes
                                  (in the text: from r_1 to 2 r_1, r_1 = m^(1/2));
  chi_0:                          t = |x|, t0 = 0.7, c = 7  (in the text: from |x| = 1/2 to 1);
  in Theta:                       t = distance to the hole, t0 = 2 mu, c = 4  (in the text: from 4 mu to 8 mu); c_* is computed for it.
So the numbers may differ from those of the written construction by the error terms of Proposition 8.2, not in the leading term.

Files
  fe3d.py          mesh (Netgen outside, structured spherical layers at the holes), isoparametric Lagrange elements of order p
  static_fem.py    glued metric with curvature (exact 2-jets), pointwise algebra by automatic differentiation (JAX), assembly,
                   MKL Pardiso, Newton iteration or the contraction of Proposition 7.2 (one factorisation at u = 0)
  test_sds.py      test with a known solution: one hole at the centre must give Schwarzschild-de Sitter
  lambda_test.py   lambda(m,s) for two holes, the square, the octahedron
  find_zero.py     solves lambda(m,s) = 0 and tests an integral identity of static solutions
  uniform_inverse.py  constant of the uniform linear estimate (Proposition 6.1) for several holes, in weighted L2 norms, with and without
                   the parameters lambda_a. With them, all orders agree. Without them the constant grows like 1/m^2: elements of order 2
                   and 3 do not resolve this (about 1e2 and 1e3 at every m), order 4 does down to m = 3e-3, order 5 down to m = 1e-3
  onehole_control.py  the same constant for one hole (exact Schwarzschild-de Sitter, type l = 1, even), with and without the parameter
                   lambda, by ordinary differential equations; needs only numpy, scipy, sympy; also run by ../run_all.sh
  batch1.sh        series of lambda_test.py for the square, order 3; batch2.sh: convergence in the order; batch3.sh: zero for the
                   octahedron and uniform_inverse.py; batch4.sh: square, order 4; batch5.sh: uniform_inverse.py with orders 3, 4, 5. show.py prints the tables out/table_*.txt
  out/             outputs; out/old_mesh/ are outputs of a first version with a poor mesh at the holes (superseded; its runs for
                   small m failed with "inverted element")

Environment. Python 3.12 with ngsolve/netgen (mesh generator only), jax, pypardiso, numpy, scipy:
  python3 -m venv --system-site-packages VENV; VENV/bin/pip install ngsolve jax pypardiso
Here it is in venv, started with venv/run.sh, which sets the library path and the number of threads (NT=...).

Commands
  NT=4 venv/run.sh fe3d.py                                     geometric self-test (volumes, areas)
  NT=4 venv/run.sh test_sds.py 0.05 3 1.0 0.5 0.7              Schwarzschild-de Sitter, cubic elements
  ./batch1.sh square "1e-3 1e-4 1e-5" "0.7 0.85 1.0 1.2 1.5" 3 1.0 0.5 0.7
  NT=4 venv/run.sh find_zero.py square 1e-3 0.9 1.0 3 1.0 0.5 0.7
  NT=4 venv/run.sh uniform_inverse.py square 2 1.0 0.5 0.7 -0.5 1e-2 1e-3 1e-4
  python3 onehole_control.py                                              one-hole control, 20 s on 8 threads
  ./batch2.sh; ./batch3.sh; ./batch4.sh                                   (6, 9 and 19 minutes on 10 to 16 threads)
  ./batch5.sh                                                             (about an hour on 12 threads; order 5 needs up to 25 GB)
  venv/run.sh show.py out/square_*_p4_h1.0.txt

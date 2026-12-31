> **Working note, superseded by `solution/solution.md`.** Statements and numbering of the final document differ.

# M1 — novelty check, and the Wu–Yang pair as an explicit list of equations

Sources actually opened: Wu–Yang, arXiv:2612.38270 **v2** (30 Dec 2026; v1 of 23 Dec also read),
https://arxiv.org/abs/2612.38270 . Numbers of equations/lemmas below refer to v2.
Status words: [WY] = proved in that paper, not re-proved here; [CAS]/[num] = checked by me with the script named.

## 1. Novelty check (arXiv API, 2026-12-31, 02:43–02:46 UTC; raw answers in sources/search/s1..s12.xml)
Queries (title/abstract): "inverse scattering"+"plane wave"; "far-field pattern"; nonuniqueness+scattering;
transmission+"strictly convex"+"far-field"; Schiffer; "non-scattering"; "far-field"+homogeneous+domains;
"inverse medium"; "single incident"; "transmission eigenvalue"; author Wu + scattering; counterexample+scattering.
Entries dated 2026-12-24 or later that concern one-wave (non)uniqueness for penetrable media:

| arXiv id | content (from abstract / the parts I read) | relation to three domains |
|---|---|---|
| 2612.41111 (Diao–Fei–Liu, 24 Dec) | uncountably many *smooth variable* media with strictly convex supports and one common pattern | media are not homogeneous; contrast changes |
| 2612.43882 (Cakoni–Colbrook–Levitin–Stepaniants, 27 Dec) | families of non-spherical *non-scattering* homogeneous domains, for special (one real field) incident waves | pattern zero, not a plane wave |
| 2612.40169 (Sun–Yuan, 24 Dec) | stability of shape identification from one far-field pattern | no nonuniqueness |
| 2612.38270v2, 2612.38266v2 (30 Dec) | revised versions of the pair papers | v2 of 2612.38270 still asks: "Can three distinct domains in this class give the same g?" |

Nothing found that treats three homogeneous inclusions for one plane wave. (To be repeated before the final claim.)

## 2. The pair problem as an explicit system
Lengths times k sqrt(q), eps = q^(-1/2), p = d-2, incident wave e^{i eps x} (x = first coordinate).
Inside (Delta+1)v = 0, outside (Delta+eps^2)u = 0, u = v and d_nu u = lambda d_nu v on the boundary.

**Fields.** With beta_eps the normalizing factor of [WY, (3.11)-(3.13)], the complex field U is replaced by the two *real* fields
E_0 = Re(beta U), E_1 = Im(beta U)/(eps Re beta). For eps -> 0 and a ball B_s:
  E_0 = log rho - A(s) (d=2),  1 + A(s)/rho (d=3);   E_1 = (rho + C(s)/rho^{d-1}) cos(theta).
b_n = J_n or j_n, d_n = s b_n'/b_n, mu_n = n+p+lambda d_n, F = 1/mu_0, X = d s/mu_1,
A = log s - F (d=2), s(F-1) (d=3), C = s^{d-1}(X-s)  [WY, Lemma 2.1].

**Unknowns.** h (inner boundary r+h), H (outer boundary R+H): two real even functions of the polar angle, analytic
(norm sum (1+|n|)^{m0} omega^{|n|}|h_n|, the outer one with H_n = (r/R)^n Ht_n, m0 = 4).

**Equations.** The Cauchy data of (E_0,E_1) on the outer boundary are continued inwards as solutions of (Delta+1)V = 0 through the
shell; the jump of the radial derivative at the inner boundary must vanish:
  R_0(h,H,eps) = 0 (all orders n>=0),   R_1(h,H,eps) = 0 (orders n>=1; order 0 is automatic by a flux identity [WY, Lemma 3.10]).
So: **two real function equations for two real functions.**

**Scalar conditions on (r,R)** (lambda fixed): A(r)=A(R), C(r)=C(R) =: -M  — two equations, two unknowns, so (r,R) is isolated;
non-resonance b_n(s) != 0, mu_n(s) != 0 (n>=0, s=r,R); M > R^d; and, for lambda != 1, for rho = r/R,
  T_m = rho G_{-,m-1}(R)G_{0,m}(r) - G_{-,m-1}(r)G_{0,m}(R) != 0 (m>=2), G_{0,0}(R)G_{0,1}(R)G_{0,2}(R)G_{0,2}(r) != 0,
  rho^{-1}G_{+,1}(R)G_{0,0}(r) - G_{+,1}(r)G_{0,0}(R) != 0;
for lambda = 1: beta_* = F_R X_r/(F_r X_R) > 2/rho and sup_n |rho gamma_{n+1}/gamma_n| < beta_*.
Existence of such radii for every d, lambda and every lower bound on R/r: [WY, Theorem 5.1].

**Linearization at the balls** (s^{n+p} times WY's multipliers (4.3); I re-derived them, code/check_linear.py compares them with
nonlinear solutions):
  G_n(s)   = lambda F s^{n+p-1} [ s^2 - (lambda-1) d_0 d_n ] / mu_n,
  K_n^-(s) = X s^{n+p-1} [ lambda s^2 - (lambda-1)(n+p) - lambda(lambda-1) d_1 d_n ] / mu_n,
  K_n^+(s) = X s^{n+p-1} [ lambda s^2 + (lambda-1) n   - lambda(lambda-1) d_1 d_n ] / mu_n,
  c_n^-+ = (1/2,1/2) (d=2), (n/(2n-1),(n+1)/(2n+3)) (d=3).
A radial displacement h of B_s changes the decaying exterior multipoles Q_n rho^{-(n+p)} of (E_0,E_1) by
  dQ_n^(0) = G_n h_n,     dQ_n^(1) = c_n^- K_n^- h_{n-1} + c_n^+ K_n^+ h_{n+1}.
The pair equations say that inner and outer sphere produce the same dQ: a triangular recurrence h_{n-1} -> h_{n+1} with limit ratio
of modulus < 1 exactly because M > R^d (lambda != 1) [WY, (4.10)].

**Free parameters left** for fixed d, lambda, q, k, incident direction: the mean inner radius h_0 = tau (one real number) and the
translations (h_1 = 0 is a normalization). There is **no free function**: the set of patterns with a Wu–Yang pair near a given (r,R)
is a curve in tau, up to translations [WY, Theorem 4.6, Corollary 1.3].

## 3. Numerical example  [num]
Solver code/match_solver.py (Gauss–Newton on the multipole/interior coefficients of both domains; collocation on both boundaries;
oversampling 2). a_n = coefficient of cos(n theta) (d=2) or P_n(cos theta) (d=3) in the radial function. Output files: data/pair_example_*.txt.

| d | lambda | r, R (balls) | M/R^d | eps | N | max residual |
|---|---|---|---|---|---|---|
| 2 | 0.1007254 | 6.64246350, 9.93785250 | 1.62 | 1e-3 | 40 | 1e-9 |
| 2 | same | same | 1.62 | 5e-4 | 40 / 48 | 2e-11 / 7e-13 |
| 3 | 0.13394733 | 7.38089361, 10.74874066 | 1.41 | 1e-3 | 40 | 2e-13 |
| 3 | same | same | 1.41 | 5e-4 | 40 | 1e-13 |

At d=2, eps=5e-4 the shape coefficients agree to 8 digits between N=40 and N=48, e.g. inner a_3 = 5.7119214e-3, outer a_3 = 1.6986956e-3.
The shapes scale like eps^2 (d=3) and, in the odd modes for d=2, like eps/|log eps|, as the linear theory predicts.
This is floating-point evidence for the pair (whose existence is [WY]); it is not a proof.

Reproduce: `python3 code/run_match.py 2 6.64246350,9.93785250 0.1007254 48 5e-4` and
`python3 code/run_match.py 3 7.38089361,10.74874066 0.13394733 40 1e-3 5e-4`.

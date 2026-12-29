# Round 7, part P: the verdicts on A5, A6, A7 (Sections B5, B6, B7), and the new passages of B.R

Reviewer: fresh context. Object: `/workspace/section11/carryover.md`, copy made at 10:04:43 UTC (sha256 bfceb985...919ce), kept in `/tmp/refP_round7/carryover_copy.md`.
Times are from `date -u`. Started 10:04:39 UTC, 29 December 2026.

## 1. List of what Section 5, A5, A6, A7 use of the geometry of Part I

*Written after reading proof.md (A0-A9, A.R; Sections 1-6; 9.2; 10; 11) and before opening B5, B6, B7 (or any other part of carryover.md).*

Legend: "avail." = available on a general orbit surface as it stands; "repl." = not available, with what I think replaces it.

**Section 4.1-4.3, 5.1 (definition of the map)**

| No. | Property used (explicit or silent) | On a general orbit surface |
|---|---|---|
| L1 | `{b <= e^{-j_a}, r <= R}` is a thin neighbourhood of the axis, `b` has no critical point in it, `D_a` is a compact set with piecewise smooth boundary | avail. for `j_a >= j_a(data, R)`: `b` vanishes exactly on Gamma, `|grad b| = 1` there, `Gamma cap B_R` is compact (arcs and circles). Must be *said*: with several components of Gamma, `b` has a positive minimum off any neighbourhood of `Gamma cap B_R` |
| L2 | the coupling is on only where `b > e^{-2j_a}`, `r < R/4`; there are no exceptional orbits | repl.: `e_l` satisfies `b(e_l) > 0`, `r(e_l) <= R_0 < R/4`, so for large `j_a` every `e_l` lies in the *interior of the region where N is not constant*. The spaces `C^2_ax`, `C^1_ax(D_a)` must be read as invariant functions on M (equivalently `Z_p`-invariant functions on slices), not as functions on O in the coordinate `w^p` (in which `C^1` on the slice is only Hoelder) |
| L3 | `rho` is a global function (cut-off `chi_c = 0` near Sigma only) | repl.: `rho` exists only for `r > R_0`, so `chi_c = 0` for `r <= R_0` |
| L4 | `hat rho` exists and is unique for a merely measurable structure (Lemma 2.2(i), global isothermal map `Upsilon`) | repl.: the Hilbert space argument of Lemma 11.1(i), stated there for `f, N` as in 2.3; for inputs (f arbitrary on Sigma and on `partial B_R`) it has to be said that only ellipticity and `bar q = q` outside `B_R` are used |
| L5 | Hardy inequality for functions vanishing at both ends of the half circles `r = const` | avail. near infinity only (`r > R_0`) |
| L6 | `0 <= hat rho <= 4R` (or `pi R`) on `B_R` for fixed points (5.2) *and for inputs* (A5) | repl.: B1a must hold for measurable structures, not only for solutions |
| L7 | the Dirichlet problem (5.2) on `closure(B_R)`, a compact manifold with boundary two spheres; Schauder; uniqueness, hence axisymmetry | avail.: `closure(B_R)` is a compact smooth 3-manifold with boundary the `N_Sigma` spheres and `partial B_R`. The zero order coefficient is `< 0`, so connectedness is not needed. The coefficients must be `C^{0,alpha}` *on M*, also at `e_l` |
| L8 | the homotopy: `T_sigma` one constant; `N = delta` for `sigma <= 1/2`; `hat f = 0` at `sigma = 0` | avail.: the same constant on all components |

**Section 5.2-5.4**

| No. | Property | General |
|---|---|---|
| L9 | maximum principle for (5.2); `0 <= f <= T_sigma` | avail. |
| L10 | `Y > 0` on `D_a` (strong maximum principle up to Sigma) | avail. (local; at sigma after even reflection), O connected |
| L11 | 5.3 (frames, connection of q, (5.3)-(5.5)) at a point with `grad f != 0` | avail. off `e_l`; at `e_l` `grad f = 0` |
| L12 | Case A at Sigma, also at the poles: `theta_+ <= 0`, `f = T_sigma` constant on Sigma, `hat rho` is `C^1` up to sigma and its q-normal derivative is 0 | avail. for each component |
| L13 | Case B, C (N = delta) | avail. (local on M, at arcs and circles of Gamma) |
| L14 | Case D: "all background quantities are O_*(1)" (`K_q`, second derivatives of `beta`, `lambda`, `K^eps`) | avail., but near `e_l` only because these are smooth *on slices*; on O the statement "q is smooth" is false at `e_l` |

**Section 5.5 (two-dimensional part)**

| No. | Property | General |
|---|---|---|
| L15 | the chart `(log r, theta)`: isothermal for q, Sigma straight, covers all of `{b >= e^{-2j_a}/4, r <= 3R/4}` | repl.: finite atlas of that compact set: isothermal (or Fermi) charts at interior points, half-discs at points of sigma with sigma straight and q diagonal, slices at `e_l` |
| L16 | even reflection of `bar rho`, odd reflection of `f - T_sigma` across a straight Sigma; the off-diagonal coefficients vanish on Sigma because f is constant there | avail. in a chart in which q is diagonal and sigma is a coordinate line (isothermal or Fermi) |
| L17 | the equations hold in the weak sense / a.e. across `e_l` on the slice | repl.: averaging over `Z_p`; no contribution of the centre |
| L18 | bounds on O give bounds of `f` in `C^2(M)` over `D_a` | avail.: `pi: M -> O` is a submersion with bounded geometry on `b >= e^{-2j_a}/2` (slices at `e_l`) |

**A5**

| No. | Property | General |
|---|---|---|
| L19 | chart `(s, theta)` and the inversion `iota` | repl. as L15; `iota` = reflection in the straight side of the chart |
| L20 | Step 0, (W) for test functions that do not vanish on Sigma: derived from (F1), i.e. from the global map `Upsilon` | repl.: it is the variational definition of `hat rho` (test functions in H with bounded support); on slices (W) for all test functions by averaging |
| L21 | `hat rho <= pi R` for inputs | L6 |
| L22 | Steps 1-3: tangential difference quotients, even reflection with jumping coefficients, Meyers, `W^{2,p}` | avail. in each chart: need `A in C^1` up to sigma (f in `C^2`, N in `C^1`), symmetric, elliptic. No condition on `f|_Sigma` |
| L23 | finite cover of `D_a`, `alpha` and constants depend on `K_0` and fixed data only | avail.: atlas independent of the input (it must be an atlas for q, *not* for `bar q`) |
| L24 | "Consequences": `b` smooth and `>= e^{-2j_a}/2`; `hat N in C^{1,alpha}(M)` | avail. (slices at `e_l`) |

**A6**

| No. | Property | General |
|---|---|---|
| L25 | Step 2: Poincare on each half circle `r = const` (every such curve runs from the axis to the axis) | repl.: Poincare inequality on `O cap B_R` for functions that vanish on `Gamma cap B_R`; needs: `O cap B_R` connected, compact embedding of `W^{1,2}` in `L^2` (corners at the poles and at `Gamma cap partial B_R` are right angles, so Lipschitz), `Gamma cap B_R` of positive length. At `e_l`: `L^2` with respect to a measure for which it holds |
| L26 | test function `u'_n - u'` has unbounded support | avail.: equation holds on all of H, with the functional of 5.1 |
| L27 | Step 4: Schauder and uniqueness | L7 |

**A7**

| No. | Property | General |
|---|---|---|
| L28 | "`Sigma cap E_3'` consists of two caps" | repl.: `2 N_Sigma` caps (needs `Sigma` in `{r < R/4}` and `j_a` large) |
| L29 | `E_3 cup D_a = B_R` | avail. (definition of the sets). Circles of Gamma: interior part of `E_3`. `e_l`: in `D_a`, not in `E_3'`, for large `j_a`; harmless in any case, since M is smooth there |
| L30 | Proposition 5.1 on all of `closure(B_R)`; `0 <= f <= T` | L9-L14 |
| L31 | Steps (a)-(e) local, constants from `C_*` | avail. |

Candidates for trouble that I will look for in B5-B7: L2/L14/L17 (exceptional orbits are inside the coupled region), L4/L6 for inputs, L20 (test functions), L25 (Poincare), L23 (atlas for q and not for `bar q`), L3.

*(End of step 1.)*

---

## 2. Comparison of the list with B0, B1a, B5, B6, B7, B8

Read after step 1 was saved (10:07:12 UTC).

| Items of the list | Where the write-up treats them | Result |
|---|---|---|
| L1 (tube around Gamma, `D_a`), L2 (`e_l` inside the coupled region; spaces of invariant functions) | B5 "Setting", B8 (row "lower bound for `j_a`"), B0 (a function on O is an invariant function on M, lifted to `D_l` near `e_l`) | complete |
| L3 (`rho` exists only for `r > R_0`) | not said | finding P-3 (COSMETIC) |
| L4, L6, L21 (`hat rho` and `0 <= hat rho <= pi R` for inputs) | B0 ("Structures": no boundary condition for f), (B0.3), Lemmas B.1, B.2, B1a "for every bar q as in B0" | complete |
| L5, L25, L26 (Hardy, Poincare, test functions with unbounded support) | B6, (B6.1), density of bounded support | complete |
| L7, L8, L27 (Dirichlet problem, uniqueness, degree) | B6, Step 4; B.R, second paragraph (reason for the uniqueness) | complete |
| L9-L13 | [A 11.3], B7 (4th bullet), Lemma B.2 | complete |
| L14 (Case D: background quantities bounded near `e_l`) | only "S = 0 at `e_l`" is given | finding P-1 (MINOR) |
| L15, L16 (charts for the two-dimensional part, orthogonality, continuity of the reflected matrix) | B7, last paragraph | complete |
| L17, L20 (weak form on slices and up to sigma) | B5, Step 0 | complete |
| L18, L24 (from slices to M) | B5, "Consequences" | complete |
| L19, L22, L23 (atlas for q, Steps 1-3) | B5 | complete, see P-2 (COSMETIC) |
| L28-L31 | B7 | complete |

No property of the geometry of Part I that Section 5, A5, A6 or A7 uses is overlooked in a way that affects a verdict.

## 3. What I re-derived

**B5.**
- *Atlas.* `D_a` is compact and contained in `U`, which is relatively open in O and contains its part of sigma. So corners of `D_a`, points of `sigma cap {b = e^{-2j_a}/2}`, points with `r = R/2` and points of the level set of b are all *interior* to `U` (or lie on the free side `x_1 = 0`). They need no special treatment. For large `j_a` all `e_l` are in the interior of `D_a` (`r(e_l) <= R_0 < R/2`, `b(e_l) > 0`). `D_a` stays away from the poles, from Gamma and from `r = R`.
- *Step 0.* (B0.3) is the definition of `hat rho`; a `phi in W^{1,2}` with compact support in a half-rectangle, extended by 0, is in H although it does not vanish on sigma. On `D_l`: averaging over `Z_p` leaves the integral unchanged (matrix and `hat rho` are invariant), and the average descends to a function in H. (b5) is correct (Dirichlet integral `2 pi/log(1/eps)`).
- *Steps 1-3.* No condition on `f|_sigma` enters. Tangential translations preserve `x_1 = 0`; `A` is `C^1` up to `x_1 = 0` because `f in C^2(closure B_R)`, `N in C^1(M)`; the reflected matrix `P(A o iota)P` jumps in its off-diagonal entries, which is allowed for Meyers' theorem; `(PMP)(Pa).(Pb) = Ma.b` holds even without symmetry. `det A = 1` in every chart, so the chart need not be isothermal. All constants depend on `Lambda_0(K_0)`, on `||A||_{C^1} <= C(K_0)` and on the fixed atlas (an atlas for q, not for `bar q`), hence not on the homotopy parameter, which enters N only through a number in `[0, lambda_1]` added to lambda.
- *Slices.* `D_l x S^1 -> M` is a local diffeomorphism, so `C^{k,alpha}` of an invariant function on M and on `D_l` are the same. `b`, `lambda` are smooth on `D_l`; so `hat N in C^{1,alpha}(M)` and the coefficients of (5.2) are in `C^{0,alpha}(closure B_R)`.

**B6.** Difference of the two weak equations: both sides are continuous on H, and the cut-off argument gives density (the angular inequality needs `k > R_0` only). (B6.1): `O cap B_R` is connected (a path that leaves `B_R` can be replaced by one on the connected sphere `partial B_R`), its corners (poles, `Gamma cap partial B_R`) have angle `pi/2`, functions in H have trace 0 on `Gamma cap B_R`, which has positive length; Rellich on slices near `e_l`. Correct. Completeness of H follows as stated. Step 4: `closure(B_R)` is a compact manifold whose boundary has `N_Sigma + 1` components, without corners in dimension 3; Schauder and the maximum principle (zero order coefficient `-C_S kappa/N < 0`) do not see the topology. Degree: at sigma = 0 all boundary values are 0 and `N = delta`, so `hat f = 0`; the homotopy `(0, Y[sf], e[sf])` is compact by B5 and B6 for `N = delta`.

**B7.** `E_3 cup D_a = closure(B_R)` holds by the definition of the sets, whatever O is. `Sigma` lies in `{r <= R_0}`, so `Sigma cap E_3' = Sigma cap {b <= (7/8)e^{-2j_a}}` is the union of `2 N_Sigma` caps. Around a circle of Gamma only the interior estimate is used. Two-dimensional part: in Fermi coordinates `q = dx_1^2 + G^2 dx_2^2`, `A^{12} = -N^2 f_1 f_2 / sqrt(det bar q)` vanishes on sigma if `f_2 = 0` there, and `A^{11}, A^{22}` are reflected evenly; so the reflected matrix is `C^{0,alpha'}` on the full square. In a chart with `q_12 != 0` on sigma this fails (`A^{12} sqrt(det bar q) = -q_12`), so the condition named in B7 is the right one. The algebraic step `|I - ta|^2 = 1 - 2 det a/|a|^2` of 5.5 holds in every chart. Proposition 5.1 bounds S on all of `closure(B_R)`: either the maximum point `x_0` of w has bounded S, or Cases A-D apply at `x_0`, which then is not an `e_l`. So it is used only as a sup bound that is proved.

**B8.** The entries for `C(K_0)`, `alpha(K_0)`, `C_R`, `C_*`, `gamma'` are correct. They do not enter 11.4-11.6.

**Uses.** I searched l. 1249-1733 of proof.md for every reference to Section 5, Theorem 4.1 and the regularity theory: A5-A7 are used only in l. 1290, as map.md says.

**New passages of B.R.**
- *(b15)*: correct. `A grad Re F = (d_2 Im F, -d_1 Im F)` was checked symbolically with the orientation and sign conventions of (a). It is divergence free in the weak sense because `Im F in W^{1,2}_loc`. The inverse is quasiconformal, i.e. conformal for a structure with bounded eccentricity, so the same argument applies to it. This is what Lemma B.5 needs (only qualitatively).
- *(b9), clause in parentheses*: correct. A connected surface with boundary stays connected if one boundary circle is removed, so its image lies on one side of the Jordan curve. I also checked the rest: the "other sides" are pairwise disjoint and, by invariance of domain and connectedness of the sphere, they exhaust the complement; the nesting for shrinking collars is right.
- *(a), the two sentences after "De Giorgi's theorem"*: correct and sufficient. I opened the Wikipedia article: it states Hoelder continuity and says nothing on constants. I also opened [Ki, Theorem 1.8] (TeX source on arXiv): for m = 0 the right-hand side contains `||u||_{C^{0,gamma}}` with `gamma <= 1/4`, so a uniform Hoelder bound *is* needed. In dimension 2 Meyers' estimate gives `grad u in L^p` with a uniform `p > 2`, hence a uniform bound in `C^{0,1-2/p}`; take `gamma <= min(1/4, 1-2/p)`. The circle `r = R` is in the interior of the doubled picture, so the interior estimate is enough. Proposition B.6, Step 5: uniform `C^{1,gamma}` bounds on each side, together with convergence in the energy norm, give continuity in `(t, Z)` up to the circle. Proposition B.6'(d): locally uniform convergence of `v_j`; and `v_j - v -> 0` in `C^{0,gamma}` by interpolation, `(A_j - 1) grad v -> 0` in `C^{0,gamma}` by (c). Both work.
- *Second paragraph of B.R*: correct in substance; I compared it with the list in A.R item by item. Wording: P-4.

## 4. A concrete example

I tried to break B5-B7 on the surface suggested in the task: the half plane minus two half discs (two spheres `Sigma_1, Sigma_2`, so two arcs sigma and four poles), minus a disc (a circle of Gamma), with one exceptional orbit of order 3 in the interior of `D_a` (q flat on the slice, `Z - e = w^3`). Parameters as in Theorem 4.1: `delta = 1/4`, `M = 3`, `j_a = 1`, `eps_2 = 2`, `R = 21.1`, `gamma = 55` (`gamma >= gamma_0` holds), `eps_1 = 0.2`, `kappa T = eps_1/2`, `theta_+ = 0` for K. By hand no step fails, for the reasons in 3. My own program (P1 finite elements, not based on the scripts in `checks/`) gave the following. It is a test, not a proof.

*(i) The coupled system (S1)-(S3)*, solved by iterating the map of 5.1 along the homotopy, T = 2:

| nodes | max S | max rho_bar/R on B_R | range of f | range of N | at `e`: Y = N | C_R in (B6.1) |
|---|---|---|---|---|---|---|
| 4510 | 1.939 | 0.989 | [0, 2] | [0.25, 2.860] | 0.6444 | 125.94 |
| 17795 | 2.132 | 0.990 | [0, 2] | [0.25, 2.860] | 0.6450 | 126.00 |
| 70690 | 2.164 | 0.990 | [0, 2] | [0.25, 2.860] | 0.6451 | 126.02 |

The coupling is fully switched on at the exceptional orbit (`w = 1`, `N = Y`), as L2 predicts. For T = 4, max S = 3.91 and 4.08 on the first two meshes. On the finest mesh the iteration was stopped by a time limit, at an increment of 3e-5, and for T = 4 on the second mesh by the limit of 60 steps, at 5e-5; in the other cases the increment is below 1e-8. (Meshes 2 and 3 are uniform refinements of mesh 1, started from the solution on mesh 1.)

*(ii) Inputs with f not constant on sigma* (oscillation 0.68 on Sigma, f not 0 on `r = R`; then `d_nu rho != 0` on sigma, up to 0.25, so the even extension of `hat rho` has a kink). Largest difference of the gradient between consecutive meshes (4510, 17795, 70690, 281780 nodes): on sigma 0.040, 0.019, 0.0095; near `e` on the slice 0.071, 0.031, 0.013; elsewhere in `D_a` 0.040, 0.026, 0.014; in a ring of distance 0.3-0.85 from `e`, in which my input is very steep, 0.53, 0.33, 0.10. `sup |grad hat rho|` over `D_a` is 3.14, 3.23, 3.23, the Hoelder-1/2 quotient away from `e` is 2.9, 3.9, 4.0. So `hat rho` is `C^1` up to sigma from inside, as (A5.1) says.

*(iii) Continuity (B6)*: for `f_n = f + p/n`, `sup_{D_a} |grad(hat rho_n - hat rho)|` decreases like 1/n (n = 4,...,64).

*Limits of this test.* The metric and K are not a solution of the constraints (Theorem 4.1 uses only `tr K = 0`, `theta_+ <= 0` and the fall-off). `E_1` in `lambda_E` was replaced by 1000, because `E'` is about 300 here; the existence proof allows any positive number. `tilde c_M` is only `C^1`. The three-dimensional estimates of A7 were not tested as such.
*An error of mine, for the record:* in a first run max S grew under refinement (2.0, 11.7, 35.0). The cause was my mesh: one boundary vertex was at distance 0.010 from `Sigma_2` instead of on it, so f had no Dirichlet value there. After the correction (`fixmesh.py`) the values are those in the table.

Scripts: `/tmp/refP_round7/scripts/` (`geom.py`, `fixmesh.py`, `solve.py`, `refine_tests.py`, `inputs_test.py`, `inputs_test_mild.py`, `ring_test.py`, `symbolic.py`); logs in `/tmp/refP_round7/out/`.

## 5. Findings

**FATAL: none. GAP: none.**

**P-1 (MINOR). B7, fourth bullet (l. 312).** "exceptional orbits are excluded in Case D because S = 0 there". This shows only that the maximum point `x_0` is not an `e_l`. The bound `C_*` of Case D must also be uniform for `x_0` *arbitrarily close* to `e_l`; the proof of Proposition 5.1 takes this from "all background quantities (q, beta, K^eps, lambda and their derivatives) are O_*(1) near x_0", and on O the metric q is not smooth at `e_l`. The statement is true: away from its centre the slice covers O locally isometrically, and `K_q`, `beta`, `lambda` and their derivatives are smooth on `D_l`, and `K^eps`, `grad K^eps` on M, so they are bounded there. The same holds for [A 9.2(a)], which also names only S = 0. *Fix:* add "and the constants in Case D are uniform near the `e_l`, because `K_q`, beta, lambda are smooth on the slices and `K^eps` is smooth on M".

**P-2 (COSMETIC). B5, "Setting" (l. 271-277).** The estimates of Steps 1-3 hold on smaller concentric sets (A5: `Q -> Q' -> Q''`), so `D_a` has to be covered by the *smaller* sets. *Fix:* "... finitely many sets of the following kinds, such that the concentric sets of a quarter of the size still cover `D_a`".

**P-3 (COSMETIC). B0, l. 41 (used in B6, Step 2).** `chi_c` is taken from Lemma 11.1(i), which refers to 5.1, where only "`chi_c = 0` near Sigma" is required. On a general O the function rho exists only for `r > R_0`, so one needs `chi_c = 0` for `r <= R_0`. `hat rho` and `u'_n - u'` do not depend on the choice. *Fix:* one clause in B0.

**P-4 (COSMETIC). B.R, second paragraph (l. 366).** (i) "the divergence theorem and Meyers' estimate [Me, Theorem 2], which A.R lists as opened": A.R lists only [Me, Theorem 2] as opened; the divergence theorem is in its list "quoted from memory". The sentence can be read either way. (ii) The places in parentheses are not complete: Arzela-Ascoli is also used in Proposition B.6'(d) (this is the purpose of the uniform Hoelder bound), and so is the maximum principle on an unbounded plane domain (Steps 2 and 3 of A1 applied to v). *Fix:* "Besides the divergence theorem, and Meyers' estimate, which A.R lists as opened, ..."; add "Proposition B.6'(d)" in both places.

## 6. Verdicts

| Item | Verdict |
|---|---|
| A5 (B5): carries over with changes | NOT REFUTED |
| A6 (B6): carries over with one change | NOT REFUTED |
| A7 (B7): carries over verbatim (with another number of boundary pieces) | NOT REFUTED; one clause should be added (P-1) |
| A1, first half, *for inputs*, as A5 and A6 use it (B0: Lemmas B.1, B.2; B1a) | NOT REFUTED |
| B8, entries for the constants of B5-B7 | NOT REFUTED |
| map.md, places where A5-A7 are used | NOT REFUTED |
| B.R: (b15); clause in (b9); two sentences on uniform Hoelder bounds; second paragraph | correct (wording: P-4) |

## 7. What I did not check

- The computations of 5.3 and 5.4 (identities (5.3)-(5.5), the inequality in Case D) were not re-derived. I checked only which properties of the geometry they use.
- The standard theorems behind A5-A7 (Meyers, Krylov, interior gradient estimate, Schauder, Leray-Schauder degree) were taken as quoted. I did not open Meyers' paper; I read the statement of [Ki, Theorem 1.8], not its proof.
- B1b, B2, B3 (Lemma B.5, Propositions B.6 and B.6') and B4 were read only as far as my items need them; I give no verdict on them. I did not run the scripts in `checks/`.
- Sections 12-14 of proof.md were only searched for uses of Section 5, not read completely.

END OF REPORT

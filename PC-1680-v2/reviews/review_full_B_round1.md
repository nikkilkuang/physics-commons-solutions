# Referee report "full B", round 1

Document: `/workspace/solution/solution.md`. It is identical to the assembly of the seven part files, and lines below refer to those files.
My scripts and outputs are in `/workspace/scratch/review_full_B/`. **All numbers marked (FP) are floating-point tests, not proofs.**

## Verdict: PASSED AFTER MINOR FIXES

I found no error that breaks the Main Theorem. Four gaps (G1–G4) need a citation, a short argument or a sentence. None of them changes a statement or a constant.
G2 does not touch the existence result at N = 4096, and that case alone gives Reall's statement in D = 5.

What the verdict rests on:
- The arguments of Parts 0–4 and the text of Part 5 were re-derived by hand. The exact algebra behind (S1)–(S4) and (2.9) was rerun and tested with my own code, not redone by hand.
- The linear theory was tested with my own global discretization, including the filled horizon, the axes and the end.
- The Arb code was rerun and read, but **not audited line by line**. For N = 4096 the theorem depends on that code and on python-flint. For N >= N_0 it does not, but it uses (S5), see G2.

## Points 1–9

| # | What I tried | What I found | How sure |
|---|---|---|---|
| 1 Ellipticity, extension | Re-derived Lemmas 1.1, 1.2 and Theorem 1.3. Grid test of P_t and of the best T+bZ (T2). Complex metric in the collar (T3). | For t < t_* some T+bZ is timelike at every point, including ergoregion, axes and corners. Gluing is legitimate: every local operator equals the encoded operator on invariant sections, and every symbol has positive real part. Nothing is lost between invariant and all sections, because the averages over the compact group commute with the operator. | High |
| 2 Spaces, Gårding, index | Re-derived (0.2), (1.2), Theorems 1.6, 1.7. Tried to find a missing kernel or cokernel at the end or at the horizon, by hand and by least squares (T6). | Weight -1 lies strictly between the indicial roots -2 and 0 of the Laplacian on R^4, so nothing is missed at infinity. The complex lower-order terms are absorbed. Numerically W_2 on j = 0 is injective and onto. | High |
| 3 Regular at the horizon | Re-derived (0.1), Lemma 0.1, (4.2)–(4.4), Lemma 4.2, Proposition 4.3. Solved the linear problem in exactly this class (T5). | Smoothness on the filled manifold gives a Kruskal extension with kappa = 1 and generator T+Omega_t Z. The class contains the zero mode: my global solver finds it there. Fixing kappa and Omega is harmless, since for each t it is a separate problem between fixed spaces. | High |
| 4 Large N, (H_N) | Re-derived all constants of Theorem 1.8 and Corollary 1.9. Local and global eigenvalue computations (T4, T5). Tested (A1) as an operator inequality (T8). Sampled (C1)–(C7) (T9). | The signs are right: the spin term gives -4a for tensors and -2a for covectors. Exactly one eigenvalue crosses zero, at sigma = 0.55298 for N = 4096. Higher harmonics and covectors stay far from zero. | High for the text, medium-high for the code |
| 5 Nonlinear step | Re-derived Part 3. Looked for trivial, pure-gauge, non-real or non-Ricci-flat solutions. Computed the second-order backreaction in the j = 0 channel at N = 8 (T7). | l_N(u) = s excludes u = 0. Injectivity of W_1 excludes pure gauge and removes the DeTurck vector. The real class is preserved. u = s u_1 + O(s^2) with (u_1)_N != 0. The IFT is uniform on the compact I at fixed N. One definition is missing (G4). | High |
| 6 j = 0 | Re-derived §2.3–2.6. Checked (2.9) and the CHT family with my own code (T10). Computed the Jacobian of L. Tested Theorem 2.1 directly, without Part 2 (T6). | The logic M = A∘L with dim L(C) <= 4 is correct. Neither Jacobian vanishes at any t tested. sigma_min > 0 at all t tested. | High |
| 7 Exactly two Killing fields | See "Scenarios" below. Re-derived Lemmas 4.5, 4.6 and Theorem 4.7. | No scenario escapes the argument. | High |
| 8 Known theorems | See "Consistency" below. | No contradiction found. | Medium-high |
| 9 Other | Attribution, quotes, interval bookkeeping, wording. | G1–G3, C1–C4. | High |

## A. Errors that break the theorem

None found.

## B. Gaps that need an argument or a citation

**G1. The ellipticity criterion is not attributed.**
- *Where:* `front.md` line 53: "It is positive exactly where $T$ and $Z$ span a timelike plane." The same content is in `part1_B4.md` Lemma 1.1 (line 75) and Theorem 1.3 (line 83), presented as the new step B4.
- *Problem:* A. Adam, S. Kitchen, T. Wiseman, arXiv:1105.6347, already state that the harmonic (DeTurck) Einstein equation on stationary metrics with Killing fields T, R_a is elliptic when the orbit space is Riemannian, also inside ergoregions, and that kappa and Omega are fixed by the horizon regularity conditions. See `/workspace/sources/1105.6347/PaperV1.tex` lines 85, 332, 355–370, 465, 648. The paper is in the project's own source folder but is cited in none of the `.md` files. An expert would object at once.
- *Repair:* Cite it in `front.md` Section D (lines 76–77) and in the references of Part 1 (lines 222–227). Say what is new here: the criterion is *verified* for these seeds for t < t_*, and it is turned into a global Fredholm statement of index 0 on the filled manifold by gluing.

**G2. (S5) is imported from an unpublished package.**
- *Where:* `front.md` line 73: "*From prior* (unchanged, not re-proved here): Result A, i.e. existence, uniqueness and non-degeneracy of the contact $(t_*,x_*,j_*)$, $P_t>0$ for $t<t_*$, ...". It is used as (S5), `part1_B4.md` line 25, in Theorem 1.3, in §1.4 and in Theorem 1.8, step 1.
- *Problem:* The case N >= N_0 depends on it, and a reader of this document cannot check it. For N = 4096 it only identifies the certified zero t' with "the first parameter" t_*. The positivity needed for t in I is certified again by (C1) and (C2).
- *Repair, either:* (a) include the short separation-of-variables proof of the prior package (I read it and found no error); *or* (b) state that near t_* it follows from (C1), which gives P_t > 0 outside D for t in [t_*-0.57/4096, t_*], together with `contact.py` (uniqueness in the box, positivity on the rest of D) and the signs of Hess P and of dP/dt at the contact. Also say explicitly that the N = 4096 result does not need (S5) if t_* is replaced by t'.

**G3. The interval I in Lemma 0.2 is not the one used for N = 4096.**
- *Where:* `part1_B4.md` line 49: "**From now on $g_t$ denotes $\Psi_t^*g_t$ for $t\in I$**, where $I=[t_0,t_*]$ is fixed in §1.4."
- *Problem:* In §1.4 (line 140) t_0 is "so close to t_*", not explicit. Part 5 (line 4) uses I = [t_*-0.57/N, t_*-0.54/N], which need not lie in [t_0, t_*]. Read literally, continuity in t between *fixed* spaces, which Part 3 needs, is not set up for N = 4096.
- *Repair:* One sentence: for N = 4096 apply Lemma 0.2 with I = [t_1, t_2] of Part 5. The lemma holds for every compact I in (0,1).

**G4. The operator 𝔏_u is extended to all sections without being defined there.**
- *Where:* `part3_nonlinear.md` line 59: "So the construction of Theorem 1.3 extends $\mathfrak L_u$ to an operator on all sections of $S_2$ with coefficients of the same type ...".
- *Problem:* On invariant fields the splitting F_t(u) = 𝔉_t(p; u, ∇u, ∇²u) (lines 26–28) is not unique, since derivatives along ∂_τ and Z can be traded for zeroth-order terms. The symbol of 𝔏_u on *all* covectors therefore depends on the choice made on each patch, and the choice is not stated.
- *Repair:* Define 𝔉_t^(α) on each patch of Theorem 1.3 by the expression 𝔼 with ∂_σ = 0, conjugated with J_p, minus the square of the Lie derivative along ∂_τ as in Theorem 1.3(b) (it vanishes on invariant fields). Put 𝔉_t = Σ χ_α 𝔉_t^(α). Then 𝔏_u = Σ χ_α 𝔏_u^(α), each 𝔏_u^(α) u = F_t(u) = 0 on its patch, and the symbol is Σ χ_α q_u^(α) with positive real part. The rest of Lemma 3.4 is unchanged.

## C. Cosmetic points

- **C1.** `front.md` line 17: "for every real $s$ with $0<|s|\le s_2$". The rotation theta -> theta + pi/N preserves the class (N) and sends s to -s, so u(t,-s) is the rotated u(t,s) and D(t,-s) = D(t,s). Negative s gives nothing new if t(-s) = t(s) is chosen. Add a remark.
- **C2.** `front.md` line 74 says "a polynomial frame". `part5_N4096.md` line 11 says "a constant frame", which is what is used in §5.3. Correct line 74.
- **C3.** `part4_geometry.md` line 54: "on the collar with $b=\Omega_t$, because $-g(K,K)=\mathsf a\varrho^2$ and $\mathsf a$ is bounded below". This is true only on the small collar of Theorem 1.3(a), not on the region j >= 9/10 where zeta = 1. Near t_* the field K is timelike for all x only for 1-j < 0.0256 (FP). Say that "collar" means {j > 1-delta_0} with the delta_0 of Theorem 1.3(a).
- **C4.** Title and Section G: "axial". Z = d_phi + 2 d_psi vanishes only at the ring centre (x,j) = (1,0). It has no axis of codimension 2, and its orbits on j = 0 have Z_2 isotropy. Say that "axial" means "generates a U(1)", as in the rigidity theorem.

## Scenarios for a third Killing field (point 7)

- **Boost.** Excluded in Lemma 4.6(b): [T,Y] = cY with c != 0 forces the whole asymptotic part to vanish. The nilpotent case is (c).
- **Translation.** It has non-zero Z-weight (±1, ±2). Then Y(g_tt) = 0 and mu != 0 exclude it. If mu could vanish the argument would fail, but mu > 0 by Proposition 4.1.
- **Rotation not close to the torus.** Its asymptotic part must commute with the antisymmetric part of 𝓑. That part is regular because c_phi != ±c_psi (exact, and 4.05 at t = 0.9457 (FP)), so its centralizer is the torus. I re-derived the contraction argument that removes the symmetric part S; it is correct.
- **Field that exists only for a sequence s_n -> 0.** Theorem 4.7 argues by contradiction for an arbitrary sequence, so this is covered.
- **Incomplete or local field.** 𝔨(s) contains all Killing fields of the exterior; completeness is not used.
- **Limit field 𝖶 singular at the horizon.** This was my best candidate. (4.5) with the smooth right-hand side E h_* bounds the encoded covector and its first derivatives up to 𝓗. Codimension 2 then suffices for the weak equation, and W_1 is injective. No loophole.

## Consistency with known results (point 8)

- **Rigidity** gives K = T + Omega Z and at least one U(1), which is what exists. **Biaxial uniqueness** needs two U(1)s and does not apply.
- **First law and Smarr.** At first order in s all charges are unchanged, because h_* contains only the characters ±N. At second order the solution of T7 keeps kappa and Omega fixed. I did not compute M, J, A at second order.
- **Zero mode at threshold.** omega = 0 = m·Omega because theta(K) = 0. This is the usual onset of a superradiant mode. T is exactly Killing, so there is no radiation. The mode decays at least like r^-2.
- **Topological censorship.** Topology is that of the seed; the exterior is simply connected.
- **Durkee, arXiv:0812.0235.** The proved case Phi = 0 is not contradicted. The remark about general Phi is quoted correctly.

## Numerical tests (all FP, own code from hep-th/0612005 unless stated)

**T1 Seeds** (`t01`, `t02`, `t11`). Max |Ric| <= 2e-9 at 400 random points for each of 4 values of t. Omega_psi/Omega_phi = 2, kappa constant and equal to the closed form, all cone constants 1, p_1, p_2, p_3, H > 0.

**T2 P_t and best T+bZ** (`t03`). 1599 x 1599 grid clustered to all edges, 15 values of t. For t <= 0.94585: P > 0 and a timelike T+bZ at every grid point. For t >= 0.94586: P < 0 near z_*. Contact at t = 0.9458505407970484, dP_min/dt = -9.66684.

**T3 Collar** (`t15`, `t37`). -G(K,K)/(1-j) > 0 on the horizon for all t tested. K is timelike for all x only while 1-j < 0.0256 near t_* (0.049 at t = 0.9). On 1-j < 0.025 the real parts of ĝ and of its inverse are positive for all t tested (scaled minimum eigenvalues 0.33 and 0.009 at t_*). A collar with delta_0 <= 0.025 works.

**T4 Local operator, N = 4096** (`t04`, `t12`). Lowest eigenvalue of W_2/N: -0.0288 at sigma = 0.55, +0.0678 at sigma = 0.56; the next one is >= 1.8. On I the lowest real parts of W/l are >= 5.09 (tensors, j = 2) and >= 4.74 (covectors, j = 1).

**T5 Global Galerkin operator with filled horizon, axes and end** (`glob.py`, `t16`, `t17`, `t21`), at moderate N, where the document claims nothing:

| N | t_b | N(t_* - t_b) | local 1/N fit |
|---|---|---|---|
| 8 | 0.8645818 | 0.65015 | 0.66089 |
| 16 | 0.9081155 | 0.60376 | 0.60683 |
| 32 | 0.9277573 | 0.57899 | 0.57980 |

- The value tends to 0.55277. The determinant changes sign at t_b, and the next eigenvalue is far away (9.9 for N = 8).
- The N = 8 mode satisfies |tr h|/|h| = 8e-6 and |beta h|/|∇h| = 6e-6, both decreasing with resolution.
- At t_b(8), W_1 (l = 8, 16, 24) and W_2 (l = 16, 24, 32) have no eigenvalue near 0 (smallest 15.2 and 33.2). So the linear hypothesis (H_N) seems to hold already for N = 8. This is FP evidence only; it might allow a certificate at much smaller N.

**T6 Direct test of Theorem 2.1 (tensors)** (`t18_ld.py`, `t30`, `t36`, `t20`). Least squares over smooth decaying biaxial tensors, nothing taken from Part 2. sigma_min = min |W_2 h|_Y/|h|_X in the scale k = 1:

| t | 0.005 | 0.02 | 0.1 | 0.3 | 0.5 | 0.7 | 0.8 | 0.9 | 0.93 | t_*-0.553/4096 |
|---|---|---|---|---|---|---|---|---|---|---|
| sigma_min | 0.108 | 0.177 | 0.261 | 0.288 | 0.266 | 0.222 | 0.171 | 0.111 | 0.091 | 0.0797 |

- At the last t the values for increasing resolution are 0.203, 0.0855, 0.0798, 0.0797. For t <= 0.7 the table uses a single resolution.
- Surjectivity at the same t: residuals of W_2 u = f for three generic f fall from 2.3e-1, 1.3e-1, 5e-2 to 9.5e-4, 1.2e-3, 2.8e-4.
- *Correction of my own work:* my first version (`t18_j0.py`, files `t18_*.out`) lost precision near the horizon and gave 0.148 at the last t. That number is wrong and must not be used. The values above come from the corrected evaluation in the co-rotating frame.

**T7 Second-order backreaction, N = 8** (`t35`). Solving W_2 h_2 = -Q_0(h_1,h_1) for j = 0 with kappa, Omega and all periods fixed: relative residual 1.2e-1, 2.4e-2, 2.3e-3, 4.4e-3 for increasing resolution. The total DeTurck vector at O(s^2), relative to its quadratic part, is 5.2, 1.5e-1, 4.8e-3, 3.4e-4. So no conical defect and no surviving gauge vector appear at this order. The harmonic 2N was not solved.

**T8 (A1) as an operator inequality** (`t10`, `t13`). Local Hermite bases at 8 points, four of them with j >= 0.9; l = 3 to 200, some 4096. The smallest eigenvalue of form minus right-hand side is positive in all cases (>= 24.8).

**T9 Certified quantities at N = 4096** (`t07`, `t08`). The ratio in (C1) is at most 0.337 (bound 0.5). The quantities of (C2), (C3), (C5), (C6), sampled at 1800 random points of D (300 for each of 6 values of t in I), violate no bound. The residual norm in (C7), without the cutoff terms, is 4.3e-4 and 4.1e-4 (bound for the full norm 1.25e-3).

**T10 Comparison family** (`t05`, `t06`). CHT equals PS on the balanced line to 9e-40. (2.9) agrees with numerical differentiation at 5 parameter points. The Jacobian of L is non-zero at 6 values of t.

**Project scripts.** I reran every script listed in Section E, from a copy. All exit with code 0, and all stages of `certify_4096.py` report PROVED. The only changes in the copy were 16 -> 6 processes in `certify_4096.py` and `residual.py`. The exact polynomials of `ringadm.py` agree with my metric to 3e-15.

## What I did not or could not check

- **Arb and Taylor-model code**: read, not audited line by line. An error that keeps all sampled values inside the bounds would escape me.
- **No global discretization at N = 4096.** There I have the local operator, the sampled certificates and the trend from N = 8, 16, 32.
- **No nonlinear numerical solution**, only second order in the j = 0 channel at N = 8.
- **N_0** is not effective, so there is nothing to test for N >= N_0 beyond the proof.
- **sigma_min** was computed at isolated t only. For t > t_* it is not converged, and it is not needed there.
- **Part 6**: script rerun, quotations compared with the source; formulas (6.2)–(6.4) not recomputed. The proof does not use Part 6.
- **Novelty and the literature search** (`front.md` lines 110–118): no network access.
- As instructed, I did not read the other reviews, the log or the plan before writing this report. I also did not read `/workspace/prior/review.md` and `checker_limits.md`. In `/workspace/scratch/` I saw directory names and opened only my own folder.

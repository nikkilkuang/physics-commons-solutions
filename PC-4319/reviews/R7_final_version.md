# Review R7 of `solution_v7.md`

- Start: Wed Dec 30 13:46:06 UTC 2026. End: Wed Dec 30 14:50:57 UTC 2026.
- File read: `reviews/solution_v7.md`, 606 lines, sha256 `390eb150d152af8e23f4f47f20e6f1c5b957233212b5ac8aa701d35c3e4a682c` (the same at the start and at the end).
- I read all 606 lines of this file. I opened no other file in the run folder (no plan, log, README, review, script or source). My own scripts and outputs are in `reviews/scratch_R7/`.

## Verdict

**Yes: Theorem 1.2 and Corollary 1.3 are proved as stated, up to the facts listed in Section 12 and three elementary standard facts that are missing in that list (finding 1).**

I looked for an error and did not find one.

## Findings

FATAL: 0. MAJOR: 0. MINOR: 1. TYPO: 0.

**1. MINOR. The list in Section 12 is not quite complete.** Three standard facts are used but not listed.
- Line 168: "Projection to type $\ell$ is an average over $SO(3)$ with the character of $\mathcal H_\ell$ as weight". This is the projection formula from the orthogonality relations for characters. Item 3 lists only the decomposition and its completeness.
- Line 407: "the flows ... satisfy $\phi_j^t(y)\to\phi^t_\infty(y)$". This is continuity of the flow in the vector field ($C^1_{loc}$ convergence, Gronwall). Item 4 lists only smooth dependence on initial values and parameters.
- Line 413: "A compact Lie group with Lie algebra $0$ is finite." Item 2 does not contain it.

All three facts are true and their hypotheses hold where they are used. Repair: add one sentence each to items 3, 4 and 2. No proof changes.

### Remarks (not counted as findings)

- Line 289: "where Lemma 5.1(c) applies" is used for $|x|\le\frac32$. The displayed estimate in 5.1(c) is only for $|x|\le\frac12$. For larger $|x|$ the last statement of 5.1(c) (convergence to $\mathbf g_0$ on compact sets) is what is needed. It is part of the same lemma, so nothing is missing.
- Line 332: the "absolute constant $C_2$" is stated with a short reason only. I checked it: divide the geodesic between two points of the slightly changed ball into four pieces; the end points of each piece lie in one ball of the old norm.

## The places that needed special care

**Lemma 3.4 (index 0).** Correct. $\mathcal P=\mathcal L-\frac12\mathcal Z$ is formally self-adjoint, because $\mathcal Z$ is antisymmetric. No boundary terms occur, because the horizon charts are pieces of $S^4$ and $X_S$ without boundary. The test tensors in a horizon chart need not be static; the averaging argument handles this. Strong ellipticity is not used. The Douglis–Nirenberg interior estimate needs only an invertible symbol, in dimension 3 (interior charts) or 4 (horizon charts).

**Lemma 4.5 and Proposition 4.6 (kernel on Schwarzschild).** Correct for all $\ell$ and both parities. I derived (4.5)–(4.7), (A.7) and all eliminations with my own code, for symbolic $L=\ell(\ell+1)$ and a general $Y$. I also derived the full operator $\mathcal L_S$ for each mode and computed its smallest singular values. There is exactly one null vector, for $\ell=1$ even, and it equals $T^{(v)}$.

**Proposition 6.1, Step 3, several holes.** Correct.
- The cases are exhaustive. $t_j\in[m_j,1]$. After passing to a subsequence, $t_j\ge c'$ (A), or $t_j\to0$ with $t_j/m_j\to\infty$ (B), or $t_j/m_j$ is bounded (C). B1, B2, B3 cover all limits of $t_j/D_j$.
- Other holes: in B2 the limit lives on $\mathbb R^3$ minus $n$ distinct points, and Proposition 4.2 allows this. In B3 and C the other holes go to infinity. In A and B1 all holes collapse to one point.
- Horizons: in A and C the limit is taken in the fixed charts $S^4$ and $X_S$, where the norm is defined. So the limit is regular across the horizon.
- Uniformity in $s$: the contradiction sequence contains $s_j$, and $I$ is compact.
- Orthogonality: $\Theta_j$ has support in $|y|\le8$, a fixed compact set of $X_S$. After scaling the condition is exactly $\int\chi(|y|/4)\langle\tilde u_j,T^{(p_1)}\rangle dv_S=0$. It passes to the limit.
- Symmetry: $v$ is fixed by $G_{p_1}$, so $v\in\mathbb Rp_1$ by (A2). One parameter is left, and the orthogonality removes it.

**Lemma 7.1 and Proposition 7.2.** Correct. The weights give $w_0^{2-\nu}w_0^{-2}w_0^{2\nu}=w_0^{\nu}\le m^{\nu}$. The contraction works because $\varepsilon_mm^{-|\nu|}\to0$ (exponent $\frac56+\frac1{20}-\frac1{10}>0$). The map $F_s$ is the identity in the coordinates $(\tau_S,y)$ near the holes, so it respects the regularity classes, and the continuity argument is complete.

**Proposition 8.2.** Correct, with the right sign and coefficient. I recomputed all exponents: $J_3=O(m^{5/3-|\nu|})$, $J_2=O(m^{3/2+|\nu|/6})$, all errors in $J_1$ are $O(m^{3/2})$. $J_1$ was computed for eight configurations (below).

**Section 10.** Correct. Lemma 10.1 excludes Killing fields that are transverse to the boundary. The hypothesis $K_S>3$ holds on $S_a$ for small $m$ by part 5. The blow-up argument uses only $C^2_{loc}$ convergence away from $P$ and the distances to the $S_a$. Finiteness of the isometry group and the spacetime statement follow.

**Theorem 1.2 as stated.** $h$ and $N$ are smooth up to $\partial M$ by (2.2). The surface gravities are $1$ and $\frac1{4m}$ by (2.2), so no horizon has a conical singularity for its own period. $N>0$ inside because $\mathbf g$ is positive definite and $\partial_\tau\neq0$ there. Every $m<m_0$ is covered, because $m_0$ is the minimum of finitely many thresholds.

## Table of statements

"CAS" means exact computer algebra or exact rational arithmetic, "num" means floating-point numerics; both with my own code.

| Item | Confirmed? | How |
|---|---|---|
| Section 1, Lemma 1.1 | yes | by hand; enumeration of all rotations of $P$ for $n$-gons ($n=3,\dots,9,12$) and the five solids |
| Theorem 1.2, Corollary 1.3 | yes, up to the listed facts | sum of the items below |
| 2.1 lift | yes | CAS for general $h,N$ |
| 2.2, 2.3, (2.1), (2.2), 2.4 | yes | by hand; Einstein and Ricci-flat property by CAS |
| (3.1), (3.2), scaling of $\mathcal F$ | yes | by hand; num (spectral, general background): difference quotient converges to $\mathcal L$; scaling to $10^{-13}$ |
| Lemma 3.1 | yes | by hand, with the eigenvalues $1,-1,\frac12$ |
| Lemma 3.2 | yes | by hand |
| Lemma 3.3 | yes | by hand; num: both sides $0.0039259241337776$ for a background with large $E$ |
| Lemma 3.4 | yes | by hand |
| Lemma 4.1, Proposition 4.2 | yes | by hand |
| Proposition 4.3, (4.1) | yes | by hand; (4.1) by CAS; no kernel for $\ell\le8,15,30$ by num |
| Lemma 4.4 | yes | by hand and CAS |
| Lemma 4.5 | yes | by hand; fundamental solution and its flux by CAS |
| Proposition 4.6, (4.3)–(4.7) | yes | by hand; CAS with symbolic $L$; num for $\ell\le10,15,20,30,50$ |
| 5.1, 5.2, (5.1)–(5.4) | yes | by hand and CAS |
| Lemma 5.1 | yes | by hand; num for $j\le2$, $m=10^{-9},\dots,10^{-17}$ |
| Lemma 5.2 | yes | by hand; formulas by CAS; sizes by num |
| 5.3, (5.5), (5.6) | yes | by hand; $c_*$ independent of $m,s$ by num |
| Proposition 6.1 | yes | by hand; num for two holes |
| Lemma 7.1 | yes | by hand |
| Proposition 7.2 | yes | by hand; num for two holes (existence of the solution and the bound; continuity in $s$ by hand only) |
| Lemma 8.1 | yes | by hand; num for general affine $k$, a non-radial cut-off and a singular $\Psi$ (relative error $10^{-12}$) |
| Proposition 8.2 | yes | by hand; $J_1$ by num for eight configurations; full $\lambda(m,s)$ by num for two holes |
| Section 9 | yes | by hand |
| Section 10, Lemma 10.1, (10.1)–(10.4), finiteness, spacetime | yes | by hand; $\mathrm{Ric}(\mathsf n,\mathsf n)=3-K_S$ by CAS on Schwarzschild–de Sitter |
| Section 11 | not checked, except two numbers | not part of the proof; the one-hole constants with $\lambda$ ($1.745$ and $1.93$) are confirmed in the limit $m\to0$ |
| Section 12, facts 1–6 | true as stated and sufficient at each use, except finding 1 | by hand, from general knowledge |
| Section 12, tables and sources | not checked | |
| Appendix A | yes | by hand; (A.2)–(A.5) by CAS for arbitrary $N,u,\rho$; (A.7) and the eliminations by CAS |
| Appendix B | yes | by hand and CAS |

## Main numbers

**$J_1$ for $n\ge3$.** The cut-offs and $r_1=m^{1/2}$ are those of the text. All values satisfy the smallness conditions of 5.1. The table shows $J_1/(16\pi\mathsf BM_*)$ and the predicted $-\gamma/\mathsf A$.

| configuration, $m$ | $s$ | $J_1$ | predicted |
|---|---|---|---|
| triangle, $10^{-9}$ | 0.5 | $-2.914322\cdot10^{-3}$ | $-2.914365\cdot10^{-3}$ |
| triangle, $10^{-9}$ | 2 | $+1.457168\cdot10^{-3}$ | $+1.457196\cdot10^{-3}$ |
| square, $10^{-9}$ | 0.5 | $-3.449129\cdot10^{-3}$ | $-3.449181\cdot10^{-3}$ |
| tetrahedron, $10^{-9}$ | 2 | $+1.701112\cdot10^{-3}$ | $+1.701142\cdot10^{-3}$ |
| octahedron, $10^{-9}$ | 0.5 | $-4.147544\cdot10^{-3}$ | $-4.147595\cdot10^{-3}$ |
| dodecahedron, $10^{-10}$ | 2 | $+1.596304\cdot10^{-3}$ | $+1.596311\cdot10^{-3}$ |

I also ran the pentagon, cube and icosahedron, and $s=0.8,1,1.3$. In all 100 runs $|J_1-\text{leading term}|\le0.083\,m^{3/2}$.

**Two antipodal holes** (axisymmetric, $\sigma=\frac14$). (A1) and (A2) hold for this symmetry group, and Sections 5–8 do not use $n\ge3$. I wrote a spectral-element solver for (6.1) and the full nonlinear problem (7.1). Values of $c_*\lambda/(16\pi D)$:

| $m$ | $s=0.5$ | $s=0.8$ | $s=1$ | $s=1.25$ | $s=2$ |
|---|---|---|---|---|---|
| $10^{-4}$ | $-3.43418$ | $-0.74453$ | $+0.01071$ | $+0.61729$ | $+1.75608$ |
| $10^{-5}$ | $-3.48532$ | $-0.75850$ | $+0.00237$ | $+0.61160$ | $+1.75129$ |
| $10^{-7}$ | $-3.49945$ | $-0.76235$ | $+0.00010$ | $+0.61009$ | $+1.75011$ |
| $10^{-9}$ | $-3.499972$ | $-0.762492$ | $+0.000005$ | $+0.610004$ | $+1.750005$ |
| $s-s^{-2}$ | $-3.5$ | $-0.7625$ | $0$ | $+0.61$ | $+1.75$ |

The row $m=10^{-9}$ uses polynomial degree 9, the other rows degree 6. With degree 6 the row $m=10^{-9}$ changes by up to $1.4\cdot10^{-4}$. For $m\ge10^{-5}$, and for $s=0.5$ at $m=10^{-7}$, I took $r_1<m^{1/2}$, because the cut-offs of the text do not fit there. At $m=10^{-9}$ and $10^{-10}$ the cut-offs are exactly those of the text.

- Zero of $\lambda$: $s_m=0.99642,\ 0.99921,\ 0.99983$ for $m=10^{-4},10^{-5},10^{-6}$. There $A_c+\sum_aA_a/(4m)=3\int_MN\,d\mu_h$ holds up to $2\cdot10^{-9}$, $2\cdot10^{-10}$, $2\cdot10^{-11}$. This identity was not imposed.
- Constant of Proposition 6.1 in weighted $L^2$ norms, with $\lambda$, $s=1$, for $m=10^{-4},\dots,10^{-10}$: $6.24,\ 7.00,\ 7.46,\ 7.74,\ 7.92,\ 8.03,\ 8.11$ for $\nu=-\frac12$, and $8.69,\ 10.7,\ 12.4,\ 13.8,\ 14.9,\ 15.9,\ 16.7$ for $\nu=-\frac1{10}$. From one $m$ to the next the increments shrink by the factors $0.60$–$0.68$ and $0.83$–$0.84$. This fits a finite limit; it is not a proof. The values for $s=0.5$ and $s=2$ differ from these by at most 5 percent.
- Bound of Proposition 7.2: $\sup w^{-\nu}|u|/\varepsilon_m$ for the nonlinear solution, $\nu=-\frac1{10}$, is $15.6,16.2,15.9,15.5,15.3$ for $s=\frac12$, $4.41,4.35,4.32,4.31,4.30$ for $s=1$ and $6.19,5.97,5.82,5.72,5.65$ for $s=2$ ($m=10^{-6},\dots,10^{-10}$). Here $\varepsilon_m=Dr_1^{1-\nu}$ with the $r_1$ that was used; for $s=\frac12$, $m=10^{-6},10^{-7}$ this $r_1$ is smaller than $m^{1/2}$. The bound does not grow. The maximum lies in the gluing annulus.
- The constant of Proposition 6.1 without $\lambda$, $s=1$, $\nu=-\frac12$, degree 10: $4.7\cdot10^6$ at $m=10^{-4}$ and $4.2\cdot10^8$ at $m=10^{-5}$. It grows like $m^{-2}$, as expected.

**Kernels.** Smallest singular values in a weighted $L^2$ norm, highest resolution. Schwarzschild: $6\cdot10^{-15}$ for $\ell=1$ even (the next one is $0.95$); $0.18$ and $0.13$ for $\ell=0,2$ even; at least $0.98$ in all other cases. De Sitter: $0.18$, $0.60$, $0.14$ for $\ell=0,1,2$ even; at least $1.1$ in all other cases. The values for $\ell=0,2$ even still decrease slowly with the resolution. My estimate for their limit is $\frac18$, from the flat operator at this weight; I did not prove it.

**One hole, $\ell=1$ even, $m\to0$.** I computed the two limit constants with $\lambda$ in the pointwise norm $|u|$. Schwarzschild with $\Theta$: $1.7446$ ($\nu=-\frac12$) and $1.9274$ ($\nu=-\frac1{10}$). De Sitter: $1.655$ and $1.722$. The larger ones agree with the values $1.745$ and $1.93$ printed in Section 11.

**Smallness condition.** $(\beta/4)^6\sigma^2=8.4\cdot10^{-9}$ for the triangle, as printed.

## What I did not check

- The paper [McC] and all other cited papers. So I did not check the "cf." references, the table of counterparts in Section 12, the claims about what is new, or the literature statements.
- The primary sources of the textbook facts. I judged these facts from general knowledge.
- The scripts named in Section 11 and their results. In particular I did not reproduce the finite-element values for the square and the octahedron, the Schwarzschild–de Sitter test, or the one-hole constants without $\lambda$. My two-hole values have a similar size and the same trend, but they are a different problem.
- For $n\ge3$ I made no three-dimensional numerical test of Proposition 6.1, Proposition 7.2, $J_2$, $J_3$ or the final solution. There I rely on the written proof, which I followed line by line. Only $J_1$ was computed for $n\ge3$.
- My numerics have no error bounds. They use $L^2$ type norms (once a sup norm), not the Hölder norms of the text. The kernel tests cover finitely many $\ell$. The proof for all $\ell$ rests on the algebra with symbolic $L$ and on the arguments in the text.
- Lemmas 3.2, 3.4, 4.1, 7.1, Proposition 4.2, Section 9 and the arguments of Section 10 were checked by hand only.
- No explicit value of $m_0$ is claimed, and I did not try to find one.
- Section "Origin of this text" and the statements about earlier reviews.

Notes on my own runs: `s2_conformal.py` was too slow and was stopped at the time limit; `s2c_conformal_jets.py` replaces it. In `s2b_conformal_jets.py` a rounding call gave false negatives; `s2c` has exact arithmetic. `s9_kernel_svd.py` and `s17_dS_modes.py` used unsuitable norms; `s9b_kernel_reg.py` and `s17b_dS_modes.py` replace them. `s14b.py` stopped for $m=10^{-3}$, because my mesh does not allow such a large $m$. `s18_lemma51.py` shows rounding errors at $m=10^{-13}$; `s18b_mp.py` repeats this with 60 digits.

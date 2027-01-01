# Review F9_1: Corollary F9 (finite order, small horizons) and the paragraph "Small rings"

Start: Wed Dec 30 21:03:06 UTC 2026. End: Wed Dec 30 21:40:59 UTC 2026 (both from `date -u`).

**Version read:** `scratch/draft_F9/F9_text.md` (md5 0da4c08e…), `scratch/draft_F9/thmF_finite_order.py` (24a98a0a…), `solution/solution.md` (4d331e99…). No existing file was changed. My scripts and outputs (`out*.txt`): `scratch/referee_F9/`.

## Verdict: correct after minor fixes

Corollary F9, its proof and all eight numbers are correct. The second italic statement (limits Λ_j→0) is correct, and its proof works once three things are said explicitly. What must change is the text around it: "no way out" claims more than is proved, and the last sentence leaves out hypotheses.

## (a) Must fix

1. **"Small rings", first sentence** ("Exceptional parameters are therefore no way out for rings whose S² is small …"): *not justified.* F9 excludes no exceptional value. By (P1) the exceptional values are dense in (0,ε) as well; F9 only says that a mode there has order n>n₀. Proposal:
   > *Small rings.* Exceptional values of 𝓑²/|Λ| exist for arbitrarily small |Λ|/𝓑², too, and F9 does not exclude them; but only modes of high order are left there. If the throat is BTZ×S² and the horizon is C^∞, the solution agrees with extremal BTZ×S² at the horizon up to an order that tends to infinity for |Λ|/𝓑²→0 (λ fixed). (|Λ|/𝓑² is small if and only if the S² is small compared with the AdS radius; this is the regime of the thin ring candidates of arXiv:2611.26287.)

2. **"In particular, such rings are not close to an asymptotically flat ring":** true only for the kind of closeness used afterwards. Proposal: "So such rings, exceptional or not, cannot converge to an asymptotically flat ring with all derivatives up to the horizon. Precisely: …"

3. **Statement about sequences: say which coordinates and which f_j.**
   * Add to the hypothesis: r₀ independent of j, components independent of φ¹,φ², horizon data in the form (C1).
   * Say f_j∈C^∞(S²). If a term linear in φ² were allowed (as in F.1), "c_j and f_j converge" would be false in general: 𝖦(bz) *is* the first-order part of (C5) with c=hb (`tilt.py`), so only c_j+h_jb_j is determined. Such a term is not needed.
   * Say that c_j and D_Af_j are fixed by the first-order data (X_{zz}=2c_j, X_{zA}=h_jD_Af_j), hence do not depend on n₀. This is used in "Hence all Taylor coefficients …", which holds after the change of section by f=lim f_j.

4. **Last sentence (asymptotically flat ring): missing hypotheses.** (g,F) is only given for r<r₀, and Lemma F4 stands in a part with Λ<0. Proposal: "If (g,F) is the neighbourhood of the horizon in a *connected* solution (M,g,F) of the theory with Λ=0 *in which (R2) holds*, then F²=2𝓑²≠0 on all of M∖ℋ by Lemma F4, whose proof does not use the sign of Λ. So (M,g,F) is not asymptotically flat, because there F²→0. ((R2) holds for such rings under the usual assumptions: arXiv:0812.3424, or (T1)–(T3) and Lemma F6, which is proved for every Λ.)"

5. **`thmF_finite_order.py`, docstring:** "Every root found is inserted into the condition again" is not true; the code contains no such check. Delete the sentence or add the check. (The results are right, see (c) 3.)

## (b) Optional

1. **A stronger and simpler argument for the thin rings (recommended).** For ℓ=0, n=1 the elimination leaves the row (3H−4)X₇=0. So for *every* Λ<0, every λ and every H, exceptional or not, X₇=0: on a smooth type I horizon the mean of ∂_rF² over the S² vanishes at r=0 (modes with ℓ≥1 average out, a change of section does not matter). For both extremal strings that are the near zones in arXiv:2611.26287 it does not vanish: F²=6/q² at r=0 and dF²/dr=−48Q_R/q⁴, resp. −48/q³ (sympy, their coordinate r, which is regular and linear in the affine parameter at the horizon).
   For the supersymmetric ring (R=1, q=0.7, Q=2.3) the first-order coefficient of F² is negative for all six values of x that I computed. So these cannot be limits of smooth type I solutions with Λ<0 even if only the first-order data converge. F9, F2 and (R2) are not needed. This is what really shows that exceptional parameters do not help near the known candidates.
2. **Finitely many derivatives suffice** for a given limit: if (g,F) is not locally AdS3×S², its Taylor coefficients differ from those of (C5) at some finite order N (f and c are fixed at first order, then F2), and convergence of the coefficients up to order N, with their derivatives along the S², is already impossible.
3. **ε is far from uniform in λ.** ε(0.99,1)=0.00078 and ε(1.01,1)=0.0019, but ε(1,1)=0.3265, because for |λ|=1 the dangerous roots lie exactly at Λ=0. Say that the numbers hold for |λ|=1 exactly, and that "for a fixed λ" is essential. For all λ and n₀, ε≤1/3 ((P2), n=1, ℓ=3, H=2).
4. Give the sequence statement a number (part 2 of F9, or F10). The planned text in `00_header.md` cites it as "Corollary F9", but it is not part of the corollary; and there, too, (R2) for the limit should be mentioned. (Its wording "harmless in the following sense: …" is otherwise better than "no way out".)
5. "Order" in F9 means order in the sense of (C6). An invariant consequence is F²=2𝓑²+O(r^{n₀+1}).
6. Table in C.4, type I, ℓ=0, n=1: add "3H≠4, true for Λ<0". The text below the table says this only for n≥2, and it is exactly what fails at Λ=0.
7. In F.6 M denotes M∖ℋ; for (M_j,g_j,F_j) write "as in F.1".
8. In units of the AdS radius L (a²/L²=ε/(4(4/3−ε))) the numbers for |λ|=1 read a<0.284L, 0.234L, 0.203L, 0.182L.

## (c) What I checked

**1. Finiteness and ε(λ,n₀): correct for every real λ.**
* By (C2) with 𝓔=0, H=4/3+2|Λ|/𝓑² and 1/a²=2−H/2 (units 𝓑=1). So ε=(H_min−4/3)/2, where H_min is the smallest element of the finite set. Roots at H=4/3 itself are rightly left out, because Λ<0.
* (P3)=K²−(2s+4−H)K+s²−(H+4/3)s and (CS)=K²−2pK+Q with p=y²+μy+2−H/2, Q=(y²−H)(y²+2μy): leading term K², bounded coefficients, K≥(δ/2)ℓ(ℓ+1). So only finitely many ℓ remain for n≤n₀.
* I re-derived the cases of Lemma C1 (values 4L(L−2) at H=0; ℓ=1 factors): no identities, also for μ=0. At λ=0 (CS0) reads h=0 and never holds. δ is needed: the roots of (P2) with fixed n accumulate at H=4.

**2. Steps 4 and 5 up to order n₀: correct.**
* Each row of the table concerns one pair (n,ℓ), and the conditions at order n contain only this n. 𝒮_n contains only lower orders.
* *Pivots.* I ran a copy of `deform_spectrum.py btz … -v` for all six cases. The allowed pivots (n, n+1, n+2, 2n+1, n−1 for n≥2, L, L−2 for ℓ≥2, h, h²−4) and the simplest cofactors (constants, multiples of h, 5(h²−4) for ℓ=n=1) do not vanish for H∈(4/3,4). So they add no exceptional value at any order.
* *n=1.* The conditions are (P2), (P3), q(h), q(−2h) for ℓ≥1 and (h−μ)(h+2μ)≠0 for ℓ=0, i.e. (C3) and (CS0) at n=1. *ℓ=0, n≥2:* 3H(n²+n−1)>4.
* *"Suitable Gaussian null coordinates":* those of the section shifted by f, with (z,θ,φ) as in (C1). The first-order data are exactly linear in f, because f scales with ε.
* *Independent test on the 5D equations* (`own_kernel.py`: my own code of the full equations, linearised by complex step, singular values; no use of `deform_lin.py`):
  * It reproduces the gauge mode and the first-order part of (C5). (C5) solves the full equations for Λ<0 and Λ=0 (residual 2·10⁻¹⁵).
  * λ=1 and 0, n≤n₀≤4, 19 values of H in (4/3,H_min), both signs of h, ℓ≤10 (ℓ≤25 at four of them): only the expected kernel at n=1, none for n≥2. At H_min there is one more null vector (≤10⁻¹⁵).
  * λ=0, ½, 1, 1.05, 1.3, 2: all roots of (C3), (CS0) with n≤4, ℓ≤8, 4/3<H<3.95 (2904 cases, counting the sign of h) give an additional null vector (≤3·10⁻¹¹); 10768 random points away from the roots give none.

**3. Numbers: all eight confirmed** (`own_eps.py`). With h=(2/√3)x all conditions are polynomials in x with rational coefficients for rational λ; I isolated their roots exactly. Range of ℓ: each condition is at most quadratic in K, so ℓ(ℓ+1)≤K₊/(2−H/2) with the larger root K₊, bounded by interval arithmetic on 4/3≤H≤2.

| | n₀ | H_min | condition (n,ℓ) | ε | relevant ℓ |
|---|---|---|---|---|---|
| \|λ\|=1 | 1 | 1.986360003 | (CS), (1,4) | 0.326513 | ≤4 |
| | 2 | 1.812666734 | (CS), (2,5) | 0.239667 | ≤5 |
| | 3 | 1.711544000 | (CS), (3,6) | 0.189105 | ≤6 |
| | 4 | 1.645505526 | (CS), (4,7) | 0.156086 | ≤8 |
| λ=0 | 1 | 8/5 | (CS), (1,1) | 2/15 | ≤3 |
| | 2 | 1.522232968 | (CS), (2,2) | 0.094450 | ≤4 |
| | 3 | 1.479652716 | (CS), (3,3) | 0.073160 | ≤6 |
| | 4 | 1.452757797 | (CS), (4,4) | 0.059712 | ≤7 |

All are y=−h(n+1). The script agrees with my code also for n₀=5,…,9 and (n₀≤3) for λ=½, 0.99, 1.01, 1.3, 3. For n₀≤9, 1/ε grows linearly, about 1.12n₀+1.9 (|λ|=1) and 3.08n₀+4.4 (λ=0).

**4. "Small rings".**
* *Convergence:* correct with the additions in (a) 3. h_j→h≠0 because h_j²=(4/3)𝓑_j²+2|Λ_j|. D_Af_j=X_{zA}/h_j converges with all derivatives. The coefficients of order ≤n₀ in the old section are universal polynomials in f_j, its derivatives and the constants, so they converge.
* *F2 at Λ=0:* I traced the sign of Λ through Steps 0–6. It enters only through C²>0, which makes q Riemannian and is used in (F3). (F1) contains Λ with either sign; (F5), Lemma F3 and Step 6 do not contain it. In (D1) type I has Γ=1, k=h∂_z, F₀=0, so C²=h²=(4/3)𝓑²>0. The other hypotheses (same coordinates, same near-horizon geometry, C^∞ up to r=0) hold for the limit and (C5) with Λ=0.
* *Consistency:* smooth solutions with Λ=0 and this throat that are not AdS3×S² do exist (extremal string, supersymmetric ring). They have the ℓ=0 mode with n=1, which has n<1 for every Λ<0. So they are not limits, as claimed.
* *Regime:* arXiv:2611.26287 uses the ungauged string as seed and requires its length scales to be much smaller than the AdS radius. The remark is right. In the thin limit the near zone is this string rather than a ring, so (b) 1 is the more relevant statement.

## (d) Not checked

* Proposition F2, Lemmas F4, F6 and C.4 Steps 1–2 as such; I only followed the role of Λ and of the orders n≤n₀.
* For ℓ>25 and all ℓ at once I rely on the symbolic elimination (spot checks up to ℓ=60).
* The theorem of arXiv:0812.3424 on (R2). The metric of the supersymmetric ring is quoted from memory, but I checked numerically that it solves the Einstein equations.
* Whether uniform bounds on a *fixed* number of derivatives suffice in the sequence statement. The weights in Step 6 of F2 suggest it; I did not work it out.
* The other files in `scratch/draft_F9/`, except the sentences on F9 in `00_header.md` and F.7.

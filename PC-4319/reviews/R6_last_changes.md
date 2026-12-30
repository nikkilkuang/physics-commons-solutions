> Note by the author of the proof: the reviewer could not create this file and returned the report as a message. It is saved here verbatim;
> only this note was added.

# Review R6 of `solution_v6.md`

30 December 2026, 12:48 to 13:13 UTC.
sha256 of `reviews/solution_v6.md`: `f422673a450981dd34fcfe9d45b513b626f2a4eebc1479fd68a6c87af392e92e`

I did not create `reviews/R6_last_changes.md`, because my own instructions forbid writing report `.md` files. This message is the complete report and can be saved there as it is. My scripts and outputs are in `reviews/scratch_R6/`.

## Verdicts

- **Part A:** Every changed sentence that belongs to the proof is true and does its job. None introduces a circularity. I found only small omissions.
- **Part B:** The list in Section 12 is not complete, and one listed fact is too weak for its use. No listed fact is false.
- **Part C:** The eight constants are right and the script computes what the paragraph says. The sentence on R5 claims more than that output file shows, but my own computation supports it.

There are no FATAL or MAJOR findings.

## Findings

1. **MINOR, line 84:** "$c_0$ is so small that this geodesic is unique".
   - This is true, but it uses an external fact that Section 12 does not list.
   - Repair: add to fact 5 that, for metrics with uniformly bounded coefficients, small geodesic balls are convex. Two points are then joined by exactly one shortest geodesic, which stays in the ball.

2. **MINOR, line 119:** "Hence the range of $\mathcal P$ is $(\ker\mathcal P)^\perp$ in $L^2_G$".
   - The text only shows that the complement of the range lies in $\ker\mathcal P$. The converse needs $\int\langle\mathcal Pu,\phi\rangle=0$ for $u\in H^2_G$, and Lemma 3.3 covers only $C^2$ tensors.
   - The index statement for $C^{2,\alpha}_G\to C^{0,\alpha}_G$ is not at risk, because Lemma 3.3 applies there directly.
   - Repair: add one sentence, "Conversely … by Lemma 3.3 and density of smooth regular tensors in $H^2_G$".

3. **MINOR, lines 119, 330, 459:** "So $\ker\mathcal P$ is finite-dimensional … closed" and "So $\mathcal A_s^{-1}$ depends continuously on $s$".
   - Two functional-analysis facts are missing from fact 4. An estimate with compact remainder gives a finite-dimensional kernel and closed range. A bijective bounded operator has a bounded inverse, and inversion is continuous.
   - Repair: add both.

4. **MINOR, lines 391, 397, 459:** fact 4 lists only "continuous dependence on parameters".
   - "$K$ extends smoothly to $M$" needs smooth dependence.
   - Line 397 needs that a field tangent to $\partial M$ on compact $M$ has a flow for all times.
   - Repair: state both in fact 4.

5. **MINOR, lines 138, 150, 154, 174, 391, 569:** two facts are used but not listed.
   - They are the commutation of covariant derivatives (Ricci identity) and the invariance of $\mathrm{Ric}$, $\mathrm{Ein}$ and $\mathrm{Hess}$ under diffeomorphisms.
   - Repair: add both to fact 5.

6. **MINOR, line 289:** "the interior Schauder estimate on $B(x)\subset2B(x)$ applies".
   - That estimate uses coordinate Hölder norms, while the seminorm is now defined by parallel transport.
   - Repair: add that the two differ by at most $C\sup|T|$, because the rescaled Christoffel symbols are bounded.

7. **MINOR, line 448:** "Review R5 found the same behaviour with other code for one hole glued as in Section 5".
   - With $\lambda$ the file supports this: the constant is 1.37 ($\nu=-\frac12$) and 1.43 ($\nu=-\frac1{10}$) at all three $m$.
   - Without $\lambda$ the growth is visible only from $m=10^{-3}$ to $10^{-5}$. At $10^{-5}$ the last two resolutions still differ by a factor of about 18. From $10^{-5}$ to $10^{-7}$ the constant grows only about 4-fold instead of $10^4$-fold.
   - The file does not name the background.
   - My own code for one hole glued as in Section 5 confirms the claim. For $\nu=-\frac12$ it gives $3.2\cdot10^4$ and $2.8\cdot10^8$ at $m=10^{-3},10^{-5}$ without $\lambda$, and 1.36 with $\lambda$.
   - Repair: name the range of $m$ in which the growth is resolved.

8. **TYPO, line 448:** three details of the script's conventions are not stated.
   - The constant bounds only the weighted $L^2$ norm of $u$, not $m^{1-\nu}|\lambda|$. Including that term changes it only to 1.746 and 1.93.
   - $\Theta$ is cut off by $\chi(r/(8m))$, not as in 5.3. With the cut-off of 5.3 I get about 1.66 and 1.73.
   - For $\nu=-\frac12$, "1.74 for all three" should be 1.745, since the value at $m=10^{-3}$ is 1.7450.

9. **TYPO, line 119:** "applies word for word".
   - (2.1) is stated for static tensors on all of $M$. In a chart, the divergence theorem for compactly supported fields replaces it.

10. **TYPO, lines 26, 61, 65, 139:** three elementary facts are not listed.
    - They are the symmetry groups of the Platonic solids, the curvature of the unit $S^4$, and that $\mathbf g_S$ is Ricci-flat.
    - The last one follows from the text's own formula in Lemma 5.2(c) with $c=0$. I checked this by computer algebra, so a reference is enough.

## Part A in detail

- **Lemma 3.4 (line 119):**
  - Formal self-adjointness is now justified for both kinds of test tensors.
  - On horizon charts $E$ is $0$ or $3\tilde{\mathbf g}$, so $\mathcal Z=0$ there and $\mathcal P=\mathcal L$.
  - I tested Lemma 3.3 numerically with non-static tensors on a 4-torus. The asymmetry of $\mathcal L$ equals the $\mathcal Z$-term to a relative error of about $10^{-12}$.
- **Section 2.4 and Step 1 (lines 84, 289):**
  - There is no circularity. The geometry statement uses only (5.2), Lemma 5.1 and $c_0\le\frac1{16}$, never the norm.
  - $w$ has Lipschitz constant below 1.4 with respect to $\tilde{\mathbf g}$ (at most 1.26 in my samples). So $w(x')\ge0.82\,w(x)$ on $2B(x)$, and the constant $\frac14$ has ample room.
  - Balls that miss a horizon lift isometrically from the chart to $M^\circ\times\mathbb R$, so the two conventions agree. On $X_S$, $w$ is Lipschitz up to the horizon.
- **Lemma 5.1(c) (line 247):** correct. It follows from $R\ge\frac D2$, $4r_1\le\beta D$ and $\beta\le\frac14$, and gives $D\le\frac83|x|$, which is what is needed.
- **(10.3) (line 403):** correct. $\rho_a\ge\frac\mu2$ gives $\mu H_a\le1$. For $\rho_a\ge r_1$, $\mu_+H\to0$.
- **Facts 1, 4, 5 (lines 456, 459, 460):** true as stated; see findings 1 and 3 to 5.
- **Line 373:** agrees with the table at line 485.

## Part B: full list

| Fact | Lines | Listed? |
|---|---|---|
| Ricci tensor of a static metric | 54, 538, 544, 599 | yes, 5 |
| First variation of Ric and $R$ | 91–95, 111–113 | yes, 5 |
| Contracted Bianchi identity | 107, 137, 164 | yes, 5 |
| Bochner's formula | 139 | yes, 5 |
| $\nabla_X\nabla K=-\mathrm{Rm}(K,X)$; $\Delta\eta=0$ | 158, 164, 391, 405 | yes, 5 |
| Gauss, Codazzi, Riccati equations | 393, 538–544, 571 | yes, 5 |
| Conformal transformation formulas | 261, 551, 593 | yes, 5 |
| Interior Schauder and $L^2$ estimates | 119, 154, 158, 162, 289 | yes, 1 |
| Elliptic regularity (quasilinear, weak, classical) | 107, 119, 129, 137, 162 | yes, 1 |
| Compact embeddings, Arzelà–Ascoli | 119, 299–303, 405, 413 | yes, 4 |
| Index under compact perturbation | 119 | yes, 4 |
| Contraction principle | 324 | yes, 4 |
| Distribution supported at a point | 133, 156 | yes, 4 |
| $\Delta\lvert Y\rvert^{-1}=-4\pi\delta_0$ | 343 | yes, 4 |
| Maximum principle | 158, 164 | yes, 4 |
| Homeomorphisms preserve the interior | 413 | yes, 4 |
| Smooth invariant tensors in polar coordinates | 65, 77, 170 | yes, 4 |
| Peter–Weyl, Frobenius, completeness | 166–168, 197 | yes, 3 |
| Myers–Steenrod, Lie group, Lie algebra | 413 | yes, 2 |
| Linear ODEs and flows | 194, 391, 395, 397, 405, 407 | yes, 4, but too weak for 391 and 397 |
| Unique shortest geodesics in small balls | 84 | **no** |
| Finite kernel and closed range from an estimate | 119 | **no** |
| Density of smooth tensors in $H^2_G$ | 119 | **no**, not mentioned |
| Bounded inverse, continuity of inversion | 330 | **no** |
| Index count for one constraint and one parameter | 305 | **no**, elementary |
| Ricci identity | 138, 150, 154, 569 | **no** |
| Invariance of curvature under diffeomorphisms | 150, 174, 391 | **no** |
| Curvature of $S^4$; $\mathbf g_S$ Ricci-flat | 61, 65, 137–139 | **no** |
| Symmetry groups of the Platonic solids | 26 | **no**, elementary |
| Identities for $\ell=1$ harmonics | 168 | **no**, elementary |
| Fundamental solution of $\Delta+\nabla\mathrm{div}$ | 156 | **no**; follows from fact 4, and I verified it |

I did not count elementary steps: the divergence, implicit function and intermediate value theorems, Hölder algebra, pushing curves off $\partial M$ (413), extending isometries to the completion (413), and that a compact Lie group with zero Lie algebra is finite (413).

## Part C in detail

| $\nu$ | Source | $m=10^{-3}$ | $10^{-4}$ | $10^{-5}$ | with $\lambda$ |
|---|---|---|---|---|---|
| $-\frac12$ | text | 6.9e4 | 6.9e6 | 6.9e8 | 1.74 |
| $-\frac12$ | output file | 6.86e4 | 6.93e6 | 6.94e8 | 1.745 |
| $-\frac12$ | my code | 6.87e4 | 6.94e6 | 6.95e8 | 1.745 |
| $-\frac1{10}$ | text | 7.2e4 | 7.3e6 | 7.3e8 | 1.93 |
| $-\frac1{10}$ | output file | 7.18e4 | 7.25e6 | 7.26e8 | 1.93 |
| $-\frac1{10}$ | my code | 7.18e4 | 7.25e6 | 7.26e8 | 1.93 |

- Rerunning the script reproduces the stored output exactly.
- I derived the operator independently. Its coefficient functions agree with the script's to $7\cdot10^{-14}$.
- My recomputation uses a different discretisation. The norms, the pairing with $\Theta$ and the minimisation over $\lambda$ are as described in the paragraph.

## Not checked

- [McC], the cited papers and the Wikipedia comparisons, including whether the 1955 paper contains the $L^2$ estimates.
- Line 421 (`run_all.sh` and its run time) and line 497 (what R3 and R5 checked).
- The `uniform_inverse.py` numbers in the same paragraph, and the rest of Section 11.
- `modes_lib.py`: executed through the script, not read.
- The proof outside the changed passages: read once in full, not re-derived.

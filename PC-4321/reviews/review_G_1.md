# Referee report on part G (Theorem G: families of inhomogeneous near-horizon geometries)

Started Wed Dec 30 18:11 UTC 2026 (time stamps from `date -u`; end time at the bottom). Fresh reader, no previous knowledge of the project.

**Reviewed:** `solution/parts/G_families.md` (md5 7d4737d7…, line numbers refer to this version) and `solution/code/thmG_families.py` (md5 51ba86c7…).
**Read for it:** `F_global_rings.md` (all), `C_rigidity.md` (all), `D_zero_dipole_nogo.md` (all), A.0 of `A_counterexample.md`, `task.md`, the scripts `nh_reduction_check.py`, `deform_lin.py`, `deform_spectrum.py`, `thmF_modes.py`, and the report `review_C_1.md`.
**Own scripts and all outputs:** `scratch/referee_G/`. They import nothing from `solution/code`.

## Verdict

* **Part 1: correct after minor fixes.** I followed every step of G.2 and found no gap in the proof. The *statement* omits one hypothesis that Theorem F, part 2, has (issue 1).
* **Part 2: correct after minor fixes.** Steps 1–5 are complete. All arithmetic is right, and the decisive sign h/𝓑=−σ√H is right: I confirmed it by an independent linearisation of the 5D equations. The text does not contain the orientation convention on which this sign depends (issue 2).

No fatal issue. Issues 1 and 2 need one sentence each.

## Issues

1. **[must fix] Line 14 (last sentence of part 1) and line 60: a hypothesis of Theorem F, part 2, is missing.**
   Theorem F, part 2, assumes that ϱ²g is of class C³ up to the conformal boundary. Theorem G says only "an asymptotically locally AdS5 end", and A.0 defines this term with a C^{1,1} metric ϱ²g. So line 14 claims more than Theorem F gives. (The curvature argument that removes the C³ hypothesis in Corollary F1 (III) uses homogeneity.) The statement on rings in global AdS5 is not affected; it uses part 1 (a).
   *Fix A:* add "(ϱ²g of class C³ up to the boundary, as in Theorem F, part 2)".
   *Fix B (removes the hypothesis; my suggestion, please check):* let k∦v. If F=0 at some x, then Φ=0 and c̃=c+μΦ²=0 there, so c=0, which contradicts 2l∫Γ<(8/3)cq (Theorem D). So F has no zero on N_s, poles included.
   In a frame with F=E e⁰∧e¹+B e²∧e³ one has |Ric−Λg|²=4[2(E⁴+B⁴)−(7/9)(B²−E²)²]≥(44/9)(E⁴+B⁴), so it is bounded below by a positive constant on N_s. By step (ii) of the proof of Theorem F, part 2, the same bound holds on M∖ℋ. But |Ric−Λg|²→0 at an end in the sense of A.0. (On the four members tested |Ric−Λg|² lies between 4.03 and 22.8.)

2. **[must fix] Line 86: the orientation behind "in the conventions of part C" is not stated anywhere in the text.**
   Neither C.1 nor D.1 says for which orientation (C2), (C3) and (D4) hold. It is only in comments of two scripts (`nh_reduction_check.py`: ε^{vrx12}=−1/√−g; `deform_lin.py`, line 103: ε^{vrzθφ}=−1/√−g), and E.2 uses the opposite one, ε^{vrzθφ}>0. The conclusion depends on it: with the other sign of h there is a non-gauge mode with n=1, ℓ=3 at every base point, and (ii) fails. So a reader cannot check the decisive sign from the text.
   *Fix:* add to Step 2 (and to C.1, D.1): "(D4) and (C2), (C3) hold for ε^{vrxφ¹φ²}<0 and ε^{vrzϑφ}<0; part E uses the opposite orientation." An intrinsic check is (C2): type II with h=+2μ𝓑 solves the equations only for ε^{vrzϑφ}<0. The sign itself is correct.

3. **[minor] Line 159, (b): "where (P1) has infinitely many solutions" is false for some L.** At H=4J/(4+J) condition (P1) reads T n(n−1)=ℓ(ℓ+1), T=L(L+1)/2. This is a Pell equation only if T is not a square. For L=8 (T=36) the only solution is n=2, ℓ=8, because (2ℓ+1)²−36(2n−1)²=−35 factorises; L=49, 288, … are similar.
   What is needed remains true: n=2, ℓ=L always solves (P1), so N₀ never satisfies (ii). *Fix:* "(P1) always has the solution n=2, ℓ=L, and infinitely many if L(L+1)/2 is not a square".

4. **[minor] Line 49: the count of derivatives is not right as written.** (𝖣₀𝖣₀*)² contains *four* derivatives of the leading coefficients of 𝖣₀ (one of them from forming the adjoint) and three of the other coefficients. The leading coefficients contain g but no derivative of g, so C⁴ for g and C³ for F are still what is needed.

5. **[minor] Lines 15 and 139: say that 𝒫 is dense.** (P1) alone gives a dense set of H (C.2), and H↦|λ| is continuous and piecewise monotone, so 𝒫 is dense in [−4,4]. Parts C and F mention the density of their exceptional sets. Likewise, nothing is proved about the closure of Z, so no open interval of s is claimed to be excluded; one sentence would help.

6. **[minor] Line 137: "The same is true for L=5,7,9".** This is right for (i), (ii) at N₀. If families are meant, the transversality for general L is needed. It is checked only in the script (`cas`, 4): ∂_b(ν−Jθ₀)=2−J−(J+2)/(4b)≠0. Please put it in the text.

7. **[wording] Line 156: "For s=0 the values are the exact roots …; this confirms the sign".** The s=0 rows are computed from the exact formula, so they confirm nothing by themselves. The confirmation is that the numerical values for s≠0 tend to them. (I computed s=0 numerically as well, see below.)

8. **[wording] Line 157: the example for Z.** The even exponent that crosses n=2 at s≈0.08 is no obstruction for *rings*: N_s has the reflection x→−x, A→−A, so by Theorem F, part 1 (b), only odd modes matter. The odd exponent that crosses n=5 (you mention it for σ=+1) is the relevant example. It would also be worth stating that for these families part 1 (b) gives the stronger result.

9. **[wording] Line 4: "irrational value of H …, where none of the conditions … can hold".** Irrationality excludes only (P1), (P2), (CS0). (P3) and (CS) need the elimination in Step 4. Write "and none of the conditions holds there".

10. **[wording] Line 15: "there are two such families".** The proof gives at least two (L=3, σ=±1), and L=5,7,9 should give more. Write "two such families are constructed here".

11. **[wording] Symbols with two meanings.** 𝒫 is the exceptional set of λ and also the projection in (G12); this one should be changed. Also: N (geometry, n(n+1), number of nodes), φ (angle and Φ/s), V (vector field and operator V[R]), s₁ (point of I in G.2, radius in part 2), P₃ and (P3), ∂₁ (rotation in G.1–G.2, k in G.3). In G.1, "v" in k∦v should be introduced as the Killing field that vanishes at the poles.

12. **[wording] Two missing half-sentences.** (G9) uses the affine r of the Gaussian null form, r=Γ·r_(D1). In (G12) V[𝓡_φ] is defined because 𝓡_φ is odd; the same parity argument puts the values of 𝓕 into the stated spaces.

13. **[minor, documentation]** `thmG_families.py` is not listed in `code/README_codes.md`, and its commands are not in `99_reproduce.md`.

## What I verified, and how

**Part 1 (G.2), by hand, step by step**
* *Step 1.* (G2) rederived. For n≥2 the equations for α, η, β, χ̂ are uniquely solvable (factors n−1, n, n+1, n). For n=1 𝖣₀ maps into g₁(∂_r,∂_r)=0, α stays free, and the remaining freedom is exactly 𝖦(f₀). So (G3) holds; averaging over U(1) is harmless.
* *Step 2.* The symbol sequence is exact at the middle term, also on 𝒱¹₀ (ζ(e₁)=0). The mixed terms are of lower order in both equations. The Hodge argument is correct for orders 1 and 2: (𝖣₀𝖣₀*)² balances the orders, 𝖣₁𝖧u=𝖣₁𝖣₁*𝖣₁u, and so on.
  *Numerical test* (`symbol.py`): symbol computed from the full linearised 5D equations, all 20 components, at 3 points of an inhomogeneous member with 2 covectors each. Rank smb(𝖣₀)=6, nullity smb(𝖣₁)=6 on 𝒱¹ and on 𝒱¹₀, smb(𝖧) positive definite.
* *Step 3.* C⁴ and C³ suffice (issue 4). The reduction to (1−𝖯R_s)|_{im𝖯} is correct in both directions. The rank argument and the connectedness of I give (G5), so Z is countable.
* *Step 4.* (G6) rederived: ½Γγ^{ab}X_{ab}=−∇^a(Γ∇_af)+k(f), det γ=1. Hypothesis (i) is used correctly: it makes the tilt a non-trivial class, so "(ii) at n=1" is the same as m₁=1.
  *Numerical test* (`tilt.py`): 𝖦(z) built from (G2) solves my linearised equations about two members and one base point (residual ≤4·10⁻⁹), and the functional is 2.0000000000=k^z(x₊−x₋).
* The conclusion follows from Theorem F, part 1 (a), Corollary F8 and Theorem F, part 2, up to issue 1.

**Part 2, Steps 1–3**
* (Q𝒞)'=0 modulo (D4)–(D6), (G13) and (G14) by my own symbolic script (`sym.py`).
* *The branch.* Own solver (`branch.py`) that uses the integral equations (G12), not the authors' differential form. It converges to 10⁻¹⁵ and reproduces c, the range of Γ and the dipole charge of all five members. Examples: σ=−1, s=0.08: c=−0.1643444, q=−3.52013; σ=+1, s=0.04: c=0.1385111, q=6.21386. The smallest singular value of the discretised D_X𝓕(X₀,0) is 0.12 and 0.10 (σ=−1, 40 and 56 nodes) and 0.036 (σ=+1, both), so it stays away from zero, as claimed.
  The branch also exists numerically for λ=−1, 0.5, 1.7, 2.5, 3 and 3.9.
* *Full 5D equations.* Own tensor code (all-lower Riemann formula) applied to (G9): Einstein residual ≤6·10⁻⁹ and Maxwell residual ≤3·10⁻¹⁰ for the five members; |𝒞|≤5·10⁻¹¹ for the four members tested. With the opposite orientation the Maxwell residual is 2 to 3. So (G9), including ϖ, ς, κ and 𝖥, is right.
* Checked by hand: poles, equal periods, ring condition, function spaces, division by 1−x², compactness, injectivity, regularity, analyticity in s, non-homogeneity (Φ/Γ is invariant and changes sign) and q≠0 (Theorem D; numerically 1.23<1.54 in 2l∫Γ<(8/3)cq for σ=−1, s=0.08).

**The sign (independent of the scripts of C and D)**
* I linearised the 5D equations about the base points in the frame and orientation fixed by (D4), own discretisation (`modes.py`, `run1.py`, `run2.py`, `fine.py`), λ=1, both σ, both parities. In the windows around n=1,…,5 (±0.13) and 7, 8, 9 (±0.1) the exponents found are exactly the roots of (C3), (CS0) for h/𝓑=−σ√H, to 10⁻⁵, none missing and none in addition except the gauge modes at n=1. (Four roots were resolved only by a finer scan: one of each of the close pairs at 1.9807, 2.042, 4.9987, and 8.09935.) With h/𝓑=+σ√H the lists do not agree; then there would be an even non-gauge exponent exactly at n=1 for both σ.
  Examples, σ=−1, even: found 0.97205, 1.10628, 2.04264, 3.02463; the other sign predicts 0.98077, 1.00000, 2.02463, 3.04264.
* Type II, λ=½, h=+2μ𝓑 solves the 5D equations only for ε^{vrzθφ}<0. So (C2) and (D4) use the same orientation.

**Steps 4 and 5 (arithmetic)**
* By hand: (G10), (G11), 147H²−856H+1200=0, H=(428±8√106)/147, discriminant 27136=64·424 (not a square), (G15), (G16), all coefficients of (P3) and (CS), (G17), both eliminations, 53Y²−1106Y−275, the cubic polynomial and its values −146, 630, 70, −70.
* By own script (`arith.py`, `arithL.py`): exact search in ℚ(√106) finds no solution of (P3), (CS) with n,ℓ≤1200. Resultants: ∝Y(Y−2)(53Y²−1106Y−275) for (P3) and ∝m²(m−1)(m+1)²(53m³+159m²−72m−286) for (CS). With the other sign of h the only solution with n,ℓ≤300 is n=1, ℓ=3. For L=5, 7, 9: H irrational and no solution of any condition with n,ℓ≤600.
* 𝒫 is well defined and countable. ±1∉𝒫 because |λ|=1 forces H to be one of the two irrational roots, and these satisfy none of the conditions. 0∈𝒫 is right (H=20/7, n=3, ℓ=5: 60=60).

**G.4**
* `thmG_families.py cas`: ALL OK. `num` run for all five members and `follow` for one: they reproduce the table, the residual ≤3·10⁻⁹, "35 to 78" exponents and the one exception (s=0.10, even).
* *Independent discretisation* (Legendre–Galerkin with explicit regularity at the poles, K=42): all 50 entries of the five rows with s≠0 are reproduced to all five decimals. Example s=0.08, σ=−1: 0.98318, 2.00024, 3.03636, 3.99559, 5.04099 | 0.95029, 2.01980, 3.11315, 3.98141, 5.02521.
* The even exponent of the σ=−1 branch crosses n=2 at s≈0.0795.
* Kernel at n=1 with Γ^{1/2}S₁=const, own code, both base points and four members: exactly one even mode (singular value ≤2·10⁻¹¹, the next one ≥4·10⁻⁴) and no odd one, i.e. m₁=1.

**Scope sentences.** Apart from the issues above, the introduction, the paragraph after the theorem and "What part G does not cover" are accurate. In particular "By part 1 this remains true along every real-analytic continuation" is correct.

## What I did not check

* Theorem F, Corollary F8, Theorem D and the exact elimination behind the table in C.4 were taken as given. For the table I only made the numerical comparison above (orders up to 9), not a proof for all n, ℓ.
* The number of exponents in (0.4, 5.6) was not recounted with my own code; I scanned only windows around the integers.
* Fix B in issue 1 is a sketch. It relies on step (ii) of the proof of Theorem F, part 2.
* Literature and novelty.

Finished: Wed Dec 30 18:36:15 UTC 2026 (`date -u`).

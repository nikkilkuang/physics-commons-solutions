# Review K-1: part K, "Purely magnetic rings" (Theorem K, Corollaries K5, K6)

Start: Thu Dec 31 10:55:13 UTC 2026. End: see the last line.
Reviewer: independent, fresh context. I did not know the project and did not read any earlier review (I only looked at the layout of review_N_1.md). No network was used. No existing file was changed.

Files read (md5):

    215280a142c6b807b0de7fac22dcf31d  parts/K_magnetic_rings.md   (identical to part K in solution.md)
    c5d6ce9251b82154bcf7189cbd06f9de  solution.md
    4d72d40031e0be52e34d08e5428e0277  parts/C_rigidity.md
    03f722392a9e9e93f5479f0dd95e4269  parts/D_zero_dipole_nogo.md
    686ae139ee73c77372df17dc14adb767  parts/F_global_rings.md
    28fd4085b257a8abde4ae43109e20712  parts/G_families.md          (statements only)
    1bf820adf24ec5532067f2c0884d7557  parts/J_local_rigidity.md    (end of J.4 to J.7)
    f3577b5a8576b792a71edbcaa85344a3  parts/00_header.md
    76ebceea0b040ca79e744ff18b218aa1  parts/99_reproduce.md
    6038660c10630bfd4068e07ac8075e39  novelty.md
    ecacc344e8121bb56368f2b4b1d468a7  code/README_codes.md
    297effa3bc82941aa05ad8bb6ad088a9  code/thmK_equations.py
    d8eed0aa2adbe83feb347de138b68a09  code/thmK_tests.py
    5de1316e0c8d9c98b9b40d1cbe52c927  code/thmK_coincidences.py
    a3652e024cecf1a78d87a68383c53dad  code/thmF_double_cs.py
    175d685ed493bf3e323cc097381e3e05  code/deform_spectrum.py      (run, not read in full)
    0cecc0f96e54e16e6e0437485cceaf4b, 23faac28e8ac98ca702fde977ec25eb0, ab8dcd2312139bc6abbe98f12b8bdf83   code/outK/{ads,equations,flat}.txt
    b2899bb4675799f4cdee1a0cfe755488  papers/hep-th_0402149/dipolering_v3.tex
    5c8406e268f86c712e95e531566ae5ee  papers/1011.5618/dipringpaper_v2_hepth.tex
    867a71102a1a19027c4bfe6797f912da  papers/2611.26287/main.tex   (relevant passages)

Own scripts and logs: `scratch/k1/review_K/` (`own_*.py`, `logs/`; the authors' programs were run on a copy in `code/`).

## 1. Verdict

**Correct after minor fixes.** I found no gap in the proofs of Theorem K, Lemmas K1–K4 and Corollaries K5, K6, and no unstated hypothesis. The Λ=0 dipole ring satisfies every lemma that can be stated for Λ=0 and escapes exactly where the text says it does, at ∫Γy=0.

What has to be changed is in K.8 and in the introduction: one remark on the scope is wrong. It says that for the throat BTZ×S² a behaviour u~r^mP₁, m<1, is left open for horizons of low differentiability, and that this is what one should expect. That behaviour contradicts the part's own sign statement (K3). The remark is not used anywhere, but it tells the reader the opposite of what the argument gives: the theorem is in fact stronger than stated. A few other sentences say slightly more than is proved.

| Step | Decision |
|---|---|
| K.1, definition (K1), Theorem K as stated | correct |
| K.1, remark "the other sector" | correct, but the hypotheses must be named (issue 6) |
| K.2, signs (K3) | correct |
| K.2, F=α∧∂₁^♭, F∧F=0, (K4) | correct |
| K.2, identities (K5), (K6), also across the axes of ∂₁ | correct |
| K.2, Σ a smooth Riemannian 3-manifold | correct |
| K.3, (K7), conformal group, (K8) | correct (reference: issue 16) |
| K.3, (K9), continuity of β and u on the closed disc | correct, needs a word at ℐ∩{z₂=0} (issue 7) |
| Lemma K1 | correct (small additions: issues 8, 9) |
| Lemma K2 | correct (a drawing and one sentence would help: issue 10) |
| Lemma K3 and "Consequence: y≡0" | correct (issue 9) |
| Lemma K4 | correct; no solution with y≡0 is missed |
| K.6, Case 1 | correct |
| K.6, Case 2 | correct; the reduction to Steps 3, 5, 6 of Proposition F2 is legitimate |
| Corollary K5 and the remark after it | correct (issue 11) |
| Corollary K6 | correct |
| Table in K.7 | correct (recomputed) |
| K.8, Λ=0 | correct, needs more words (issue 4) |
| K.8, near-horizon geometries with Λ<0 | correct (recomputed) |
| K.8, "What is used", first half | true, needs more words (issue 5) |
| K.8, "What is used", last three sentences | **wrong** (issue 1) |
| K.8, application to arXiv:2611.26287 | correct, not overstated |

## 2. Issues

### Must fix

**1. K.8, paragraph "What is used", from "For the throat BTZ×S² the only behaviour that Lemma K2 allows …" to the end of the paragraph.**

*Problem.* The text says that u~r^mP₁(cosθ), m(m+1)=(4−H)/H<2, is allowed, so that |ξ|²~r^{1+m} with m<1; that therefore Theorem K does not exclude magnetic extremal rings with a horizon of low differentiability; and that this is what one should expect for extremal limits of dipole rings in AdS5. But this behaviour is impossible in M:

 * D=Y²−PZ=Y(Y+uZ). Near the throat Y=c₂hr(1+o(1)), Z=c₂²(1+o(1)). If u~c r^mP₁ with m<1, then uZ dominates Y for small r, so D<0 on the half of the S² where u<0, i.e. where |ξ|²>0. (K3) says D>0 on M∖R. In words: span(ξ,∂₂), and so 𝔞_p, would be spacelike there, against Lemma F6. (K3) does not depend on the differentiability of the horizon.
 * Equivalently, |ξ|²/r²~r^{m−1}→∞, so the near-horizon limit would not be BTZ×S²; "for the throat BTZ×S²" is then void. The mode is (P2) with ℓ=1 and n=m−1. For every H∈(4/3,4) one has −1<n<0: it is a relevant deformation, which grows towards the horizon. At Λ=0, H=4/3 it is marginal (n=0) and leads to the throats of the dipole rings. (m=0.884, 0.618, 0.264, 0.025 for H=1.5, 2, 3, 3.9.) It is a solution of the full linearised system, not only of (K6): with my own linearisation the σ-even kernel for ℓ=1, n=m−1 has dimension 1 and δg_vv≠0 for these four H, and dimension 0 for a nearby n. It is not a gauge mode; those have n=1.

*Correction.* The minimum is to delete these sentences. Better, replace them by the correct statement:

 > In K.6, too, finitely many derivatives suffice. If U≡0 and g converges to (C1) at a rate r^ε together with first derivatives, then u=o(r), and by (K6) u is flat at r=0 or u=c r^mP_ℓ(cosθ)+O(r^{m+ε'}) with c≠0, m>0, m(m+1)=ℓ(ℓ+1)(4−H)/(2H). For ℓ=1 m<1, because H>4/3, which contradicts u=o(r); for ℓ≥2 P_ℓ changes its sign at least twice in (−1,1), which contradicts Lemma K2; the flat case is Case 2. So there is no purely magnetic extremal ring in global AdS5 with a horizon of finite differentiability (say g∈C³ up to ℋ) either. The mode r^mP₁, the only one with a single change of sign, is a relevant deformation of BTZ×S². So one should expect that extremal limits of magnetic dipole rings in AdS5 have no near-horizon geometry of the form (D1) at all (heuristic).

I checked the algebra, the exponents and the two contradictions. The regularity statement is a sketch: which C^k is needed for D.1, for (K11) and for the expansion of u (the usual shift of contours, with the operator P₀ of Case 2) must be worked out by the authors if they want to claim it. (I expect that the existence of the near-horizon limit in C²_loc is enough, with a three-cylinder argument in place of the contour shift, but I have not proved this.) It would also merge Cases 1 and 2 into one argument.

*Consequence elsewhere.* The same expectation appears at the end of J.6 ("One should therefore *expect* that such rings, if they exist, have a horizon at which the metric is not C¹") and in F.7 (e) ("this is probably the generic situation: … a generic ring with this throat is not even C¹ at the horizon"). These passages look only at the modes ℓ=0 and ℓ=2 with 0<n<1 and do not mention the mode (P2), ℓ=1, with −1<n<0, for which the throat BTZ×S² itself is lost. They are not theorems and nothing depends on them, but they should be brought into agreement with K.8.

### Should fix

**2. Introduction, first paragraph: "we show that it has no counterpart in global AdS5".** This is more than is proved: a counterpart with an electric field or with rotation along the S², or with a horizon that is not smooth, is not excluded. Proposed: "we show that it has no purely magnetic counterpart with a smooth horizon in global AdS5 (Theorem K; assumptions (𝖠1), (𝖠2))".

**3. Introduction, second paragraph: "its nodal domains extend from the horizon to infinity, where the signs are known".** Domains of {u>0} may end at the axis R of ∂₂ instead, where u=+∞ (the proof of Lemma K2 allows this: 𝖯₊ contains R̂). Proposed: "extend from the horizon to infinity or to the axis of ∂₂, where the signs are known".

**4. K.8, "Λ<0 is essential in Lemma K3 only".** The statement is true and it is the most important consistency check of the part, but as written the proofs use Λ<0 or the AdS boundary in four more places, so the reader cannot see it. Add the replacements for Λ=0:
 * (K8), 𝖯₋, 𝖯₊: with ξ=∂_t+Ω∂₂ at infinity, u→(1−Ω²ρ₂²)/(Ωρ₂²), ρ₂=|z₂|, which decreases from +∞ to −Ω<0; add the arc ρ₂∈[0,∞] to the disc. The cyclic order is the same.
 * Lemma K1 (iii), κ>0: for Λ=0 κ=F²/3≥0 and κ≢0 suffice. κ≡0 is impossible: the integrals over [x₋,x₊] of the first two equations (K11) would give k=0 and then C=0, while C²>0 by Q''=−2C² and Q>0 inside, Q(x_±)=0.
 * Lemma K4, case Z'=c₁≠0: for l=0 Q is a quadratic polynomial, so |Q'(X₁)|=|Q'(X₂)|, and the regularity condition |Q'(X_i)|=2T(c₁X_i)^{3/2} gives X₁=X₂, a contradiction.
 * K.6, Case 1, ℓ≥3 from H>4/3: for H=4/3 the equation is ℓ(ℓ+1)=(n+1)(n+2), so ℓ=n+1≥2, and P_ℓ still has at least two changes of sign.

   The result for Λ=0 is then: y≢0, y≤0, (Q/y)'=½, so y=2Q/(x−x₀) with x₀>x₊, and Γ/Z=const·(x−x₀)². This is the dipole ring: for μ=½ Γ/Z∝(13x+14)² in the coordinate x∈[−1,1] of hep-th/0402149, in which the inner axis is x=+1; so x₀=14/13>1 after x→−x. Say this; it shows that the proof excludes for Λ=0 exactly what it should.

**5. K.8, "So Theorem K holds for every conformal boundary metric with these properties".** Lemma K1 (i) is proved with the *constant* boundary value β_∞=arctanΩ+2πm, so this is not immediate. It is true; add:
 * replace β_∞ by β|_ℐ̂: min(0,min_ℐ̂β)≤β≤max(0,max_ℐ̂β). By (K9) β extends continuously to the end of ℐ̂ on R̂, with a finite value of Y/Z=b/a. So, if g(ξ,∂₂)>0, β|_ℐ̂ takes values in a compact subset of [2πm,2πm+π/2), and (𝖠2) gives m=0. If g(ξ,∂₂)≡0 on ℐ, then β≡0 and k=0, as in (iii).
 * u=+∞ at ℐ∩{z₂=0} needs −ϱ²P>0 there. This follows from F.6 (iii): the timelike T∈𝔞 is aξ+b∂₁ there and g(ξ,∂₁)=0, so |ξ|²<0.
 * |ξ|² may vanish on intervals of ℐ̂. Only the order matters: every point with u<0 comes before every point with u>0.

**6. K.1, remark "the other sector": "So for λ=0 rings that are symmetric under φ¹→−φ¹ with either sign for A are excluded".** For one of the two signs this is Theorem K, which needs (𝖠1), (𝖠2). Add "with (𝖠1), (𝖠2)", and say that "symmetric" means that the reflection is an isometry that maps F to F or to −F.

### Suggestions

**7.** (K9) at the points of ℐ∩{z₂=0}: there the plane z₁=const meets 𝔹 only in one point. Say that one uses coordinates (t,ϱ,arg z₁,z₂) of the manifold with boundary M∪ℐ, in which the z₂-discs lie in {ϱ=const}. Then the argument is right with ϱ²g∈C¹.

**8.** Lemma K1 (i): say that |∇β| is bounded on supp η near R (β is smooth there and supp η stays away from ℐ). With this the term is even O(δ²·δ^{-1}·δ²)=O(δ³).

**9.** Lemma K3 divides by k in U. For a general N as in the lemma k≠0 follows from the integral of the second equation (K11), 2∫κΓ=k²∫Z/Γ. The same equation is used in Lemma K1 (iii) before it is stated; put (K11) before Lemma K1 or make this a separate line.

**10.** Lemma K2 (ii): the paths may touch the arcs ĉ± of ∂𝖡̂, so the closed-disc version of the crossing statement is used (glue a collar to the disc and prolong the ends of the paths). Add a drawing; this is the point that every reader will check. For example:

      |z₁|
       |
       * <- ℐ∩{z₂=0}, u=+∞
       | `-.                              order on ∂𝖡̂:
    R̂  |     `-.   𝖯₊ (u>0)                x₋, x₁, x₂, x₊ | ĉ₊ | 𝖯₋ | 𝖯₊ (rest of ℐ̂, R̂) | centre | ĉ₋ | x₋
   u=∞ |        `.
       |          \   𝖯₋ (u<0)            u(x₁)<0<u(x₂): x₁–𝖯₋ and x₂–𝖯₊ cross          (excluded)
       |  x₋.--.x₊ |                      u(x₁)>0>u(x₂): x₁–𝖯₊ and x₂–𝖯₋ are nested     (allowed)
       *---/ ℋ̂  \--*--> |z₂|
     centre ĉ₋    ĉ₊

**11.** K.7, "the characteristic polynomial of the second sector is q(hn)q(−h(n+1))": add "up to non-vanishing factors". With symbolic ℓ and n the program prints 16·q(hn)q(−h(n+1)); for n=1 it prints 16·q(h)q(−2h)/(L(h²−4)), L=ℓ(ℓ+1), i.e. without a factor that does not vanish for H<4. A reader who compares the output with the text will stumble over this.

**12.** K.7, "Particular values of λ": for rational λ≠0 there is an exact necessary condition for a coincidence with (P1) or (P2). There H and K are rational and q(νh)=R+S·μh with rational R, S, where S=0 implies R=−4K≠0; so μh∈ℚ, and H/3 must be the square of a rational number. This explains why so few values are found and makes a longer search easy. With H=4L/(2m+L), L=ℓ(ℓ+1), m=j(j+1), j≤10⁴, odd ℓ≤20001 there are 47 such H, and with n'≤2000 no further coincidence for |λ|=1 or ½. ((P3) is not covered by this argument.)

**13.** Tests: `thmK_tests.py flat` tests only the first equation (K6) and only one extremal ring. Good additional tests, which I made: both identities (K5) on non-extremal dipole rings, and on Kerr–AdS5 with one rotation (class (K1), Λ<0, F=0).

**14.** For u=rU(x) the first equation (K6) on (D1) reads (Q(Z/Γ)U')'=−2C²(Z/Γ)U, which is y'=−(2kZ/Γ)U. This is a check of (K11) by (K6) in one line and worth a remark.

**15.** Say that F≡0 is included in the theorem, and that the local solutions (C5), (C8) have P≡0; so the global fact P<0 on R is really needed in Case 2 and no argument at the horizon alone can replace it.

**16.** Give a reference for "every compact subgroup of a connected Lie group is conjugate to a subgroup of a given maximal compact one" (Cartan, Iwasawa, Mal'cev).

**17.** K.6, Case 2: say that u and ln(𝖶/𝖶₀) are smooth functions on the S² (|∂₁|/(a sinθ) is smooth and positive at the poles), so P₀ acts on functions on S² and the perturbation term has no singularity at the axes.

## 3. Answers to the seven points

1. **K.2.** (K3): on M' det Gram(ξ,∂₁,∂₂)=−|∂₁|²D<0 by Lemma F6; the sign of |∂₁|² is constant on the connected set M' and positive near the axes; at axis points and on R non-degeneracy gives the rest. The hypotheses are those of Lemma F6 (via F7). F has no 𝔞^⊥-component because ι⋆F=0, and none in 𝔞∧𝔞 because of Step 1 of F6; with (K1) F=α∧∂₁^♭, so F∧F=0. I derived R^i{}_j=−½|G|^{-1/2}∇_m(|G|^{1/2}G^{ik}∂^mG_{kj}) on the orbit space and (K5) from it, without the authors' program. In (K5) D^{-1}(Y∇P−P∇Y) is a smooth vector field on M∖R, because D>0 there; so its divergence vanishes on the axes of ∂₁ by continuity. ℝ×U(1) (ξ,∂₂) acts freely and properly on M∖R (the isotropy group at an axis of ∂₁ is the circle of ∂₁), so Σ is a smooth manifold.
2. **K.3.** Correct. The identity component of the conformal group is the covering of SO₀(4,2) with maximal compact subgroup SO(4); the centraliser of the torus is so(2)³; α≠0 by F.6 (iii); Ω₁=0 because g(∂₁,ξ)=0. (K9) needs only that ϱ²g is C¹: Z needs continuity, and Y needs the first derivatives of an invariant 1-form that vanishes at z₂=0. Uniformity in x in (K7) gives continuity at the horizon poles. m=0 follows from cosβ≥0 and β→0 at ℋ. Y>0, Z>0 and k>0 follow as stated.
3. **Lemma K2.** Correct. The cut-off function (u−ε)₊ has compact support in 𝖡₀, also at the centre and at the two ends of R̂. The order on the circle is x₁, x₂, 𝖯₋, 𝖯₊ (drawing in issue 10). x₋ is the pole of the inner axis. K.5 uses exactly the excluded pattern u(x₁)<0<u(x₂), and for ℓ≥3 (already for ℓ≥2) ±P_ℓ contains both patterns. I could not construct a counterexample (section 4). The hypothesis "at most one change of sign on ℐ̂, in this order" is needed: without it the pattern does occur.
4. **K.5, Lemma K4.** (K12) and the boundary terms are correct. y(x_*)>0 with y(x_±)=0 gives y'(x₁)>0, y'(x₂)<0 for some x₁<x_*<x₂, so U(x₁)<0<U(x₂). Lemma K4: from QY₁'−Q'Y₁+Y₁²=0 one gets Z''=0 wherever Z'≠0, so the two cases are exhaustive (c=0 included). In the case Z'=c₁≠0 the cubic has the third root to the right of the interval and the two regularity conditions contradict each other. y≡0 has no other solution.
5. **K.6.** Case 1: □(r^mP_ℓ)=0 on (C1) is H m(m+1)=(2−H/2)ℓ(ℓ+1), m=n+1; correct. Case 2: (K6)₁ is linear and homogeneous without zeroth-order term, the unperturbed operator is ∂_s²+b₁∂_s+Δ_{S²} with constant b₁, so Lemma F3 applies with V=ℂ, and Step 6 needs only flatness of u and a perturbation O(e^{ε₁s})(|u|+|∂u|). Then P=0 near ℋ, P≡0 by Lemma F4 and connectedness, and P<0 on R is the contradiction.
6. **K.7.** The action of σ on the amplitudes and the gauge modes is right; n=1 is covered; Proposition F2 and Lemma F4 are used with their hypotheses. c₁=0 follows from |∂₁|²≠0 at points of R. Corollary K6: all pairs are treated; the identity of two functions m_{ν,L} forces L=L'; the only identity with (CS0) is (n,ℓ)=(1,1), n'=2, i.e. h=−2λ/√3, which lies in the range exactly for 1<|λ|<√3. The table is right.
7. **K.8.** See issues 1, 4, 5. The statements about hep-th/0402149 (N=3, ν=0, regular degenerate horizon, balanced), 1011.5618 (analytic extension also of extremal dipole rings) and 2611.26287 (quotation at line 3247 of main.tex; the "magnetic null wave" is purely magnetic at leading order) are correct.

*Unstated hypotheses:* none found. *Contradictions with other parts:* none. The solutions of part A have the boundary ℝ×S¹×S² and are dyonic; Theorem G concerns near-horizon geometries only, and those that are purely magnetic violate Lemma K2; (C5), (C8) have P≡0. The quoted earlier results (D.1, Theorem D, C.1–C.4, F2, F3, F4, F6, F7, (C7), (F10), (F12)) say what part K takes from them.

## 4. What I checked, and how

*By hand:* (K3)–(K10); the Ricci identity and both divergences, also on AdS5; (K11) from the near-horizon limit of (K6) (issue 14) and on (C1); (K12); (QY₁'−Q'Y₁+Y₁²)'=0; the cubic; the exponents; the series of m_{ν,L} and the factor (L−L')(LL'+4−ρ²); the entries h=−√3 ((P1) with n=2, ℓ=3: K=3; μh=−2; q=9−9=0) and H=192/49 of the table; the Λ=0 versions in issue 4.

*Identities (K5) on own examples:*
 * Emparan's N=3 rings, typed from the LaTeX source, (μ,ν)=(0.3,0.2), (0.6,0.05) (not extremal), (0.5,0): both divergences ≤5·10⁻³⁹, single terms up to 362.
 * Kerr–AdS5 with one rotation (Λ<0): both divergences ≤10⁻¹³⁷, R^ξ{}_ξ=R²{}₂=−4/L².
 * Lemma K1 (i) on Kerr–AdS5, (a,r₊)=(0.3,0.6), (0.7,0.4), (0.9,2), (0.2,0.25), L=1: 0<Y/Z<Ω and D>0 on the whole grid.

*Lemma K2, attempts at a counterexample:* div(𝗐∇u)=0 on a square that models the orbit space, with random strongly varying weights, also degenerate at the horizon. In 250+350 runs with boundary values as in the theorem the signs from the inner to the outer pole were +, −, or +− (173 times), never −+. Controls: with the signs on ℐ exchanged −+ occurs (26 of 250); with +,−,+ on ℐ −+ occurs in 60 of 120. So the test can see violations, and the hypothesis on ℐ is essential.

*Near-horizon geometries, Λ<0:* own shooting code, branches L=2, 3 (four amplitudes each) and L=5 (three): |∫Γy|≤8·10⁻¹⁵ with ∫Γ|y| up to 2.27; C²Γ−k²Z has exactly L zeros. Lemma K4: 200000 random cubics, the ratio of the two regularity conditions is always >1.

*Λ=0 dipole ring (50 digits), μ=0.05, 0.3, 0.5, 0.8, 0.95:* D>0; 0<Y/(ΩZ)<1; |ξ|² changes its sign exactly once on each of 41 curves, from − at the inner to + at the outer axis; near-horizon data (μ=½): (K11) with l=0, (K12)=0, y≤0. So the ring satisfies Lemmas K1 and K2 and (K12), and only ∫Γy=0 fails.

*Linearised system for Corollary K5:* own linearisation of the 5D equations about BTZ×S², σ-odd sector. The background satisfies the field equations. The greatest common divisor of the maximal minors is q(hn)q(−h(n+1)) times a non-vanishing factor for ℓ=1, 2, 3, both with symbolic n and for n=1. Single minors with a non-vanishing cofactor: ℓ=0: −n(n+1), times (hn+2μ)(h(n+1)−2μ); ℓ=1: −n/(2h²), for n=1 −1/(2h²); ℓ=2, 3: −n²(n+1)/4, for n=1 −½. So the odd kernel is trivial if and only if (CS), resp. (CS0), fails, with the same sign convention for μ.

*Table (own code, floating-point filter confirmed with 80 digits; n≤150, odd ℓ≤151, n'≤2000, all of (P1)–(P3), (CS), (CS0)):* λ=1: h=−√3 and 8√3/7; |λ|=½: h=±8√3/7 with n'=15 (h>0), 14 (h<0), ℓ'=153; λ=0: exactly the 17 listed values; 𝓑²/|Λ|=2/(H−4/3). Pairs (b), n,n',ℓ,ℓ'≤40: none for λ²=1, ¼, 9/100, 37/10; H=2 and 3/2 for λ=0; only h=−2λ/√3 for λ²=2 and 5/2. None of 3024 pairs (ν,ℓ), (ν',ℓ') with ℓ≠ℓ' gives identical functions m_{ν,L}.

*Issue 1:* r^mP₁ solves (K6)₁ on (C1) for m(m+1)=(4−H)/H; the σ-even kernel of my linearised system (`own_evensector.py`, 40 digits) has dimension 1 for ℓ=1, n=m−1 at H=1.5, 2, 3, 3.9, dimension 0 at n=m−0.93, and dimension 1 (gauge mode) at n=1; the same for ℓ=2 with its own exponent; with u=0.1·r^mP₁ and c₂=1 D<0 at the outer pole for r<4·10⁻¹⁰, 10⁻³, 0.02, 0.05 at H=1.5, 2, 3, 3.9.

*Authors' programs (on a copy):* `thmK_equations.py`: all lines True. `thmK_tests.py flat` and `ads`: the numbers of outK. `thmK_coincidences.py 1 150 151 2000`: 22724 values, 2 coincidences, as in the table. `thmF_double_cs.py 1 40 40`: none. `deform_spectrum.py btz … -v`: sectors as quoted.

## 5. Not checked

 * The proofs of D.1, Theorem D, F2, F3, F4, F6, F7 and of the theorems quoted there (as agreed), and Theorem G.
 * The table in C.4, except the σ-odd sector for ℓ=0, 1, 2, 3 and the mode (P2) for ℓ=1, 2 at four values of H. For ℓ≥4 Corollary K5 relies on the authors' elimination with symbolic ℓ, whose factor I only compared.
 * Coincidences beyond the stated ranges.
 * The regularity needed for the stronger statement proposed in issue 1.
 * Novelty of the result.

End: Thu Dec 31 11:43:47 UTC 2026.

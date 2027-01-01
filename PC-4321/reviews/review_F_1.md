# Review of F.2 (Proposition F2, Lemma F3, steps 0-6) and Lemma F4

Text reviewed: `solution/parts/F_global_rings.md`, version of 30 Dec 11:52 (md5 6e5ff0a3...). For the setting: D.1 with (D6), (D9); C.1, C.4 Step 1; also B.1 (B3), A.3, C.2-C.5 as far as F.2 refers to them.
I did not read log.md, plan.md or other reviews. Test scripts: `scratch/review_F2/` (t1-t10).

## (a) Verdict

**Correct after minor fixes.** I tried to break every step and found no gap. One sentence of step 3 is false as written (issue 1; harmless for the proof), and a few facts that the proof needs are true but not stated.

## (b) What was checked, and how

### 1. Steps 0 and 1: smooth frame components, closed system. OK

* *Smoothness (by hand).* With t = ln r the frame has constant structure constants in the (e0,e1)-part ([e0,e1]=e0) and those of S^2 otherwise. So connection, curvature and covariant derivatives are universal rational expressions in 𝗀 and its D-, X-derivatives, with det 𝗀 = -det γ. No explicit r occurs. F(e0,e_a) = -r^{-1}∂_aA_v is smooth because A_v=O(r) (C.4, Step 1). For N the components do not depend on r.
* *(F1) (test t7).* I verified these identities on random 5D jets (generic Lorentzian metric, generic closed F; residuals about 1e-14):
  □F_{bc} = ∇_bJ_c-∇_cJ_b+Riem∗F with J_b=∇^aF_{ab};  □∇F = ∇□F+∇Riem∗F+Riem∗∇F;  □Riem = ∇∇Ric+Riem∗Riem.
  Inserting the field equations: J = const·ε∗F∗F, so ∇J = ε∗F∗∇F and ∇∇J = ε∗(∇F∗∇F+F∗∇∇F); ∇∇Ric = F∗∇∇F+∇F∗∇F. With ∇F and Riem in U, all of this is at most first order in U and of degree one in ∇U. The Chern-Simons term does not spoil closure.
* *C^2>0 (test t2).* From the v-rho Einstein equation of (D1), for **arbitrary** constant k (k∥v, k∦v, k=0):
  (QΓ'/Γ)' = -2C²+2lΓ+|k|²/Γ+(8/3)Φ²/Γ+(4/3)Qγ^{ij}a_i'a_j'. Every term is smooth on S², so the integration is legitimate and C²>0.

### 2. Step 2: derivatives of y. OK

(□_{g1}-□_{g2})U2 contains y∂²U2, ∂y∂U2 and U2∂(Γ1-Γ2), hence y, ∂y, ∂²y. 𝒬1-𝒬2 at fixed U2 contains y and ∂y. Nothing higher occurs, because Riem is itself an unknown. This is what (F2) says. Flatness of W and y, with all D- and X-derivatives and uniformly on S², follows from equality of the r-derivatives at r=0.

### 3. Step 3: isothermal coordinates, poles, P0. OK, except for one false sentence (issue 1) and one omission (issue 2)

* *(F3)*: g^{ρρ}=C²ρ²/Γ, g^{ρx}=0, g^{xx}=Q/Γ (t2). θ_N/b is the distance from the pole in the metric Γ^{-1}γ, so (θ_N,φ¹) are smooth polar coordinates at both poles and identify the section with the round sphere.
* *Existence and decay (by hand)*: the conjugated form is ≥(1-ε1²-small)‖∇ζ‖² on H¹0(S) by the Poincaré inequality, and e^{-ε1 s}𝖿∈L² since ε1<ε. Lax-Milgram and local estimates give the claim. Growth at s→+∞ is allowed and irrelevant. ds-ds_N is O(e^{ε1 s}), hence integrable at -∞. Odd reflection of η gives smoothness at the axes.
* *Numerical test (t6, spectral)*: for a perturbation e^{0.7s} the ratio |η/sinθ|e^{-0.7s} stays at 0.10-0.12 for -15≤s≤-3; for e^{1.6s} the decay is only e^{s}. So min(ε,1) is the right threshold.
* *S at the poles*: at a pole S is a rotation-invariant form with S(ds,ds)=0 and S(dθ,dθ)=0, so it vanishes. With E=Euler field and R=∂_φ, a smooth invariant S with these zeros is b(ϖ²)∂_s⊙R+γ(ϖ²)E⊙R-β(ϖ²)R⊗R near a pole. So S=Z⊗∂_φ+∂_φ⊗Z with Z=S^{sφ}∂_s+S^{θφ}∂_θ+½S^{φφ}∂_φ, which is even smooth. In t6 S^{φφ} stays bounded next to the pole (0.2265, 0.2240, 0.2192 at the three nearest nodes, where 1/sin²θ is about 415 at the first).
* *Exact removal of S*: S^{ij}∇_i∇_jW = 2[Z(∂_φW)-(∇_Z∂_φ)W] with ∂_φW=MW, M constant. This is exact, including the s-dependent part of S. It matters: a leftover e^{ε1 s}∂²W could not be absorbed in step 6.
* *P0 explicitly for scalars u=e^{imφ¹}f on any throat (D1) (t10)*:
  (Γ/b²)□ = ∂_s²+Δ_{S²}+(C/b-2imk¹/(bC))∂_s+(Q'/(2b√Q)-cotθ)∂_θ-m²(Γγ^{11}/b²-1/sin²θ)-imk¹/b².
  The coefficients are s-independent and bounded at the poles, also for the extreme Kerr string throat.

### 4. Step 4: (F5), (F6), (F7). OK

* *(F5)*: derived by hand (B=½𝓛_{∂r}g, B_{ir}=0, Riccati equation) and tested in the frame, for generic functions in exact arithmetic (t1): (D+w)(D+w-1)𝗀_{ij} = ½((D+w)𝗀)_{ia}γ^{ab}((D+w)𝗀)_{bj}-2R(e_i,e1,e_j,e1) with w=2,1,0. A copy of the author's script also returns True. See issue 3 for the meaning of g^{kl}.
* *(F6)*: 2τ∫|u|²s_t e^{-2τs}J dt ≤ ∫(2|u||Du|+C|u|²)e^{-2τs}J dt; the boundary term at r2 has the good sign. D is replaced by D+w or D+w-1 at the cost of ‖u‖, harmless for large τ.
* *(F7)*: ‖D²y‖≤C‖W‖ (from the equation), ‖DXy‖≤(C/τ)(‖∂W‖+‖W‖), ‖XXy‖≤(C/τ²)(‖∂²W‖+‖∂W‖+‖W‖). No integration by parts in x is needed, so the x-dependence of the weight at fixed r is harmless. In t9 all six scaled constants stay between 0.3 and 4.3 for τ=5,...,40.

### 5. Lemma F3. OK

* *Multiplicity*: 𝓗=⊕_a L²_{m_a}(S²), one harmonic for each l≥|m_a|, so multiplicity ≤dim V. P(n) maps 𝓗 to itself because P0 commutes with U(1). Without equivariance dim𝓗1 would grow like j and the argument would fail; it is used correctly.
* *(F9) and case (i)*: |n|+y≤2|n+y| for Re n>0. The perturbation has norm O(1/|η|) relative to n²-Y², for all τ≥1 and not only on good lines. |n|/|η|≤Cτ gives the second estimate.
* *Case (ii)*: the segment Re n∈[j,j+1], |η|≤η0 lies in |n-n0|≤2η0+½<R. In |n-n0|≤4R one has |Re n-y|≥Y0-4R-½ on 𝓗2, so P22 is invertible with j-independent bounds. P11=O(j) because |n-y|=O(1) and |n+y|=O(j) on 𝓗1. The Schur complement and its 11-block are used correctly.
* *Jensen/Harnack*: M and c are j-independent; at most log2(M/c) zeros in radius 2R; |n-z_i|≥2R on the outer circle; Harnack factor (2R+R)/(2R-R)=3; excluded projections have total length ≤2δN1<½. All correct.
* *Numerical test (t3, t5)*: matrix pencils with 2-4 weights and random smooth equivariant B1, 𝒟 that are not small. G=sup_η‖(|n|+Y)P(n)^{-1}‖ on the best sampled line in [j,j+1]:

| coefficients | j | G |
|---|---|---|
| b0=1 | 10, 20, 40, 80 | 7.5, 7.6, 7.6, 7.7 |
| b0=6 | 80, 160, 320, 640 | 62, 71, 60, 61 |
| b0=10 | 80, 160, 320, 640, 1280 | 312, 238, 190, 163, 156 |

  The constants can be large (one strip, b0=10, j=40, gave 844) but do not grow with j. ‖|n|²P^{-1}‖/τ, ‖Y²P^{-1}‖/τ and |n|‖YP^{-1}‖/τ are bounded as well (tested for j≤80).

### 6. Step 6. OK

* Laplace transform and Plancherel are legitimate, since χW is flat at -∞ and zero for large s; ∂_s→n without boundary terms.
* Powers of τ. The y-terms contribute C𝒳/τ in total (one power to spare). The term e^{ε1 s}(|W|+|∂W|) has **no** power to spare and is absorbed only by the smallness of r2. This works because the first line of (F8) has no loss.
* Region r2/2<r<r2: it carries [P0,χ]W, the difference between W and χW in (F7), and the cut-off terms in e^{ε1 s}∂W. All are ≤C_We^{-τs_*}. Order of choices: r2 first, then j.
* Conclusion: ‖W‖_{L²(s<s')}≤(C/τ)e^{τ(s'-s_*)}→0 for every s'<s_*. Then y=0 by the ODE along x=const.

### 7. Lemma F4. OK

* g^{ij} (indices transverse to K) is positive definite iff K is timelike, so K-invariant harmonic functions with prescribed independent differentials exist locally, and so does t with K(t)=1. The signs in da=-ι_KF and ι_K(F-da∧dt)=0 are right.
* *Structure (t8)*: R_{ab}+½g^{cd}∂_c∂_dg_{ab}-∂_{(a}Γ_{b)} and ∇^aF_{ab}-g^{ac}∂_a∂_cA_b+∂_b(∇·A)+(∂_bΓ^c)A_c do not depend on the 2-jet of (g,A). So in harmonic coordinates and Lorenz gauge the Maxwell equation contains no second derivative of the metric at all. The system is block diagonal, which is more than the text claims.
* Morrey's theorem as quoted in arXiv:0704.2508 (Theorem 1.1 there: second-order system, analytic in all arguments, det of the symbol ≠0, C^{2+μ} solution) applies.
* Compatibility of charts: g^{-1}+βK'⊗K' is positive definite for large β iff K' is timelike, and K' is analytic in the first chart. The argument also covers two charts belonging to the same K.

### Interface with F.3 (only what F.2 must deliver)

The near-horizon data do not change under a change of section (κ=0). In the coordinates of a section {v=½f} with f∋cφ² the components are invariant under ∂1 and ∂2'. D^{(n)}=0 for n≥1 together with equal N gives a flat difference of g and of F. So Proposition F2 applies as used in F.3, part 1 (ii) and part 2 (i). In "Consequence for part C" the exact solutions are analytic at r=0 and in Gaussian null form, so the application is legitimate.

## (c) Issues

1. **Minor (false statement, no effect on the proof).** Step 3, first sentence: "the inverse metric g1^{-1} defines a metric q3 on (0,r0)×S²". This is wrong if k has a ∂1-component large enough for an ergoregion. From (D1), det q3^{-1} ∝ C²Γ(Q+ΓP²ω²)-(k¹)²PQ. For the extreme Kerr string throat (the starting point of part B) this is ∝ x⁴+6x²-3: q3^{-1} is Lorentzian for |x|<0.681 and degenerate at |x|=0.681. By continuity the same holds for the part B horizons close to that throat (small ε); I did not test the particular k∥v horizons listed in F.5. The proof only uses the tensor q3^{-1} and the 2D quotient q, which is Riemannian since C²>0.
   *Repair:* say "a smooth symmetric tensor q3^{-1}, not necessarily definite", restrict to small r, and add that ∂1-equivariance is needed here for ellipticity, not only for the multiplicity bound.
2. **Minor (missing sentence).** Step 3, passage to (F4): only boundedness of S is stated, but (F4) needs the error O(e^{ε1 s}).
   *Repair:* "S-S_N=O(e^{ε1 s}) with all derivatives and vanishes at the poles, so Z-Z_N=O(e^{ε1 s}); the same holds for the other first-order coefficients and for replacing θ_N by θ in their arguments."
3. **Minor (ambiguity).** (F5): g^{kl} must be the block of the inverse of the full 5-metric (g^{vv}=g^{va}=0, g^{ab}=γ^{ab}). With the inverse of the 4×4 matrix (g_{ij}) the identity is false (t1).
4. **Minor.** Steps 3 and 5: W takes values in a subbundle E⊂S²×V (tensors tangent to S²), while P(n) acts on all V-valued functions.
   *Repair:* extend the lower-order coefficients with the orthogonal projection V→E; take V complex with a U(1)-invariant inner product and an equivariant embedding S²⊂ℝ³.
5. **Minor.** Lemma F3 (ii): state the order of the constants (b0, η0, R, Y0, then M, c, N1, δ), the condition j0≥4R+1 (so that (F9) holds in the whole disc), that zeros are counted with multiplicity, and that ‖𝖤^{-1}‖≤C/j follows from the lower bound on |𝖿| through the adjugate matrix.
6. **Minor.** (F8)⇒(F10): ∂²w contains ∂_s∇w. Add |n|‖∇u‖≤½(|n|²‖u‖+‖Δu‖).
7. **Minor.** Step 6: say that the constants in (F4), (F7), (F10) do not depend on r2∈(0,r2⁰] nor on τ. Otherwise "choose r2 small and then j large" is not justified.
8. **Minor.** Statement of F2: add "for the same Λ, λ and orientation". For C²>0 replace the parenthesis on k∥v by the frame-independent identity in item 1 above.
9. **Minor (optional).** Lemma F4: "block triangular" can be replaced by "block diagonal"; say that t is one of the harmonic coordinates and that β is chosen locally.
10. **Minor.** "Consequence for part C": F2 treats r≥0 only. For a horizon that is smooth from both sides apply it also to r≤0 through (v,r)→(-v,-r), which preserves the Gaussian null form.
11. **Typo-level.** Symbols with two or more meanings inside F.2: C (constant of (D1) and generic constant), S (strip and tensor), N (near-horizon geometry and number of zeros), 𝗀 (metric components and 𝖿/∏(n-z_i)), y (metric difference, l+½, coordinates y^i). In Lemma F4, Morrey's theorem is Theorem 1.1 (not "Theorem 1") of arXiv:0704.2508.

## (d) Not checked

* Theorem F itself, F.3 parts 1 and 2 beyond the interface above, F.4-F.6, and the code `thmF_modes.py`.
* That (D1) is the general U(1)²-invariant near-horizon geometry (D.1 and the papers quoted there); I only found the reduction plausible.
* Theorem C, its table and exceptional sets; the proofs of Corollaries C2 and C4 (Nomizu's theorem included).
* Morrey's original theorem and the papers of Müller zum Hagen; I used the statement quoted in arXiv:0704.2508 (local copy).
* The numerical tests support the analytic checks; they are not proofs. Lemma F3 was tested with random coefficients, not with the actual B1, 𝒟 of the full system for U.

# Referee report 1 on part E ("Theorem E", R×U(1)×SO(3), all |λ|≤1)

Read: `parts/E_cohomogeneity_one.md`, `code/thmE_cas.py`, `code/thmE_series.py` only. Theorem A taken as given.
Own scripts: `scratch/review_E/` (names in brackets below).

## Verdict: correct after minor fixes

* **Theorem E itself (D ≡ ln a on [0,R) for 0<|λ|≤1) is proved.** I found no wrong step in E.2–E.6. Every formula there was confirmed independently, by code or by hand.
* **The consequence "not asymptotically locally AdS5" has a gap (issue 1).** It is true, and a short argument closes it (given below), but it does not follow from D=const on [0,R) alone.
* **The boxed statement needs its qualifier |λ|≤1 (issue 2)**, and the last sentence of the regularity remark does not follow from the theorem (issue 3).

First incomplete step in reading order: E.1, line 17 ("Consequently … everywhere"). First incomplete step inside the proof: E.3, "Tilt" (issue 4).

## Issues

**1. [gap, closable] E.1, lines 17–19: D is controlled only on the Gaussian null patch [0,R), and the patch can end at finite R where the spacetime is regular.**
This is the generic case, not an exotic one:
* type II, tilt c≠0: e^{2B}=(1+cw₁r)²−c²h₀r² always has a positive zero because h₀>w₁². Example λ=1/2, l=𝓑₀²=1, c=1: R=0.5674, and there −det(orbit metric)=h₀r²=0.414>0, a regular Lorentzian orbit;
* (E6): R=π/(2√2|α|); type I with cw₁<0: R=1/|cw₁|.

The worry is real. For λ=1, H=3 the solution with a *rough* horizon (D-mode r^0.80, no tilt) has a patch ending at r≈0.47 with D−ln a≈0.24, and a locally AdS5 region lies *beyond* it (D'L→1.0000, K_{θφ}L²→−1.0000, L²=4/l). The same local spacetime with tilt c=4 has R=∞ [r8].

*Repair.* Where the R×U(1) orbits are Lorentzian use g=dρ²+G_AB(ρ)dx^Adx^B+e^{2D}dΩ², dρ=dr/√f, −det G=f e^{2B}. For det G≠0 the field equations are a regular analytic ODE system, so D(ρ) is analytic and D≡ln a continues through e^B=0. The orbit space of the domain of outer communication (DOC) is an interval. It can end at an axis of U(1). It cannot contain a null orbit: that would be an invariant null hypersurface separating horizon and infinity, which causal curves cross in one direction only. Hence D≡ln a in the whole DOC, K_{θφ}=1/a²>0 there, and no AdS5 end exists. (Checked numerically for six solutions continued past the patch: D constant to 4·10⁻⁷ or better, no AdS5 region [r11].)

**2. [minor, but necessary] Box in E.1, line 19: "if and only if λ=0" must say "for |λ|≤1".**
For every |λ|>1 the statement D≡const is *false*, so nothing is proved there. Take y=2μ𝓑₀/w₁=−2, i.e. H=μ², possible exactly for 1<|λ|<√3. Then y(y+1)=2, x=(x₁,0,α) is allowed, and
D−ln a = −2α²r²/(5−4/(3H)) + … . For μ=3/2, 𝓑₀=1, w₁=−3/2, l=11/24, 1/a²=7/8, α=1 the exact series is −(54/119)r²−(7983018/35190085)r⁴−…; it satisfies all reduced equations and the constraint [r13, r13b]. The leading coefficient also matches numerical integration at λ=1.02, 1.1, 1.3, 1.5, 1.7 [r14]. For |λ|>3/2 there are in addition modes a_z~rⁿ with n=|y|−1≥2, which are C²/C¹ and again give non-constant D (integrated for λ=1.7 and 2 [r12]).
So the hypothesis |λ|≤1 is sharp, which is worth stating next to "(|λ|≤1 enters here)" in E.6. In the cases I integrated (λ=1.02–2) the S² collapses and AdS5 is not reached, so the boxed claim may still hold there, but not by this proof.

**3. [minor] E.1, Remark on regularity, lines 23–25: "The theorem says that this is unavoidable" does not follow.**
The theorem says that D≠const is incompatible with (g∈C² *and* F∈C¹). That hypothesis can fail with g∈C² and bounded curvature: for 1<y<2 (always so for |λ|=1, λw₁𝓑₀>0) the mode a_z~r^y gives g_zz−1~r^{2y}, but F_rz~r^{y−1}∉C¹. The claim survives only because these solutions happen to have D≡ln a. For every y>0, y≠½, there is the exact type-I solution

    g = dϱ²/(w₁²ϱ²) + 2ϱ dv dz + (1+c₁ϱ−kϱ^{2y})dz² + a²dΩ²,   F = β d(ϱ^y)∧dz + p vol,   k = 2β²y/(2y−1)

(sympy, all 20 components [r5]; checked against the ODE in the Gaussian null gauge [r9]; y=1 is (E6)).
The list of modes is also incomplete: for −2<y<−1 the regular a_z mode rⁿ, n=|y|−1∈(0,1), is not null and sources D at second order, D−ln a = (2/3)(1+2y)/(2n(2n+1)−1−4/(3H))·a_z² ~ r^{2n} (coefficients confirmed to 5 digits [r12]). Its divergence is r^{2n−2}, not r^{n−2}.

*Repair.* Either write "for λ≠0 a non-constant D violates g∈C², F∈C¹", or prove the stronger and true statement "0<|λ|≤1 and D≢const ⇒ R_{rarb} unbounded". Sketch: bounded R_{rarb} gives bounded B',D' (Riccati) and bounded P (R_rr=2e^{−2B}P²). In t=ln r the system has constant coefficients up to O(e^t), so Y=Y₀+O(r^ε) and no mode with n<1 is present. Then argue as in E.5–E.6, comparing in case 3 with the family above for equal x₁ and equal lim r^{−y}a_z. This would also strengthen the theorem to "g∈C² suffices". (I verified the family and the exponents, not every line of this sketch.)

**4. [minor] E.3 "Tilt", lines 51–54, used in E.5 (line 88) and E.6.1–2: invariance of the horizon data is used but not stated.**
Add: w̃₁=ñ[g(ξ,ζ_c)]=w₁, Ẽ₀=F(ñ,ξ)=E₀ (since F(ζ_c,ξ)=0), 𝓑̃₀=𝓑₀, ã=a. True, and checked in 12/12 cases.

**5. [minor, wording] Lemma E1 and its uses.** "Same horizon data" must include l, μ, p, so that Q=a²E₀ and J=a²w₁ agree. In E.6.3 the lemma is applied to the smaller system with a_z≡0; say so.

**6. [minor, wording] Setting, lines 10–13.** Two facts worth one line each:
* the regularity assumption is chart-independent: dr/dx and the shifts of v,z are algebraic in g_ab(x), so C²/C¹ in any adapted chart gives C²/C¹ in the Gaussian null chart;
* f>0 for r>0 is automatic, since (Uf')'=2Uα̂>0.

**7. [cosmetic]**
* Complement: Theorem A must be read for all signs of (E₀,𝓑₀); for τ<0 the side r>0 is the interior (S² collapses there), so only τ>0 gives an AdS5 exterior.
* E.6 end: for cw₁<0 the side r>0 is the inner side of extremal BTZ.
* `thmE_cas.py` line 86 prints an unfinished formula for a_v' (the computed value 0 is right).
* `thmE_series.py` calls itself an "independent check of Theorem E", but it starts from the reduced equations and sees only formal power series, so it cannot detect rⁿ modes.

## Answers to the questions asked

1. **Setting: correct.** Averaging the section function works (compact group commuting with ξ). S² admits no invariant one-form. dF=0 makes F_vz constant, and R_vv=0 on the horizon against the source 2F_vz²e^{−2B} gives F_vz=0 (checked exactly). w(0)=0 holds because ξ is normal to the horizon. The regularity assumption is natural (classical solution up to the horizon) and used correctly.
2. **Reduced equations: correct**, including the Chern–Simons terms.
3. **Horizon data and (E2): correct.** Also dr/dr̃=√((1+cw)²−c²f e^{−2B}) exactly.
4. **(E3), C¹ claim, block structure, spectrum, Lemma E1: correct.** The Gronwall step at r=0 is sound, because the common Y₀ gives Z=O(r) and ⟨Z,JZ⟩≤0 removes the 1/r term.
5. **Type II: correct** (characteristic polynomial, (E5), both other roots <2h₀).
6. **Type I: correct in all cases**, including y≤−1. (E6) is an exact solution for both signs of α, and the argument a_z≡0 for 1<y<2 is sound.
7. **Complement: correct.** Curvature formulas K_{θφ} and R_{rarb}: correct. Overstated: issues 1–3.
8. **Numerics support the theorem** (next section).

## Independent checks

| check | method | result |
|---|---|---|
| (a),(b),(c),(m),(i), constraint [r1] | own Ricci/Maxwell–CS code, exact rational random 2-jets, stereographic S² | 72/72: all 20 components vanish; without the constraint only E_rr≠0 |
| λ=1 is minimal supergravity [r5] | BMPV solution inserted | solves the equations iff \|λ\|=1 |
| (E2) [r2] | geodesic equation solved as exact series, metric and F pulled back; 4 backgrounds (2 type II, λ=0 with D'(0)≠0, (E6)) × 3 tilts | 12/12 |
| J [r3, r3b] | own 𝒢; exact characteristic polynomial and ranks of J, J² at rational points | 75/75 as in the text, 0 semisimple; inner product constructed in 165/165 applicable cases |
| root inequalities [r15] | 2·10⁵ random data per type, 0<\|λ\|≤1 | no violation; (E5) to 10⁻⁶; \|y\|<2 |
| (E6) and general-y family [r5, r9] | sympy in 5D; ODE integration | exact; D−ln a <2·10⁻¹⁵ |
| K_{θφ}, R_{rarb} [r9] | exact jets | 8/8 each |

**Item 8, exponents [r4].** Random perturbations in all 8 directions of the full nonlinear ODE in t=ln r, 80-bit arithmetic, Prony fit; the matrix N is not used. Exponents found in D−ln a:

| λ | data | exponents of D |
|---|---|---|
| 1 | type I, H=1.4, 2, 3, 3.9 | 0.98404, 0.88444, 0.80171, 0.76170 |
| 0.2, 0.4, 0.6 | type II, l=𝓑₀² | (0.20657, 0.99320), (0.16738, 0.96955), (0.09397, 0.91491) |
| 0.8 | type II, l=5𝓑₀² | (0.0106, 0.95027) |
| 0 | type II, l=𝓑₀² | (0.21880, **1.00000**) |

They agree with the text's m_± to 5–8 digits (fewer for the smallest exponents). For λ≠0 the exponent 1 occurs only in B and a_z (the tilt). A second code from my own equations in proper-distance gauge, using neither (a)–(i) nor the text's gauge, reproduces them to 5–7 digits, except the small exponents of type II, which agree to 2–5 digits [r10].

**Item 8, direct search for smooth solutions [r6].** Spectral least squares on [0,1] with D(1)−ln a=0.02 imposed and the tilt fixed. RMS residual for polynomial degree K:

| case | K=6 or 8 | K=48 |
|---|---|---|
| λ=0, type II | 3·10⁻¹⁵ (K=8) | 1·10⁻¹⁵ |
| λ=1, type I, H=2 (both signs of w₁) | 6.7·10⁻³ | 3.7·10⁻³ |
| λ=0.5, type II | 9.5·10⁻³ | 4.3·10⁻³ |
| λ=0.3, type II | 5.2·10⁻³ | 2.1·10⁻³ |

Exponential convergence for λ=0, with B'(0)/D'(0)=0.6000000000 and 0.3103448276, exactly Theorem A's 3a²l/(3a²l+1). For λ≠0 only slow algebraic decay (about K^−0.3 to K^−0.4), i.e. no smooth solution.

**Global behaviour [r7, r8].** For λ≠0, extremal solutions with an AdS5 region do exist but have rough horizons. For λ=1, H=3: −(D''+D'²)=2.5·10⁴, 1.0·10⁷, 4.1·10⁹ at r=e^−10, e^−15, e^−20. For λ=0 it stays at −0.0837.

## Not checked

* arXiv:0708.2402 (no network): neither its exponents nor the claim that its solutions are of this kind. My own λ=1 solutions do behave as the remark describes.
* Theorem A (taken as given) and the text of parts A and D. My λ=0 runs with τ>0 (l/𝓑₀²=0.3, 1, 5) did reach AdS5.
* Item 8 is numerical evidence at sampled parameters, not a proof. The strengthened statement in issue 3 is a sketch.
* Run limits: five exploratory runs hit time-outs of 100–200 s, beyond the one-minute guideline, and multithreaded BLAS probably exceeded 3 cores briefly. Their unfinished cases are not used above.

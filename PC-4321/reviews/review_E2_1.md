# Referee report 1 on part E, second version ("Theorem E / Corollary E2 for all λ≠0")

Start: 2026-12-30 16:12 UTC

Read: `E_cohomogeneity_one.md` (all of it, concentrating on E.1, E.6, E.7 Steps 4–5), the conventions in parts A and D, `thmE_cas.py`, `thmE_series.py`, `thmE_monotone.py`.
I also read the earlier report `review_E_1.md`, to see what had been covered. The derivations and scripts below are my own (`scratch/reviewE2/ref/`).
Line numbers refer to `E_cohomogeneity_one.md`.

## Verdict: correct after minor fixes

**I found no gap in Theorem E or Corollary E2.** Every formula of E.6 and every case distinction in Lemmas E2 and E3 is right, and Steps 4 and 5 of E.7 close the argument.
What needs fixing are side statements in E.1 (issues 1–3) and a few missing sentences (issues 4–7).

## Answers to the six questions

1. **(E9)–(E14): correct**, including signs and the constants (0, 0, 0, −J/2, 0). V²q=−κJX holds with J=a²w₁. Derived by hand and confirmed exactly with my own 5D code and on power series.
2. **Lemma E2: correct.** For y>0 the sup argument is sound. For y<0 the start at points with |a_v|=A and the open–closed argument are sound. In step 2 all cases are covered (r₀=0; δ'(r₀)=0; δ'(r₀)>0), also if components accumulate at r=0.
   The regularity assumption enters exactly where the text says: a_v=O(r²) needs F∈C¹ and E₀=0; δ=O(r²) needs D∈C² and m₂≠2h₀.
3. **Lemma E3: correct.** Zeros of G_vz and G_zz do no harm. They do occur (numerically G_zz runs from about 1 down to −4·10³…−5·10⁴, and G_vz changes sign), but the proof only divides by V and det G, and uses Y≠0 only where X=0, where det G<0 guarantees it. An interval of timelike orbits is enough, provided it contains the orbits near the horizon (issue 5). I also have a second, independent proof (issue 8).
4. **|λ|>1 in the second case: correct; |λ|=1: correct.** N, y(y+1), J₃ and its eigenvalues y−2, −y−3 are right. For |λ|=1, y²∈(4/3,4) excludes y=1 and y=−2, so a_z≡0 and Lemma E1 for the subsystem gives BTZ×S² or its near-horizon geometry. This is a statement about the solution on [0,R) and its continuation.
5. **E.7: correct.** D≤ln a holds on all of M, and Step 5 is right (totally null ⇒ dimension ≤1 ⇒ fixed points ⇒ trivial isotropy representation ⇒ trivial action near ℐ). The standing assumptions suffice. Two sentences are missing (issues 4 and 6).
6. **Claims without proof: two in E.1** (issues 1 and 2). "Collapses at a finite distance" is not quite what the script shows; it can, however, be proved (Supplement).

## Issues, by importance

**1. [minor gap in a side statement] E.1 lines 28–29, "The second case occurs"; E.2 line 52.**
The convergent series solves (a),(b),(c),(m),(i). A solution of the field equations must also satisfy S'+B'²+2D'²+2e^{−2B}P²=0, which line 52 calls "not needed". That is true for Theorem E, but not for this existence claim. Neither the text nor `thmE_series.py` checks it.
The claim is true. *Fix:* add the analogue of (I1),(I2) of part A. With

    con := ½f'S + f(2B'D'+D'²) − [(3/2)l + e^{−2D} − 𝓑² − E² − ¼e^{2B}w'² + f e^{−2B}P²]

every solution of (a)–(i) satisfies (U²f·con)'=0 and 2con+f(S'+B'²+2D'²+2e^{−2B}P²)=0. As U²f·con→0 for r→0, the last equation holds. (Checked exactly.)

**2. [statement does not match the script] E.1 lines 29–30, "Numerically it collapses at a finite distance (… eight horizons with |λ| between 1.02 and 4.11)".**
 * The script stops at D−ln a=−2.5, i.e. at S² radius 0.08a. It shows strong shrinking at finite distance; the collapse is an extrapolation.
 * "It" refers to the family just described (y=−2, 1<|λ|<√3), but five of the eight horizons are not in it: y=−3, −3, −4, −6, −3.5 with |λ|=1.73, 2.43, 2.12, 4.11, 2.14. The one with y=−3.5 is not even smooth (a_z~r^{2.5}), only C²/C¹.

*Fix:* say "shrinks to 0.08a at a finite distance" and name the values of y; or drop "numerically" and use the proof in the Supplement. My own runs follow 49 horizons (|λ| from 1.0002 to 10.4) down to D−ln a=−40 at finite distance.

**3. [incomplete, easy to strengthen] E.1 line 28: existence is stated only for 1<|λ|<√3, while the theorem says "possible only for |λ|>1".**
The second case occurs for *every* |λ|>1, so the bound is sharp. Take y=−N, N≥2 an integer. It is admissible iff N/2<|λ|<√3N/2, and these intervals cover (1,∞). There a_z=αr^{N−1}+…. For N≥3 the recursion is singular only at order n=N−2, and there the right side vanishes because (m) is linear and homogeneous in a_z; so α is free. (Exact series for N=2,…,7, constraint included.)

**4. [missing sentence] E.7 Step 4, line 205: why (E8) holds on all of 𝖡°.**
"The normals of the orbits are integrable" is not the relevant property. A 4-dimensional orbit could a priori also be R×SO(3), with isotropy group U(1), and then (E8) would fail.
*Fix:* "At an interior point of 𝖡 the isotropy group acts trivially on the normal line, so the isotropy type is locally constant, hence constant on 𝖡°. So all these orbits are R×S¹×S² as near the horizon, and the flow of the invariant unit normal gives (E8). F(ξ,∂_z)=0 and p=const follow from dF=0."

**5. [wording] E.6 lines 126 and 130.** "What follows holds on every interval of 4-dimensional timelike orbits …": the constants in (E9),(E10) are the limits at r→0, so the interval must contain the orbits 0<r<ε. Lemma E3 and Step 4 do assume this. *Fix:* add it here.

**6. [wording] E.7 Step 5, line 211.** p∈ℐ is a boundary point of M∪ℐ, and Bochner's theorem is usually stated for interior points. *Fix:* one line. Averaging a boundary chart χ over SO(3) gives an invariant map with derivative dχ_p at p (the representation is trivial); it is injective near p, so SO(3) acts trivially there.

**7. [convention] E.2.** The signs of the μ-terms in (m),(i), and so in (E9)–(E13), presuppose ε^{vrzθφ}>0. The text does not say so; it is only implicit in the script (Levi-Civita symbol in the order v,r,z,θ,φ). The results do not depend on it (λ→−λ, z→−z).

**8. [optional, shorter proofs]** These also served as my independent check of questions 3 and 4. With k:=∂_s ln√(−det G), (E9)–(E11) give

    (R1)  ∂_s(X+a_v²) = kX,        (R2)  (∂_s a_v)² = −κJX²/V² + 4κ²e^{−4D}a_v².

 * *Lemma E3 (β):* as κJ<0, (R2) shows ∂_sa_v≠0 wherever a_v≠0. So a_v∂_sa_v>0 on all of I, whatever X does. While X<0 we have q<0, so ∂_s(Vk)=V(2l−(2/3)q+(4/3)p²e^{−4D})>0 and, as Vk→0 at the horizon, k>0; so X+a_v² decreases from 0, and X<−a_v² cannot return to 0.
 * *|λ|>1:* in case (β) |a_v|=A near r=0, so (E15) gives r|a_v|'≤(|y|+Cr)|a_v|, i.e. |a_v|≥c r^{|y|}. With a_v=O(r²) this gives |y|≥2, and y²=4μ²/H<3μ²=4λ² gives |λ|>1.

**9. [cosmetic]**
 * Symbols with two meanings: J (constant; Jacobian in E.4), Y (vector in E.4; G_vz), X (G_vv; a vector in Step 3), M (function in Lemma E2; spacetime), κ (in (E2); μp), h (f=r²h; boundary metric).
 * Lines 34–35, "there are more solutions": the text gives only linearised modes. In t=ln r the reduced system is autonomous, so the unstable-manifold theorem gives the solutions.
 * `code/thmE_planar.py` (line 39) was not among the files. I recomputed the planar exponent from N at μ²=1, 1/a²=0, l=4: n(n+1)=2−2b²/9, which is the quoted α.

## Supplement: in the second case the S² always collapses at a finite distance

*Claim.* In case (β) let s₊ be the end of the maximal interval on which the solution continues in the form (E8) with det G<0. Then s₊<∞, D→−∞ for s→s₊, and R_{μν}R^{μν}→∞.

*Proof.* Let Δ=√(−det G), W=Δe^D, dσ=e^{−D}ds, u=ln a−D>0. The trace of the AB-equations plus (E14) gives (R3) ∂_s[V(k+∂_sD)]=V(3l+e^{−2D}), and V(k+∂_sD)=W_σ→0 at the horizon. So W_σ>0 and W_σσ=(1+3le^{2D})W.
 *(i) s₊<∞.* g:=W_σ/W satisfies g_σ≤1+3la²−g², so g≤g₁ for some constant g₁. (E14) reads u_σσ+gu_σ=F(u)+(2/3)|q|e^{2D} with F=−e^{2D}φ(D)=(4/3)p²e^{−2D}−1−le^{2D}, which vanishes at u=0, increases, and grows like e^{2u}. As u_σ>0, u_σσ≥F(u)−g₁u_σ. If the solution existed for all σ, then u→∞ (because (Wu_σ)_σ≥F(u(σ₀))W and W→∞), then u_σ≥εe^u, and u would blow up at finite σ. So σ is bounded, and s₊−s=∫e^Ddσ≤a∫dσ<∞.
 *(ii) D→−∞.* Otherwise D is bounded below. Then W, W_σ, V, 1/V and ∫k ds are bounded. Let b=|a_v|, x=|X|. As W_σ>0, k>−∂_sD>0. So by (R1) x>b² and (x/b²)'≤k x/b², so x≤Cb². If b is bounded, then so are x, q, ∂_sD, k, ∂_sa_v; Y'=kY−JX/V−2a_z∂_sa_v and (E11) with |X|≥const>0 bound Y, a_z and G_zz, and the solution could be continued. If b→∞, then (R2) gives b'≤Cb², so b≥c/(s₊−s) and |q|≥c/(s₊−s)², and (E14) gives −∂_sD≥c/(s₊−s)−C, so D→−∞ after all. Both are contradictions.
 The Ricci eigenvalues satisfy R^θ_θ−R^s_s=2(p²e^{−4D}−q)→∞. ∎

## What I verified, and how

All scripts are in `scratch/reviewE2/ref/`. `./run_all.sh` runs the first eleven (80 s, outputs in `out_*.txt`). "Exact" means rational arithmetic.

| command | what | result |
|---|---|---|
| `check_reduction.py` | (a)–(i) ⇔ all 20 field equations, random exact 2-jets, own Ricci/Maxwell code, stereographic S² | 12/12 |
| `check_firstint.py` | orbit-space form, second derivatives from the 5D equations: (E9)–(E14), constants, (R1)–(R4), constraint, the formulas for Y', a_z' | 15/15 each |
| `check_misc.py` | propagation of the constraint (40/40); (E6) for 8 parameter sets, both signs of α (residual 2·10⁻¹⁴); N for types I and II, (E5), J₃, planar exponent | all confirmed |
| `own_series.py`, `constraint_order.py` | exact series for y=−2,−3,−4,+1,+2, most with tilt: limits of all first integrals, (E12), (E13), constraint, −(54/119)a_z'(0)²r² | all confirmed |
| `full5d_on_series.py` | second-case series inserted into the 5D equations | residual of order r¹², as expected from the truncation |
| `own_ode.py` | **test of the theorem, \|λ\|=1.04, 1.30, 1.56, 1.73:** (a)–(i) in the null chart, tilts of both signs | D'<0, X<0, q<0, a_va_v'>0 throughout; chart ends at e^B=0 with D−ln a between −0.10 and −0.29 |
| `orbit_full.py` | full second-order system, no first integral used, through G_zz=0 and zeros of G_vz, down to D−ln a=−2 | all signs persist; (E9), (E10), (E13) to 2·10⁻⁶ or better |
| `scan_collapse.py`, `collapse_proof_check2.py` | 49 horizons to D−ln a=−40; the inequalities used in the Supplement (11 horizons) | finite distance in all; inequalities hold |
| `second_case_all_lambda.py` | issue 3; and a_z≡0 with the D-mode rⁿ, n<1 | series exist for N=2..7; the rough solutions reach AdS5 for every λ, so the regularity assumption is essential |
| `spectral_rest.py mu H sign target` | search for smooth solutions with D(1)−ln a=±0.02 prescribed; no horizon expansion used | y=−2 (\|λ\|=1.30, 1.65) and y=−3 (1.73): shrinking S²: residual 10⁻¹² to 10⁻¹⁴; growing S²: stays ≥3·10⁻³. y=−1.73 and y=+2: neither sign converges (≥6·10⁻³) |
| `spectral_az.py mu H sign` | \|λ\|=1: smooth solutions with a_z(1)=0.1? | H=1.6, 3 and both signs of w₁: only slow decay of the residual (6·10⁻⁵ to 2·10⁻¹ at degree 20), no exponential convergence; controls y=1, y=−2: 10⁻¹³ |

By hand: (E2), all of Lemmas E2 and E3, the proof of Theorem E, E.4, and E.7 Steps 1–5.
The author's scripts were run once (`thmE_cas.py` 1,3,4,5; `thmE_series.py I-s`; `thmE_monotone.py`); outputs are as described, and my distances agree with the eight printed ones to 4 digits (`collapse_proof_check.py`).

Two apparent failures in my own checks were artefacts, and I resolved them. The constraint seemed violated at the last order of the tilted series (truncation: the order moves with the cut-off). In `collapse_proof_check.py` k+∂_sD seemed to change sign (cancellation; it disappears when W_σ is integrated directly, `collapse_proof_check2.py`).

## Not checked

* The cited papers (no internet), i.e. what arXiv:0911.4518 and arXiv:0708.2402 state.
* Theorem A (taken as given).
* The numerical runs are evidence at sampled parameters, not proofs. The spectral search can stop in local minima, so "no convergence" is weaker evidence than convergence.
* Run times: one exploratory run was stopped by its 175 s limit, above the two-minute guideline.

End: 2026-12-30 16:47 UTC

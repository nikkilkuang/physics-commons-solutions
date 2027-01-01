# Review of part L (Theorem L), Lemma K0 / Theorem K (new form), section K.9 (Corollary K7)

Start: 2026-12-31 13:04 UTC. Referee with a fresh context; brief: `brief_L.md`. Subject: frozen copy `v3/frozen/`.
Own scripts and outputs: `scratch/final/v3/ref_L/`.

## Verdict

**Correct after minor fixes.** Given the quoted results (list at the end), Theorem L (all four parts), Lemmas L1 and L2 and Theorem K in its new form (only F∧F=0) are proved, and so is Corollary K7, its last part with the correction a2. I found no gap in Theorem L.
Three places outside the main line have to be corrected (a1–a3); each needs one or two sentences. No theorem changes; Lemma K0, part 1, gets one more hypothesis.
While checking Lemma L2 I found that it holds for *every* λ, with a short proof (c1). With it (S1) is excluded for all λ, without a smooth horizon and without exceptions; part 4 would be superseded.

## Decisions

| step | decision |
|---|---|
| (L1), (L2), (L3), (L4); ψ, χ closed for λ=0; 𝗀, 𝗁 constant along A₁=const | correct (derived by hand; (L6) also with an own program) |
| Lemma L1 (a), all cases; (b) | correct; derived again from my own 5D equations, without (D3)–(D9) |
| Lemma L2 (i) point p∈R with dA₁≠0; (ii) ψ=0; (iii) χ=0; (iv) algebra | correct; for (iii) F−F_N=o(1) is enough |
| Theorem L, part 1, steps (i)–(vi) | correct; (𝖠1), (𝖠2) are not needed; g−g_N=o(1), F−F_N=o(1) is enough |
| part 2; part 3 | correct |
| part 4: Step 1; (L6), (L7) with signs; Step 3 and (CS0); Step 4 with Prop. F2; Step 5 | correct |
| L.5 | correct, one sentence is too short (b2) |
| Lemma K0, part 1 | proof correct, but one hypothesis is missing; false as literally stated (a1) |
| Lemma K0, part 2 (i)–(iii), also Φ≠0 and k=0; Theorem K; remark after it | correct |
| K.9: (T1)–(T3), (K17), (𝖠3) for −dt²+dz²+a₀²dΩ² (twist allowed) | correct ((T2) at ℋ: b4) |
| Corollary K7, (i)–(iii) | correct |
| Corollary K7, (iv) | true, but one step is justified by a wrong reference (a2) |
| K.9, remarks | 2 and 3 correct; exponent in 1 correct, but the example needs a wave (a3) |
| D.1 last remark; K.8 "An application", "Not covered"; F.7 (a), (e) | correct |
| F.7 (c) | one phrase is too strong (b3) |
| `thmL_equations.py` (15 lines), `thmK_equations.py` A6, A7 | run: all True; they test what the labels say |

## (a) Must fix

**a1. K.1, Lemma K0, part 1 (statement, and the sentence "Let p∈M be a point with ∂₁=0, ∂₂≠0; it exists by (T2)").** (T2) only says that ∂₁ has a zero in M. This zero can be a corner at which ∂₂=0, too, and then the lemma is false.
Counterexample to the literal statement (Λ is arbitrary in part 1; field equations checked in `a1_counterexample.py`): the 5D Melvin solution ds²=H(−dt²+dρ²+dR²+R²dψ²)+H^{−2}ρ²dφ², H=1+(4/3)a²ρ², A=aρ²H^{−1}dφ, Λ=0, any λ. M=ℝ⁵ and ∂_t is timelike everywhere, so (T1)–(T3) hold. Take the generators ∂₁:=∂_φ+∂_ψ, ∂₂:=∂_ψ. ∂₁ vanishes only at the corner ρ=R=0; ι_ξF=0 and ι_XF=0 with X=∂₂, F≢0, but g(∂₁,X)=HR²≢0.
*Correction:* in the statement "Let (M,g,F) satisfy (T1)–(T3) of F.6, let ∂₁ vanish at some point of M at which ∂₂≠0, and let ι_ξF=0 …"; in the proof "it exists by assumption". In K.9, *The field*: "… use the topology only through (T1)–(T3) and the existence of a point with ∂₁=0, ∂₂≠0". All uses (rings in global AdS5, K.9) satisfy this.

**a2. K.9, proof of Corollary K7, (iv): "By (K17) the solution is invariant under σ̂ (proof of Corollary K5)".** That proof goes in the other direction (invariance ⇒ vanishing components). (K17) gives g_{vφ}=g_{zφ}=0, but evenness of the coefficients (C6) also needs g_{θφ}=0, which (K17) does not say.
*Correction (closes the gap):* "In Gaussian null coordinates with γ_{θφ}=0 at r=0 we have g_{vφ}=g_{zφ}=0 by (K17) and g_{rφ}=0. The form θ^1=∂₁^♭/|∂₁|²=dφ+(g_{θφ}/|∂₁|²)dθ is closed by (F12), so g_{θφ}/|∂₁|² does not depend on r, and g_{θφ}=0. So θ^1=dφ, F=dA₁∧dφ, and (g,F) is invariant under σ̂ (as in L.4, part 4, Step 4)."

**a3. K.9, remark 1, and section 0, Corollary K7 ("With horizons that are not smooth such solutions exist: arXiv:0708.2402"); also `novelty.md`, row 0708.2402.** With g_tt=−g_zz alone the example is not in the class considered: g_zz→0 at the horizon, so for periodic z the S¹ has length zero there (massless BTZ), and there is no horizon with sections S¹×S² as in (R1′).
*Correction:* add a wave: for ds²=e^{2V}(−dt²+dz²)+dρ²+e^{2D}dΩ² the metric plus W(dt−dz)², W=c·e^{2V}∫_ρ^∞e^{−2V−2D}dρ', c>0, solves the same equations with the same F; W→c/(ha²)>0 at the horizon, g_zz=e^{2V}+W>0, and the conformal boundary does not change.
Then all hypotheses of the first part of Corollary K7 hold and the exponent is the one stated. (`string_wave.py`: field equations by computer algebra; flow from the throat to locally AdS5 for |Λ|/𝓑²=0.05, 0.3, 0.7, 1.2.) If the paper contains such a wave, cite that; I could not open it.

## (b) Should fix

**b1. "circle where ∂₂=0"** (introduction of L; L.1, last paragraph, twice; section 0, Theorem L, twice). {∂₂=0} is {z₂=0}: at fixed time a *disc* (the axis of ∂₂), an arc only in the orbit space. Write "the axis of ∂₂, i.e. the set {∂₂=0}".
Also in the introduction: not every curve A₁=const is shown to end there; say "the first flux vanishes near the axis, the second one near the horizon, and by analyticity everywhere".

**b2. L.5, first remark:** "Corollary K7 applies to those with a locally AdS5 end" → "applies to those that satisfy the other assumptions of K.9 (topology and causality as there, (𝖠2), (𝖠3))".

**b3. F.7 (c):** "whatever the near-horizon geometry" is not true for part 4 of Theorem L (exceptions: type II; BTZ×S² with (CS0)). Add "(part 4 of Theorem L: with the exceptions named there)". Not needed if c1 is used.

**b4. K.9, *The field*:** "F(ξ,∂₂)=0 at ℋ". With (R1′) the field need not extend to ℋ. Write: "F(ξ,∂₂) is constant on M, and by (R1′) it is r·F(r^{-1}ξ,∂₂)=O(r) for r→0; so it is 0".

## (c) Suggestions

**c1. Lemma L2 holds for every λ. Then part 3 holds for every λ, with (R1′) only, and part 4 and its exceptions are not needed.** (My own derivation, not checked by anybody else; `newlemma.py`, `ads3_check.py`.) *Claim: Λ<0, λ∈ℝ, a ring with a near-horizon geometry in global AdS5, (S1) ⇒ purely magnetic.* Proof for λ≠0:
1. (L2)–(L4) and Lemma L1 (a) (a₁'≠0) hold for every λ. By (L2) dA_v∧dA₂=0, so ∇_μ(|∂₁|^{−2}∇^μA₁)=2μ{A₂,A_v}/√(−g)=0; step (i) of Lemma L2 is unchanged, and dη:=(√D/|∂₁|)⋆_q dA₁ is closed.
2. Put ⋆_q[(|∂₁|/√D)(Z dA_v−Y dA₂)]=g₁dA₁ and ⋆_q[(|∂₁|/√D)(Y dA_v−P dA₂)]=h₁dA₁ (these are ±ψ, ±χ). (L6) says d(g₁−2μA₂)∧dA₁=0, d(h₁−2μA_v)∧dA₁=0. Near p∈R g₁=0 and A₂=A₂|_R on R̂; near ℋ h₁→0 and A_v→A_v|_ℋ. So with E:=A_v−A_v|_ℋ, B:=A₂−A₂|_R, first on open sets and by analyticity on M,

       Z dE−Y dB=−2μB dη,      Y dE−P dB=−2μE dη .                                             (*)

3. Near p use ϱ=ϱ₂, s: P=P₀(s)+O(ϱ²), Y=O(ϱ²), Z=ϱ²+O(ϱ⁴), E=α(s)+O(ϱ²), B=ϱ²B₁(s)+O(ϱ⁴), η=const+½ϱ²n₀(s)+O(ϱ⁴) with n₀=±√(−P₀)∂_sA₁/|∂₁|≠0. The ds-part of the first equation gives α'=0; the second one gives P₀B₁=μαn₀ (dϱ) and P₀B₁'=μαn₀' (ds). Hence αP₀'=0.
4. If α≠0, g(ξ,ξ) is constant on R near p, so on all of R. But ϱ²g(ξ,ξ) has a negative limit at ℐ∩{z₂=0} (there the timelike T of F.6 (iii) is a combination of ξ and ∂₁, and g(ξ,∂₁)=0; as in K.8), so g(ξ,ξ)→−∞: a contradiction. So α=0, i.e. E=B=0 on R. By (*) D∂_ϱE=−2μ(YE−PB)∂_ϱη and D∂_ϱB=−2μ(ZE−YB)∂_ϱη, i.e. |∂_ϱB|≤Cϱ(|E|+|B|), |∂_ϱE|≤Cϱ|E|+C|B|/ϱ; so E=B=0 near p, hence on M. ∎

   With Theorem K: under (𝖠1), (𝖠2) *(S1) does not hold, for any λ*; so for every λ≠0 an extremal ring with (R1′) rotates along both circles. The local analysis of part 4 is then needed only for the first remark in L.5 (R=∅).
   Tests: (*) holds with exact factors on the supersymmetric string of (J12) (electric and magnetic field, |λ|=1); on AdS3×S², where g(ξ,ξ) *is* constant along R, regular solutions with α≠0 exist and solve the linearised Maxwell–Chern–Simons equations. So the condition αP₀'=0 is sharp.

**c2. The open case (S2), λ=0, can be narrowed to ι_{∂₂}F=0.** Exchange the roles of ∂₁, ∂₂ in Lemma L2. If A₂ is not constant, the flux ι_{∂₁}ι_{∂₂}⋆F vanishes (curves A₂=const end on the inner axis), so |∂₁|²dA_v=g(ξ,∂₁)dA₁, and g(ξ,∂₁)/|∂₁|² is constant along the curves A₁=const. These run into ℋ where a₁'≠0 (a₂'=0 by the near-horizon equations, and a₁'≡0 is excluded by the last remark of D.1), where the quotient tends to 0. So g(ξ,∂₁)=0, the ring is static, against part 1.

**c3. Notion of "static".** Say that T is taken in 𝔞. A combination of ∂₁, ∂₂ alone vanishes at the centre, so it is not timelike there; T must have a ξ-component. Killing fields outside 𝔞 are not considered.

**c4.** The theorem could state what is left for 0<|λ|<√3/2: for |λ|≤½ only type II; for ½<|λ|<√3/2 also (CS0) with n=1, i.e. 𝓑²/|Λ|=3/(8λ²−2). `README_codes.md`, line of `thmL_equations.py`: "(L2)" should be "(L1), (L3)".

## What I checked, and how

* *Near-horizon equations* (`nh_general.py`, `lemL1_check.py`, `D3_check.py`): my own Ricci and Maxwell–Chern–Simons code. For γ₁₂=0: E₁₂=−(Q/Γ)(k¹k²/(2Γ²)+2a₁'a₂'), (Γγ₂₂a₁')'=−k¹Φ/Γ−2μΦa₂', (Γγ₁₁a₂')'=−k²Φ/Γ+2μΦa₁'. With k¹=0 or k²=0 these three and the behaviour at the poles give Lemma L1 directly (Theorem D is needed for q≠0 if μ=0, and for k=0 ⇒ λ=0). In case (iii) Γ is constant because of l≠0, and h=2μ𝓑 as in (C2). (D7), (D8) with general ω agree (part 1, step (iii)).
* *(L6)*: `L7_own.py`, 5D equations with an arbitrary orbit metric and ε^{vrxφ¹φ²}<0. *(L7)*: `L7_lead.py`, exact rational arithmetic with random data at one point x, n=1, 2, 3, 4, 7, with arbitrary O(r)-corrections of g and F: they do not enter at leading order. For general n I checked (L7) by hand only; my symbolic version (second half of `L7_own.py`) did not finish within 2 minutes.
* *Orientation*: `orient_C1.py`: with ε^{vrzθφ}<0 the full equations for (C1) give (C2), and the ℓ=0 perturbation of BTZ×S² gives (hn+2μ𝓑)χ_z=(n+1)χ_v, (h(n+1)−2μ𝓑)χ_v=0, i.e. (CS0) with the signs of C.2, C.4 and L.4.
* *Test on exact solutions* (`strings_test.py`, `nullwave_test2.py`, `strings_L7.py`): both strings of (J12) with electric charge satisfy (S1) and (L7); they realise the two alternatives of (CS0) at Λ=0, |λ|=1: h=μ𝓑, n=1 (supersymmetric string) and hn=−2μ𝓑, n=2, χ_v=0 (null wave).
* *Lemma K0, part 2*: F∧F=0 is enough; Φ≢0 leads to a purely electric N (excluded), k=0 and k∥∂₁ are excluded as written; the limits need only F−F_N=o(1), because ∂_xA₁ stays bounded up to the poles.
* *K.9*: every sentence. |Weyl|²=(4/3)a₀^{−4}; boosts do not descend to periodic z; ∂₂ has closed orbits, so X∝∂_z on ℐ and (𝖠3) holds. In (ii) only the sign of y' and y(x_±)=0 are used, not (K12). The test functions have compact support.
* *Use of quoted results*: D.1–D.3, (C1)–(C3), F.1, F2, F4, F6, (F12) are used with their hypotheses; Theorem K is used only for rings with (R1′), (𝖠1), (𝖠2).

*Search for a counterexample; Λ=0.* None found. Theorem A: static, and all of (S0)–(S2) hold; Lemma L2 fails there because R=∅ (𝗀 is a non-zero constant), as the text says.
For Λ=0: Lemma L1 (b) fails (throat of the extreme Kerr string: vacuum, k∥∂₁, γ₁₂=0), in L1 (a)(iii) the argument for Γ=const fails (it divides by l), and Theorem K fails (Lemma K3); so parts 2, 3 and the end of part 4 are lost. Lemma L2 and part 1 still work (Theorem D holds with 0<(8/3)cq), and Step 4 of c1 only gives g(ξ,ξ)=const on R. This agrees with the solutions I know of (general knowledge, not checked here): the extremal dipole ring has (S1) and is purely magnetic; the supersymmetric ring (|λ|=1) rotates along both circles; I know of no regular static ring. Checked: the charged strings with (S1) realise exactly the exponents of (CS0).

## Not checked

The proofs of D.1–D.3, Theorem C and the table in C.4, Proposition F2, Lemmas F4, F6, F7, and K.2–K.8 (read, but taken as proved, as the brief says); the literature; `thmK_tests.py`, `thmK_coincidences.py`, `thmK_rational_search.py`.

End: 2026-12-31 13:41 UTC

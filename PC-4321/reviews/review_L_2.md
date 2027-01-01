# Referee report on part L in its present form (Theorem L, Lemma L2 for every λ, Proposition L3), changed passages of parts K and F, summaries

Start: 2026-12-31 13:52 UTC. Referee with a fresh context. `review_L_1.md` was not opened. Document: the frozen copy `frozen2/` (ROOT). Own scripts: `scratch/final/v3/ref_L2/`.

## Verdict

**Correct after minor fixes.** I found no gap and no counterexample in Theorem L, Lemma L1, Lemma L2 (every λ), Proposition L3, Lemma K0 and Section K.9. The fixes concern texts only: one outdated sentence in README.md and one sentence in novelty.md that says more than Theorem L.

## Decisions

| step | decision |
|---|---|
| (L1), (L2) | correct (own 5D program, non-diagonal orbit metric, exact arithmetic) |
| (L3)–(L5): forms ψ, χ; one orientation of 𝔞^⊥ gives the *same* sign on both right-hand sides; third right-hand side ∝ dA₂∧dA_v = 0; ψ, χ smooth on M, ψ=0 on R | correct (by hand and with own program) |
| L2 (i), the point p∈R | correct; the leading term 4j²ϱ₂^{2j−2}e(s) cannot be cancelled |
| L2 (ii), (iii): constants, curves, open sets, passage to M | correct. F−F_N=o(1) is enough: ⋆F is bounded in the frame, so χ(∂_x)=O(r), r∂_rA_v=O(r), and A₁→a₁(x) uniformly (F(∂₁,∂_x) is bounded also at the poles) |
| L2 (iv), (L6) and its solved form | correct (by hand; exact solutions, see below) |
| L2 (v) | correct: parity in ϱ₂, form of q (R is totally geodesic), ds-component of ν, α'=0, P₀b₁=μαn₀, P₀b₁'=μαn₀'. R=ℝ×{z₂=0,\|z₁\|<2} is connected, does not meet the tube and ends on ℐ. P₀<0 on all of R by (K3), so P₀ cannot vanish. ϱ²g(ξ,ξ) has a negative limit for every ring of F.6 with (S1), because T=aξ+b∂₁ at z₂=0; (𝖠1) is not needed |
| L2 (vi), uniqueness at the axis | correct; both integrations gain a factor ϱ₂² |
| Lemma L1 (a), (b) | correct. I rederived Theorem D (all inequalities and integrals) and checked (D3)–(D9) with an own 5D program, also for k∥∂₁. The vacuum case needed in (b) also follows directly: for γ₁₂=0, F=0, k∥∂₁ the integrals of the three equations give 2l∫Γ=0 |
| Theorem L, part 1 | correct; needs neither (𝖠1) nor (𝖠2) nor Theorem K; Lemma L2 is used only for λ=0, i.e. its steps (i)–(iv) |
| Theorem L, part 2 | correct; statement about the near-horizon geometry |
| Theorem L, part 3 | correct; Lemma L2 gives (K1) on M, and K.2–K.6 need nothing else than (K1), (R1′), (𝖠1), (𝖠2), Λ<0 |
| Proposition L3 | correct with (R1), (R2), (S1), λ≠0, connectedness; Steps 1–5 checked; (L9) and (CS0) reproduced with the orientations of D.1 and C.1 |
| consequence of L3 for Corollary K7 | correct; (𝖠2), (𝖠3), topology and the locally AdS5 end are named in the text |
| Lemma K0, part 1 with the new hypothesis; uses in K.1 (iii), K.9, L.4 (v) | correct; the hypothesis is satisfied in all three places. Part 2 re-read, correct |
| K.9: the field, Corollary K7 with step (iv), remark 1 | correct |
| K.7 last paragraph, sentence in F.1, last sentence of "Families" in F.6 | correct |
| section 0, F.7 (c), (e), K.8, L.6 | claim what is proved, with the hypotheses |
| README.md, novelty.md | see (a) 1, (b) 1 |
| `thmL_equations.py` (18 lines, 45 s), `thmK_equations.py` (34 s) | all True; the lines test what their labels say |

## (a) Must fix

1. **README.md, "Which open part it addresses", line 23.** The text "those without rotation along the S¹ (λ≠0) or along the S² (λ=0; smooth ones for |λ|=1)" describes the previous version. It contradicts Result 3 of the same file, section 0 and Theorem L, part 3, which hold for every λ and do not need a smooth horizon. Correction: "those without rotation along the S¹ (λ≠0) or along the S² (every λ), and those with homogeneous near-horizon geometries and generic parameters (proved, under the assumptions named in Result 3)." (No mathematical error; the old sentence claims less than is proved.)

## (b) Should fix

1. **novelty.md, row arXiv:0907.0410 (line 10):** "by Theorem L no *static* ring in global AdS5 exists" says too much; Theorem L is about extremal rings with (R1′). Correction: "by Theorem L there is no *static* extremal ring in global AdS5 with a near-horizon geometry in the sense of (R1′)". In the conclusion of the same file add "(Theorem L, under the assumptions stated there)", because the statement on the S² also needs (𝖠1), (𝖠2).
2. **Meaning of "rotates" (L.1, "Words used below" in section 0, README line 5).** The definition is clear, but the sentence "must rotate along both circles" will be read as "both angular momenta (or both angular velocities) are ≠0". Theorem L does not say this: part 3 says that g(∂₁,ξ) and g(∂₁,∂₂) do not both vanish identically, and part 2 says the same of g(∂₂,ξ) and g(∂₂,∂₁). Add one sentence, e.g. in L.1: "These are statements about the metric; they do not say that the angular momentum or the angular velocity that belongs to ∂₁ or to ∂₂ is different from zero."

## (c) Suggestions

1. *Exact example for the remark after Lemma L2* (Λ=0, |λ|=1; checked with `own_axis_test.py`): with f^{−1}=a+(2/9)g²r₂², w=g a r₂²+g³r₂⁴/9,
   ds²=−f²(dt+w dφ²)²+f^{−1}(dr₁²+r₁²(dφ¹)²+dr₂²+r₂²(dφ²)²), A=(√3/2)f(dt+w dφ²)−(g/(2√3))(r₁²dφ¹+r₂²dφ²).
   It satisfies (S1), F∧F≠0, and (L6) exactly with 𝖾=A_v, α=√3/(2a)≠0 on the axis of ∂₂; g(ξ,ξ)=−1/a² is constant along the axis and P₀b₁=μαn₀. So step (v) uses exactly what is needed. It would be a good test line in the program.
2. *Shorter end of step (v).* By (L6) d𝖻 is parallel to ν=dn, so near p 𝖻 is a function of n=n_R+½ϱ₂²n₀(s)+…; hence b₁/n₀ is constant along R, and with P₀b₁=μαn₀ so is P₀.
3. *Proposition L3 for λ=0.* With μ=0 the determinant of (L9) is n(n+1)C²Γ/Z≠0, so Steps 1–4 give: for λ=0 N belongs to class (ii) of Lemma L1 (static throats, like that of Theorem A), or (M,g,F) is purely magnetic and Corollary K7 applies.
4. *Scope of Lemma L2.* No condition on F at ℐ is used, so external fields are allowed. For Λ=0 the proof works for a ring with (S1), if a₁ is not constant and g(ξ,ξ) is not constant along R; this agrees with the known rings (see (e) below). It also seems to work for non-extremal rings, with the bifurcation surface (ξ=0, so χ=0 and A_v=const) in place of (R1′): then a ring with (S1) has A₁=const or no electric field. (I did not work this out in detail.)
5. Section 0, Theorem L: "with the given conformal boundary its only regular solution is …" can be read as (𝖠1), which Lemma L2 does not need. Better: "and since g(ξ,ξ) is not constant along this axis, its only regular solution is …". Also: each of the two conserved quantities is known at *one* of the two places (𝗁−2μA_v at the horizon, 𝗀−2μA₂ on the axis).
6. K.7, last paragraph: for N=2 (n=1) the formula for the roots is 0/0; the equation is then linear with the root ρ=2.
7. Run times: in my runs `thmL_equations.py` took 45 s and `thmK_equations.py` 34 s. This does not contradict 99_reproduce.md ("less than about 30 s" on an otherwise idle machine), because the machine was in use by others (load about 130 on 96 processors when I looked, at 14:23 UTC). Measure `thmL_equations.py` once more on an idle machine and list it with "about a minute" if necessary.

## What I checked and how

*By hand:* all steps of L.2–L.5; Theorem D with both inequalities; Lemma K0; K.9 completely; the use of D.1–D.3, C.1, (CS0), F2, F4, F6, (F12), (K3), (K7) and the end of Lemma K4 (each says what is taken from it).

*With own programs (exact arithmetic unless stated):*
* `own_maxwell.py`: Maxwell–Chern–Simons equation in index form with ε^{vrxφ¹φ²}<0, general orbit metric q(r,x) with q_{rx}≠0, random functions: (L1), (L3), (L5); the opposite orientation of the planes fails for both equations at once.
* `own_L9.py`: (L9) for n=1,…,4 on a metric with arbitrary corrections of relative order r that respect (S1), and with next-order terms in A₁, A₂, A_v: leading terms agree, no lower ones. `own_CS0.py`: ℓ=0 Maxwell modes on (C1): determinant n(n+1)(hn+2μ𝓑)(h(n+1)−2μ𝓑).
* `own_NH.py`: (D3)–(D9) from the 5D equations on random 2-jets.
* `own_BPS_test.py`, `own_BPS_test2.py`: two-centre supersymmetric strings (|λ|=1, Λ=0, (S1), F∧F≠0, dependence on both orbit coordinates). Field equations to 10⁻⁴⁰; (L2) holds; 𝗁=2μA_v (value 0 at the horizons) and 𝗀−2μA₂=const at all test points, with the same orientation. So the conservation laws and the horizon value in step (iii) are confirmed on a solution that is not a product.
* `own_axis_test.py`: steps (ii), (iv), (v) near an axis of ∂₂, see (c) 1.
* `own_nullwave.py`: K.9, remark 1. With W=e^{2V}f all field equations reduce to (e^{2V+2D}f')'=0. Numerical flows AdS3×S²→AdS5 for H=3.33, 2.61, 1.83, 1.46: W→c/(ha²)>0 at the horizon, We^{−2V}→0 at the boundary, W+e^{2V}>0. In v, φ²=z−t+… the metric is 2dvdr+2e^{2V}dvdφ²+(W+e^{2V})(dφ²)²+e^{2D}dΩ², which gives (R1′) with sections S¹×S²; ξ=∂_t+∂_z is null; t is a time function because W≥0, so there are no closed timelike curves; the exponent solves n(n+1)=1+4/(3H).
* `own_K7.py`, `own_K7table.py`: quadratic equation for λ=0, its roots, common roots of neighbouring solutions of N²−3m²=1, opposite parity; H=2, 3/2, 84/61, 308/229, …; for all orders and ℓ up to 40 only H=2, 3/2 (up to 400 also 84/61, 308/229). The λ=0 row of the table in K.7 is reproduced (rational values).
* `thmL_equations.py`, `thmK_equations.py` rerun in a copy. Twelve deliberate errors (signs, exponents, coefficients in A2, A4–A8, B2, C1–C3 of the first and A8, E6 of the second program) all give False, so these lines are not empty.

*(e) Plausibility.*
* Λ<0 enters Lemma L2 only through Lemma L1 (a₁'≠0) and through g(ξ,ξ)→−∞ along R; Theorem L uses it again in Theorem D and Theorem K. The degenerate horizon enters only through a₁'≠0 and the O(r) estimates. The ring topology enters through the topology of R and the form of N.
* Theorem A: static, but ∂₂ has no zeros; step (ii) has no starting point.
* Extremal dipole ring (Λ=0): purely magnetic, as the lemma says. Supersymmetric black ring: its angular momentum along the S² is not zero, so (S1) fails. Supersymmetric strings: (S1) and F∧F≠0, but no axis R; the half of the argument that starts at the horizon holds (checked). For them (CS0) holds with n′=2|λ|=2 at H=4/3, and for Λ<0, |λ|=1 n′ is no longer an integer, in agreement with Proposition L3.
* S³ horizons: Reissner–Nordström–AdS5 has (S1) and A₁=const, so step (i) fails; the known charged rotating solutions with λ≠0 violate (S1). No contradiction found.
* Physical content for λ=0: E is parallel to B, the field lines of B cross the disc R at right angles, so E=0 on R, and flux conservation along the lines gives E=0 near R, hence everywhere. For λ≠0 the first-order system (L6) takes the place of flux conservation.

## What I did not check

The contents of the cited papers (no network), in particular the statements on arXiv:0708.2402 and 2611.26287; the proofs of K.2–K.8 beyond reading them once (no error seen); the proofs of F2, F4, F6; the tables of C.4; parts A, B, E, G, H, J, N; status.json. The formulas for the supersymmetric black ring and for charged S³ black holes used in (e) are from memory.

*Frozen copy:* `md5sum -c frozen2_md5.txt` at the end gives OK for 86 of the 87 files. The exception is `status.json`: its time stamp (13:51:44) is the same second as that of the list and earlier than my start, so the list does not belong to the present state of this file. I did not change any file in ROOT.

End: 2026-12-31 14:24 UTC

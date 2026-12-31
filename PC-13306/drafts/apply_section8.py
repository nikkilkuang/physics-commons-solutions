"""Adds the reviewed Section 8 to solution/solution.md and adapts the sentences that said 'not explicit'. To be run only after review D and its repairs. Usage: python3 drafts/apply_section8.py [--write | --preview FILE]"""
import sys
P='solution/solution.md'; s=open(P,encoding='utf-8').read(); sec=open('drafts/section8_draft.md',encoding='utf-8').read().rstrip()+'\n'
assert sec.endswith('Section 6, items 8–12.\n')
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# Section 0
sub("**Idea.** We perturb a contact so that","""**Quantitative form.** Sections 2–4 prove the Theorem by a compactness argument, without rates. Section 8 gives a second, direct proof with explicit powers of the gap δ. It also gives a rate in (a) and an explicit example for (b): two touching unit discs, one of them with an explicit sequence of small bumps; the same example works for all α ∈ (0,1/6] and all θ₁θ₂ > 0 (Corollary 8.2(c)).

**How to read.** Each of the two proofs is complete. First proof: Sections 1–4. Second proof: Section 1; hypothesis (H0) of Section 2; Steps 1–4 of Section 3; from Step 5 only the notation, the estimate (3.14) and the value of λ₂^∞; the algebra of Step 6; the constructions of Section 4; Section 8. Sections 5 and 6 are not used in either proof.

**Idea.** We perturb a contact so that""")
# Section 2
sub("M, b, φ, α, θ, r₀, on the limits f_i⁰ (through the modulus of continuity of (f_i⁰)' at 0), on U, ℓ_* below, and on the rates in (H1)–(H3).","M, b, φ, α, θ, r₀, on the limits f_i⁰ (through the modulus of continuity of (f_i⁰)' at 0), on U, ℓ_* below, and on the rates in (H1)–(H3). A version with explicit powers of δ is Proposition 8.1.")
# Section 4.2, end
sub("The thresholds ξ_n come from a compactness argument and are not explicit.","The thresholds ξ_n come from a compactness argument and are not explicit. Corollary 8.2(b) replaces them by an explicit condition.")
# Section 6
sub("The three reviewers wrote independent codes:","""8. `num/duality_defect.py`: test of the dual identity behind Section 8. For two explicit arcs with bumps on both, dP/dτ is computed directly from the undifferentiated velocity of these arcs (not from (3.12); u^{ext} = 0 and no cut-off χ_R). The two velocity terms are of order 1e-2 to 1e-1; the sum should tend to 0.
 *Slope 0 at the centre:* it does so like δ^(2α) in all nine cases α = 0.05, 0.1, 1/6 and θ = (1,1), (1,2), (1,−1): 1.7–5.6e-3 at δ = 1e-3, and at δ = 1e-7 0.5–1.3e-3 (α = 0.05), 2.9–7.0e-4 (α = 0.1), 0.9–2.1e-4 (α = 1/6). The local exponents between δ = 1e-6 and 1e-7 are 0.10, 0.20–0.21, 0.33–0.35. (At δ = 1e-8 the values still decrease, but reviewer E found quadrature errors of up to about 20 % there for α = 0.05, 10 % for α = 0.1 and 5 % for α = 1/6.)
 *Slope 0.3δ^(1/4) at the centre*, as (Q1) admits, α = 1/6: a term of order δ^(1/4) is added (found by reviewer D). The sum is below 1e-4 at δ = 1e-8, but for θ = (1,1), (1,2) it changes sign and shows no clean rate.
 *Controls*, α = 1/6, θ = (1,1) / (1,2): with the wrong sign of λ₂^∞ the sum stays at −0.22 / −0.33, with 𝒜 instead of its transpose at −0.056 / −0.084, and with a fixed slope 0.02 at the centre it is 5.8e-4 / 8.1e-4 at δ = 1e-8 (first-order value of that slope term, computed by D: 6.0e-4 / 8.7e-4). For θ = (1,−1) the first two controls would change nothing, since 𝒜 is symmetric and λ₂^∞ = 0.
9. `num/dual_function.py`: (8.4) to 10 digits; the adjoint equation (8.2) with the convolutions done in physical space (relative error ≤ 3.4e-7); the pairing is constant along the linear flow; ‖Ψ₂‖ = c₂.
10. `num/pairing_nonlinear.py`: the pairing P(τ) of Section 8 along the full nonlinear evolution of the two discs of item 4 (α = 1/6, θ = (1,1), b = 0.1, τ₁ = 8), divided by its value P_lin = b∫φ''ψ₂(·,0)dX for the linear flow. ‖ψ(τ)‖ decreases by a factor 10 from τ = 0 to 8.

| τ | δ=1e-3 | δ=1e-4 | δ=1e-5 | δ=1e-6 |
|---|---|---|---|---|
| 2 | 1.055 | 1.025 | 1.006 | 1.001 |
| 4 | −0.493 | 1.015 | 1.030 | 1.007 |
| 6 | 0.585 | −0.131 | 1.019 | 1.019 |
| 8 | −0.033 | −1.113 | 0.530 | 1.015 |

 So P is nearly constant on a range of τ that grows as δ → 0. The deviations are effects of the motion of the pair in physical time, mainly its rotation and the stretching along the contact, which closes the gap: at δ = 1e-4, τ = 8 (t = 0.37) the tangent at c(t) has turned by 0.86 rad, so the slopes are not small, and the minimal gap is 0.82δ. In coordinates along this tangent, 1 − P/P_lin is 0.061, 0.281, 0.718, 1.138 for δ = 1e-4, then 0.012, 0.053, 0.142, 0.310 for
 1e-5 and 0.003, 0.010, 0.025, 0.054 for 1e-6 (τ = 2, 4, 6, 8). This is consistent with a phase error proportional to t = δ^(2α)τ: the deviation is quadratic in a small phase, which gives a factor 10^(4α) ≈ 4.6 per decade. (In a linear strip model of reviewer E, a plausibility check, the rotation alone gives 18–39 % of these values at δ = 1e-5 and 1e-6; rotation, stretching and the finite-gap error of Λ₂ together give 81–92 %.) Half the node density changes the values at δ = 1e-5 by less than 1e-4. (The run at δ = 1e-6 uses half density.) A code of reviewer D with its own dual function and pairing (the contour-dynamics solver is adapted from `num/two_patches.py`; τ₁ = 6, δ = 1e-6) gives P(τ)/P(0) in [1.000, 1.017] for θ = (1,1) and in [0.999, 1.024] for θ = (1,2); at δ = 1e-5 it gives [0.96, 1.03] for (1,1), but for (1,2) the ratio falls to 0.11 at the final time.
11. `num/check_explicit_datum.py`: admissibility and (Q1)–(Q3) for the datum of Corollary 8.2(c), in multiprecision arithmetic for k ≤ 10. The condition b_kΛ_k ≥ 1 holds from k = 8 on for α = 1/6 and from k = 10 on for α = 1/10 (with ε₂ = 1/4). Control: for x_k = 2^(-180k) and α = 1/6 it never holds (b_kΛ_k stays at 1/4).
12. `num/check_exponents.py`: the 31 comparisons of powers of δ used in Section 8, in exact rational arithmetic for α = i/3600, i = 1,…,600. (Reviewer E checked them exactly on the whole interval (0,1/6].)

Reviewers A–E wrote their own codes:""")
sub("B for the constructions of Section 4 and the statements of Section 5; see `reviews/`.","B for the constructions of Section 4 and the statements of Section 5, D for (8.4), for (8.7) as an exact identity at finite δ (agreement to 1e-10), for item 8, and for the dual function and the pairing in item 10 (not for the solver), E for the datum of Corollary 8.2(c) and for dP/dτ at τ = 0 in the geometry of that datum (two touching circles, base point x_k); see `reviews/`.")
# Section 7
sub("The datum in (b) is H², but its curvature is unbounded near the contact point. The thresholds in (b) are not explicit.","The datum in (b) is H², but its curvature is unbounded near the contact point. The constants C_*, ε_* of Section 8 are not computed, and its exponents are not optimised: the rate there is explicit but very weak. For α = 1/6 and bounded curvature the bound is Λ = δ^(-1/360), so Λ = 2 needs δ = 2^(-360), and in the explicit example the condition b_kΛ_k ≥ 1 first holds at x₈ = 2^(-2048) (α = 1/6, ε₂ = 1/4). The numerical runs of Section 6 show growth at far larger δ.")
sub("Part (b) is self-contained apart from standard analysis (it uses only the definitions of [JZ]).","Part (b) is self-contained apart from standard analysis (it uses only the definitions of [JZ]).")
sub("the same holds for the results of [JZ] quoted in the Remark in Section 0.","the same holds for the results of [JZ] quoted in the Remark in Section 0. There are two proofs of both parts: by compactness (Sections 2–4) and with explicit powers of δ (Section 8).")
sub("## References\n",sec+"\n---\n\n## References\n")
if '--write' in sys.argv: open(P,'w',encoding='utf-8').write(s); print('written',len(s))
elif '--preview' in sys.argv: Q=sys.argv[sys.argv.index('--preview')+1]; assert '/solution/' not in Q; open(Q,'w',encoding='utf-8').write(s); print('preview written to',Q,len(s))
else: print('dry run ok',len(s))

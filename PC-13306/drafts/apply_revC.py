"""Repairs asked for by reviewer C (numbers m1-m6 of scratch_revC/own_findings_before_reviews.txt). Run on solution/solution.md before apply_postC.py."""
import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
# m1
rep("Of the condition α ≤ 1/6 only α < 1/4 is used in this section, in the last integral of (3.13c).","The condition α ≤ 1/6 is not used in this section beyond α < 1/2 (see the end of the proof of (3.13c)); it is the range in which Theorem 1.6 is available.")
rep("δ^(1/2)∫^{2r/δ}|X'|^(-1/2−2α)dX' ≤ C(r)δ^(2α), as α < 1/4. ∎","δ^(1/2)∫^{2r/δ}|X'|^(-1/2−2α)dX' ≤ C(r)δ^(2α), as α < 1/4. (For 1/4 ≤ α < 1/2 the left side is O(δ^(1/2)log(1/δ)), which also tends to 0.) ∎")
# m2, m3
rep("τ₁ is explicit, see (3.17): τ₁ ≤ max{1, σ₀^(-1) log(2√5 M/(|b|√c_φ))}, where","τ₁ is explicit, see (3.17): for M ≥ 1, τ₁ ≤ max{1, σ₀^(-1) log(2√5 M/(|b|√c_φ))}, where")
rep("M, b, φ, α, θ, on U, ℓ_* below, and on the rates in (H1)–(H3).","M, b, φ, α, θ, r₀, on the limits f_i⁰ (through the modulus of continuity of (f_i⁰)' at 0), on U, ℓ_* below, and on the rates in (H1)–(H3).")
# m4: Lipschitz bound in t first
rep("*Proof.* Fix (x,t) (for t = 0 and t = T_j the derivative in t is one-sided). By (1.7),","*Proof.* By (F3) and (3.1), |f_i(x,t) − f_i(x,s)| ≤ 2U|t−s| locally in (−r,r) for |t−s| small. Fix (x,t) (for t = 0 and t = T_j the derivative in t is one-sided). By (1.7),")
rep("By (F3) and (3.1), |f_i(x,t) − f_i(x,s)| ≤ 2U|t−s| locally in (−r,r) for |t−s| small; interpolation with (3.1) shows that\n∂_xf_i is continuous in (x,t).","The Lipschitz bound in t and interpolation with (3.1) show that\n∂_xf_i is continuous in (x,t).")
# m5
rep("**Normal form at a contact.** Let z⁰ be a touching pair and let 0 be a contact point (translate).","**Normal form at a contact.** (1.5) and (1.7) are invariant under translations and rotations of the plane, applied to all curves at once. Let z⁰ be a touching pair and let 0 be a contact point (translate).")
# m6
rep("(linear: 0.57/0.82, 0.90/0.43, 0.88/0.47, 0.64/0.77).\n","""(linear: 0.57/0.82, 0.90/0.43, 0.88/0.47, 0.64/0.77).
 For larger δ the response with θ = (1,−1) does grow later: for δ = 1e-3 it is 3.3/3.1 at τ = 4, for δ = 1e-4 it is 2.7/1.6 at τ = 8 and 14.6/9.3 at τ = 10. There the solution *without* the bump grows as well: its Ḣ²-norm rises from 2.5 to about 7-8 at t ≈ 0.4 in both runs, i.e. at a fixed
 physical time, not at a fixed τ. So this is the O(1)-time dynamics of a pair of opposite patches and not an effect of the gap; in the variable τ it moves to infinity as δ → 0.
""")
open(p,'w').write(s); print('review C repairs applied')

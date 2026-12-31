"""Last small repairs after rereading the revised draft."""
import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
rep("So the data-to-solution map H² → L^∞_tḢ² is not locally bounded at z⁰, however short the time interval.","So the data-to-solution map H² → L^∞_tḢ², which Theorem 1.6 defines on separated pairs, is not locally bounded at z⁰, however short the time interval.")
rep("in H² to a touching pair, and the Ḣ² norms of the solutions","in H² to a touching pair (the other two terms in (1.11) stay bounded because the limit curves are simple), and the Ḣ² norms of the solutions")
rep("forces the Ḣ² norm above M within time τ₁n^(-2α), for all large j.","forces the Ḣ² norm above M within time τ₁n^(-2α), unless the solution ends before, for all large j.")
rep("has Ḣ²-norm ≤ n on [0,1/n]. Then z⁰ₙ → z⁰ in H². By Theorem 1.6","has Ḣ²-norm ≤ n on [0,1/n]. As b = 1/n and δ_n ≤ 1/n, the H²-closeness above gives z⁰ₙ → z⁰ in H². By Theorem 1.6")
rep("the norm of the linearised flow is ~ 2|θ₁|p(1) t n^(2α). This is","the norm of the linearised flow is ~ 2|θ₁|p(1) t n^(2α) as n → ∞ at fixed t > 0. This is")
rep("- *The instability used in this paper* sits","- *The instability used here* sits")
rep("The columns approach the linear prediction as δ → 0, as Step 5 asserts.","The columns approach the linear prediction as δ → 0, in line with Step 5.")
rep("""(linear: 0.57/0.82, 0.90/0.43, 0.88/0.47, 0.64/0.77).
""","""(linear: 0.57/0.82, 0.90/0.43, 0.88/0.47, 0.64/0.77).
 For θ = (1,2), δ = 1e-4, τ = 8 it is 16.3/11.5 (linear: 24.4/17.3): same trend, not yet converged.
 For α = 0.1, θ = (1,1), curve 2 at τ = 8: 1.18, 1.67, 2.03 for δ = 1e-4, 1e-5, 1e-6 (linear: 2.42). Convergence is slower here, because the time unit δ^(0.2) decreases slowly.
5. `num/symbolic_checks.py`, `num/symbolic_checks2.py`: the identity behind (3.6), the formulas for S_i, N², exp(−iξτN) and 𝒢, and the conserved quadratic forms of Section 5, by computer algebra.
6. `num/heuristic_regime.py`: for α = 0.1 the threshold n₀ of Section 5 is 9.2, 59, 553 and the limiting factor 6.16, 42.0, 402 for θ = (1,2), (1,1.1), (1,1.01). For θ = (1,1), t = 1, the norm of the linearised flow divided by n^(2α) is 1.4391 at n = 1e10
 (2p(1) = 1.4391), and 2.7082 for α = 1/6 (2p(1) = 2.7082).
7. `num/check_L_functional.py`: for two unit discs with a bump at gap δ = 1e-1,…,1e-6, the functional (1.11) is 25.17 for all δ if the signs are opposite, and equals 1/δ from δ = 1e-2 on if they are the same (Remark in Section 0).

The two referees wrote independent codes for (3.6), (3.12), (3.13), 𝒜 and the nonlinear strip; see `reviews/`.
""")
open(p,'w').write(s); print('final repairs applied')

"""Small additions queued while review C was running. Run on solution/solution.md after the report of reviewer C (and after its repairs)."""
import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
rep("`num/check_sign_kernel.py`.) With the minus sign,","`num/check_sign_kernel.py`.) In their later paper arXiv:2512.16128, (1.3), the same authors define K with the opposite sign, which is consistent with (1.5). With the minus sign,")
rep("See README.md for commands. Kernel normalised to κ₀ = 1.","See README.md for commands. The scripts and their outputs are in `num/`, with a copy next to this file in `solution/code/`. Kernel normalised to κ₀ = 1.")
rep("Doubling the number of nodes and halving the time step (δ = 1e-3) changes the entries in the fourth digit.","Doubling the number of nodes and halving the time step at δ = 1e-3 changes the entries in the fourth digit; so does halving the time step at δ = 1e-5 (tested up to τ = 6). So the remaining distance to the last column is an effect of the finite δ.")
rep("The proof uses Theorem 1.6 of [JZ] only for the existence and blow-up alternative of the separated data in (a).","Part (b) is self-contained apart from standard analysis (it uses only the definitions of [JZ]). Part (a) also uses Theorem 1.6 of [JZ], for existence, uniqueness and the blow-up alternative (1.8) for the separated data. "
"We rely on that theorem as stated in the preprint and did not check its proof; the same holds for the results of [JZ] quoted in the Remark in Section 0.")
rep("We do not know whether a same-sign touching pair with an H² patch solution exists; for such pairs, if any, uniqueness is not discussed.",
"We do not know whether a same-sign touching pair with an H² patch solution exists; for such pairs, if any, uniqueness is not discussed. (Heuristically, non-existence for *every* pair is not to be expected from this mechanism: where the gap is δ, analytic boundaries have content "
"~ e^(−c/δ) at frequency 1/δ, and the growth factor over a fixed time T is only ~ e^(CTδ^(−2α)) with 2α < 1.)")
block=s[s.index("## References"):]
s=s.replace(block,"""## References

- [JZ] J. Jeon, A. Zlatoš, *Well-posedness and finite time singularity for touching g-SQG patches on the plane*, arXiv:2509.01687. Framework, Theorem 1.6, heuristic.
- [HSZ] J. K. Hunter, J. Shu, Q. Zhang, *Two-front solutions of the SQG equation and its generalizations*, arXiv:1904.13380. Section 4: linear stability of two flat fronts.
- J. Jeon, A. Zlatoš, *Well-posedness for low regularity solutions to the g-SQG equation with regular level sets*, arXiv:2512.16128. Cited for the sign of the kernel in (1.3).
- A. Zlatoš, *Local regularity and finite time singularity for the generalized SQG equation on the half-plane*, arXiv:2305.02427; A. Kiselev, L. Ryzhik, Y. Yao, A. Zlatoš, *Finite time singularity formation for the modified SQG patch equation*, arXiv:1508.07613. Half-plane results, where odd symmetry forces opposite signs.
- A. Kiselev, X. Luo, *The α-SQG patch problem is illposed in C^{2,β} and W^{2,p}*, arXiv:2306.04193. Ill-posedness in C^{2,β} (β < 1) and in W^{2,p}, p ≠ 2, for a suitable range of regularity; a different mechanism, not related to contacts.
""")
open(p,'w').write(s); print('post-C additions applied')

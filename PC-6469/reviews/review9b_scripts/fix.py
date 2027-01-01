p='reviews/review9b_analysis.md'; t=open(p).read()
i=t.index('Replacement for the second half of the proof:'); j=t.index('**S3.')
new='''Replacement for the case |Omega_ci| <= 1 of the proof (the case |Omega_ci|>1 can stay): "If |Omega_ci| <= 1, then M_r-|J_r| = 2F_r+(|Omega_r|-1)|J_r| > 0 as shown. Let the gas carry (|J_r|+|J_2r|, J_r, J_2r) and give the rest, delta_r = M_r-|J_r|-|J_2r| >= 2F_r-|J_2r|, to the hole: S*_K(q_c+q_r) >= S_K(E_c+delta_r, J_c) >= S_c+delta_r/T', with T' the largest temperature of the holes (E,J_c), E_c <= E <= E_c+delta_r. Here |J_2r|/F_r = O(r0), and S_r/F_r = 4 pi mu (1+sqrt(1-chi^2))/|K| = O(r0), so this exceeds S_c+S_r for small r0. The argument needs delta_r to be small, not J_r, so it also holds for r0 -> 0, R -> infinity at fixed J_r [M; that the reaction of the hole is uniform in R is a scaling argument as in 4.3, A]." Label the remark "[M], uniformity in R [A]" and refer to this.
Do not extend the sentence "M_r > |J_r|" to holes with |Omega_c1|>1: there J_r can have the sign opposite to Omega_r and M_r-|J_r|<0 (about 0.3 % of my sampled equilibria, last_checks.txt). The manuscript uses it only for |Omega_ci| <= 1, correctly.

'''
t=t[:i]+new+t[j:]
t=t.replace(' up to the form printed in misc_own.txt, nonzero for chi<1.',', nonzero for chi<1 (misc_own.txt).')
t=t.replace('CHECKS\n','''**M7. Sec. 5.1, "Take any non-extremal Kerr-AdS5 hole".** The restriction is not needed for Prop. 5: at T=0 one has q(x+)=0 and, since then b != 0, q is strictly increasing, so -det h is still positive and increasing for x>x+. Optional: "(the same holds for T=0)".

## Labels and the overall claim

- [P] for Lemmas 1, 2, 4, 5, Prop. 3 and (3.1) is honest: the text says that [P] means "proved from (G1)-(G4) and the first law". [A] at folds, for the first law with several horizons and for the finite-thickness arguments is honest. [C] and [N] are used correctly in Secs. 2-5. [M] is honest for Props. 4-6; the closing remark of 5.2 has no label and needs one (S2).
- Is something used that is not in (G1)-(G4)? Only the order of limits (horizon fixed while G -> 0), which is stated below (G4) but not numbered, and the first law, which is stated. In the remark of 5.2, where R may grow with G, the text says so and marks it [A].
- "Partial result: lemmas under stated assumptions (gas; first law with one term per horizon), leading-order matched asymptotics, and numerics without rigorous error bounds. Not a proof." This is justified for the analytic part. I would add "and physical or scaling arguments (folds, uniformity in the radius), marked [A]", because these are neither lemmas nor matched asymptotics.

## What I checked and how

1. Lemma 1: every step by hand, including the cone argument for J_2=0 (the replacement g-eps(g-(|g2|,0,g2)) lies in C), the signs in (c), the extremal remark and the fold discussion. At folds the text claims only [A]; the statement of Theorem 1 of arXiv:1512.02644 and the first law in hep-th/0702111 were compared with the sources. Lemma 2: correct for suprema that are not attained.
2. Prop. 3: global coordinates (S,J1,J2), compactness, exclusion of |a|,|b| -> 1, S=0 and T=0 by hand. Numerically (prop3_own.py): 24 random charges (12 bare, 4 rank-2, 8 rank-4; both signs of J_i, J2=0 and |J1|=|J2| included), SLSQP from up to 60 starts over (r,a,b) with the four linear cone constraints and T >= 0: own maximum / sstar - 1 between -1.1e-9 and +3e-11. At the optimum |Omega_i|=1 exactly where the gas carries J_i. Seeds (1.1), (1.2) and (3.1) re-derived by hand.
3. Prop. 4: M, J1, J2, S and (4.1) derived from F = 2 pi D |K| mu/2 of the Kerr string by differentiation (prop4_own.py), equal to the formulas in 4.1 to 15 digits at a generic point with chi != 0. Inequality: 1750 random rings (R from 1e-3 to 1e3, eps from 1e-5 to 1/3, chi = 0, 1 and random) with an own S*_K (agrees with sstar to 4e-7): (4.2) with the factor 1.22 never violated; largest ratios 0.0245, 0.0776, 0.135, 0.257, 0.462, 0.770 at eps = 0.001, 0.01, 0.03, 0.1, 0.2, 1/3, as in the table. The ratio grows with eps at fixed R and chi (used in the Corollary), on a grid. Proof steps (i)-(iii) by hand. (4.1a) and its minima 1.27 and 1.73, the amplification factor 1.55-1.67 of 4.3 and the Emparan-Reall numbers 1.14 and 1.30 confirmed.
4. Prop. 5: -det h and |K|^2 re-derived with sympy from the Hawking-Hunter-Taylor form of the metric, difference zero; q(x+)>0 <=> T>0; omega_d(x+)=Omega_c1. 224238 sampled equilibria (co- and counter-rotating) all have |Omega_ring|>1. Prop. 6: no sampled case at eps = 1e-3 with S_c+S_r >= S*_K. Formula (5.1) re-derived by hand. Remark: for (11,5,5) the infimum of E-|J1|-|J2| over holes with J2=5 is 1.891 (a=0, r -> 0); ratios 0.765, 0.941, 0.985 reproduced by rerunning check_helical.py (not independent).
5. Lemmas 4, 5: proofs by hand; bound of Lemma 4 never violated on 40000 thin rings and 17515 Kerr-AdS5 holes (last_checks.py).

## What I did not check

Sec. 1.5 and Secs. 6-7; the data in the last table of 4.3 and the M=10 numbers; the gas formulas of 1.3 beyond power counting; the evolution search behind the table of 5.2; equilibrium of off-plane and helical orbits around a rotating hole (only [N] in the text); the matched expansion at next order; existence of the initial data assumed at folds.
''')
t=t.replace('ENDTIME','11:16')
open(p,'w').write(t)

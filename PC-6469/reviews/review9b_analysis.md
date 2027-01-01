> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 9b: analytic part (Secs. 0-5) of solution.md

Date: 2027-01-01. Start 11:03 UTC, end 11:15 UTC (`date -u`). Referee with fresh context; only solution.md Secs. 0-5, the supporting scripts and the cited sources were read. Own scripts and outputs: scratch/r9b.

## Verdict

No FATAL finding. One MUST FIX: a wrong equation in the proof of Prop. 6, which does not change the result (S1). Lemmas 1, 2, 4, 5 and Props. 3, 4, 5 are correct under the stated assumptions; I re-derived them by hand and tested Props. 3-6 with own code. Prop. 6 is correct as a statement, but its written proof uses two formulas that are false for a ring with S2 spin (S1), and it does not cover the limit R -> infinity for which the remark at the end of 5.2 needs it (S2). Both are repaired by a short replacement text. The labels are honest, with two small exceptions (S2, M5).

| item | result |
|---|---|
| 1. Lemma 1 (a), (b), (c); Lemma 2 | correct; definition of "regular" misses mixed families (S3); wording "largest" (M1) |
| 2. Prop. 3, form of S*_K | correct; one unstated step, r -> 0 with T >= 0 (M2); 24 own maximisations agree with gg_entropy.sstar |
| 3. Prop. 4, formulas of 4.1 | correct; formulas re-derived, inequality confirmed on 1750 random rings with own S*_K |
| 4. Prop. 5 | correct |
| 4. Prop. 6 | statement correct, proof wrong as written for chi != 0 (S1); not uniform in R (S2) |
| 4. remark at end of 5.2 | claim correct; "from below" does not follow from Prop. 6 (S2) |
| 5. Lemmas 4, 5 | correct |

## FATAL

None found.

## MUST FIX

**S1. Sec. 5.2, proof of Prop. 6: wrong free-energy formula for rings with S2 spin.**
Sentence: "To leading order q_r = O(r0), S_r = O(r0^2), with F_r = D|K|/(8T_r) = T_rS_r and M_r = 2F_r+Omega_rJ_r, J_r = D(K.d_phi)/(8T_r|K|)."
The proof includes S2 spin (it carries J_2r, and 5.1 says "with or without S2 rotation"), but the first and the last formula hold for chi=0 only. With the formulas of 4.1, sympy gives F_r = pi mu D, T_rS_r = sqrt(1-chi^2) F_r and D|K|/(8T_r) = (1/2)(1+1/sqrt(1-chi^2)) F_r (spin_F.py). The reason is that Omega_r2 J_2r is of order r0, not r0^2, because Omega_r2 ~ 1/r0. M_r = 2F_r+Omega_rJ_r is right for every chi, so the conclusion survives.
Replacement: "To leading order q_r = O(r0), S_r = O(r0^2), with F_r = pi D|K|/(2(kappa_r+sqrt(kappa_r^2+Omega_r2^2))) = T_rS_r+Omega_r2J_2r (= D|K|/(8T_r) = T_rS_r for chi=0; Omega_r2 is the S2 angular velocity relative to the local frame), M_r = 2F_r+Omega_rJ_r and J_r = F_r (K.d_phi)/|K|^2. Here J_2r = O(r0^2), but Omega_r2J_2r = O(r0)."

## SHOULD FIX

**S2. Sec. 5.2, Prop. 6 against the closing remark: the limit R -> infinity is not covered.**
Sentences: "Fix the hole (T_c>0) and the ring radius and let r0 -> 0" and, in the remark, "with an Omega_c=1 hole and r0 -> 0, R -> infinity at fixed ring charge J_r, ... S_c+S_r -> S*_K from below."
The remark takes r0 -> 0 and R -> infinity together, while the bound on r0 in Prop. 6 depends on R; the expansion used there, S_K(q_c+q_r) = S_c+(M_r-Omega_c1 J_r-...)/T_c+O(r0^2), fails when J_r stays finite. So "from below" is not proved by Prop. 6, and the remark carries no label. The gas repairs this and makes Prop. 6 shorter. Own test (misc_own.py (v), a=0.3, b=0, J_r=1): (S_c+S_r)/S*_K = 0.798, 0.978, 0.9975, 0.99977 at R = 3, 10, 30, 100, and (S*_K-S_c-S_r)T_c/delta_r = 1.009 to 1.000, as the text below predicts.
Replacement for the case |Omega_ci| <= 1 of the proof (the case |Omega_ci|>1 can stay): "If |Omega_ci| <= 1, then M_r-|J_r| = 2F_r+(|Omega_r|-1)|J_r| > 0 as shown. Let the gas carry (|J_r|+|J_2r|, J_r, J_2r) and give the rest, delta_r = M_r-|J_r|-|J_2r| >= 2F_r-|J_2r|, to the hole: S*_K(q_c+q_r) >= S_K(E_c+delta_r, J_c) >= S_c+delta_r/T', with T' the largest temperature of the holes (E,J_c), E_c <= E <= E_c+delta_r. Here |J_2r|/F_r = O(r0), and S_r/F_r = 4 pi mu (1+sqrt(1-chi^2))/|K| = O(r0), so this exceeds S_c+S_r for small r0. The argument needs delta_r to be small, not J_r, so it also holds for r0 -> 0, R -> infinity at fixed J_r [M; that the reaction of the hole is uniform in R is a scaling argument as in 4.3, A]." Label the remark "[M], uniformity in R [A]" and refer to this.
(For |Omega_c1|>1 I did not prove that q_r lies in C. In my double-precision samples M_r-|J_r| < 0 appeared at some near-extremal points; the 4 different ones I recomputed with 40 digits gave M_r-|J_r| > 0, so those were rounding errors (ergo2.txt). The present argument for this case does not need it.)

**S3. Sec. 2, definition of "regular": families in which only some components have J_2=0 are not covered.**
Sentences: "(for families with J2=0 the J_{I,2} are left out)" and "(For families with J2=0 the statements for i=2 are void.)"
Sec. 5 treats a ring without S2 rotation around a hole with b != 0. There J_{r,2}=0 identically and J_{c,2} != 0. J_2 cannot be moved between ring and hole inside this family, so Lemma 1(b) does not give Omega_{r,2}=Omega_{c,2}, and neither sentence applies. No later result uses this equality, but the lemma as stated is not proved for such a family.
Replacement: "(a J_{I,2} that vanishes on the whole family is left out)" and "(The statements for i=2 hold for the components whose J_{I,2} varies, and are void if there is none.)"

## MINOR

**M1. Sec. 2, Lemma 1(a).** "The largest leading entropy ... is S*_X(q) = sup{...}". The sup need not be attained; for thin Saturns in the rank-2 region it is not (remark in 5.2), and there S*_X = S*_K. Replace "The largest" by "The supremum of the", and add after Lemma 2: "If S_X < S*_K for every bare member, the sup may still equal S*_K, but it is then not attained, so there is no phase."

**M2. Sec. 3, proof of Prop. 3.** "The sup is therefore attained on the closure of the family (S>0, T >= 0) or at S=0." The edge r -> 0 is not discussed; for ab != 0, S -> infinity there at T<0. Add: "For T >= 0, a^2b^2 <= r^4(1+2r^2+a^2+b^2), so S -> 0 for r -> 0."

**M3. Sec. 4.1, "so every thin ring is a regular member".** The Jacobian shown is that of (M,J1,J2), while "regular" is defined with (S,J1,J2). Add: "(for T>0 the two are equivalent by the first law)". I checked the second Jacobian directly: -48 pi^4 mu^4 R^3 (1+7R^2+9R^4) sqrt(2+3R^2) (1+sqrt(1-chi^2)) / (sqrt(1+3R^2) sqrt(1-chi^2)), nonzero for chi<1 (misc_own.txt).

**M4. Sec. 4.1, "At fixed T and chi the free energy is F ~ sqrt(-det h)|K|".** The variation has to be done at fixed T, Omega1, Omega2. Add: "(Omega2/T depends on chi only, so fixed T and Omega2 is the same as fixed T and chi)".

**M5. Sec. 0, item 3, "for a thin enough ring around a fixed hole (Prop. 6)".** Prop. 6 also fixes the radius. Write "around a fixed hole at fixed radius", or use the text of S2.

**M6. Sec. 2, first law, "derived in hep-th/0702111 for vacuum gravity in flat space".** That derivation has one rotational Killing vector (xi + Omega_i zeta); the paper here uses two. Add "with one rotation; the extension to two is immediate".

**M7. Sec. 5.1, "Take any non-extremal Kerr-AdS5 hole".** The restriction is not needed for Prop. 5: at T=0 one has q(x+)=0 and, since then b != 0, q is strictly increasing, so -det h is still positive and increasing for x>x+. Optional: "(the same holds for T=0)".

## Labels and the overall claim

- [P] for Lemmas 1, 2, 4, 5, Prop. 3 and (3.1) is honest: the text says that [P] means "proved from (G1)-(G4) and the first law". [A] at folds, for the first law with several horizons and for the finite-thickness arguments is honest. [C] and [N] are used correctly in Secs. 2-5. [M] is honest for Props. 4-6; the closing remark of 5.2 has no label and needs one (S2).
- Is something used that is not in (G1)-(G4)? Only the order of limits (horizon fixed while G -> 0), which is stated below (G4) but not numbered, and the first law, which is stated. In the remark of 5.2, where R may grow with G, the text says so and marks it [A].
- "Partial result: lemmas under stated assumptions (gas; first law with one term per horizon), leading-order matched asymptotics, and numerics without rigorous error bounds. Not a proof." This is justified for the analytic part. I would add "and physical or scaling arguments (folds, uniformity in the radius), marked [A]", because these are neither lemmas nor matched asymptotics.

## What I checked and how

1. Lemma 1: every step by hand, including the cone argument for J_2=0 (the replacement g-eps(g-(|g2|,0,g2)) lies in C), the signs in (c), the extremal remark and the fold discussion. At folds the text claims only [A]; the statement of Theorem 1 of arXiv:1512.02644 and the first law in hep-th/0702111 were compared with the sources. Lemma 2: correct for suprema that are not attained.
2. Prop. 3: global coordinates (S,J1,J2), compactness, exclusion of |a|,|b| -> 1, S=0 and T=0 by hand. Numerically (prop3_own.py): 24 random charges (12 bare, 4 rank-2, 8 rank-4; both signs of J_i, J2=0 and |J1|=|J2| included), SLSQP from up to 60 starts over (r,a,b) with the four linear cone constraints and T >= 0: own maximum / sstar - 1 between -1.1e-9 and +3e-11. At the optimum |Omega_i|=1 exactly where the gas carries J_i. Seeds (1.1), (1.2) and (3.1) re-derived by hand.
3. Prop. 4: M, J1, J2, S and (4.1) derived by differentiation from F = pi D mu, mu = |K|/(2(kappa+sqrt(kappa^2+Omega2^2))), of the Kerr string (prop4_own.py), equal to the formulas in 4.1 to 15 digits at a generic point with chi != 0. Inequality: 1750 random rings (R from 1e-3 to 1e3, eps from 1e-5 to 1/3, chi = 0, 1 and random) with an own S*_K (agrees with sstar to 4e-7): (4.2) with the factor 1.22 never violated; largest ratios 0.0245, 0.0776, 0.135, 0.257, 0.462, 0.770 at eps = 0.001, 0.01, 0.03, 0.1, 0.2, 1/3, as in the table. The ratio grows with eps at fixed R and chi (used in the Corollary), on a grid. Proof steps (i)-(iii) by hand. (4.1a) and its minima 1.27 and 1.73, the amplification factor 1.55-1.67 of 4.3 and the Emparan-Reall numbers 1.14 and 1.30 confirmed.
4. Prop. 5: -det h and |K|^2 re-derived with sympy from the Hawking-Hunter-Taylor form of the metric, difference zero; q(x+)>0 <=> T>0; omega_d(x+)=Omega_c1. 224238 sampled equilibria (co- and counter-rotating, double precision) all have |Omega_ring|>1. Prop. 6: no sampled case at eps = 1e-3 with S_c+S_r >= S*_K beyond rounding (1e-9 relative). Formula (5.1) re-derived by hand. Remark: for (11,5,5) the infimum of E-|J1|-|J2| over holes with J2=5 is 1.892 (found at a=0, r -> 0), in agreement with ">= 1.89"; ratios 0.765, 0.941, 0.985 reproduced by rerunning check_helical.py (not independent).
5. Lemmas 4, 5: proofs by hand; bound of Lemma 4 never violated on 40000 thin rings and 17515 Kerr-AdS5 holes (last_checks.py).

## What I did not check

Sec. 1.5 and Secs. 6-7; the data in the last table of 4.3 and the M=10 numbers; the gas formulas of 1.3 beyond power counting; the evolution search behind the table of 5.2; equilibrium of off-plane and helical orbits around a rotating hole (only [N] in the text); the matched expansion at next order; existence of the initial data assumed at folds.

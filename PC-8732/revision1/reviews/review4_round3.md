FINAL

# Review 4 (round 3): revision/step4_stationarity.md and what changes.md claims from it

Read: proof.md at the lines named in the brief (and, for single points, l. 60-145, 258-292, 375-383, 434-447, 715), step4_stationarity.md complete, changes.md complete, README.md, the author's stored check outputs and the heads of two of his scripts. Not read: log.md, plan.md, status.json, anything in reviews/, other folders of scratch/ (except the brief).

"By hand" below means: I re-derived it myself. Numbers come from my own scripts in /workspace/scratch/review4/ (own Regge-Wheeler solver, own toy hole, own tests), not from the author's.

## Summary

No FATAL objection and no GAP. I could not break the Proposition (0.1) or the Consequence (0.2). Four MINOR points and seven points of WORDING remain. Two of the MINOR points (M1, M2) are sentences of section 10 that are wrong or not derived as they stand; both concern terms that stay o(S0), and both have a repair of a few lines.

| No. | place | seriousness |
|---|---|---|
| M1 | sec. 10, "Exceptional labels" (l. 362); sec. 1 (l. 34) | MINOR |
| M2 | sec. 10, "Packets that belong to no slot" (l. 368); table row "first and last cut" (l. 430) | MINOR |
| M3 | sec. 1 (5a), sec. 3: entropies in the state of the ideal hole may be infinite | MINOR |
| M4 | changes.md items 5 and 9: "kappa = 0.0438 if assumption 5 holds only for Gamma >= 1e-5" is kept beside a bound now called proved | MINOR |
| W1-W7 | see below | WORDING |

## Objections

### M1. MINOR. The weight of the exceptional mass labels is not <= S0^-3 in the late slots

*Statement that fails* (sec. 10, l. 362): labels "for which the mass differs from M by more than ln S0 Planck masses ... By statements 2 and 3 of A2 their total weight in all slots is at most S0^{-3}", and "Together this contributes only o(1)".

*Why.* The slots run until S_BH = S0/ln S0. A mass fluctuation grows during the evaporation like 1/M^2. The package gives the variance itself (proof.md l. 715): Var M = (d_E/4a)(M0^4 - M^4)/M^4 = 0.0654 (M0^4/M^4 - 1). At S_BH = S0/ln S0 this is (0.256 ln S0)^2. So the threshold ln S0 is only 3.9 standard deviations, for every S0, and the weight outside is about 9e-5, not S0^-3. The stated weight is right only while S_BH > 0.63 S0/sqrt(ln S0) (`sec10.py`). Statement 2 of A2 ("up to O(sqrt(ln S0)) Planck masses", proof.md l. 305) is correct at a fixed fraction of the evaporation, but Hawking's own state violates it in the last part of the range that is used here. So for these slots the hypothesis contradicts the rest of A2.

*Effect.* None on (0.2). In the slots concerned even a complete failure costs at most 1.485 * 0.63 S0/sqrt(ln S0) = o(S0). But it is not o(1), and it is not covered by (11.2).

*What settles it.* Either stop the slots at S_BH = delta' S0 with a fixed delta' and let delta' -> 0 at the end (then statement 2 is true with a constant that depends on delta', and the rest costs at most 1.485 delta' S0), or take the threshold ln^2 S0 (weight about exp(-7.6 ln^2 S0); the mass is then still known to a fraction ln^{5/2}S0/sqrt(S0)) and assume statement 2 in the matching form. The same remark belongs to statement 2 of A2 in the package.

### M2. MINOR. The bound 20 sqrt(S0) ln S0 for Q_0, Q_{n_s+1} and Q^+ is not derived

*Statement that fails* (sec. 10, l. 368): "For given position of the hole at the end of each of these times ... assumption 3 and (9.3), now without packets, bound the entropy of this radiation: it is on average at most 1.001 times Hawking's value".

*Why.*
1. Assumption 3 is formulated for a slot of the length S0^{1/4} r0, because the hole moves by much less than r_h in this time. The times here are 3 xi to 4 xi, about 1.5e3 sqrt(S0 ln S0) r0. With the recoil constants of the package the hole moves in 3 xi by 950 sqrt(ln S0) r0 (rms, one axis) at the Page time, and by 3500 sqrt(ln S0) r0 at S_BH = 0.1 S0 (`windows.py`). Relative to its position at the end, the radiation is not in the low partial waves, and assumption 3 says nothing about the second moments relative to this one position.
2. (9.3) needs Lemma D for the trace of N_H, and Lemma D is stated for omega >= omega_min = S0^{-1/16}/r0. Q_0, Q_{n_s+1} and Q^+ contain frequencies down to S0^{-b}/r0 or S0^{-2b}/r0.
3. For Q^+ no first label X is given, so the position has about S0^{9/4} cells of the size S0^{-1/4} r0, not S0. The label then costs up to about (9/4) ln S0, not ln S0.

*Effect.* None on (10.3), (11.2) or (0.2). The count that the text uses for Q_1 ... Q_{n_s} works here as well: N = 1.8 sqrt(S0) ln S0 quanta (this number does not depend on the frame) in D modes, D a power of S0, have at most the entropy D g(N/D) <= N[1 + ln(1 + D/N)], a few times sqrt(S0) ln^2 S0. This is far below the first term of (10.3). Theorem 2(a) of the package gives the same order.

*What settles it.* Replace the sentence by this count (and 20 sqrt(S0) ln S0 by O(sqrt(S0) ln^2 S0)), or cut the three times into pieces of the length L with their own labels.

### M3. MINOR. Entropies of the ideal hole can be infinite

*Statement that fails* (sec. 3, l. 131-139): S(A|B) := S(AB) - S(B) is used in the state Psi° for B = E_p and B = R°_p.

*Why.* (5) restricts Psi° on N(u_{nu-1}) only by the trace distance delta_5; (5b) bounds quanta only for the f_i, i in I. A state such as (1-delta)rho_x + delta sigma with S(sigma) = infinity is allowed. Then S°(E_p) and S°(E_p F_p) are infinite, and S°(F_p|R°_p) is "infinity minus infinity". If R7 holds with exact numbers, Psi° = Psi_x and there is no problem; it arises only in the weaker form of (5).

*What settles it.* One line in (5): Psi° has a finite mean number of quanta in N(u_{nu-1}). Or define S(A|B) := S(A) - I(A:B), which is finite because S°(F_p) is finite by (5b). Duality for pure states, strong subadditivity and [Wi, Meta-Lemma 17] (its bound does not depend on B) hold in this form, and nothing else changes.

### M4. MINOR. The variant "assumption 5 only where Gamma >= 1e-5" is not covered by the proof

*Statement* (changes.md items 5 and 9, both keep it; also README l. 24 of the package): with assumption 5 only for Gamma >= 1e-5, kappa = 0.0438 and the bound is about 0.025 S0. The lower bound beside it now has the label "proved".

*Why it is not covered.* (5)/(1.2) demands ||B - B^lin|| <= eps_5 for the packets a_j = a(phi_j), which contain all frequencies of one common band in every channel of the set A. In the examples of section 12 this includes frequencies with Gamma = 1.5e-13 (graviton, l = 3, omega = 0.1/r_h) or 7e-23 (l = 4, omega = 0.04/r_h). What the text proves is that the *errors* need not be small compared with Gamma. It does not prove a result in which nothing is assumed where Gamma < 1e-5. The number itself is right: I find 1.0427, 1.0438 and 1.0495 for the limits 1e-6, 1e-5 and 1e-4.

*What settles it.* Use the filtered packets a(y phi_k) instead of the a_j: with B~_ik = [f_i, a(y phi_k)*] the operators a(y phi_k) - Sum_i B~_ik* f_i commute with all f_i, their commutator matrix is (1/W) Int zeta^2 |z|^2 plus errors, hence <= 1 + errors, and only frequencies with Gamma > q occur. Or keep the sentence and mark it "numerical, not covered by II.3".

### Wording

- **W1** (sec. 1, l. 81). "(5) follows from R7 as it is worded": (1.3) does not follow from R7 alone. R7 bounds the errors only "as a matrix"; a matrix of norm eps_5 spread over the S0^{1/4} earlier packets of the slot satisfies this and spoils (7.3), as section 11 says itself. The sentence of R7 on causality speaks of the amplitude of the linear wave equation. (1.3) comes from assumption 1 ("Waves that come in much later than the radiation has gone out commute with it"), read with a summable rate. So: "from R7 and assumption 1". With this reading I agree that (5) is not stronger than the package. Also "delta_5 = 0" should be "delta_5 negligible", since the a_j commute with N(u_{nu-1}) only up to negligible numbers. And if only the first part of the label is used, it must be noted with the accuracy S0^{-1/4} r0 instead of r0 (ln K <= 3 ln S0; nothing changes).
- **W2** (sec. 10, l. 350). "The projections on z": position and M_rest do not commute, [X, M_rest] = iP/M (the package says so after Theorem 3's algebra, sec. 5), so there is no joint projection on a cell. Harmless: measure first the mass, then the position. The products P_X P_M lie in R_X(u_nu), the mixture is exact, each state stays pure, and the concavity step is unchanged (tested on random states with non-commuting parts, `labels.py`).
- **W3** (sec. 10, l. 364). "All cuts, for all X, lie before the cut u^+ = u + 2 xi" is false for u_P < u < u_P + xi, because the cut 0 lies at original times up to u_P + 3 xi. There (0.2) is trivial (only the radiation of a time <= xi comes in). One sentence is missing.
- **W4** (changes.md, item 14). After items 15 to 26 the following sentences of the package are no longer true and are not in the list: "the 33 editorial edits" (proof.md l. 7, l. 131; README l. 30; issue.md l. 42), "Nothing else was changed. A script checked that, apart from these 33 edits, ..." (proof.md l. 135), and "copies, verbatim" (README l. 30, issue.md l. 42).
- **W5** (changes.md item 6 and README l. 10). The bounds are called useful for "P >~ 10^6 r_h" in one place and for "about 10^5 r_h and more" in the other.
- **W6**. If II.3 becomes part of proof.md, omega_min has two meanings (A1: S0^{-b} T_H; here S0^{-1/16}/r0), as has u_0 (general cut in Theorem 1; here the cut 0). Within the text P is the period and a momentum, and n is the occupation number and a direction.
- **W7** (sec. 12). In the lines "best" the bound is not "as small as possible": I find 0.40 instead of 0.51 (q = 1e-6, P = 1e5) and 1.9 instead of 2.9 (q = 1e-8, P = 1e5). The printed values are valid upper bounds.

## Steps that I tried to break and that held

- **Sec. 0.** (0.1) is the sum of (8.4), (9.5) and (10.1), with the right factors. The defect of the original step is real: in my toy hole (real l = 1 barrier, emission modulated with the period P) the bound from one lattice is between 0.60 and 1.34 times the stationary value, and its mean over the offsets is below it.
- **Sec. 1.** I looked for a hole that satisfies R7 and assumption 1 but not (5): none found, apart from the point in W1. (3a) and (3b) are the package's "relative errors o(1) at every frequency"; displaced holes change the high partial waves only by a fraction that vanishes, because omega >= S0^{-1/16}/r0. (3c) is used in the right direction. The label from what is left *after* the slot does not bias assumption 3 (recoil of one quantum about S0^{-1/2} of a cell).
- **Sec. 2.** (2.2) to (2.7) by hand.
- **Sec. 3.** The sum telescopes for every offset. (3.2): I opened [Wi] (arXiv:1507.07775, TeX source); Meta-Lemma 17 says what is used, for arbitrary B, and the constants 8 delta_5 and 4 g(delta_5) follow. The sign (true hole -> ideal hole) is right. (3.3) by hand.
- **Sec. 4.** Commutators of d, e, c by hand, also for C with negative eigenvalues. (4.5) and (4.6) also numerically with random errors in B, a second channel and early rows bounded by theta_d: (4.6) closes to 5e-11 (`sec4.py`). The c commute with N(u_{nu-1}) and F_1 ... F_p; they need not commute with later packets.
- **Sec. 5.** Lemma A (i) to (iii) by hand, also for states with <z> or <zz> different from zero and for zero eigenvalues.
- **Sec. 6.** Lemma B by hand; the inequality may be used in this direction because the function S(N) increases with N. Objects that depend on x, p, s (B, delta^4, delta^5) are kept out of the average and bounded by norms.
- **Sec. 7.** (7.1) to (7.4) by hand, including the joint concavity of delta g(2N/delta) and the case delta_5 > 1/2.
- **Sec. 8.** Lemma C by hand and for 60 random symbols; (8.2) on 2e5 random pairs; (8.3) and (8.4) by hand.
- **Sec. 9.** (9.1) to (9.5) and Lemma D by hand; Lemma D also in one numerical example. The mean over s of Pi h Pi is (9.4).
- **Sec. 10.** The chain of labels, step by step, by hand and on random pure states (first part costs ln K, second part costs nothing, adaptive labels need not commute, concavity at the end). Lemma E, the count of D, the Bogoliubov weight where the frame changes. Numbers: 163.4, 353.9, 31.6 r0, 57.7 r0, 171.9, 965 (text: 163.5, 354, 31, 58, 172, 965).
- **Sec. 11.** (11.1), (11.2) up to M1, the order of the limits, and uniformity in the slots (m is the same in all slots). Own solver: kappa = 0.042545, photons 0.04411, gravitons 0.02879, sigma = 1.8837e-3, 5.922 and 0.2519 per quantum, beta = 1.48469, S_BH(u_P) = 0.59754 S0, deviation 0.02438 S0.
- **Sec. 12.** kappa_par = 0.0594, 0.0161, 0.0047, 0.0004. kappa_per for the choices of section 11 agrees in 14 of the 15 entries; for q = 1e-8, P = 1e5 I find 9.8e5 instead of 8e5, where the bound is meaningless anyway.
- **Sec. 13 and sources.** Opened: [HP] Theorem 2.1, [Ru] eq. (3) and Theorem 6, [WGC], [KGE] eq. (1), [Wi]. Each says what it is cited for, with the right number. The stored outputs of the author contain the quoted 0.993, 0.504, 0.97 and 1.03 (not re-run).
- **changes.md.** All 31 "Old" quotes that my script finds occur word for word in the package. Apart from M4 and W4 I found no place that is missing, and no new sentence that claims more than the text proves. The README claims no more than the text.

Not examined: whether assumptions 1, 3, 5 and A2 are true for a real hole (the size of delta_5 in section 1 is an estimate, and is called one), and the other steps of the package.

## Verdict

The claim holds. The Proposition follows from assumptions 1, 2, 3 and 5 in the form of section 1, and this form of assumption 5 is not stronger than R7 taken together with the causality in assumption 1. The Consequence follows with statements 2 and 3 of A2, where statement 2 has to be read with the restriction of M1. kappa = 0.04255 is unchanged and confirmed by an own computation. All error terms are bounded and are together o(S0) in the stated order of limits; the two bounds that are wrong or not derived as written (M1, M2) can be replaced by bounds that are still o(S0). The result is conditional on physical assumptions, and it is asymptotic: for real holes the bounds say nothing, as the text states.

Nothing that affects the claim has to be repaired before it may be recorded as proved, but the two passages of section 10 named in M1 and M2 should be corrected in the same step, because one of them is false as written and the other is not derived.

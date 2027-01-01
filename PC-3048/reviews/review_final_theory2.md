# Referee report 2: theory of part (b) (Secs. 8, 9, 10, 13, 15) and the changed passages of Sec. 1

Started 2026-12-31 13:05 UTC, finished 2026-12-31 13:44 UTC.
Reviewed: `scratch/review_e/solution_frozen.md` (81012 bytes). My code: `scratch/review_e/own/`.
Notation: l = ln t / l0, h = sigma/sigma_G, a = lattice constant, v = -d<g>/dl, F_s = static force (field of the static branch at the given <g>, minus the actual field).

## Verdict

**No FATAL finding. The proofs of (A), (B) and (C) in Sec. 9(vi) are correct as stated.** I went through every step and found no wrong inequality.
**The answer in Sec. 8 and the conclusion of Sec. 13 are not acceptable as written.** They say that local jumps remove both logarithmic laws, in every dimension. For L2 this is wrong. Near and above d = 6 the decay through the plateau stays linear in ln t when jumps dominate. Its window even grows faster than in mean field. In d = 3 both laws are lost, but already because of the static exponents, not because of the linear law that the text blames.
What has to change: a few sentences in Secs. 8, 9(vii), 13 and 15 (MAJOR 1 and 2), and one attribution in Sec. 1 (MAJOR 3). No new simulation is needed. The answer "no" for d = 3 is not touched.

## FATAL

None.

## MAJOR

### MAJOR 1. Jumps do not remove L2. The reason given in Sec. 8 and the conclusion of Sec. 13 are wrong for this law
**Where.**
* Sec. 8, item 2: "Both logarithmic laws rest on d_l g ~ (force)^(1/2). Jumps make the mean velocity proportional to the mean force."
* Sec. 13: "So the logarithmic laws are not the asymptotic laws in any dimension."
* Sec. 8, headline: "No. [...] For other dimensions it rests on the argument of Sec. 13."

**What is wrong.**
1. Only L1 rests on the square root. L2 is a straight line in ln t because the force is nearly constant for |g| << |sigma|^(1/3). This is true for any relation between velocity and force. The square root fixes only the slope.
2. With jumps and mean-field statics (d > 6) one has v ~ |h-h_c| + C (g-g_c)^3, up to a logarithm. The decay through g_c is again linear in ln t. Height ~ |h-h_c|^(1/3), as in mean field. Slope ~ |h-h_c| instead of |h-h_c|^(1/2). Window ~ |h-h_c|^(-2/3) instead of |h-h_c|^(-1/6).
3. The head of Part (b) says about the window: "This growing window is what makes the law characteristic of the singularity." By this criterion L2 survives for d > 6 at late times. The table in Sec. 13 has the right exponents, 1/3 and 2/3. One may define L2 by its amplitude B = sqrt(6 abs(sigma))/pi. Then the text must say so, and must add that a logarithmic decay with vanishing height and growing window survives.
4. Close to d = 6, Sec. 13 itself says "L2 keeps B ~ |sigma-sigma_c|^(1/2)" before the jumps take over. Afterwards the slope is ~ |sigma-sigma_c|. For d = 5.5 the first-order exponents give height 0.27, window -0.23 (smooth) and -0.73 (jumps). So the argument of Sec. 13 does not support "no" for L2 near d = 6. Sec. 8 does not mention this.
5. In d = 3 the linear law is not the cause. Take the published static exponents and smooth motion, i.e. the first relation in (13.1). Then z = 0.62, theta = 0.04 (L1 has 2) and the height exponent is 0.02 (L2 has 1/3). Both laws are lost already through the statics, whatever the relation between velocity and force.

**How I know.** Own code for the infinite-range model (`mf_stat.py`, `mf_dyn.py`, `lag.py`, `l2jump.py`, `an_l2.py`), P = 0.2:

| h-h_c | slope at g_c | width of the part with slope within 20 % | height of this part | same width without jumps |
|---|---|---|---|---|
| -1e-3 | 4.6e-3 | 32 | 0.146 | 6.0 |
| -1e-4 | 3.7e-4 (direct simulation: 3.76e-4) | 182 (direct: 180) | 0.068 (direct: 0.067) | 8.8 |
| -1e-6 | 2.7e-6 | 5.5e3 | 0.0147 | 18.9 |
| -1e-8 | 2.1e-8 | 1.5e5 | 0.0032 | 41 |

Local exponents at the end of the table: slope 1.05, width -0.72, height 0.33. The rows come from the lag of a single jump, without fit. The direct simulation is independent of that.

**Smallest fix.**
* Sec. 8, item 2: "In d = 3 the plateau hardly varies before it is lost (1/delta = 0.02, beta/nu = 0.025). This alone removes both laws. In addition the correlator relaxes by local jumps. They replace L1 by a slower power of ln t, for d > 6 and weak noise only after an exponentially large ln t. They do not remove L2: near and above d = 6 the final decay stays linear in ln t, with slope ~ |sigma-sigma_c| and a window that grows faster than in mean field."
* Sec. 8, headline: say "No in d = 3". Then: L1 is replaced for every d (if rho > 0); L2 keeps its form near and above d = 6, with other exponents; d = 4, 5 conjectured.
* Sec. 13: "So, if rho > 0, L1 is not the asymptotic law in any dimension. L2 keeps its form for d > 6 and close to 6; the exponents of its slope and window change."
* The headline of `README.md` ("They do not survive at the singularity for d<6") and `log.md` (entry on MAJOR 3) say the same and need the same change.

### MAJOR 2. (9.4) is a correct identity, but it is not the law that Secs. 13 and 15 take from it
**Where.** Sec. 9(vii), sentence after (9.4). Sec. 13: "For d > 6 the force at the singularity is ~ (g-g_c)^3, so L1 is followed by [...]", "All this needs v >> kappa_0". Sec. 15: "The step from jumps to a linear law follows from 9(v) and is confirmed without fit".

**What is wrong.**
1. The right side of (9.4) contains the actual <g^3>. The cubic law of Sec. 13 is that of the static force F_s. The two are not equal. A region that has lost its static state stays near it for a time ~ ln(1/v). This changes <g^3> at a given <g>. The change is also proportional to v, and it is larger than kappa_0 v.
2. In the author's test model I find F_s/(kappa_0 v) = 30 for P = 0.1 (from l = 16 to 90) and 17 for P = 0.2 (h-h_c = -1e-4). It grows like ln(1/v), up to 45 at v = 1e-6. In the symmetric variant of MINOR 10 it is 6 to 10. So v = F_s/kappa_0 is wrong by this factor.
3. The exponents survive, because the lag is linear in v up to the logarithm. But this is the missing step, and it is not contained in 9(v). What the test confirms without fit is only <(d_l g)^2>/v = rho W. That is kinematics.
4. The condition v >> kappa_0 is too weak by the same factor. For P = 0.1 the local exponent between l = 4 and 8 is already 1.29 (1.78 without jumps), although v falls only from 38 to 7 kappa_0 there.
5. "In a time of order one, however slowly <g> changes" is not right. The time is ~ ln(1/v). This is what decides the coefficient.

**Smallest fix.** Add after (9.4): "At a given <g> the right side is smaller than the static force F_s, because regions that have lost their static state need a time ~ ln(1/v) to leave it. This lag is proportional to rho v ln(1/v). Hence F_s = Lambda v with Lambda ~ rho ln(1/v), larger than kappa_0. For smooth motion the lag is even in v, so F_s ~ v^2." Then use Lambda instead of kappa_0 in Sec. 13 ("needs v >> Lambda") and Sec. 15. Write g-g_c ~ (ln t/ln ln t)^(-1/2), or "up to a logarithm", also in Sec. 13. In Sec. 15 write "follows from the lag of the jumping regions" instead of "follows from 9(v)".

### MAJOR 3. "The A3 singularity corresponds to this end point" is published, in a paper that is cited for something else
**Where.** Sec. 1, "Known before", item on arXiv:1507.06422, and "I found no published counterpart of: [...] Part (b)". Sec. 13, late times for d > 6.

**What is missing.** Nandi et al., arXiv:1401.3253, write near the end: "Indeed, the A2 line is analogous to the spinodal line of the RFIM [ref.], which terminates at the A3 RFIM critical point." This is the central idea of 9(i) and Sec. 12. The text cites the paper only for d_c = 6 and "the analogy with the random-field Ising model". Directly after arXiv:1507.06422 it gives the identification without a source.
The same paragraph names "the possibility that above d>6 MCT indeed captures the correct behaviour", says that the dynamics of the RFIM in high dimensions has not been worked out, and calls the comparison "a topic worth a further studies". Sec. 13 answers this question for (U) and does not say so.

**Smallest fix.** "[...] which terminates at the A3 point (arXiv:1401.3253)". In Sec. 13 one sentence: "arXiv:1401.3253 left open whether MCT is correct above d = 6. For (U) it is, up to a time that is exponentially large for weak noise." Limit the claim of novelty to the equation, the exact statements, the numbers for d = 3 and the late-time law.

## MINOR

1. **Sec. 8, table, row 2, "proved for (U): both laws are cut off".** The table is "in the limit g0 -> 0". In this limit a -> 0. L1 is proved only for fixed a, and in the continuum only the lower half of the window of L2 is removed ((C) is needed for the upper half). Sec. 15 says it for L1, Sec. 8 does not. Fix: "proved: L2 also in the continuum limit (lower half of its window), L1 on a lattice of fixed spacing".
   *Better fix (my argument, nobody has checked it).* Let -lap Z + Z = s in B, Z = 0 on its boundary, and E = {|Z| <= Lambda in B}. Start the comparison solution from G' + Z with G' = G1 + Lambda + 1 instead of G1. The white noise cancels: the starting force is -Z + r g + g^3. It is positive and at most of order Lambda^3, for every a. The rest of (C) goes through with the cells of (B). P(E^c) <= C l^d exp(-c Lambda^2) uniformly in a for d <= 3. The best choice Lambda = l^(2/15) gives <g>(l) <= C exp(-k l^(4/15)), also for a -> 0. Test (`uni.py`, d = 3, a = 1, 1/2, 1/4, 1/8): largest starting force 34, 47, 54, 63, against 5, 12, 40, 108 for the uniform start. To be written down: steps 5-8 on a lattice, uniformly in a.
2. **(C) starts from a uniform G1 at l1, but (U) starts as 4/l^2 for l -> 0**, i.e. from G1 = infinity. C and k depend on G1 (M contains G1^3). Say so, or use that 4/l^2 + b + Z with b >= Lambda + 1 lies above this solution, because its force is at least 64/l^6 (where abs(Z) <= Lambda; at large distance b has to grow slowly).
3. **Sec. 8, item 1, "in every dimension".** In d = 1 there is no singularity to move: in an infinite chain with Gaussian noise strong local fields stop every avalanche. For d = 2 it is debated whether the hysteresis loop has a critical point (arXiv:1710.04032, last section). Write "in every dimension in which it exists".
4. **Sec. 8, "exponentially long time".** It is l = ln t/l0 that is exponentially large.
5. **Sec. 8, "the logarithmic laws live at small |g|".** Not true for L1 at l < 3. Write "L2, and L1 at late times".
6. **Sec. 8, "LJS expect the opposite".** The quotation is exact. But LJS give no range of times or distances, and von Schweidler's law is preserved only far from the plateau. In the same sense both logarithmic laws are preserved for |g| >> g0. Say "LJS expect that it persists, without giving a range".
7. **Sec. 8, headline, "for ln t < 3 l0".** This is the number for d = 3; (10.2) has 5.4, 16 and 85.
8. **(9.4), "c_1 >= 1".** If jumps carry the fraction f_J of the change of <g>, Jensen's inequality gives c_1 >= (1-f_J)^2. Besides, c_1 grows like ln(1/v), because dg/dx ~ x^(-1/2) before each jump. Neither matters for the result.
9. **Sec. 9(vii), "(U) does not change under l -> -l".** The equation (d_l g)^2 = R does not. The condition d_l g <= 0 does.
10. **The test model does not obey 9(v).** With different K_i the average of K_i (g_i - <g>) is not zero: -0.015 for P = 0.1 and -0.056 for P = 0.2 at the critical point. The couplings are not symmetric and there is no energy H. With the K-weighted mean instead of <g> the model is symmetric. I ran this variant for P = 0.2: local exponents 1.19, 0.81, 0.63 for l = 8, 16, 32, the same crossover. So the conclusion stands. Say it, or change the model.
11. **`mf_jumps.out` does not exist**, and the run for one value of P took more than 45 minutes on the busy machine (`code/README.md`: 20 min for all). At present a reader cannot check the table against an output file.
12. **Step 7, the reason for delta_0 > 0 is missing.** One line is enough: the mean of the integral I of V along the path is at least (3/4) 2^(-d) c^2 times int_0^1 (4 pi u)^(-d/2) exp(-d/4u) du, and 1-exp(-I) >= I (1-exp(-V_max))/V_max.
13. **(C), "for bounded symmetric noise".** Add "with bounded density", which (9.1) needs.
14. **arXiv:1507.06422.** The description is correct, but two points are missing. (a) The link between A2 and the RFIM spinodal is not theirs; they credit S. Franz et al., Eur. Phys. J. E 34, 102 (2011). (b) They state that disorder "does not destroy the spinodal transition altogether", contrary to Rizzo; it moves and changes its nature. 9(ii) cites Rizzo for "no singularity left" at A2. Say that this holds for the unbounded cubic H, and that the RFIM keeps a displaced transition.
15. **arXiv:2403.07565 (Leuzzi and Rizzo) is not cited.** It derives the logarithmic decay at A3 from static replica theory and says that "there is at present no understanding of the fate of the dynamical power-law (and logarithmic) decays found in mean-field theory". This is the question of part (b). `M1_A2_construction.md` mentions it, the solution does not.
16. **arXiv:1309.3194 is cited, but there is no copy in `sources/` and no entry in `log.md`.** The rules allow only sources that were opened. Confirm it or remove it.
17. **Sec. 13.** "Avalanches become relevant" below d = 5.1, and jumps decide the late times in every d. A reader will see a contradiction. Add: above 5.1 they are irrelevant for the statics, but they still produce the friction.

## Answers to the specific questions

1. **Are (A), (B), (C) proved as written?** Yes, all three. See the table. Missing are one line in step 7 and the words "with bounded density" in (C).
2. **Do they remove both laws at mu_1 = 0?** On a lattice of fixed spacing: yes, both, for a uniform start. In the continuum limit, d <= 3: the lower half of the window of L2 only. L1 and the upper half are not proved there (MINOR 1 has a way). Since (A) holds at every h, there is also no other point on the line mu_1 = 0 where L2 could reappear.
3. **(9.4)?** Correct as an identity; its use is incomplete (MAJOR 2). The test is fair for what jumps do once they exist. It cannot show that they exist, which the text says. It has the defect of MINOR 10. The numbers are right: my kappa_0 is 0.00456 and 0.01574; my exponents for P = 0.1 are 0.92, 0.69, 0.57, 0.52 at l = 8, 16, 32, 64 (text 0.93, 0.69, 0.56, 0.50); the lag law gives 0.51, 0.47, 0.46 at l = 64, 128, 256 (text 0.50, 0.46, 0.44). The deviation from 1/2 is the logarithm. A copy of the current script gives 0.928, 0.692, 0.569 at l = 8, 16, 32. So the numbers follow from the code within 0.01 (the text has 0.56 for the last one).
4. **Sec. 13?** The exponents, (13.1), the window exponent and the table are correct, and the attributions are right. The conclusion about L2 is not (MAJOR 1).
5. **Secs. 8 and 15?** Sec. 15 is honest, apart from "follows from 9(v)" and "so L2 is cut off" in the continuum. Sec. 8 says more than the rest supports (MAJOR 1, MINOR 1, 3).

## Step table

| step | verdict | how checked |
|---|---|---|
| (A) 1: V >= r + (3/4) g^2, V >= w^2/4, w <= (4 delta)^(1/3) | correct | by hand |
| (A) 2: one-to-one, Schur complement, Hadamard, (9.1) | correct | by hand |
| (A) 3: Feynman-Kac, expansion of the product, order of limits | correct | by hand |
| (A) 4: S(t) <= C exp(-k' t^(1/3)); holding times independent of the path; the event n >= omega t/2 can be split off | correct | by hand |
| (B) 5: norm and gradient of eta_j; sigma_j independent; map is the gradient of a convex function, so one-to-one | correct | sympy, by hand |
| (B) 5: (P A^-1 P)^-1 <= P A P | correct (Schur complement; P A P is even diagonal) | by hand, random matrix |
| (B) 5: Cauchy-Schwarz, constant pi^2 d + r + 3c^2, (9.3) | correct | by hand; own solver in d = 3 (6144 cells, a = 1/4): no cell at c = 0.02 (bound 0.47); 0.016 at c = 0.1 (bound above 1) |
| (B) 6: g >= u/2 where u > 2 z_j; r >= 0 used | correct | by hand |
| (B) 6: comparison function, (sum)^3 >= sum of cubes, value 6d in the central cube | correct | by hand, 1.2e6 random points |
| (B) 6: independence for disjoint cubes | correct | Z depends on s in its cube only |
| (B) 7: V bounded, int V >= (3/4) 2^(-d) c^2 | correct | by hand |
| (B) 7: killing probability delta_0 > 0 | correct, reason not given | MINOR 12; heat-kernel integral 0.200, 0.045, 0.010 for d = 1, 2, 3 |
| (B) 7: counting, factor 2, exponents 1/2 and 1/(2 3^d) | correct | union over 2^n subsets; 3^d colours |
| (B) 8: strong Markov, E prod F/b <= 1 | correct | windows [T_k, T_k+1] do not overlap |
| (B) 8: Cauchy-Schwarz and average over the noise | correct | the cells depend on the path only |
| (B) 8: number of cells, at most 2N exceptions, probability <= 0.282, 0.080, 0.022 (N = 1; d = 1, 2, 3), tail exp(-n/8) | correct | by hand, exact binomial for n < 2000 |
| (B) result: K depends on d only for abs(h) <= 1, r < 1 | correct | r >= 1 is covered by step 1 |
| (C): box, order, g^B >= g, event E, P(E^c) | correct | by hand |
| (C): M = r G1 + G1^3 + Lambda, use of 9(iv) | correct | the largest force does not grow for r >= 0, also with a fixed boundary |
| (C): D, starting value, S(l/sqrt M) with (9.1) in the box | correct | walks that leave B contribute zero |
| (C): symmetry for the static term | correct | E is symmetric; exponentially small in l |
| (C): Lambda = l^(2/13), exponent 4/13; 1/3 for bounded noise | correct | sympy |
| (C) as a statement | confirmed in d = 1, Gaussian noise, r = h = 0 | direct run (`c_test.py`): local exponent 2.0, 2.7, 6.5, 15, 30 at l = 2...6 |
| (C) for the start of (U) and for a -> 0 | not covered | MINOR 1, 2 |
| Consequences at mu_1 = 0 | correct on a lattice; continuum: lower half of L2 only | by hand |
| (vii): contribution rho W v of the jumps | correct | by hand, own simulation |
| (vii): c_1 >= 1 | wrong in general, harmless | MINOR 8 |
| (vii): "mean velocity proportional to the mean force", used with F_s | incomplete | MAJOR 2 |
| (vii): rho > 0 for r < 0 | estimate, labelled as such | plausible |
| (vii): table of the test | correct within 0.02 | own code, two variants; lag law; copy of the script |
| 13: static exponents, z = 1/2 + eps/4, theta = 2 - 2 eps, window -1/6 - eps/9 | correct | by hand |
| 13: z = 2 + O(eps^2), theta = 1/2 - eps/4 | correct | cond-mat/9507118 |
| 13: table d = 3, 4, 5 and both rows d > 6 | correct | recomputed from tables 1 and 2 of cond-mat/9807336 |
| 13: d = 5.1 | correct | arXiv:1710.04032 |
| 13: conclusion "in any dimension" | wrong for L2 | MAJOR 1 |
| 10: table and (10.2) | agree with `oneloop.out`, `hartree.out` | reading; formula by hand |
| 15: activation estimate | correct | 0.10 at ln t = 20, 0.11 at 23.8 |
| [H4] in Sec. 1 | agrees with Sec. 2.5 | reading |
| Quotations from arXiv:2512.13092 and arXiv:1507.06422 | exact | string comparison with the sources; the second is in a footnote there |

## Status of `review_final_theory.md`

* **MAJOR 1** (proof narrower than the claim): resolved in Secs. 9 and 15. The false sentence on finite N is gone, Gaussian noise is covered by (C), uniformity in a by (B) for the final state. Sec. 8 still says "proved" for both laws in the limit g0 -> 0 (MINOR 1).
* **MAJOR 2** (scope of the headline): partly resolved. The basis is now given by dimension. But the surviving L2 near d = 6 has disappeared from Sec. 8 (MAJOR 1).
* **MAJOR 3** (jumps for d >= 6): resolved for L1 and in the table. A new error came in for L2 (MAJOR 1), and the derivation has a gap (MAJOR 2).
* **MAJOR 4** (disagreement with LJS): resolved, wording see MINOR 5, 6.
* **MAJOR 5** (arXiv:1507.06422): resolved, see MINOR 14. The more direct precedent, arXiv:1401.3253, is still not credited (MAJOR 3).
* **MINOR 1-13, 15:** resolved. For MINOR 5 (upper half of L2): on a lattice only.
* **MINOR 14** (width 2.4 or 2.5): cannot be checked, the table of Sec. 12 is not in this version.

## What I did not check

* Secs. 11 and 12 and everything in square brackets.
* That jumps have a positive density for r < 0 in every dimension.
* The behaviour of L2 near d = 6 in a finite-dimensional simulation. My numbers are for the infinite-range model, which stands for d > 6.
* The continuum version of (C) beyond the start state (MINOR 1).
* The other parts of part (a), and the network (not used).

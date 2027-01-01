> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

# Final review T: theory, logic and text (PC-007363)

Reviewer: independent referee without prior knowledge of the work, 2026-12-31. Read: task.md, solution/solution.md (state of 13:18 UTC), README.md, solution/code, solution/runs, the figure, the LaTeX of 2109.13645 and 2303.14879. Not read: log.md, plan.md, draft/, other reviews. Own scripts and output: reviews/scratch_T/own.

## Verdicts

| part | verdict |
|---|---|
| Theorem of Sec. 3 and its consequences (1), (2), (2'), (3), (3'), (4), (6), (6'), (iii), right-continuity | **PASS WITH CORRECTION.** Every statement is correct. One sentence in the proof of convergence is false; it is repaired in one line (F7). |
| (A) explicit families, p = 200 | **PASS** (small text corrections only) |
| (B) family (F), continuum limit | **PASS WITH CORRECTIONS.** The text shows that the values of two fixed weights converge, not that the maximizers do (F2). The conclusion is true: I closed the gap with a bound for the whole family. |
| (C) all weights on the grid, p = 200 to 3200 | **PASS WITH CORRECTIONS.** The conclusion follows from the quoted numbers with large margins. Some quoted bounds are too small by the gap that the text itself admits (F3), one statement about "what would spoil it" does not follow as explained (F4), and the use of weights that vanish on allowed distances must be discussed (F1). |
| step from (A), (B), (C) to "no" | Valid for the clock models and for the family (F). For all bounded functions on the circle nothing is established. The text says so in Secs. 6.2 and 8, but not next to the answer (F5). |

I found no error that changes the answer. The verdict on (C) concerns the logic; whether the numerical maxima of B_0 and B_3 are the true ones is the task of the second referee.

## Findings, by severity

### F1 (medium, class of weights). (C) compares with weights outside the class of the source paper, and the text does not say so

*Where:* Sec. 0, item 3: "all p/2-d+1 values are free and may vanish"; Sec. 5.4: "91 independent values f_10,...,f_100 >= 0, zero allowed"; Sec. 1, "Admissible class (task.md)".

*What is wrong:* The diluted weights h are zero on 15 to 20 % of the allowed distances. By the wording of task.md ("symmetric nonnegative angular weight ... vanishing on forbidden gaps") they are admissible, and 2303.14879 also only requires f = 0 below theta. But the paper that poses the question (2109.13645, Sec. 2) writes the bias as a term H_1 = O(1) that "alters the statistical weight of only the acceptable configurations", and states that the SAT/UNSAT transition "does not depend on H_1". A weight that vanishes at allowed distances removes acceptable configurations; it is a problem with more constraints. The whole comparison in (C) rests on such weights. A critical reader will object here, and the text never mentions it.

*What I computed (own code: eps.py, foldeps.py):* the objection can be answered. I replaced every zero at an allowed distance by eps times the value of the occupied bins, so that f > 0 at all allowed distances.

| p | weight | result | bound for alpha_d >= 37.5 (deeper / B_0) |
|---|---|---|---|
| 200 | h_.85, eps = .001, .003, .01 (folds) | alpha_d = 16.80, 16.98, 17.51; Sigma_d = .69, .67, .63 (+-.01) | .34 / .55 |
| 400 | h, eps = .001, alpha = 15.5 | informative fixed point, Sigma = .868(4) | .36 / .72 |
| 800 | h, eps = .001, alpha = 17.0 | Sigma = 1.077(5) | .44 / .96 |
| 1600 | h, eps = .001, alpha = 18.5 | Sigma = 1.267(5) | .63 / 1.25 |
| 3200 | h, eps = .001, alpha = 20.0 | Sigma = 1.484(5) | .89 / 1.56 |

Sigma decreases along the branch, so Sigma_d is at least the value in the table. All these strictly positive weights beat the deeper bound by .29 to .64. (Against B_0 alone this holds up to p = 800, at p = 1600 by only .02, and fails at p = 3200.) At p = 200 no diluted weight is needed at all: fS and f_2 are strictly positive on the allowed distances and have Sigma_d = .486 and .449, above the deeper bound .34 for every weight with alpha_d >= 37.5.

*Correction:* a short paragraph in Sec. 1 or 5.4: the class of 2109.13645, the argument with fS and f_2 at p = 200, and runs of this kind for the finer grids. The runs are needed: P*(alpha;f) is only upper semicontinuous in f, so alpha_d can jump upward when the zeros are lifted (with eps = .01 the threshold at p = 200 moves by .85).

### F2 (medium, logic of (B)). "The maximizers converge" is not shown

*Where:* Sec. 0, item 2: "the alpha_d-maximizer g_1 and the Sigma_d-maximizer g_2 converge to"; README: "the two maximizers of a four-parameter family converge to".

*What is wrong:* g_1 and g_2 are two fixed functions. Their parameters come from response surfaces at p = 800 only. What converges are alpha_d and Sigma_d of these two functions. Whether the maximizers at p -> infinity are near them is not tested, and nothing in the text excludes a member of (F) with alpha_d >= 37.59 and Sigma_d >= .424 at p = 1600 or 3200: the bounds for all weights there are .63 and .89. In addition g_1 lies on the edge of the box, so it is a maximizer only relative to this box, and it violates its own constraint after rounding and refinement: alpha_KS/alpha_d = 1.045 at p = 800 and 1.037 at p = 3200 (table 6.1), below the 1.05 that is imposed.

*What I computed (famB.py: kernel of the authors, about 100 designs per density in the box of (F), cubic surface, best five points re-evaluated; error about .005; best point checked with own kernel, see below):* the theorem closes the gap. Largest B_3 over the box of (F):

| alpha | p = 1600, fitted / re-evaluated | p = 3200, fitted / re-evaluated |
|---|---|---|
| 37.5 | .229 / .225 | .231 / .222 |
| 38.0 | .197 / .189 | .192 / .187 |
| 38.5 | .159 / .152 | .160 / .150 |
| 39.0 | .122 / .115 | |
| 40.0 | .043 / .040 | .047 / .037 |
| 41.0 | -.036 / -.039 | -.037 / -.041 |

With (6') and .01 added for errors: at p = 1600 no member of (F) has alpha_d >= 41, and every member with alpha_d >= 37.5 has Sigma_d <= .30. At p = 3200 the same holds with Sigma_d <= .36 (the larger value comes from the wider spacing between 38.5 and 40). But Sigma_d(g_2) = .422(1) and .424(2). So no maximizer of Sigma_d in (F) is a maximizer of alpha_d, on both grids, and the maxima of B_3 do not change from p = 1600 to 3200.

*Correction:* write "the values of the two fixed weights g_1 and g_2 (fitted at p = 800) converge to ...", and add the bound for the family. Then (B) has the same standing as (C).

### F3 (medium-low, numbers). The deeper bounds for p >= 400 are quoted without the gap that the text itself expects

*Where:* the tables in Sec. 0 ("the same with deeper bounds | 0.34 | 0.36 | 0.44 | 0.63 | 0.89") and 6.2, README (".34, .36, .44, .63, .89"), against Sec. 6.2: "So the maxima of B_3 found by the ascents are too low by about .02; at 37.6 the improved values are included in the table, for the other entries the same gap has to be expected."

*What is wrong:* For p >= 400 the quoted bounds are controlled by the entry M_3(40), which does not contain this gap, not by M_3(37.6). With .02 added to all entries except 37.6 I get .371, .453, .644, .902 for p = 400 to 3200. Sec. 0 says that the maxima are "numerical, with the errors given"; the errors given for B_3 on the finer grids (.002 to .004) do not contain the gap. At p = 400, M_3(42) = -.022(2) then no longer shows that alpha_d < 42; the range has to be closed with M_0(48) < 0. The size of the gap is itself not settled: it comes from two Newton steps in 9 to 12 smooth directions at a fixed pattern of empty bins. At p = 800 the first step lowered B_3 (.374 to .370) while a gain of .040 was still predicted, and the second gave .020 (localmax3_800.log); no third step was made. Annealed patterns gained up to .05 over random ones.

*Consequence for (C):* none; every maximum could be larger by .36 (p = 200) and by .55 to .79 (p >= 400), see "What has to be true for (C)" below. Since the exact values do not matter, I recommend rounded values with a stated allowance, for example .05 on every M_3, which gives .40, .48, .68, .93 for p = 400 to 3200.

### F4 (medium-low, logic). ".67" and "thirty times the statistical error" do not follow from the argument given

*Where:* Sec. 8: "on M_0(37.6) < .67 and M_0(45.5) < 0 ... The true maximum of B_0 would have to exceed the value found by .14, thirty times the statistical error, to spoil the conclusion"; Sec. 5.4: "for the level B_0 >= .67 that would spoil (7)"; README: "would have to be wrong by thirty statistical errors".

*What is wrong:* The argument given for the two densities is (6) alone. With (6) the condition is (45.5/37.6) M_0(37.6) < .700, i.e. M_0(37.6) < .578. That is .05 above the value found, about twelve errors, not thirty. The number .67 is correct, but only if (6) and (6') are combined at every alpha_d: for alpha_d = x in [37.6, 45.5],

    Sigma_d <= min{ (x/37.6) M_0(37.6) , (1 - x/45.5) log p } ,

which stays below .70 if M_0(37.6) < .667. This is not written anywhere. Also, it is not (7) that is spoiled at .67 ((7) says .55) but the comparison with h_.85.

*Correction:* one sentence with the combined rule, or the numbers .578 and .05; or refer to the deeper bounds, which have a margin of .36 at p = 200 and make the point unnecessary. In the same way "1.47 instead of .72 (p = 3200), and .77 instead of .23 (p = 400)" needs its formula, S_h - r (log p - S_h) with r = .9/37.6 and S_h = Sigma_d(h). I reproduce 1.468 and .770.

### F5 (medium-low, scope). The unrestricted "no" of Sec. 0 needs the qualifier that appears only in Secs. 6.2 and 8

*Where:* Sec. 0: "Does a weight that maximizes Sigma_d(f) also maximize alpha_d(f)? **Answer: no.**"

*What is wrong:* task.md asks about functions of a continuous angle. For all bounded functions on the circle the text itself expects that Sigma_d is unbounded and has no maximizer (Sec. 8). Then the question as posed is empty in this class, and neither (B) nor (C) answers it. What is shown is "no" for the p-state models, including the p = 200 model in which the sources quote their optimum, and for the family (F). README has this among its limitations; Sec. 0 does not mention it.

*Correction:* one sentence next to the answer. A useful addition: if Sigma_d is unbounded along weights whose thresholds stay far below the maximum, then a sequence that maximizes Sigma_d need not maximize alpha_d either. This would be the natural form of the "no" on the circle; at present it is a conjecture.

### F6 (low-medium). Remarks in Sec. 6.2 that the data contradict or do not support

a) "a vertex is frozen once p exp(-2 alpha D) is below about 1, so that log p - alpha D(f) is about (log p)/2 at the threshold". The data of the text contradict both numbers. At the thresholds of h for p = 200 to 3200, p exp(-2 alpha_d D) = .026, .019, .015, .013, .010, not about 1, and log p - alpha_d D = .83, 1.01, 1.25, 1.50, 1.71, while (log p)/2 = 2.65, 3.00, 3.34, 3.69, 4.04, larger by a factor 3.2 to 2.4. The statement can only be the leading order for log p -> infinity. Say so and give the numbers.

b) "In fact the largest complexity on the p-grid grows by about .25 per doubling of p"; README: "The largest complexity over all weights grows with the number p of states". Only single explicit weights are known, i.e. lower bounds of the largest complexity. For these the increments are .19, .26, .26, .22.

c) "If the growth continues for p -> infinity, Sigma_d is unbounded over all bounded functions on the circle". The growth quoted is that of clock models, not of functions on the circle: the pattern with .892 at p = 400 has only .709 at p = 3200 (table "A fixed pattern has a limit"). What is needed is growth with the resolution p0 of the pattern at fixed refinement k. I tested this (stepcont.py, own kernel, planted start, 20 % of the bins empty, one random pattern per p0):

| p0 | k | grid p = k p0 | decays at | informative fixed point at | Sigma there |
|---|---|---|---|---|---|
| 200 | 4 | 800 | 17.0 | 17.25 | .636(5) |
| 400 | 4 | 1600 | | alpha_d = 19.08 (fold of the text) | .825(3) |
| 800 | 4 | 3200 | 20.0 | 20.25 | 1.120(5) |
| 200 | 8 | 1600 | 17.0 | 18.0 | .548(7) |
| 400 | 8 | 3200 | | alpha_d = 19.94 (fold of the text) | .709(4) |

So the remark is plausible, but this is the evidence that belongs to it.

### F7 (low, proof). A false sentence in step (f) of the theorem

*Where:* "P_l decreases in the order of (a), so E g(nu), nu ~ P_l, is monotone in l for every convex g; therefore P_l converges weakly".

*What is wrong:* The order (a) gives monotonicity of E g for convex g under the *unconditioned* law of the message, not under P_l, which is conditioned on the planted value 0. Counterexample (convex_g.py): 5-colouring, alpha = 5.5, g(nu) = max(nu(1) - .4, 0). For l = 1, 2, ..., 12: E g(nu) = .0052, .0080, .0101, .0120, .0136, .0148, .0150, .0141, .0123, .0099, .0071, .0046 (+-.00004). It rises and then falls.

*Repair:* let R_l be the law of the same message without the conditioning; P_l(d nu) = p nu(0) R_l(d nu). E g is monotone under R_l for every convex g, so R_l converges weakly, and then P_l does, because nu(0) is bounded and continuous. The bound "Z g is bounded" holds for each degree; the sum over D is dominated by E (max f)^D < infinity. Nothing else changes.

### F8 (low, logic). The version "without folds" uses (I1), although Sec. 8 says that the conclusion does not depend on (I1)

*Where:* Sec. 8: "(I1), (I2), (G1), (G2), (A), (N), (C) ... the conclusion does not depend on them", but "Item 3 without folds": "Sigma decreases with alpha along the branch (I1), so Sigma_d(h_.85) >= .63"; the same in Sec. 6.2, "The same without folds".

*Repair:* the method of (4) gives the missing inequality. Let alpha < alpha', P = P*(alpha), and let P_inf be the limit of F_{alpha'}^l(P). For a >= alpha, F_a(P) >= P, so d/da B_a(P) = L(P,P) - 2 L(F_a(P),P) <= -L(P,P). The iteration of F_{alpha'} from P increases; on the mixture of two successive laws F(P^s) >= P^s, and (1) with Q = F(P^s), Q' = P^s shows with (2) that B_{alpha'} decreases along it as well. Hence

    Sigma(alpha;f) >= B_{alpha'}(P_inf) + (alpha'-alpha) e(alpha;f) ,

and P_inf = P*(alpha') if there is no other fixed point between P*(alpha) and P*(alpha'). Together with (4),

    (alpha'-alpha) e(alpha) <= Sigma(alpha) - Sigma(alpha') <= (alpha'-alpha) e(alpha') ,

which gives (I1) at every density where e is continuous, without assuming differentiability. I checked it on all 33 pairs of densities with an informative fixed point in six small models (none violated) and on f_1 at p = 200 between 39.0 and 39.6: .0345 <= .0365(12) <= .0373.

### F9 (low). Smaller points in the text

| # | sentence | problem |
|---|---|---|
| a | Sec. 6: "we use only grids with l d >= 4, i.e. p >= 1600, for the limit" | contradicts 6.1 ("follow a + b/p^2 from p = 800 on") and Sec. 8 ("extrapolated from p = 800, 1600, 3200"). For the cell averages there are only two grids, so the 1/p^2 law is not tested there. |
| b | Sec. 5.3, table of the two maximizers | the parameter region of the designs is not stated, so "maximizer" has no defined domain. From the raw files: A 2.25 to 2.80, B1 -.24 to .79, B2 -.60 to .05, C -.05 to .10 for the alpha_d surface; A 3.43 to 5.37, B1 -.20 to 1.60, B2 -.59 to .29, C -.15 to .15 for the Sigma_d surface. |
| c | Sec. 8: "294 starts without a prescribed pattern of empty bins, 259 of them on the boundary" | 37 of the 259 starts do have empty bins (20 + 6 + 8 + 3, Sec. 5.4). |
| d | Sec. 5.4: "Largest values found" | three entries of M_0 are below single values in ballsearch.jsonl, which interval.py does not read: 38.9: .417 against .4249(27); 42: .165 against .172(3); 45.5: -.126 against -.1227(26). This is the noise of a maximum over many evaluations and does not change a bound. The level that belongs to the ball at alpha = 42 (.45) is not stated. |
| e | Sec. 6.2: "57 to 80 % for the weights with the largest B_3" | I find 83, 66, 60, 56 % for p = 400 to 3200. |
| f | Sec. 5.4: "ten further starts, made with a larger step, oscillate around the same maximizer" | seven of the ten end at Sigma = .193 to .217 with contact values 2.75 to 2.95 instead of 3.2; they are not converged. Not used in the argument. |
| g | Checks table: h at p = 800, alpha = 17.0: "against 1.036(1)" | Sec. 6.2 gives 1.045 for the same weight and density. 1.036 is the last iterate in holed.log, the plateau is 1.046. Own value 1.051(5). |
| h | Sec. 9: 2303.14879 "takes 37.71(1) 'as the maximum for alpha_d in the space of functions f(x)'" | the quote is exact, but the sentence there is "empirically computed ..., allowing us to estimate". Write "estimates". |
| i | Figure, label "f_S: largest Sigma_d without empty bins" | fS is the end point of one ascent (Sec. 5.1). Write "largest found". |
| j | Sec. 10, quick_check.py: "flat weight, f_1, f_2, fa4, fS" | the script and README also have h_.85. |
| k | (5): "for some l" | in practice different l are used at different densities (B_0 closes the range, B_3 is used near 37.5). Write "with l chosen for every alpha". |
| l | Sec. 5.5: the rate is .073 "instead of e_d = .054, because the published weight is stationary at alpha_d + .5 and not at alpha_d" | to first order the rate at such a point is e at the density of stationarity. I find e = .065 at alpha = 38.2, so the offset explains about half of the difference, not all of it. |
| m | Sec. 3, (B) | not stated, but it follows from (iii) for all l: Sigma_d(f) = lim B_l(alpha_d;f) >= 0 for every weight. This is worth a sentence, because it shows that the clusters at alpha_d are never sub-dominant, i.e. that alpha_d as defined in Sec. 1 is the quantity asked for in task.md. |
| n | Sec. 6.2: "Two tests show that the random search is sufficient at the accuracy needed here" | "indicate", not "show": the directed search starts from the best random patterns, and the annealing minimizes E N of a flat weight, not B_0. For B_3 the random patterns were not sufficient (annealed ones were better by up to .05). |
| o | README: diluted weight for theta = 2 pi/30 at "27.36(3)" | Sec. 7 has 27.36(2). |

## What has to be true for (C), and does the text say it?

Let S_h = Sigma_d(h), and let a_0 = 37.5 < a_1 < ... < a_n be the densities used. By (6'), (C) holds if for every i

    M_l(a_i) < c_i = S_h - r_i (log p - S_h)   for some l ,    r_i = (a_i - a_{i-1})/a_{i-1} ,      and  M_l(a_n) < 0 for some l,

together with two facts about explicit weights: Sigma_d(h) >= S_h, and some admissible weight has alpha_d >= 37.5. No supremum has to be attained: only Sigma_d(f) <= B_l(alpha_d(f);f) <= M_l is used, and for alpha_d the statement holds for every maximizing sequence. With the values of the text and S_h lowered by two errors (need.py; densities up to 42, the higher ones have larger margins):

| p | S_h - 2 errors | M_3 found < c_i | smallest margin, l = 3 | smallest margin, l = 0 |
|---|---|---|---|---|
| 200 | .690 | .303 < .665 (37.7), .261 < .617 (38.3), .212 < .678 (39), .139 < .632 (40), .065 < .633 (41) | .36 | .14 |
| 400 | .882 | .309 < .868 (37.6), .265 < .828 (38), .230 < .815 (38.5), .129 < .683 (40), -.022 < .627 (42) | .55 | .18 |
| 800 | 1.137 | .389 < 1.122, .345 < 1.078, .305 < 1.064, .185 < .921, .015 < .860 (same densities) | .73 | .19 |
| 1600 | 1.396 | .592 < 1.380, .544 < 1.332, .504 < 1.317, .359 < 1.163, .195 < 1.097 | .79 | .15 |
| 3200 | 1.612 | .817 < 1.595, .768 < 1.543, .716 < 1.527, .597 < 1.360, .409 < 1.289 | .76 | .06 |

So (C) follows, and it is robust: it fails only if the numerical maximum of B_3 is too small by .36 (p = 200) or .55 and more (p >= 400) at some density. The text states this structure correctly (Sec. 3 (B), 5.4, 6.2) except for F3 and F4. The value 37.5 is not delicate either, although alpha_d(g_1) = 37.604(15) at p = 3200 is close to it: with a = 37 the same densities give .40, .40, .49, .70, .93 (without errors) instead of .34, .35, .43, .62, .88 (a37.py), still far below Sigma_d(h).

## What I verified independently

*Theorem (own derivation of every step, own code):*
- (1), (b): exact enumeration, 4000 random cases, p = 2 to 7, with and without zeros of f (exact1.py). |E log Z_ij - I(Y_1;Y_2)| <= 2e-15; |second difference - I(Y_1;Y_2|Y_1',Y_2')| <= 3e-15; smallest value -3e-16. No violation of L <= D(f) or of 2 L(delta_0,P) - L(P,P) <= D(f).
- (2), (2'), (3), B_0 >= B_1, d/dalpha E log Z[delta_0] = 2 L(P_1,delta_0): exact enumeration for p = 3 to 7 with zeros of f (exact2.py); agreement with finite differences to 8 digits for (2), up to the truncation of the Poisson sum for the others.
- B_l decreasing, B_l -> Sigma, (4), (6'), D(f) <= (log p - Sigma)/alpha: own population dynamics with 2 x 10^5 messages for six small models (4- and 5-colouring; p = 7 and 8 with strong modulations; p = 9 and 12 with zeros at allowed distances), 5 densities each (small_pd.py). No significant increase of B_l, no violated inequality. I found no counterexample.
- No hidden assumption: Poisson degrees are stated and used in (d); zeros of f are harmless (Z > 0 almost surely, L <= D(f) < infinity); ties between laws are harmless; the supremum in M_l runs over all weights, admissible or not, as the text says. (6) also holds if M_0(a) < 0. (I3), alpha_d = min alpha(e;f), is exact: an informative fixed point at alpha implies that P*(alpha) is informative.

*Definitions:* alpha = M/N, sign and normalization of the complexity (scale invariant), the m = 1 recursion and the gradient agree with 2109.13645 (reconstruction equations, definition of Sigma, eq. (Gradient_Complexity)) and with task.md. The procedure "alpha_d + 0.5" and the extrapolated 32.37 are as in the source. The quotes from both papers are exact.

*Identities:* (I1), (I2), (G1), (G2), (I5)/(A), (N), (C), the formula for B_0 of a weight that is flat on its support and the mean of N: derived by hand, correct. (N), (G1), (G2), (A), (C) are indeed not used for the answer. (8) is correct as a statement about the limit p -> infinity (percolation of contact edges), with the level of rigor that the text gives it.

*Tables:* interval.py and tables.py, run in a copy on solution/runs, reproduce the tables 5.1, 5.2, 6.1, 7, the folds of the diluted weights and all bounds. Table 5.4: 102 of 105 entries agree with the raw data (exceptions: F9 d). Table 6.2: all 28 entries for B_0 and 27 for B_3 agree. The extrapolations of 6.1 (a + b/p^2: 37.59, 31.76, .048, .423) follow from the table. The entropy balls (.0255/.113, .0233, .0156, .0166), the contact shares, 1/(2w), and the differences .40, .58, .76, .81, .81 are correct. "Those with alpha_d >= 38.5 have Sigma_d <= .217" agrees with the 341 admissible designs.

*Own kernel (tpd.c, no shared code):* Sigma(h_.85, 17.0) = .630(2), text .633(1); h at (p, alpha) = (400, 15.5), (800, 17), (1600, 18): .851(3), 1.051(5), 1.382(6), text .846, 1.045, 1.389; h at p = 3200, alpha = 19.5: 1.584(6), consistent with the fold 1.622 at 19.38. Fold of h_.85: 16.66, .69 to .70. Sigma(f_1, 39.0) = .173(1), text .171(1); flat weight just above its threshold (34.63): .093(2), text .0910(7). B_3 of the best weights at alpha = 37.6: .393(7) at p = 800 (stored .390(2)) and .815(12) at p = 3200 (stored .817(2)). Step function of the pattern p0 = 400 on the grid p = 3200 at alpha = 20.5: .582(2), text .580(2).

*Contact family beyond the scanned range:* Sigma just above the threshold for A = .02, .3: .05, .06; for A = 8, 12, 20, 30, 50, 80: .19, .07, .02, .004, .002, .001. There is no second maximum, so A = 4.68 is the maximum for all A.

*Largest thresholds of the margins in 5.3:* with alpha_KS >= alpha_d I get 39.02(2), .085, as in the text.

## What I could not check

- Whether the numerical maxima of B_0 and B_3 are global (second referee). My statement on (C) is conditional on that, with the margins of the table above.
- My bound for the family (F) uses the kernel of the authors for B_3 (checked at the best points at alpha = 37.5 with own kernel: .222(4) against .225 at p = 1600, .220(9) against .222 at p = 3200) and a cubic surface over about 100 points per density. A narrow maximum between the points is not excluded, but the residuals near the maximum are only .001.
- The Monte Carlo runs, the response surfaces beyond the raw files, the maximization at the other angles beyond the reproduction of the tables.
- Statements in Sec. 9 on papers other than 2109.13645 and 2303.14879, the literature search, the doctoral thesis, and everything that refers to log.md or reviews/.
- The two entries of the table of checks that were announced as "in progress" (they are filled in the version I read; I did not test them, and no conclusion rests on them).

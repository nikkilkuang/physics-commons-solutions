# Referee report, theory part 3

Text: `scratch/review_g/solution_frozen.md` (line numbers "l. n" refer to it).
Scope: Summary, "Known before" and novelty paragraph (Sec. 1), Secs. 8, 9, 13 (without the d=4 simulation), 15.
Marks: **[V]** verified by my own calculation or my own code, **[R]** only read or compared with the source.
My files: `scratch/review_g/own/`. No file of the author was changed. Start 15:03 UTC, end: see last line.

## Verdict

**No fatal error. Theorem 9(vi)(C) is correct, and so are (A), (B) and the "Consequences at mu_1 = 0".** Sec. 8, both of its tables, (13.1), the late-time exponents near and above d = 6 and the tables of the infinite-range model are correct as well. The headline for d = 3 is neither too strong nor too weak.
The text is acceptable after two short corrections, neither of which changes an exponent, a table or the answer:
1. The logarithm in the friction law (9.5) is right for the infinite-range test model, but it is not the v -> 0 law of (U).
2. A published formula for the gradient coefficient exists in a paper that the text itself cites, so the novelty claim for "the explicit formula for Gamma" is too strong.

## FATAL

None.

## MAJOR

**M1. The logarithm in (9.5) is not the final law for (U).** Place: 9(vii), l. 451-453 and first bullet l. 457; also l. 57 ("the law (9.5)") and l. 627 ("confirmed without fit").
*What is wrong.* The text derives Lambda ~ rho ln(1/v) from a marginal state that is reached smoothly at a rate ~ v. This needs a smooth drive. In the infinite-range model there is one: each jump changes the common field by 1/N. In (U) at fixed h there is none:
* The only drive of a region is the jumps of other regions.
* The elastic response between jumps has a finite range 1/m_s, also at the singularity. There the total inverse response vanishes, i.e. m_s^2 equals the contribution of the jumps, m_s^2 = rho J_0 > 0 (J_0 = source strength of one jump).
* After a jump every smooth motion in (U) stops in finite time, because d_l u = -(lambda u)^{1/2}.

So for v -> 0 the jumps within the range of a region are separate events, each of which gives a finite kick. The region is pushed past its instability by a finite amount, its mean delay stays finite, and **Lambda tends to a constant**. The logarithm can hold only while many jumps overlap within the range during the delay, i.e. for v >> v* ~ m_s^d/rho ~ rho^{d/2-1}. Inside the linear regime v << rho this is an intermediate window; for weak noise it exists only for d > 4 (estimate).
*Consequence.* For (U) the final form of the first bullet is (ln t)^{-1/2}, not (ln t/ln ln t)^{-1/2}. "Why" item 3 (l. 367) already states it without the double logarithm. The proportionality v ~ F_s, all exponents and the second bullet stay.
*How I know.* This is an argument, supported by three small tests [V]. None of them is a direct test of (U).
* `spinodal2.py`, fixed field, no external drive: 100 000 bistable sites relax just below the field at which the static branch is lost, and Lambda = F_s/v is measured with the static branch of the same sample (two samples each). v falls from about 5e-2 to 2e-3.
  Infinite range: Lambda = 1.69, 2.04, 2.34, 2.55 and 1.69, 2.00, 2.28, 2.44, i.e. steady growth by 0.23-0.25 per unit of ln(1/v) in the first two steps, as (9.5) says (theory about 0.3 asymptotically).
  Three random neighbours per site: 2.42, 2.54, 2.63, 2.37 and 2.51, 2.71, 2.55, 2.28, i.e. growth by only 0.10 and 0.16 per unit of ln(1/v) in the first step and by 0.08 and -0.15 in the second.
  Caveat: the finite size lowers Lambda at the smallest v, more strongly in the second model (25 000 sites: 2.18, 2.45, 1.50, 1.11), so the last value of each row is not safe. A first version with a cruder F_s (`spinodal.py`, 200 000 sites, one sample, arbitrary units) shows the same difference: 1.57, 1.91, 2.24, 2.49 for infinite range, 2.23, 2.30, 2.21, 2.33 for three neighbours. The test shows that the logarithm is strongly suppressed; it does not prove that Lambda becomes constant.
* `kicks.py`, one site, lag area per jump. Smooth drive at rate 1e-1 ... 1e-6: 2.99, 4.14, 5.43, 6.76, 8.08, 9.40 (0.58 per unit of ln(1/rate), theory 0.581). Discrete kicks of size 0.1, 0.03, 0.01, 0.003: the area saturates at 3.87, 4.49, 5.10, 5.78.
* `ramp.py`, 1200 bistable sites in a slowly ramped field, slope of the lag against ln(1/rate) for falling rate. Infinite range: 0.84, 0.73, 0.68, 0.65 (theory about 0.65). Two random neighbours, same number of jumps and same static response: 0.78, 0.58, 0.43, still falling. (Here the external ramp is itself a smooth drive, so part of the logarithm must survive.)

*Smallest fix.* After (9.5) add: "The logarithm needs many jumps within the elastic range during one delay, as in the infinite-range model. In (U) at fixed h this range is finite; for v -> 0 regions are driven by single finite kicks, the delay stays finite and Lambda tends to a constant. The final law is then v = F_s/Lambda without logarithm (argument, not tested for (U))." Change l. 457 to (ln t)^{-1/2}, "with (ln t/ln ln t)^{-1/2} in the infinite-range model and possibly in an intermediate window". In l. 627 write "confirmed without fit *for the infinite-range model, including the logarithm*". In l. 591 "up to logarithms" can go for d > 6.

**M2. Novelty of the formula for Gamma; what arXiv:1206.2482 contains.** Place: l. 52 and l. 57.
*What is wrong.* l. 52 credits arXiv:1206.2482 with "static microscopic formulas for the counterparts of sigma and Delta sigma^2" and does not mention Gamma; l. 57 says there is no published counterpart of "the explicit formula for Gamma". In that paper the letter sigma is the coefficient of p^2, i.e. the counterpart of **Gamma**. The distance to the transition enters through mu sqrt(epsilon), and Delta = -m_2 - m_3 is the counterpart of Delta sigma^2. The Supporting Information gives the gradient coefficient explicitly in the replica-HNC approximation, together with numerical values. The same formula is in arXiv:1210.7304 (in the author's source folder, not cited), also in its form for three dimensions.
*How I know.* Read in both sources (`HNC_lambda_PNAS_errata_arXiv.tex` l. 438, 554-559, 939-972; `HNC_Long.tex` l. 2190, 2195). With G = 1 - rho Delta c the formula is identical to (1/8 rho^2) int k_0^2 [G d_z^2 G - (d_z G)^2]; I checked this numerically (`hnc_sigma.py`, difference below 1e-16) [V]. This is the structure G nabla^2 G - |nabla G|^2 of the author's Gamma, with a different weight.
*Smallest fix.* l. 52: "static microscopic formulas (replica-HNC) for the counterparts of Gamma (called sigma there), of the distance to the transition, of lambda and of Delta sigma^2 (arXiv:1206.2482, arXiv:1210.7304)". l. 57: "the explicit formula for Gamma *within MCT*; a replica-HNC formula of the same structure is known at A2".

## MINOR

1. **"Why" item 3 (l. 367) and l. 580: proportionality alone does not give 1.3.** v ~ F_s gives phi = 1 - 1/delta, i.e. 0.98 in d = 3. The value 1.33(23) comes from the published z and would mean a friction that itself grows like |delta sigma|^{-0.35(23)}. The author's own data lie between: phi = 1.14(7), and (h_c - h)/v_m rises from 0.36 to 0.6-0.67. Fix: "from 0.5 to about 1; with the published z to 1.3". (In d = 4 and 5 the relation gives 0.90 and 0.84, in agreement with 1.04(16) and 0.81(14), which supports the linear law.) [V]
2. **Proof of (C), small T.** Step 9 needs T^2 >= d Lambda, and t >= c T Lambda^{-3/2} in step 10 fails for T -> 1. Say "for T >= T_0(d); for smaller T (C) follows from step 12 and monotony with a larger C". [V]
3. **Proof of (C), l. 430.** "Constants that do not depend on a" is not true for S(t) on the lattice (steps 3-4: epsilon, kappa and omega depend on a). Uniformity comes only through the limit a -> 0 at fixed T with (B), as the last paragraph says. State it that way: the continuum bound holds for the limit (lim sup) a -> 0. [V]
4. **l. 443, "continuous data".** The start g_0 and the boundary value G do not match on the boundary of B. The heat flow removes this at once and nothing changes, but the word is wrong. [V]
5. **Infinite system.** <g>_infinity and <g>(l) are not defined precisely (l. 390). One sentence is enough: limits of periodic boxes; the bound (C) is uniform for side >= 2T. Also, 9(iv) is stated for a start "from the same state", while step 10 uses a start above g; add "or from a state above it". [V]
6. **l. 445 overstates `decay_check.py`.** "Steps 9 and 10 hold at every site and time": the script tests step 9 only at l = 1 and with constant b (no box B, no g^+-). My own test covers the full statement (see step table) and finds no violation. [V]
7. **Notation.** Lambda is a cutoff in the proof of (C) and the friction in (9.5); c, k, C, E, T and J also have several meanings. Rename at least the cutoff.
8. **Test of 9(vii).** (a) The table shows "-" for P = 0, l = 256. The `.out` file has 2.77 there, a loss of numerical accuracy near zero force; say so. (b) The time step 0.05 makes F_s/v 1-2 % too low (in my code 0.2134 -> 0.2154 and 0.2283 -> 0.2314 at l = 128 and 256, P = 0.3, when the step is halved); state this error. (c) "No free parameter" is right, but the measured v and m enter the prediction; add this. [V]
9. **l. 635.** arXiv:1304.0318 finds theta = 1.4847(11), i.e. 1.48. The value 1.49(3) is quoted there from other authors. [R]
10. **z = 1.68(26) is called "published"** (l. 557). cond-mat/9807336 gives z = 1.68 +- 0.07 from one collapse and sigma nu z in its table. The error 26 is the author's propagation; say so. [V/R]
11. **Sec. 15 is not complete:** the d = 4 simulation (Sec. 13) and the estimate (10.2) are missing from the list.
12. **Height of the final decay:** 1.4 g_0 in l. 352, but 0.7 -> -0.8, i.e. 1.5, in l. 559. Use one number.
13. **Summary (l. 4), "drifts like ln ln t".** Sec. 12 says more carefully "cannot be distinguished from". Add "expected (ln t)^{-theta}, theta about 0.02".
14. **Dimensions 3 < d < 6.** The headline speaks about d = 3 only. One sentence in Sec. 8 would help: L1 is replaced as well; L2 keeps its form near d = 6, with other exponents for slope and width.
15. **(9.4):** c_1 is not strictly constant; the smooth motion near marginal states adds a factor ln(1/v). Harmless, because the term is ~ v^2. [V, estimate]
16. **Not verified (no network):** as far as I remember, a delay at marginal states and its effect on the velocity were discussed for mean-field models of driven disordered systems (charge-density waves). A short literature check before calling (9.5) new would be prudent.

## Answers to the questions

1. **Theorem (C): correct.** Every inequality of steps 9-12 has the right sign. In particular: (b+Z)^3 >= Z + 1 + |h| for both signs of Z; 0 <= nabla^2 b <= 1 also for lattice second differences, and the periodic continuation (a minimum over images) can only lower nabla^2 b, of which only the upper bound is needed; R(-4-b+Z) <= 0; 9(iv) needs only R(f) <= M and is not disturbed by negative forces; g^+- and the boundary values do not depend on the noise outside B; the union bound for E^c is uniform in the box size; T^{2/15} balances t^{1/3} and Lambda^2. The statement (every h, r >= 0, any d on a lattice, d <= 3 in the continuum) is covered. I could not break it numerically.
2. **Consequences at mu_1 = 0: they follow,** for both halves of the L2 window and for L1.
3. **9(vii).** (9.4) is correct. (9.5) with its logarithm is correct for the infinite-range model, the prediction is derived correctly, and it contains no fitted number. The conclusions for L1 and L2 are right for this model. For (U) see M1.
4. **Sec. 8.** (8.1) holds for mean field (theta = 2, 1/delta = 1/3, phi = 1/6; slope 1/2, width -1/6). Both tables agree with Secs. 10-13 and with cond-mat/9807336. Each statement is supported by the section it names, except item 3 of "Why" (minor 1).
5. **Sec. 13.** (13.1) and the late-time exponents are correct, including z = 2 from v ~ F to first order in epsilon. At epsilon = 1 the late-time formulas give theta = 0.25, 1/delta = 0.22, phi = 0.78, consistent with the published values for d = 5.
6. **Attributions.** The quotations from arXiv:2512.13092 and arXiv:1507.06422 are exact. The descriptions of 1105.5230, 1401.3253, 1405.6557, 2403.07565, 1203.4849, 1309.3194, 1710.04032, cond-mat/9310038 and cond-mat/9507118 are fair. Exceptions: M2, minor 9 and 10. The rest of the novelty claim is fair as far as the local sources show. Two recent papers in the source folder that are not cited in the text (arXiv:2612.18833, mean-field A3 on the Bethe lattice; arXiv:2608.21219, fluctuations at A2) do not contradict it.
7. **Sec. 15: honest.** Proof, expansion, argument, numerics and conjecture are kept apart correctly. Changes needed: M1, minor 9 and 11. The estimate for activated jumps (0.0016; epsilon about 0.1 at ln t = 20; T l_0 ~ g_0^{3/2}) is correct.

## Step table

| Step | Verdict | How checked |
|---|---|---|
| 9(i)-(v) | correct (wording: minor 5) | by hand [V] |
| (A), steps 1-4, (9.1), (9.2) | correct | by hand [V]; `trap_bound.out` read [R] |
| (B), steps 5-8, (9.3) | correct | by hand [V]; copy of `cell_bound.py` run, all printed bounds hold (they are far from sharp) |
| (C), step 9: U, E, lower bound | correct | by hand; own code `thmC_d2.py`, six cases: d = 2, 3, 4, r = 0-0.5, h = -1.5 to 0.7, periodic box of side exactly 2T: max(g-U) = -2.3 to -3.8, min(g_inf+4+b-Z) = 6.7 to 8.5 [V] |
| (C), step 10: box, f, g^+ | correct (minor 2, 4) | by hand; same runs: max(g-f) = -0.27 to -1.97 [V] |
| (C), step 11: g^- <= g_inf <= g^+ | correct | by hand; order holds, w lies below its random-walk bound by 0.24 to 1.14 [V] |
| (C), step 12: rare noise, choice of Lambda | correct | by hand [V] |
| (C), limit a -> 0 | correct as a limit at fixed T (minor 3) | by hand [V] |
| (C), decay in d = 1 | as stated in the text | copy of `decay_check.py` run: local exponent 2.0 at l = 2 or below, 7.6-7.8 at l = 4, 15.7-16.3 at l = 5 for length 256 (text: 18 for length 512; <g> is only 0.007 there, so the value depends on the sample); three lattice constants agree [V] |
| Consequences at mu_1 = 0 | follow | by hand [V] |
| (9.4) | correct (minor 15) | by hand; kappa_0 = 0.0047 and 0.0240 against <(d_l g)^2>/v -> 0.0048 and 0.0246 in my code [V] |
| (9.5), infinite-range model | correct | re-derived; own code `mf_own.py` reproduces exponents, F_s/v and predictions of the table within 1-2 % for l = 8-256 [V] |
| (9.5), equation (U) | logarithm wrong for v -> 0 (M1) | argument and three small model tests [V], not tested on (U) |
| Table below the critical point | correct | own code: slopes, widths and heights agree within 3 % for all three fields and both values of P; `mf_jumps.out` (15:18 UTC) agrees with the text [V] |
| (8.1), first table of Sec. 8 | correct | recomputed with errors from cond-mat/9807336 (`expo.py`) [V] |
| Second table of Sec. 8 | agrees with Secs. 10-12 | compared; the numbers of those sections were not checked [R] |
| (13.1), no renormalisation of (d_l g)^2 | correct | by hand: the one-loop terms are ultraviolet finite at d = 6; exponents with `expo.py` [V] |
| Late times near and above d = 6 | correct, if rho > 0 | by hand [V] |
| Attributions, quotations | fair (M2, minor 9, 10) | compared with the local LaTeX sources [R] |
| Sec. 15 | honest (minor 11) | compared with Secs. 8-13; activation estimate recomputed [V] |

## Not checked

* Part (a), Secs. 2-7; the numerical tables of Secs. 10-12 and 14; the d = 4 simulation.
* `trap_bound.py` and `exact_checks.py`: output read only, not run.
* The existence of the infinite-volume limit in full detail (I only checked that the bounds are uniform in the box size).
* A direct test of the missing logarithm in (U) itself, and the claim rho > 0 for r < 0, which the author marks as an estimate.
* Literature beyond the sources stored locally.
* Changes made to the author's files after the text was frozen (I saw that some are newer, e.g. `code/steps_9_11.py`, but did not review them).
End: 15:47 UTC, 31 Dec 2026.

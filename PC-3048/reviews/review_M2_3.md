# Referee report 3 on Part (a) of `solution/solution.md` (Secs. 1-7)

Started 2026-12-31 10:01:20 UTC (`date -u`); finish time at the end.
Version reviewed: `solution.md`, 38745 bytes, modified 10:00:46 UTC, md5 `26b1c2f2cfd280ce8af231965ce4838e` (unchanged at 10:31:57 UTC).
My code and outputs: `scratch/review_c/own/`; reruns of the author's scripts in a private copy taken at 10:01:45 UTC, `scratch/review_c/code_copy/`. I changed nothing under `solution/` or `sources/`.
The author edited `code/lattice_sor.py` (the solver of (U)) at 10:28:40 UTC, during this review. I recomputed the two (U) rows I had tested with the new version: identical in all printed digits. The other scripts I used are unchanged.
I formed my opinion of Sec. 2.5 and ran my one- and two-loop tests of it before opening `review_M2_2.md`.
Notation: T is the projector of (2.11), T_l the ladder temperature (calligraphic T in the text), chi the ladder, U and V as in Sec. 2.5.

## Verdict

**Yes, after two MAJOR changes of wording. No FATAL finding.**
The new static argument of Sec. 2.5 is correct. I re-derived it, tested it with my own code on all one- and two-loop diagrams including mixed ones, and on a sample at three loops, and it holds for more general vertices than the text assumes.
Two statements built on it say more than is shown: the reduction of [H4] to the fluctuation-dissipation theorem (MAJOR 1), and "all loops are of relative order g0" for averages over the random field where the static background has soft modes (MAJOR 2).
Neither changes the form of (E), d_c = 6, or (E) as the limit g0 -> 0.
Sec. 2.2 is correct and Sec. 1 describes the noise strength honestly. The table of Sec. 4 supports (U) as the g0 -> 0 limit of the full-memory lattice model.

## FATAL

None.

## MAJOR

### MAJOR 1. [H4] is honestly labelled as an assumption, but it is not as weak as claimed, and the reason given for it contains a wrong equation
**Where.** Sec. 1, [H4]: "it follows if the fluctuations inside a metastable state obey the fluctuation-dissipation theorem"; Sec. 2.5, "Dynamics".

**What is wrong.**
1. *Wrong condition.* "The condition T phi = phi is sum_{b != a} phi_ab = 0" is false at n = 1. With E the pair-replica incidence matrix, E^T T = (2/n) 1_n 1^T exactly. So the row sums r_a of a critical fluctuation are all *equal*, not zero, and <r_a phi_i> = 2 T_l chi at n = 1, as large as <phi phi> itself.
   This is where TUT = 4 11^T in (2.11) comes from. With r_a = 0 one would get TUT = 0, and the second term of (2.12) would be absent. The paragraph contradicts (2.11).
2. *The implication is not shown.* If a two-time fluctuation obeys the theorem configuration by configuration, then r(t) = int_0^t R(t,s) ds + C(t,0) = 0 and a frozen amplitude decouples completely. But the fluctuating fields inside a loop obey the theorem only through relations between their correlation functions.
   What the rule needs is that <r(t) phi(t1,t2)> does not depend on t on the plateau. That is a quasi-static assumption about the loops (all time differences of order l0 in ln t). Equilibrium dynamics always satisfies the theorem, so as written a reader will take [H4] as practically guaranteed. It is not.
3. *One factor 1/l0 is not enough.* A c-insertion at a three-ladder vertex has the naive weight 1/(mu3 g0). J is bilinear in derivatives, so the weight becomes O(1) only if both the background *and* the in-state fluctuation vary on the scale l0 (factor 1/l0^2 ~ mu3 g0). With the single factor (mu3 g0)^(1/2) quoted in the text the insertion would still be enhanced by (mu3 g0)^(-1/2).
4. *The strength of [H4] is understated.* "As relevant as the kept terms by naive power counting" holds only for m = 1. By (2.13) without the rule, loops of three-ladder vertices with m background insertions are of order g0^(1-m): for m >= 2 they *grow* as g0 -> 0. If [H4] failed, (E) would not be the leading order at all. The last sentence of Sec. 7 has the same understatement.

**How I know.** (1) exact rationals, n = 4-7 (`test5.py`), and `n_limit.py`. (2), (3) by hand; the two-time identity in `twotime.py`. (4) own power counting.

**Smallest fix.** In Sec. 1 replace "it follows if ..." by "I expect it if the loops are quasi-static (time differences of order l0) and equilibrium holds inside a state; this is not derived". In Sec. 2.5 replace the row-sum equation by "all row sums are equal". Say "at least as relevant" in [H4] and Sec. 7.
A better identity than J[g+c] = J[g] is available. For any phi(t,t'), not necessarily time-translation invariant, with phi(t,t) = 0 and R = d_s phi, the cross term with a frozen c in the two-time quadratic form is 2(lambda-1) c phi(t,t'), which vanishes at lambda = 1. It takes three lines and applies to the objects that occur in the loops.

### MAJOR 2. "All loops beyond the trees of (E) are of relative order g0" fails for averages when the background has soft modes, i.e. for r < 0 in d = 3
**Where.** Sec. 2.5, bold sentence after (2.13); Sec. 5, table, value 0.012; Sec. 7, item 1.

**What is wrong.** (2.13) assumes chi[c] = O(1/(mu3 g0^2)) everywhere. For r >= 0 the static functional is convex and this is safe. For r < 0 there are places where c(x) is close to a local instability.
Let eps be the lowest eigenvalue of the static Hessian in units of mu3 g0^2 and tau = g0 T_l/Dsig2. The one-loop source terms are -2 tau chi + 12 tau c^2 chi^2 (see MINOR 1), i.e. ~ tau/eps^2, and the response adds 1/eps. For a saddle-node P(eps) ~ eps, so the average of the *first-order* coefficient already diverges.
What remains is a shift of the local threshold by ~ tau^(1/2), hence a correction of relative order g0^(1/2), not g0. It still vanishes for g0 -> 0. At the A3 point it means about 0.1 instead of 0.012.

**How I know.**
* One-site model averaged over a Gaussian field (`toy_instab.py`), local exponent of the mean shift in tau: 1.00, 1.00, 1.00 at r = +1; 0.54, 0.51, 0.61 at r = -1.
* Static end states of (U), d = 3, L = 12, spacing xi0, 120 samples each (`gap.py`). At r = h = 0 the lowest eigenvalue is never below 0.17. At r = -0.65, h = -0.05 it goes down to 0.014, with P(<0.05) = 0.03, P(<0.1) = 0.11, P(<0.2) = 0.29. This is compatible with P(eps) ~ eps, but only four samples lie below 0.05.
* The exponent 1/2 for the lattice is my estimate, not a computation.

**Smallest fix.** Add to the bold sentence: "order by order, for a background without soft modes. Near local instabilities of the static solution (r < 0 in d = 3, Part (b)) averages receive corrections of order (g0 T_l/Dsig2)^(1/2), which also vanish for g0 -> 0." Repeat the qualifier in Sec. 7, item 1.

## MINOR

1. **Sec. 2.3, table, row 6, and (2.8): wrong sign, and one term of the size of row 5 is missing.** At n = 1 the diagonal element of T is -1, so row 6 is **-**3 mu3 g T_l int chi. Closing the four-ladder vertex with the uniform part of (2.12) gives **+12 mu3 g^2 T_l int chi^2**, which is of the order of row 5. In d = 3 its singular part equals that of row 5, so it doubles the effect.
   Two independent routes give -2 T_l chi - 3 mu3 g T_l chi + 12 mu3 g^2 T_l chi^2: the diagrams (`test1.py`) and the replica determinant (`oneloop_det.py`). In (2.8) the single pole has coefficient -1 for the total correlation of one pair, and 2 or 3 for the connected in-state part (with or without the reference), not +1. `review_M2_2.md` accepted the sign of row 6; I disagree.
2. **(2.13), powers of mu3.** I get (mu3 g0)^(n_W+2n_4-m) instead of g0^(n_W+2n_4-m). As printed, (2.13) does not reproduce the entry mu3 g0^2 T_l/Dsig2 of the table in Sec. 5. The conclusion is unaffected.
3. **Sec. 2.5, index structure.** The proof uses V1 = U, which holds for the two cubic invariants kept in arXiv:1203.4849. That paper says it dropped the other invariants, and integrating out the non-critical modes generates them, so "an analytic shift of the couplings" is not sufficient as it stands.
   The rule survives. Every replica-symmetric cubic vertex has V1 = alpha 1 + beta U + gamma 11^T, and V11 = alpha 1 at n = 1. The A3 condition mu2 = 0 is alpha = 0, and then T(V1)T = (4 beta + gamma) 11^T, which is all the rule needs. Add these two lines.
4. **Sec. 2.5, non-critical lines.** The statement is right but unproved. Reason: V(T,T,A) = 0 identically at lambda = 1 for all n (A = 1 - T), and T U A = 0. Hence a vertex on a non-critical line always carries at least two of them.
   This holds for the two-invariant vertex only. With the other invariants of MINOR 3 mixed loops are possible, but each uniform end absorbed there costs a non-critical line, i.e. a factor mu3 g0^2 for a gain of at most (mu3 g0)^(-1/2), or the loop is local and falls under MINOR 3 (by hand).
5. **Sec. 2.5, the result is stronger than stated.** Loops made only of three-ladder vertices vanish identically beyond one loop: their self-energies have no T part, so V:G = 4 T_l chi exactly. In all my cases a non-zero L-loop diagram has an exponent of at least L (complete for L = 1 and 2, sampled for L = 3); I have no proof of this for general L. The row "0.09 x 0.012" in Sec. 5 is therefore an overestimate (for backgrounds without soft modes).
6. **Sec. 2.2 (iii), saturation.** "The closure saturates (2.7) exactly" is true only with the F_0 used in `noise_strength.py`, i.e. a soft-mode memory (N kappa^2/2) F(2S-F). MCT's own bubble is (N kappa^2/2) F^2. With it the bound exceeds the density part by (2-f)/f times the hard part, so (2.6) violates the bound in this toy model too. Say which F_0 is meant.
   Condition (c) is not needed for the inequality: another conserved field can only increase <s^2>. It is needed for (2.6).
7. **Sec. 1, attribution.** I found nothing listed as new in the five sources I was asked to check (keyword search and reading of the relevant sections, not of every page). Three things should be said where the credit is given:
   (i) at lambda < 1 without mu3, (E) is stochastic beta-relaxation (Rizzo, arXiv:1405.6557; LJS). `solution.md` never names it, only M1 does.
   (ii) LJS state d_c = 6 at A3 and expect that the equation "could be derived along the same lines ... provided that higher-order terms in the expansion are retained". Sec. 2.4 (i) contradicts this expectation and should say so.
   (iii) arXiv:1305.4136 says that Gamma "can be expressed in terms of the right and left eigenvectors" without printing the formula, and the supplement of arXiv:1206.2482 prints the static counterparts (sigma, m2, m3).
   From memory, not opened: Biroli, Cammarota, Tarjus, Tarzia, PRL 112, 175701 (2014), on random-field criticality in glass-forming liquids. Check whether it belongs in the list of known results.
8. **Sec. 4, "a constant ~ 4 in ln t".** The table gives 3.1-4.5 for g0 <= 0.025, slowly increasing. In my rerun it also depends on the level (5.1 at <g>/g0 = -0.7, g0 = 0.00625). Better evidence is the extrapolation given below.

## Answers to the specific questions

**Sec. 2.5, possible escapes.**

| candidate | result |
|---|---|
| tadpoles, disconnected parts | covered; included in the enumeration |
| general index structure of V, W, phi^4 | no escape (MINOR 3). Six cubic and six quartic invariants, two random sets of weights (`test2.py`): all 48 general V-only two-loop diagrams vanish, also those with ladders only; all 48 with one phi^4 vertex obey the bound |
| several external legs | no escape. For E legs the exponent is E + n_W + 2n_4 - m with 2m - E <= 2n_W + 3n_4, i.e. at least E/2, hence at least 1 (by hand) |
| non-critical lines | no escape (MINOR 4) |
| n -> 1 with singular factors | no escape. With the full propagator, including 1/N and the resummed longitudinal mode, the limit is regular and V:G contains neither Dsig2 nor c (`n_limit.py`) |
| large q | constant shifts of sigma and mu1; for d >= 4 also a c^2 term (mu2), as the text says |
| small q, soft modes | **escape for r < 0: MAJOR 2** |

**Mixed diagrams.** One and two loops, vertices V, W, phi^4, every line T or uniform: 436 diagrams, 78 non-zero, no violation of 2m-1 <= 2n_W+3n_4 or of exponent >= 1. Example: phi^4 with a uniform self-loop, third line to a V tadpole: value 4 (n_4 = 1, m = 1), order g0^2.

**Secs. 1, 5, 7.** The list of assumptions is complete apart from the two conditions in MAJOR 1 and 2. Local time-translation invariance and e = 0 are used for J; Sec. 3.1 says so. The control statement is correct as worded once these two conditions are added.

**Sec. 4, check (2).** I reran two cases; all printed digits agree with the table: sample 0 at the mean-field point (g0 = 0.2, 0.05, (U)), and sigma/sigma_G = -0.07, sample 2 (all five g0 and (U)).
* Numerical errors are negligible: a four times smaller step in (U) moves the switch from 11.683 to 11.680; N = 64 instead of 32 in the full model changes nothing (11.376 at g0 = 0.05).
* Extrapolating the *full model alone* in 1/l0 (last three g0) gives 11.695 at <g> = 0 against 11.680 from (U), and agrees within 0.015 at the five other levels between +1 and -0.7. Final values differ by -0.011, -0.003, -0.0007, -0.0002, 0.0000 for g0 = 0.1 ... 0.00625.

**The table supports the statement**, within its stated limits: gradient and noise are put in by hand, one kernel with mu4 = 0, small lattices.

## Status of the MAJOR findings of `review_M2_2.md`

| finding | status |
|---|---|
| 1. Class 4 is an unlisted assumption; control parameter does not suppress it | **Resolved for the statics** (Sec. 2.5, verified here). In the dynamics it is now listed as [H4] and carried through Secs. 1, 5 and 7, but its description needs MAJOR 1. The mechanism is the one that report suggested, so `class4_checks.py` is not independent of it; my code is |
| 2. Known formulas presented as new | **Resolved.** I compared mu3, zeta and epsilon_2 with `logpaper.tex`. Remaining: MINOR 7 |
| 3. Noise strength contradicts the "exact" bound | **Resolved.** Sec. 1 calls it an estimate and gives the 7 %; one value is used throughout; conditions are listed at (2.7). Remaining: MINOR 6 |

## Step table

| step | verdict | how checked |
|---|---|---|
| (2.1)-(2.3) | correct | by hand |
| (2.4), T_l in (2.8) | correct within [H3]; sign in (2.8), MINOR 1 | own route: sampling covariance = (S-F)^2 1 + F(S-F) U + 2F^2 11^T, projected with T, gives both |
| (2.5) | correct; the later-time terms also cancel for q between two different later times | own computer algebra (`s22.py`) |
| (2.6) | correct under [H2], [H3] | equals the full derivative of the plateau equation (`s22.py`); values 0.0151 and 0.0322 recomputed |
| (2.7) and conditions | correct; (c) not needed | by hand; 0.0170, 0.074, f_0 = 0.953 recomputed |
| noise in Sec. 1 | honest | reading |
| (2.9), (2.10) | correct | `s22.py` |
| Sec. 2.3, rows 1-5 | correct | by hand; row 5 by two routes |
| Sec. 2.3, row 6 | wrong sign, one term missing | MINOR 1 |
| (2.11), (2.12), rule | correct | by hand; `test1.py`, `test3.py`, `n_limit.py` |
| (2.13), inequality, exponent >= 1 | correct up to powers of mu3 | own power counting; enumeration |
| bold conclusion | correct for backgrounds without soft modes | MAJOR 2 |
| "Dynamics" | identity correct, reasoning not | MAJOR 1 |
| Gamma in Sec. 1 from (3.2) | correct | by hand |
| mu1, mu3 against Goetze-Sperl | correct | source |
| (4.2) | correct | `s22.py` |
| (5.1), (U), d_c = 6, exponents at A2 and A3 | correct, in the dynamics under [H4] | by hand |
| table in Sec. 5 | 0.4, 3.6, 1.9, 1.6, 0.012, 0.09, 0.0016 confirmed | by hand |
| control statement | correct as worded, with MAJOR 1 and 2 | by hand; shifts -0.13 and -0.44 recomputed |
| Sec. 7 | complete list, two sentences to change | MAJOR 1 and 2 |

## What I did not check

* Part (b); Secs. 2.4 (iii)-(iv) and 3.1 beyond reading; the code behind Gamma, mu3, dsigma/dn and the A3 point.
* mu4 and dmu2/dsigma (entries 2.3 and 5.0 of the table in Sec. 5).
* Three or more loops completely. I sampled 484 three-loop diagrams with at most two W vertices and at most three uniform lines, for two families of graphs (nested self-energy; two self-energies in one loop): all vanish (`three_loop.py`, modular arithmetic).
  The bound alone would allow some of them to be non-zero. A control with more W vertices, and with lambda = 1/2, gives non-zero values (`three_loop_control.py`). phi^4 vertices and crossed graphs were not sampled at three loops.
* The dynamics beyond the two-time identity: I have no loop calculation there.
* The other rows of the second table of Sec. 4 were compared only with the author's own new output `test_critical.out`, with which they agree.
* Literature outside `sources`.

Finished 2026-12-31 10:33:10 UTC.

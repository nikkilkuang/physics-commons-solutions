# Review 10: complete referee report on the final text (version 12), first line to last line
Thu Dec 31 19:47:00 UTC 2026

File reviewed: `reviews/versions/solution_v12_1904Z.md`, 732 lines, sha256 `487766f0f57bd6051feb48d90c31d3b2e640cb72f769e056bc8b7efb02e03ea6` (byte-identical to `solution/solution.md`). Line numbers below refer to this file. Also read: `task.md`, `README.md`, `status.json` (both as of 19:04Z, and `status.json` again as of 19:36Z).

**Result.** I found no error and no gap. Every theorem, proposition, lemma and corollary is proved as written, given the cited results (GRS; Rein-Rendall-Schaeffer; for Section 7 only: Dafermos-Rendall). All attacks on Theorem A and Corollary 1.2 fail, for reasons that I can name. The text answers the question of `task.md` with alternative (A), for shells whose mass is below an explicit small bound. The points in the list at the end concern wording only; none of them affects a statement or a proof.

How I worked: statements first (Section 1), attacks, then all of Sections 2 to 7 line by line with pencil-and-paper re-derivation, then own scripts, then sources, Sections 8 to 10, README, status file. I went through Sections 1 to 7 twice.

## 1. Verdicts

"Derived" means: I re-derived every step myself. "CAS" means: in addition checked with my own sympy script (`sym_own.py`, starting from the Einstein tensor, not from the author's script). "Num" means: own numerical check.

| Statement | Verdict | Basis |
|---|---|---|
| Proposition 2.1 (global existence, C^1 data) | proved as written | derived; RRS Theorems 3.1, 3.2 and the paragraph after 3.2 compared with the TeX source: their conditions (restriction on m_inf, total matter below m_inf) hold with r_1 = 2M'+d/2, m_inf = M_ADM |
| Lemma 2.3 (bounds for C^1 solutions) | proved as written | derived, including (2.1)-(2.3), the partner estimates for w>0 and w<0, and the linearised flow; (2.2) CAS |
| Proposition 2.2 (all data in the class (1.3a)) | proved as written | derived: (2.4), (2.5), mollification in (r,w,L), limit, properties (a)-(d), uniqueness |
| Lemma 3.1 (pair formulas (3.5), (3.6)) | proved as written | derived |
| Flux formula (3.7), example in 3.4 | proved as written | derived; example also reproduced with the author's script |
| Lemma 4.1 (no turning back) | proved as written | derived; (4.2) Num over 400 random (L_0,E^0) |
| Lemma 4.2 (outflow, (4.4)) | proved as written | derived; Num with own N-shell code |
| Lemma 4.3 (exchange identity (4.6), (4.7)) | proved as written | derived, including (4.5) and (4.8) for data that are only Lipschitz in (r,w) |
| Lemma 4.4 (transit, constants 12 and 14) | proved as written | derived; all integrals recomputed: 1.832, 2.245, 1.308, 0.614, 5.55, sum 11.57 |
| Theorem A | proved as written | derived; Num: every inequality of Section 5 for 400 random (L_0,E^0), L_0/12-1 from 1e-4 to 100, E^0 close to both limits; N-shell runs, see part 2 |
| Corollary 1.2 | proved as written | derived; (5.3) Num for four shells |
| Lemma 6.1 | proved as written | derived; GRS formulas for G and H in Appendix A re-derived; kappa_b = E^delta/E^0 Num |
| Lemma 6.2 (energy identity (6.4)), (6.5), (6.5') | proved as written | derived; (6.4) Num to 1e-14 with own shell solver, four shells (l = 1, 1, 0, -0.4), perturbed f, m(r_b) = 1, 1.0005, 0.9995, 1 |
| Lemma 6.3 (coercivity), (6.6a), (6.6b), (6.7), (6.8) | proved as written | derived; Num: (6.6a), (6.6b), (6.7) at all quadrature nodes with r > a_L, and D <= 3N, for the same four shells |
| Lemma 6.4 (main inequality (6.9)) | proved as written | derived |
| Lemma 6.5 (equal w) | proved as written | derived |
| Theorem B | proved as written | derived; order of the constants checked (C, C_3 first, then delta_B, c_0); no continuity argument is hidden |
| Corollary 1.3 | proved as written | derived |
| Theorem C, with the paragraph on small perturbations in 7.1 | proved as written | derived, given the DR extension principle |
| Lemma 7.1 (a)-(d) | proved as written | derived; (7.1), (7.2) CAS |
| Lemma 7.2 | proved as written | derived; (7.4), (7.5) and the Hessian of r CAS |
| Lemma 7.3 | proved as written | derived |
| Lemma 7.4 | proved as written | derived |
| Lemma 7.5 | proved as written | derived |
| Lemma 7.6 | proved as written | derived, given DR Proposition 2; (7.7), (7.8), (7.9) CAS |
| Corollary 7.7 | proved as written | derived |

**Errors: none. Gaps: none.**

What I looked at in particular because the text was changed piecewise:

* *Regularity.* Sections 3 to 6 use only: characteristics exist, are unique and preserve dr dq dL; f is constant along them; j, p, rho, lambda', mu' are continuous in t and Lipschitz in r; and for (4.8) that for almost every L f is Lipschitz in (t,r,q) with bounds integrable in L. Proposition 2.2 gives all of this. No derivative of f in L, no bound of f in L and no C^1 property is used. (The good part f^g is only measurable; the Casimir argument needs no more.) In Lemma 6.5 the monotonicity of f_0 in |w| comes from (Phi4), not from regularity.
* *Definitions.* "Good" is defined with a_L of the unperturbed mass M everywhere (1.3, 5, 6.3, 7.1) and used in this sense. eta means M_ADM-M' in Sections 1 to 6 and M_ADM-M_0 in Theorem C; this is said at the place. The number of particles always contains the factor e^lambda. The comparison at equal z = (r,q,L) (Theorem B) and at equal (r,w,L) (Corollaries 1.2 and 1.3) is kept apart, and Lemma 6.5 connects them in both directions.
* *Constants.* eta_0 = M min{1/100, b_*/8, g/56} is what Lemmas 4.1(b), 4.2, 4.4 need. Theorem B needs g/112 for (6.7); condition (i) in 6.5 has it. Corollary 1.2: (1/2 + g/32 + 1/4) eta_0 <= eta_0, (E^0+g/4)(1-0.13g) >= E^0+0.12g, and 0.12g >= g/16.

## 2. Attempts to find a counterexample

My own scripts are in `scratch/review_M/`: `nshell.py` (N-shell integrator, thin shells with the pair exchange (3.5), (3.6) at crossings), `attack1.py`, `attack2.py`, `const_own.py` (and `sym_own.py`, `sec6_own.py` for part 1); outputs of the N-shell runs in the subdirectory `outputs/`. The numbers are illustrations; the reasons are what counts.

1. *Few particles with huge momenta.* Their energy counts in eta by (1.8). One crossing by null matter of energy eta at radius r changes ln(eps) of a fast infalling particle by 2 eta/(r-2m), at most about 4 eta/M at r_b, independently of the momenta. In about 71,000 random two-body trials (foreign shell with L up to 1e6 and energies up to 1e3 times the minimum) the largest |Delta ln eps| was 4.02 eta/M and the largest loss 1.32 eta/M; the bound is 12 eta/M. Fails.
2. *Dense shells crossing again and again, pumping energy.* Pumping only redistributes energy. The count (5.1) uses the energy of each particle at one time only, and a good particle that is at r = a_L has at least the potential energy Psi_L(a_L), whatever its history. After that it falls to r_b in one passage, during which Lemma 4.4 controls the exchange. Runs with up to 4.3e5 crossings (these with eta ten times larger than Theorem A allows): at least 81 % of the good particles stay in the well. Fails.
3. *Matter just outside r = 2M' moving outward.* It can only give energy to matter with radial velocity <= 0 at the same radius, never gain from it, so it brings out at most its initial energy. This is (4.4), the inequality that the count needs. 8 runs with dense matter at 2.001 < r < 2.45 moving out against infalling matter: outflow <= initial outgoing energy, m(t,r_b)-M'-In(t) > 0 at all times. Fails.
4. *Particles with L outside K.* They are foreign and enter (5.1) only through eps >= 0. All matter, whatever L, obeys Lemma 4.1(a) at r <= 3M'. Fails.
5. *M' < M and M' > M.* The barrier of the perturbed hole changes by O(|M'-M|). This is covered by b_*/8 (sign of the force) and by the term 1.37(eta+|M'-M|) (height). Fails.
6. *Particles that hover near the barrier.* At w = 0, r <= a_L the force is strictly inward, uniformly in t. A particle that hovers outside a_L is in the well state by definition and is counted there with eps >= e_min-0.025g only, so nothing is assumed about it. Fails.
7. *Least favourable data.* Particles with L close to L_0 just above the barrier top and moving inward, the others at the bottom of the well, foreign matter with energy up to about 0.1 g N_g, equality in (1.8). 84 data sets at seven parameter pairs from (L_0,E^0) = (12.3, 0.9456) to (400, 0.99912), M' on both sides of M. Up to 92.5 % of the good particles are lost, but the smallest fraction left in the well was 0.075 where zeta_0 = 0.0025, and 0.54 where zeta_0 = 0.212. Every lost particle arrived at r_b with more than E^0+0.99 g, that is more than the E^0+g/2 of (4.10). 102 further random sets at (14, 0.968), (16, 0.975), (16, 0.9962), (20, 0.98), (60, 0.994): no violation. Fails.
8. *Limits.* delta -> 0: all conditions are relative to M^delta, so the statement does not become empty. l -> -1/2: enters only through membership in the class and integrability in L. E^0 -> upper limit: g -> 0, so eta_0, zeta_0 -> 0, as they should. L_0 -> 12M^2: b_*, g -> 0 and eta_0 -> 0. L_0 -> infinity: g = 1-E^0 -> 0, s_L -> 3M, a_L > 11M/4 still holds.
9. *Is the statement empty?* No: the shell itself is in the class if Phi is locally Lipschitz; otherwise by density; and the author's run "small" satisfies all hypotheses.
10. *Theorem B.* Tall narrow bumps of f are controlled by the linear part of the Casimir function, a changed ADM mass by Delta_inf^2, and vacuum data (f = 0) are consistent with the bounds. No contradiction found.

## 3. Cited results

* *GRS (2204.10620).* Equation numbers, Lemma 2.1, Lemma 2.2, Proposition 2.3 with its misprint, Theorem 7.1 with its hypotheses ((S3) and Phi in C^1(R)), and all quotations agree with the source. The facts used ((1.5), support, M^delta formula) are used within the hypotheses; I re-derived (1.5), G and H.
* *RRS (gr-qc/9306020).* Used within its hypotheses (see the table). Uniqueness there is in the class of regular solutions; a C^1 solution as in Proposition 2.1 is regular in that sense.
* *DR (gr-qc/0411075).* Theorem 1 is stated for a rectangle in the regular or marginally trapped region of a development whose data have no antitrapped spheres. The text needs it for data without the last property. Its proof (their Sections 7 to 11) is indeed local in the rectangle, as Section 7.2 says: I followed it and found that it uses only d_u r < 0 <= d_v r, m >= 0, inf r > 0, bounds for the data on the two past edges, Proposition 2 and maximality. The time-reversed version is correct. Proposition 2 is used in 7.6 with a norm that agrees with the one defined there. The remark in 7.6 on the constants in DR's sketch of proof (bounds for the mixed derivatives cannot be 2N) is right, and so is the statement that the sign of d_u r is not used.
* *Comparison papers.* The statements on 2609.13394 (Theorem 1.4, time T_f, slices), 2305.02098 (eq. (5.3), quotation from Section 8), 2411.05124, 2612.26846, 2609.14755, 2612.29428, 0803.1775 (Theorem 6.1), 1006.2248 (Section 4) and on the nine Physics Commons issues agree with the stored sources (of the issues I read title and result part).

## 4. Does the text answer the question? Over-claims?

* Yes, in full with alternative (A), for all shells with M^delta <= eta_0/2 and all perturbations in the sense of (1.9). In spherical symmetry the pair (M', f) parametrises all constrained data on a slice t = 0, so "perturbations of the matter and metric" are covered; other slices are covered by Theorem C and Corollary 7.7. The second alternative is excluded for these shells, for every sequence of perturbations. The restriction "small" is explicit (never more than 5.2e-4 M, about 4e-5 M in the example) and is stated in the answer, in Section 10 and in README.
* README.md and status.json do not claim more than is proved. The only inaccurate phrase is the description of g (point 1). What both files say about the earlier reviews I could not check, because I was asked not to read them.
* Section 8: I re-ran all scripts in a copy of the code directory. The nine check scripts give the stored outputs (50 of 50 symbolic checks pass). The six transit experiments (`check_exchange.py`) and all eight evolution runs (`run_tests.py`, T = 3000) reproduce the stored files, up to rounding (1e-12 or less). All numbers in Section 8 that I compared agree with the outputs.

## 5. Smaller points, more important first

1. *Line 8, line 713, README line 7:* "g is the height of the barrier above E^0" (README: "above the cut-off energy of the shell"). By line 55, g = min{1, Psi_{L_0}(s_{L_0})} - E^0. For L_0 > 16M^2 this is 1-E^0, the distance to the escape energy, not to the barrier top. Also, the cut-off energy of the shell is E^delta (line 42), while E^0 >= E^delta is the bound for the *local* energy in the shell (line 339). Suggestion: "where no particle of the shell has local energy above E^0, and g > 0 is the distance from E^0 to the barrier top or to 1, whichever is smaller"; in the table: "distance of E^0 to min{1, barrier top}".
2. *Line 169:* "translations in L are continuous in L^1(R; C_b(R^2))" needs that L -> f(.,.,L) is strongly measurable. This is true, because for almost every L the values lie in the separable space of continuous functions supported in one fixed compact set, and f is measurable. Half a sentence would do.
3. *Line 474:* the chart "covers {t >= 0, r >= r_b} in the development" defines the set by the chart itself. Clearer: "whose range contains [0,infinity) x [r_b,infinity)".
4. *Line 631:* in the run with null matter (eta = 9.0e-4 M) only 390 of the 400 particles reached r_b within the run time of 30M; 6 were still in transit (`data/exchange_null_9e-4.txt`; the same in `exchange_null_3e-4.txt`). The text gives the number 400 for the other runs and nothing for this one; add it, since 3.53 is the maximum over the completed transits only.
5. *status.json, headline:* "for all t >= 0" holds for slices t = 0 of the Schwarzschild gauge; for the other slices the bounds hold for t >= t_1. README and the field `open_issues` say so. Optional.
6. *README line 3 and status.json, field `verified`:* have to be updated after this review.

## 6. What I did not check

* The reports in `reviews/`, `log.md`, `plan.md`: not read, as instructed. So statements on the history of the reviews are unverified.
* The proofs inside the cited papers: RRS Sections 2 and 3 (read; the estimates of their Section 2 are re-derived in Lemma 2.3, but not the iteration, for which RRS refer to an earlier paper), DR Sections 7 to 11 and the appendix (followed step by step to see which hypotheses enter; their C^2 estimates and the contraction argument, which is only sketched there, not recomputed), GRS Theorem 7.1 (statement only; not used).
* Textbook facts: Birkhoff's theorem, existence and uniqueness of the maximal globally hyperbolic development for Einstein-Vlasov.
* The time evolution in Theorem B, and Theorem C and Section 7.6, with own numerical experiments (only derivation, computer algebra and, for Theorem B, the static checks named in the table). The constants of Theorem B are not explicit, so there was nothing to recompute.
* (6.7) numerically for r <= a_L (it rests on Lemma 4.4) and with foreign matter.
* The novelty search: I only compared the numbers of citing papers with the stored query results. No network access.
* Zenodo records mentioned in line 664, and the repositories behind the Physics Commons issues: not opened.

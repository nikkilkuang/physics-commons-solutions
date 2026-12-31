> **Header note (added for the submission).** This is the run's plan, with its checklist, routes and obstruction notes,
> unchanged below the line. It records intermediate states; the submitted claim is stated in `README.md`.

---

# Plan for PC-007995 (kept current)

## Exact target statement
Einstein-Vlasov (EV), spherical symmetry, asymptotically flat, massive particles, black hole of mass M in the centre.
Background: a Guenther-Rein-Straub (GRS) shell f^delta (arXiv:2204.10620, Sec. 2.2: eqs. (2.6)-(2.20), Prop. 2.3; linear stability Thm 7.1), 0<delta<=delta_0.
Decide:
 (A) persistence: for every sufficiently small spherical perturbation (matter + metric, constraints satisfied) the matter mass in a
     fixed radial interval away from the horizon stays bounded below for all t>=0;   or
 (B) counterexample: perturbations arbitrarily close to a nonzero shell whose exterior matter tends to vacuum Schwarzschild on bounded radial intervals.

## Decision (first hour): pursue (A), by energy-Casimir + centrifugal barrier used as a one-way membrane
Idea in one paragraph. In Schwarzschild (polar-areal) gauge the EV system is a Hamiltonian Vlasov system with H = ADM mass.
The shell is a strict minimiser of energy-Casimir *as long as matter stays on the outer side of the barrier*; matter near the horizon
destroys coercivity. But (i) for r < s_L (barrier top) a particle with p_r <= 0 can never turn around (m >= M, p >= 0 help), so losses are
irreversible; (ii) to get there it must pass the barrier, so it carries local energy eps = e^{-lambda} sqrt(1+|v|^2) >= E^0 + gap;
(iii) the Casimir released by a lost particle is at most E_c = E^delta per particle. So each lost particle costs a *fixed positive* amount
of energy-Casimir, and energy-Casimir excess is fixed by the initial data -> number of lost particles <= C * (initial excess), for all t.

## Checklist (state 2026-12-31 20:39Z; "done" = written in solution/solution.md and self-checked; review state in brackets)
 1. [x] Read all sources; copy the shell family with equation numbers. (M1) -> Appendix of solution.md (GRS (2.1)-(2.20), Prop. 2.3, Thm 7.1)
 2. [x] Fix gauge and perturbation class. (M1) -> Section 1.1: Schwarzschild gauge, class A(M'), all constraint solutions
 3. [x] Conservation laws: L, ADM mass, Casimirs; formula for d(eps)/dt; energy budget. (M1) -> Sections 3.1-3.4; CAS checks I1-I7; explicit infallen state check_budget.py
 4. [x] Novelty check. (M1) -> Section 9, log.md 14:40Z. To be repeated before the final claim.
 5. [x] Global existence in Schwarzschild time with a central black hole -> Section 2 (RRS exterior problem, restarted) [review 1: correct]
 6. [x] One-way membrane lemma -> Lemma 4.1, 4.2 [review 1: correct; constants made explicit in version 3, review 3: correct]
 7. [x] Transit lemma. Version 1: route R1 with the flux functional G = a Q - b E on {r > r(t)} [review 1: correct, but literal constant eta_0 ~ 1e-16 M and a sup norm in the hypothesis].
        Version 3: exact identity (exchange = total time derivative + small terms), proposed by reviewer A, re-derived and checked independently -> Lemma 4.3, 4.4 with constants 12 and 14 [review 3: correct, constants confirmed by interval arithmetic]
 8. [x] Exact energy identity on r > r_b with remainder and flux term -> Lemma 6.2, 6.4 [review 1: correct]
 9. [x] Coercivity for small delta. (M2) -> Lemma 6.3 (route R1: convexity of the Casimir ~ 1/delta beats gravity; no linear theory needed) [review 1: correct]
10. [x] Closure -> Section 6.5 (Theorem B), Section 5 (Theorem A, needs only ADM mass and particle number, no Casimirs) [version 1: review 1 correct for both; version 3 states both in the energy-weighted L^1 norm, review 3: correct]
11. [x] Other initial slices -> Section 7, Theorem C. First version FAILED review 1 (serious): it quoted gr-qc/0403032 with a hypothesis missing (1-2m/r > 0 on the slice),
        so two-ended slices with trapped spheres were not covered, and it used unproved continuous dependence for non-polar slices.
        Second version (route R4, new): data only outside the outermost marginally trapped sphere; exterior region and polar chart built directly from
        the Raychaudhuri equations and the extension principle of gr-qc/0411075 (local form, from the proof of Thm 1) [review 2: correct; one false sentence on slices through the bifurcation sphere, fixed].
12. [x] Numerical cross-checks -> Section 8, solution/code, solution/data
13. [x] Fresh-context reviews: round 1 (A, B, C), round 2 (Theorem C), round 3 (core proof: no gap; complete document: claim "full solution" justified), all worked in (version 4, 16:56Z).
        Last fresh-context check of the changes between versions 3 and 4 (review4_changes.md): no error, no gap, 11 small points, all worked in (version 5, 17:17Z, final text).
14. [x] Final novelty search (16:35-16:46Z, nothing found), README.md, status.json. Claim set to "full solution" at 16:57Z.

15. [x] (opened 17:27Z, found on re-reading) DATA CLASS. The class A(M') is C^1_c, as in GRS. But GRS shells with l <= 1 are not C^1 in L (GRS, remark after Prop. 2.3: classical solution
        only for Phi in C^1 and l > 1), while their linearly stable family allows all l > -1/2. So for l <= 1 the shell itself and the natural perturbations f^delta + h are not in A(M);
        the theorems then only cover C^1 data that are close to the shell in the energy norm. Goal: enlarge A(M') to data that are Lipschitz in (r,w) for a.e. fixed L, with an L-integrable constant
        (contains C^1_c, all shells with locally Lipschitz Phi, and all f^delta + h).
        Routes (2 h together): (a) approximation by C^1_c data, with bounds for the flow derivative that are uniform in the approximation, and a stability (Gronwall) estimate;
        (b) repeat the local existence proof of RRS with dL replaced by chi(L) dL; (c) keep C^1 and state the restriction as a limitation.
        State: route (a) written out (version 6: Lemma 2.3, Proposition 2.2). review5_dataclass.md (17:57Z): proved as written, no serious error, 4 minor points and 10 points of wording, all worked in (draft of version 9).
17. [x] (opened 17:48Z, completes item 11) SLICES THROUGH THE BIFURCATION SPHERE OR THE PAST HORIZON. Until version 7 only an unproved remark. New: Lemma 7.5 (move a compact piece of the slice to the future
        along an ingoing ray just outside the first sphere with d_u r = 0; there d_u r < 0 by Raychaudhuri, and d_v r changes sign; so (H1) holds on the new slice), Section 7.6.
        First draft (version 8, under review 6) quoted Cauchy stability without proof. Since 18:05Z the needed special case is proved (Lemma 7.6: bootstrap in the vacuum triangle above the slice in null coordinates,
        continuation by the local existence theorem for characteristic data, Proposition 2 of gr-qc/0411075). Reviewed (review6_slices.md, review7_final.md, review8_sec76.md), see 16.
        18:25Z: review6_slices.md: no gap in the reduction, repairs of wording. Lemma 7.6 sharpened (metric C^1, k C^0, f small in the sup norm only; formula (7.9)), statement now Corollary 7.7 (scratch/solution_v10_draft.md).
16. [x] Fresh-context reviews of 15, of 17 and of all edits after version 4. review5_dataclass.md: proved as written, no serious error; 4 minor points and 10 points of wording, worked in. review6_slices.md: Lemma 7.5 correct as written, no gap in the reduction to Theorem C; repairs of wording asked for (definition of "small" and of "smooth data close to", time t_1, citation of Cauchy stability) and 15 small points, worked in. review7_final.md: no gap: Lemma 7.6 is correct and proves, with Lemma 7.5 and Theorem C, the statement for all these Cauchy surfaces; two small repairs of wording asked for (base sphere of the arclength; meaning of "small" and of "asymptotically flat" in 7.1) and 14 smaller points, worked in; all other changes, README.md and status.json correct. review8_sec76.md: no gap: Lemma 7.6 is correct after a small repair (the arclength has to be measured from a sphere of the compact piece), Corollary 7.7 with its definition of "close" and the paragraphs of 7.1 are correct as written, the points of review 6 were dealt with correctly; 15 small points, worked in. All points worked in (version 11). Text after item 18 = reviews/versions/solution_v12_1904Z.md; final text after item 20 = reviews/versions/solution_v13_2039Z.md.
18. [x] (opened 18:51Z) Narrow fresh-context check of the edits between versions 10 and 11, README.md, status.json and reviews/README.md -> reviews/review9_edits.md (19:01Z): no gap, no statement affected; two parentheses in the proof of Lemma 7.6 and one sentence of README.md to correct, 8 smaller points. All corrected: version 12 (scratch/final/patch12.py, seven lines), installed 19:04Z.
19. [x] (opened 19:06Z) One complete fresh-context referee pass over the final text, version 12, from the first line to the last, beginning with an attempt to break Theorem A and Corollary 1.2 from their statements alone. Reason: the last review of the whole document was of version 3; since then the data class was enlarged and Section 7.6 added, and these changes were reviewed only piece by piece. Brief: scratch/final/brief10.txt; report: reviews/review10_complete.md. Then: correct what it finds (or downgrade the claim), final entry in log.md, stop. RESULT (finished 19:47Z): no error, no gap; every numbered statement proved as written, given the cited results; no attack succeeds; the text answers task.md with alternative (A). Six points of wording, handled in item 20.
20. [x] (opened 19:48Z) Version 13. (a) The six wording points of review 10. (b) CORRECTION OF DATA: the particle code removed particles for good when they passed the outer edge of the grid (r=80M, beam run 110M); in the strong-kick runs bound particles that should return after t=1650M were lost. Found by comparing with the referee's independent thin-shell code. No proof uses these runs; affected are the last column D(3000) of the table in Section 8 and the late part of data/run_*.csv, not the columns N_lost, min eps, min N_well, min m_J. All eight runs are repeated with a grid that no particle leaves. (b2) Range of the radial periods in Section 8: 336M to 880M instead of 341M to 889M (found 20:00Z when all numbers of Section 8 were recomputed with separate programs; no other error found). (c) The prepared additions to the check scripts. (d) Fresh-context check of exactly the changes between versions 12 and 13 (text, scripts, data, README, status.json) BEFORE installing. Then install, final entry in log.md, stop. Result: review 11 (reviews/review11_changes.md) found the changes correct and no theorem or proof affected; its seven small corrections are made; version 13 installed 20:39Z.
21. [x] (opened 20:46Z) Two loose ends of version 13, no new claims. (a) Narrow fresh-context check of the passages of Section 8 that came after review 11 (differences between versions/solution_v13draft_1955Z.md and versions/solution_v13_2039Z.md, with the scripts and data behind them) -> reviews/review12_additions.md. (b) Own line-by-line re-derivation of Section 7 (Theorem C, Lemmas 7.1-7.6, Corollary 7.7), which I had only read again, not derived again, after 20:24Z. Time box 1.5 h. If something is wrong: correct it or downgrade the statement; then stop. RESULT (closed 21:07Z): (a) review 12: the additions are correct, no theorem or proof affected; two sentences about the runs and three trivial points corrected in version 14 (reviews/versions/solution_v14_2107Z.md), after I had confirmed each point with my own computation (scratch/final/attack/r12/own12.py). (b) Section 7 derived again line by line: no error; 24 symbolic checks (scratch/final/attack/sec7/derive7.py) all zero; the proofs in the two cited papers use only what Sections 2 and 7 say they use. No open item is left.

## Routes for the non-routine steps
Step 7 (energy of the lost particles when L varies; exchange of energy with other particles while crossing the annulus):
  R1 (2 h): absolute exchange along one trajectory bounded by a Morawetz/virial functional on {r > r_i(t)} built from the two quantities
      conserved by self-interaction (canonical momentum p_r and eps), plus sup bound of f for grazing encounters.
  R2 (2 h): pick a monotone weight q(r,theta) (independent of L) so that all exchange terms have a sign.
  R3 (2 h): pointwise density bounds + bounded number of crossings (Sturm-type comparison) in bounded time.
Step 9 (coercivity):
  R1 (1 h): direct: C'' >= 1/|phi'| ~ 1/delta beats the gravitational quadratic term because total mass is O(delta); no constraint needed.
  R2 (2 h): use GRS Antonov coercivity L >= gamma on dynamically accessible perturbations + rearrangement.
  R3 (2 h): use #11133 spectral information (isolated positive eigenvalue).
Step 11:
  R1 (1 h): Birkhoff in the inner vacuum region + finite-time stability between slices.
  R2 (2 h): slice-independent (conserved current) formulation of the energy-Casimir excess.
  R3: state the theorem in Schwarzschild gauge only and list other slices as a remark.

## Status notes / obstruction notes
- Short route found on the way (used for Theorem A): barrier lemma + conservation of ADM mass and particle number. Each lost, transiting or
  far particle carries local energy >= E^0 + g/2, the shell has mean local energy <= E^0, so a fixed fraction stays in the well.
- Obstruction to any argument that uses conserved quantities only (Section 3.4, check_budget.py): there are states with all matter in
  2M < r < 5M/2 and the same M_ADM, particle number and Casimirs as the shell. The barrier lemma (dynamics) is indispensable.
- Corollary 1.3, first version, was empty for -1/2 < l <= 0 (sup norm; the shell is unbounded or jumps at L = L_0). Now stated in the energy-weighted L^1 norm, without any pointwise bound; this needs a Casimir function with linear growth (Section 6.3).
- Coercivity for heavier shells (check_coercivity.py): over all perturbations with M' = M the gravitational part exceeds the positive part for delta > 3.08e-3 (M^delta = 0.071 M), but only through
  perturbations that change M_ADM. For fixed M_ADM and free M' (the case Theorem B needs) the ratio is 0.9%, 8%, 37% at delta = 1e-4, 1e-3, 1e-2. (An earlier note here said that coercivity is lost at 3.08e-3; that was wrong as stated.)
- Routes not needed: step 7 R2, R3; step 9 R2 (GRS Antonov coercivity), R3 (#11133); step 11 R3 kept only as a remark for non-polar slices.
- Not done, on purpose (outside the target or its fallback): constants of Theorem B; heavier shells (between the bound of Corollary 1.2, about 4e-5 M in the example, and the range where the second variation
  is positive, about 0.07 M); data without compact support.

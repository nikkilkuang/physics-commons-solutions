> **Note added while packaging this submission (2027-01-02).** This is the run's plan and checklist (`plan.md`), unchanged
> below this note except for one time that repeated the wording of our runner prompt and is reworded here ("If at 14:20 UTC
> on 1 Jan 2027", in the section on the aim) and two notes of the remaining time, replaced by "[time note withheld]"
> as in the trace, with its decisions and their times. Some aims and statements in it were dropped or corrected later
> (see `log.md` and `README_run.md`, "What did not work").
>
> *(End of the note. The text below is the run's file, unchanged except for the passages named in the note.)*

# Plan and checklist

Goal: four Fourier coils (order <= 16, 16 by symmetry) with official Q below the bar 4.85282e-10; L4 is Q <= 2.659043e-10.

## Idea
* The objective is a nonlinear least-squares problem (residual r = B.n/|B| on a grid) with 399 unknowns and semi-infinite inequality
  constraints. The residual Jacobian is extremely ill-conditioned, so first-order methods crawl. A batched Levenberg-Marquardt method with
  analytic Jacobians on the GPU needs 100-300 iterations per local optimisation at 0.15-0.25 ms per design-iteration.
* Runs from ordinary starts (four modular coils) all end in one basin (exploration J ~2.16e-9). The gain has to come from the *topology* of the
  coil set, so the search is global: random starts of many coil types, evolution with topological moves, many independent islands.
* Exact polishing at the end: SQP with check.py's guarded bounds and exact second derivatives.

## Where to aim, and why
* 2026-12-31 03:46 UTC: Q = 1.34119e-10, 3.6 times below the bar, L4 reached 86 min after the start. Bar and milestones no longer guide the work;
  what is left is to make Q as small as possible in [time note withheld].
* 09:35 UTC, what has been measured since:
  - The search space falls into *funnels* (the same coil arrangement with many small local minima). About 8,000 are known; the best one (class 1,1,0,0,
    exploration value F = -22.808, i.e. J = 1.29e-10 after exact polishing) was reached by several independent runs. The next ones are -22.53, -22.37, -22.35.
  - A run from random starts only (camp_e 8001) finds the known funnels again (14 of its 16 best); a run with all known funnels forbidden (nov_a) gets
    only to -21.9. So *more of the same* will not help: the moves in use have practically exhausted what they can reach at the true limits.
  - The ranking of the funnels depends strongly on the total length allowed (rank correlation between 22 m and 24.1 m only 0.12), and log J falls by
    1.2-1.5 per metre: the length is by far the most expensive limit (multiplier 1.52/m).
* Decision (09:35): search at other length limits and carry the populations to 24.1 m. Result (10:31): the ladder from 25.6 m ends in the known funnels
  (-22.801, -22.539, ...). Length ladders dropped.
* 11:22 UTC, the "ghost" landscape: the spacing limit between different coils is what blocks random starts (coils cannot pass each other). Without it random
  starts end at F = -19.8 instead of -17, and all known deep funnels are found again from scratch within 25 min. The price of putting the limit back is
  0-2.2 in log J, so only a systematic restoration tells which ghost design is good. Decision: founders and first generations without the spacing limit, then
  automatic restoration, then the true limits (code/evo9.py, "staged" search, since 13:32).
* 13:55 UTC, the polisher treated the guard terms of check.py (bounds on |gamma'''| and |gamma''| between the nodes) as constants; they cost ~13% of J.
  With these maxima as variables of the QP (code/polish2.py) the best design went from Q = 1.3052e-10 to 1.2530e-10, another member of the same funnel
  to 1.2379e-10. The guard loss left is ~1%; the best funnel has nothing more to give than another 1-2%.
* 14:42 UTC, class 1,1,0,0 (two plasma-linking coils) is exhausted: 27 independent clans reached its best funnel within an hour. Class 1,0,0,0 is not: it has
  three times as many ghost funnels, most of them seen once. The first founders with a coil that turns TWICE around the machine axis gave -22.562 at the true
  limits after 92 children (class best before: -22.38 after 12 hours).
* Decision (14:56): the effort goes to new coil topologies of the class 1,0,0,0 (and 2,0,0,0 as a smaller league): (a) random multi-turn helical founders,
  (b) surgery on the best designs (two coils wired in series, which frees one coil for a corrector). One league per founder type, so that a slowly ripening type is
  not cut by a fast one. Every other class gets a small share as a control.
* Judged by one number: the best F at the true limits, compared with -22.826 (the present best design). Everything that comes within 0.15 of it is polished
  exactly, because the polishing changes the order by a few per cent.
* Aim: Q below 1e-10 (F about -23.05). This is a goal, not a promise. If at 14:20 UTC on 1 Jan 2027 no other funnel has come close to the present best, [time note withheld]
  goes to a dense exact search inside the best funnel (sure, but only 1-2%).
* 19:15 UTC, what the evening has shown:
  - The best funnel is exhausted: 5,750 children with a finer engine, ten different arrangements with 300-390 children each, exact polishing of 20
    arrangements, enumeration of 41,700 over/under combinations: nothing below J = 1.2128e-10.
  - The map of deep ghost funnels is nearly complete for the founder types used so far (Good-Turing estimate 2 % for a new funnel below F = -22.83).
  - So a value below 1e-10 needs a coil topology that has not been sampled. Decision: class-complete search (runs/stage_f): one league for each of 23 rarely
    sampled combinations of coil types, equal effort, no drift into other classes; afterwards the remaining combinations, then the mass founder search again.
  - Second goal (dropped 19:50 UTC): a set in which no two of the sixteen coils are linked, with Q below the bar. I had used the wrong criterion: zero link number of
    every pair does not mean that the coils can be pulled apart. All designs with a coil of two turns around the axis that looked promising (F = -20.99) are linked
    like a Whitehead link; coils with turns around the machine axis can never be separated from their images (docs/unlinked.md). The best truly separable set has
    Q = 1.651582e-9 (check.py), 3.4 times above the bar; no separable design of any class came nearer. No more GPU time for it.
  - Both GPUs therefore go back to the main goal: all 562 combinations of coil types that fit into the length limit are scanned (runs/scan_a), the best unsearched ones are developed.

* 23:45 UTC, what the late evening has shown:
  - The exact polisher used since 13:55 (code/polish2.py) was jammed, not converged (log.md 23:37). With a corrected polisher (code/polish7.py) the submission went from J = 1.2104e-10 to
    1.1902e-10, and three designs with quite different coarse values (F -22.81, -22.46, -22.41) end at the same minimum. So the leading arrangement has ONE deep minimum, J = 1.1901e-10, and it is reached.
  - The coarse value F (batched LM with penalties, a few hundred iterations) does not predict where a design ends: the change by a long descent is between 0 and -40 % and differs from class to class.
    All statements of the form "class X cannot compete" were made with F and are open again.
* Decision (23:39): every class of coil types gets its own successive halving of long descents (runs/race_b, 360 start designs in eight classes, fixed shares of the GPUs).
* Decision (23:45): the polisher runs one design per process (26 iterations/s per GPU). A batched version (code/polish8.py, many designs per GPU call) should be at least ten times faster; with it all
  ~14,000 known designs can be descended, and basin hopping (random changes, exchange of coils, crossings) can use converged minima instead of coarse values. Judged by one number: the lowest converged J
  of a class or arrangement other than the leading one, compared with 1.1901e-10.

* 1 Jan, 02:56 UTC, what the night has shown:
  - The batched engine (code/deep.py, 128 designs per GPU call, about 500 design-iterations/s per GPU at 399 unknowns with all limits) had three defects of its own (positions of curvature peaks, contact
    minima in neighbouring intervals, distances by third-order Taylor series), found with designs that made no progress. After the repair it follows polish7 to 3e-4 in J and is 15-20 times faster in total.
  - Long descents of 3,350 designs of the two leading classes (runs/deep_d): the leading arrangement has not one minimum but a dense set, 1.1857e-10 ... 1.26e-10; the best registered set is now
    Q = 1.197540e-10. Basin hopping with 12,339 children (runs/hop_t, hop_b) found nothing below it: this arrangement is exhausted.
  - The limit that costs most is the coil-coil distance. Without it the same design falls from J = 1.19e-10 to 0.44e-10 within 50 iterations; the two large coils then cross in the hole of the torus.
    Closing the limit slowly from there leads straight back to the best known set, if the crossings are led past each other on the right side. So a two-step search needs no coarse merit value:
    (1) descent without the limit, (2) slow closing with all combinations of sides (code/ghostramp.py).
* Decision (02:10): survey of all 28,206 start designs of 33 combinations of coil types with that two-step search (runs/gr_a, both GPUs, about three hours). Judged by one number: a valid converged J below 1.1857e-10.
* After the survey, in this order: (a) hopping between ghost minima (exchange of coils, large displacements) if the survey shows several families below J = 0.6e-10; (b) the same two steps with new founders of
  the combinations that came nearest; (c) if neither brings a new family by about 12:00 UTC, only the final report and a last dense search around the best set.

* 1 Jan, 06:14 UTC, what the morning has shown:
  - Hopping between ghost minima (runs/gh_a), hopping at the true limits (runs/th_a-c, 260,000 children), coils rejoined with their mirror images (runs/rc_*), 663,000 fresh random designs (runs/fo_a, fo_b) and
    82,877 random openings (runs/th_d): no arrangement below the known one. All 96 fresh designs with a ghost value below -22.95 fell into known families.
  - The submitted arrangement has a floor: other parametrisations, more Fourier modes (only 1.8 % with 32 modes) and 238 variants all end at J >= 1.18556e-10. Possible gain by polishing: at most 0.1 %.
  - The price of the limits is known contact by contact (analysis/pair_price.json): the close pair of small coils costs a factor 2, the crossing of coil 1 with its own image 16 %.
  - My class lists had a gap (typical instead of shortest coil lengths; 771 combinations instead of 562).
* Decision (05:58): systematic scan of all 771 combinations (runs/fo_d). Decision (06:12): without the coil-coil limit only the turns around the plasma are protected; the two groups with hardly any developed
  designs (three coils around the plasma, 1+1+1+0; a double and a single one, 2+1+0+0) get their own evolution leagues on GPU 1 (code/evo13.py, runs/stage_p).  Judged by one number: a ghost value below -22.9.
* After that: (a) openings with patient thresholds for the ghost families without a closed design; (b) deliverables for the current best set with all checks repeated; (c) from about 18:00 UTC only the dense search
  around the best set, whole test of reproduce.sh, final report.

* 1 Jan, 08:36 UTC, what the morning has shown since 06:14:
  - New best set Q = 1.197470e-10 (07:21) with a complete ancestry (13 steps). code/chain.py repeats it from the seed of the first random design; every step equals the record in every bit.
  - The scan of all 771 combinations, the leagues 1+1+1+0, 2+1+0+0, 2+0+0+0, the patient closings of all 26 ghost families and the three other choices of the reference coil brought nothing near the best set.
  - Gap found at 07:01: coils that run around the plasma against the others. League stage_n spent most of its time on a class that the 2 MA rule excludes (found at 08:09); the admissible classes level off at
    log J = -21.53 (1,1,0,-1), -21.1 (2,0,0,-1), -20.3 (1,1,-1,-1), far from the -22.95 that is needed.
  - Of the 26 ghost families fresh random designs reach only 16. The others were found by the evolution runs alone, so the list may lack further rare families. This is the only place left where a clearly better
    arrangement could hide: one GPU hour there is worth more than polishing (at most 0.1 %).
* Decision (08:23): basin hopping around the best set stopped. Novelty search on GPU 0 (code/novelty.sh: evolution without the coil-coil limit with all known ghost minima on the tabu list, then deep descents and
  closings of every new family). GPU 1 follows when stage_q has levelled off. Judged by: number of new families below log J = -22.95, and a closed design below 1.1857e-10.
* From about 20:00 UTC: final checks, whole test of reproduce.sh, final report. If the novelty search finds nothing by then, the coverage statement gets these numbers.

* 1 Jan, 12:40 UTC, what the late morning has shown:
  - New best set Q = 1.197420e-10 (10:21; tighter stop rules of the exact finishing, same arrangement and ancestry; the smooth minimum is J = 1.18548e-10, so polishing is finished for good).
  - Gap in my strategy (10:26): families were judged by their value without any spacing limit, with the cut -22.95. New measure: the "semi-ghost" landscape (code/semi.py), spacing limit on between the small coils
    only. A design at the full limits always lies above its minimum there, and only minima below -22.8553 can compete.
  - Every design that ever converged at the full limits (1,235 different ones) and all 78,000 archived coarse designs were followed in this landscape: exactly one arrangement lies below -22.8553, the submitted one
    (-23.073, J 9.54e-11). Its four crossings closed with all 16 combinations of sides give the submitted set again. Other reference coils (312 descents): nothing new.
  - The lowest minima share one skeleton: two big flat loops around the plasma that also enclose the machine axis, and small loops on the outboard side. A generator that draws such designs at random
    (code/skeleton.py) reaches the best minimum from random starts about once in 20,000-30,000 designs, generic random designs practically never.
* Decision (12:04): systematic scan with this generator on both GPUs (code/semi_stream.py, runs/ss_skel*; 80 designs/s per GPU), until about 18:00-20:00 UTC, every 30-60 minutes deep descents of the designs that passed.
  Judged by: a semi-ghost minimum below -22.8553 in another arrangement (then closings with all sides, exact finishing). Stop rule: when several hundred hits below -22.5 have brought no new minimum, the list is complete for
  practical purposes, and the numbers go into the report.

## 15:10 UTC (1 Jan): what is left

- The relaxed landscape (limit between small coils only) is known nearly completely for the kind of the submitted design: 18 minima below log J = -22.5, estimate 18. Only the submitted arrangement lies below the value that is needed (-22.8553).
- Every one of its 17 minima leads back to the submitted design or to slightly worse ones (1.18554e-10 to 1.1856e-10 after exact polishing, submitted 1.18548e-10).
- So a better design would need a kind of arrangement that is not on the lists. The loops on both GPUs look for it until about 18:00-20:00 UTC: GPU 0 kinds whose closings are cheap, with random deformations; GPU 1 kinds with rings (does any minimum with rings lie below -22.8553 at all?).
- If a minimum below -22.8553 of another arrangement turns up: closings (code/semi_close.py), exact finishing, registration, complete refresh of the report (40 min), replay (20 min). Latest time for this: 23:30 UTC.
- Otherwise: final refresh, last reading of the report, final commit, MPS off.
- 18:55 UTC: hop loops ended (17:51). GPU 0: brute-force random scan (runs/ss_skel9), deep descents of what passes about once an hour. GPU 1: staged evolution in the tighter landscape with all 1,541 known minima on the tabu list (runs/semi_e, code/semi_loop2.sh) until about 23:00 UTC. The final refresh of the report follows then (quick version 1 min, or the complete one of 40 min if the design has changed).

## Checklist
- [x] E1: JAX functions that replicate check.py, validated on >= 20 random admissible designs, gradients vs finite differences (engine v1 03:07; v2/v3: analysis/validation_v2_v3.json)
- [x] E2: batched LM / augmented-Lagrangian optimiser, throughput measured (log.md)
- [x] Global search running on both GPUs, resumable, logs / best-so-far / checkpoints every minute
- [x] M1: check.py-valid Q < 2.659043e-9, status.json
- [x] E3: polishing engine (exact constraints)
- [x] M2: Q <= 4.85281e-10
- [x] Island campaigns (camp_a, camp_c, camp_d, camp_e): distribution of end points per topology class
- [x] Intensification around the best families (int_*, ban_*), jump moves between funnels, assembly from the coil library, tabu run
- [x] Length ladders: no new funnel; other limits: only the spacing limit matters for the search; a fifth coil does not pay (each coil needs at least 2.72 m)
- [x] Ghost landscape, staged search, pattern founders, polisher 2
- [x] Multi-turn giants and surgery founders (stage_a, stage_c): new second-best type, F -22.57
- [x] Arrangements as separate basins (evo11, enumeration of crossings), completeness estimate
- [x] Class-complete ghost search (stage_f, stage_g: 126 rare combinations; none competitive at the coarse level)
- [x] Set that can be pulled apart: best Q = 1.651582e-9, bar not reached, goal dropped (docs/unlinked.md)
- [x] Scan of all combinations of coil types (scan_a), development of the best unsearched ones (stage_g)
- [x] Corrected exact polisher (polish7), successive halving of long descents over all classes (race_a: leading family converged)
- [x] Class-balanced long descents (race_b: best of eight classes 1.188, 1.328, 1.87, 2.12, 2.29, 4.7e-10)
- [x] Batched polisher (code/deep.py), validation (24 designs against check.py), descents of 3,350 designs of the leading classes (deep_d), basin hopping (hop_t, hop_b)
- [x] Survey with the coil-coil limit off, then closed slowly with all sides of the crossings (runs/gr_a: 11,083 starts, 193 ghost minima, 4,801 closings)
- [x] Repeat the validation of deep.py after the last change; validation of all new candidates (08:21)
- [x] Hopping between ghost minima and at the true limits, fresh random designs, reconnected coils, openings (gh_a, th_a-d, fo_a-c, rc_*): nothing new
- [x] Systematic scan of all 771 combinations of coil types (fo_d, 253,183 designs); leagues 1+1+1+0, 2+1+0+0, 2+0+0+0 (stage_p)
- [x] Patient closings of all ghost families (code/patient.py); other reference coils (code/reftest.py)
- [x] Complete ancestry of the best set, repeated from the first seed (code/chain.py)
- [x] Classes with coils in the opposite sense (stage_n, stage_q: admissible classes level off at -21.53)
- [x] Novelty search for ghost families that are not on the list (code/novelty2.sh, stage_r, stage_s: one new family in 1,152 descents, not competitive)
- [x] Closings from other relative positions of the small coils (code/twin_closings.py)
- [x] Internal review of the report; 17 findings corrected; direct validation of all engines against check.py (code/validate_direct.py); complete ancestry with donors (code/tree.py)
- [x] Semi-ghost landscape: converged designs, all archives, other reference coils
- [x] Systematic scan of two-giant-loop arrangements (runs/ss_skel, ss_skel2, ss_skel3, wide generator ss_skel7: 560,000 designs); list of minima of this kind nearly complete (code/recapture.py)
- [x] All 17 minima below the best known value closed with all crossing sides (272 closings, four ends polished exactly): nothing below the submitted design
- [x] Kinds with rings: closings too expensive (480 closings); linked small coils: lowest minimum 1.49e-10
- [x] Hop loops from known minima (code/hop_loop.sh): GPU 0 kinds with cheap closings, GPU 1 kinds with rings and the tighter landscape (468,000 changed copies; ended 17:51 UTC): no other arrangement below the value needed
- [x] Evolution in the tighter landscape with all known minima on the tabu list (runs/semi_e, runs/semi_f: 17 million iterations, 130,047 designs, nothing new); brute-force random scan (runs/ss_skel9, ss_skel10: 580,000 designs, nothing new)
- [x] Coils exchanged systematically between known minima (runs/sq_cross1, sq_cross2: 168,616 designs, nothing new)
- [x] Half known, half random designs (runs/sq_mix1, sq_mix2, sq_mix3; until 00:57 UTC on 2 Jan 1,615,851 designs, from 01:44 to 02:01 UTC 115,659 more; seven deep phases, one new minimum at 1.71e-10)
- [x] Second internal review of the report: 16 points corrected (log.md, 00:27 UTC)
- [x] Multi-start exact polishing of the best designs (four rounds done; repeat after each change of the leader)
- [x] Final re-validation of the reported design; margins table (code/refresh.sh, 2 Jan, 01:00-01:32 UTC: all checks passed; reproduce.sh and reproduce.sh chain give the submitted file again)
- [x] Deliverables: submission/, README.md, reproduce.sh, statement_draft.md, candidates.jsonl, compute accounting (final, 2 Jan, 01:36 UTC)
- [x] Last half hour: both half-random searches resumed from 01:44 to 02:01 UTC on 2 Jan (115,659 designs, two deep phases, nothing new); report rebuilt with the new counts
- [x] Last minutes: basin hopping at the true limits from my own best minima (runs/hop_d, 02:09-02:17 UTC, 3,174 changed copies): nothing better than the submitted design

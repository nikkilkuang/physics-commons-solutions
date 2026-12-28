# PC-8732 · Radiation that has crossed a surface outside the horizon as an exact tensor factor, and a 4 % bound on the Page curve of every given Schwarzschild hole from reflection at the potential barrier (partial result, under stated assumptions; one step of the lower bound open)

# Part I. Statements, status of each step, limits, related work and checks

This document belongs to a Physics Commons submission on PC-8732 (Hawking-radiation entropy at a finite radius with dynamical gravity).
- **Part I** was written for this submission.
- **Part II** copies, verbatim, the parts of the run's write-up on which the claimed results depend: the whole of the run's `short_proof.md`, and excerpts of its `solution.md` with the run's own section, theorem and equation numbers. Its head lists the 33 editorial edits (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to remove or correct) and every omitted range.

In Part I, "Step n" refers to `short_proof.md` (Part II.1), and "§", "Theorem", "Corollary", "Lemma" and A1–A4, R5, R7 refer to `solution.md` (Part II.2). Units G = ħ = c = k_B = 1. S₀ = 4πM₀² is the initial Bekenstein–Hawking entropy, r₀ = 2M₀, S_rad(u) is Hawking's semiclassical entropy of the radiation that reaches null infinity 𝓘⁺ before the retarded time u, S_BH(u) is the mean value of S_BH at u, and u_P is the Page time, where the two are equal. All statements are for S₀ → ∞, with errors o(S₀).

**Claim type: partial result.** The result is conditional on physical assumptions about the hole that are not derived from a theory of quantum gravity, and the entropy statement is approximate at leading order (within 4.1 % of the maximum of the Page curve). **The proofs were checked only by AI agents** (the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5); no human has read them.

## I.1 What is claimed

**Setting.** A Schwarzschild black hole forms from a pure state in asymptotically flat four-dimensional space and evaporates into empty space, radiating photons and gravitons. Gravity is dynamical everywhere; there is no bath and no rigid region. Σ is a surface outside the horizon, and u₀ is the retarded time at which its outgoing light cone reaches 𝓘⁺.

**Assumptions** (exact wording: Step "Assumptions", Part II.1, and A1–A3, R5, R7 in §§2, 7.4.2 and 7.4.4):
1. *Free fields at null infinity (A1).* The massless out-fields (and, where waves come in, the in-fields) at 𝓘^± obey the free commutation relations exactly, in the Weyl form, also at finite G; waves that come in much later than the radiation has gone out commute with it.
2. *Unitarity* and conservation of energy.
3. *Hawking's mean occupations.* The hole emits on average Γn quanta in a wave of frequency ω (n = 1/(e^{ω/T_H} − 1), Γ the greybody factor), up to relative errors o(1); waves with ℓ > ln²S₀ and ω < T_H ln^{3/2}S₀ pass unchanged.
4. *Smooth young horizon (R5).* Until u_P every emission interval is purified by a partner system inside the hole, with total error o(S₀).
5. *Classical reflection after the Page time (R7).* For in-packets a and out-packets f within r_h ln S₀ of each other, [f, a*] is a c-number equal to the reflection amplitude r′ of the Regge–Wheeler barrier, and [f, a] = 0. The reflection is assumed to be the same in every state of the old hole.
6. *No remnants.* Every state of the hole, in thermal surroundings with any fixed ratio 0 ≤ T/T_H < 1, evaporates to S_BH = o(S₀) within a fixed multiple of its evaporation time, leaving entropy o(S₀).

Nothing is assumed about scrambling, islands or replicas, and no quantum extremal surface is computed. Assumption 6 is strong: applied to every internal state, it is in effect the dimension bound of the central dogma (see (C) and §I.4). In `solution.md` Theorems 3 and 9 are stated under its A1–A3 (A2: the emitted energy, momentum and entropy are distributed as in Hawking's state; A3: the dimension bound); `short_proof.md` gives the chain of (B) and (C) under assumptions 1–6, where the dimension bound is not assumed but obtained from assumption 6 (Corollary 5(d)).

**(A) The subsystem (Theorem 1; Step 1).** Given assumption 1, a finite set of packets of the out-radiation before u₀, cut off smoothly at u₀, generates a type-I factor N(u₀): 𝓗 = F(u₀) ⊗ 𝓗_rest(u₀), with F(u₀) the Fock space of these modes and N(u₀) = B(F(u₀)) ⊗ 1. It contains all quanta before u₀ except those within a time ~r_h ln S₀ of the cut and very soft ones, and its vacuum entropy is negligible. N(u₀) is the algebra 𝒜_rad,u₀ of [ACMP, §3.2] (arXiv:2506.04311), see also [LPRS, Ra, GKPRRR], restricted to finitely many packets; new here are only its type-I form and its location outside Σ. The exact total Hamiltonian H is excluded by choice, as in [ACMP]; this is the truncation that [GKPRRR] call physically unnatural (with H the exterior contains everything, Theorem 1(d), §3.2).
- (a) *Exact factor, depending on Σ only through u₀:* **proved** from assumption 1 (Stone–von Neumann; the cutoff error in the commutators is ≤ 5√δ).
- (b) *N(u₀) belongs to the region D_out(Σ) outside Σ and commutes with everything inside Σ:* for quantum fields with any interaction on a fixed spacetime, **proved** from isotony and Einstein causality; in classical general relativity with massless matter, **argued**, conditional on the existence theorem for the characteristic problem of [HVZ, Theorem 2] (stated there for the vacuum equations; the extension to matter is assumed); in perturbative quantum gravity, **argued** order by order, given assumption 1 at each order and the locality of [BFR].
- So the subsystem needs no minimal distance of Σ, **by construction**: it is defined by where the radiation arrives at 𝓘⁺, and Σ enters only through u₀ (u₀ = t − R_* for a sphere of radius R around a hole at rest).

**(B) Its entropy for every given hole (Steps 2–5; Theorem 9 and Corollary 5(d)).** Under assumptions 1–6, for photons and gravitons,

  S(N(u)) = S_rad(u) + o(S₀) for u ≤ u_P, and for u > u_P

  S_BH(u) − min{κ[S_BH(u_P) − S_BH(u)], S_BH(u)} − o(S₀) ≤ S(N(u)) ≤ S_BH(u) + o(S₀),  κ = 0.04255.

Hence |S(N(u)) − min(S_rad, S_BH)| ≤ κS_BH(u_P)/(1 + κ) + o(S₀) = 0.0244 S₀ + o(S₀) at all times, 4.1 % of the maximum S_BH(u_P) = 0.5975 S₀ of the Page curve. The 0.0244 S₀ is what the proof leaves open, not a predicted violation of the island value.
- *Up to u_P* (Step 2): **proved**, from assumptions 3 and 4 (strong subadditivity and Araki–Lieb; this is Mathur's argument [M09], used only for the young hole).
- *Upper bound* (Step 3, Corollary 5(b), (d)): **proved**, from assumptions 1, 2 and 6 (and, of assumption 3, only that waves with large ℓ pass the hole) (subadditivity, the entropy of thermal radiation in one-dimensional channels, and the inequality 2(EE_V)^{1/2} − 2E_V ≤ y(1 − y/2M) for E_V ≤ M/8). This is close to Zurek's reversible evaporation [Zu] and to the three steps of Frolov and Page's proof of the generalized second law [FP].
- *Lower bound after u_P* (Step 4, Theorem 9): **argued**: the proof is written out, from assumptions 1–3 and 5, and has one identified gap, the stationarity step (§I.4, item 1). Its key point is that the part c of each incoming wave that the barrier lets through acts on the hole, whatever the interior is, so the hole's entropy falls per packet at most by S(fX) − S(X) with X ∋ c, and the Gaussian state maximizes this. Per quantum that comes out, S_BH falls by 5.92 and the deviation can grow by at most 0.252 (at most 1 for any barrier). The same relative-entropy sum appears in [FP] (as the entropy production of the generalized second law) and in [Pe, §2.4] (in the condition for the quantum extremal surface); its use as a lower bound on the fine-grained entropy of every given hole is, as far as the run and the deep review found, new.
- *κ = 0.04255* (photons alone 0.0441, gravitons alone 0.0288): **numerical** (floating-point quadrature over numerically integrated Regge–Wheeler greybody factors, two quadratures and a second grid; not an interval enclosure). The deep review recomputed κ, β and the Page-time values with its own greybody solver and found agreement to the printed digits.
- *Accuracy of assumption 5 where Γ is small.* κ = 0.04255 needs assumption 5 with errors small compared with Γ at every frequency used, because the errors are amplified by (1 − B*B)^{−1/2}. If assumption 5 is assumed only at frequencies with Γ ≥ 10⁻⁵ (the modes c are then not used elsewhere), the run's computation gives κ = 0.0438 (`barrier_infinity.py`) and the bound becomes about 0.025 S₀ (4.2 % of the maximum).
- *Finite holes:* for packets of finite length the run finds κ = 0.0432 for a period of 163 r_h from the fields at null infinity alone (`barrier_infinity.py`), and κ = 0.0427 for 60 r_h if the linear wave equation holds near the hole (`barrier_period.py`); for a solar-mass hole r_h ln S₀ is 177 r_h. **Numerical**; not part of the asymptotic claim.

**(C) The state count (Step 3, last paragraph; Corollary 5(d)).** Under assumption 6, the states with one hole of mass M at a given position and velocity, in which nothing falls in later, span at most e^{S_BH(M)+o(S₀)} dimensions. **Proved**, given assumption 6 for every internal state (apply the upper bound of (B) to the maximally mixed state). This is a consequence of a no-remnant assumption that is in effect the dimension bound itself; it is not a derivation of the central dogma from weaker input.

**(D) Spheres at rest (Theorem 3).** The recoil of the radiation makes the hole wander: under A2 (the hole's emission statistics as in Hawking's state, §2), its rms displacement along one axis is 56.0 r₀√S₀ at the Page time and 185.2 r₀√S₀ at the end of the evaporation (photons and gravitons; **numerical**, from the exact greybody fluxes, with a Monte Carlo check). For everything outside a sphere at rest of radius R ≪ M₀³, under A1–A3 of §2 (A3 is the dimension bound of (C), which here follows from assumption 6), S(𝒜_Σ) ≤ p_in S_isl + o(S₀), where p_in is the probability that the hole is still inside (Theorem 3(i), **proved** in §5, with Lemma 3). So that exterior can have the island value only if R ≫ 56 r₀√S₀. The scale M₀² of the recoil is known [NVW1, NVW2, P13, Fl, Gh]; the coefficient from exact greybody factors and its consequence for spheres at rest are new but small.

## I.2 What is not claimed

The run's write-up has about 43 labelled results; only (A)–(D) above are claimed. Not claimed (most are omitted from Part II; some appear there as context):
- Theorem 4 and Theorem 10 (the number e^{S_BH} of hole states from reversibility, or from classical reflection in every internal state, R8), and the "shorter way" of Step 3, which rests on Theorem 10;
- Theorems 5, 5′, 5″, 6 and S6 and Corollaries 2, 4 and 6 (Page typicality and min-cut ("island-like") formulas in Haar-random and related models; one given dynamics with traps), and Corollary 7 with the sketch after it and the run's "note for whoever continues";
- the statements about devices and stored radiation (Theorem A, Corollaries A–C, the last sentences of Theorem 9 and of Step 1), and Corollary 5(a)–(c) as results of their own (warm surroundings); the inequality of Corollary 5(b) is used only as a step of (d);
- Theorem 2 as a result of its own (it is in Part II only because Theorem 3 uses it), Theorem 7 (the radius r_h S_BH^{1/3} for the literal central dogma inside Σ), Proposition 8 (soft gravitons), and the Supplement;
- any derivation of the island formula in the gravitational sense (no quantum extremal surface is computed or used) and any island-existence or collection-distance threshold;
- the run's phrase that the state count is "derived, not assumed": with assumption 6 it follows from an input of the same strength.

## I.3 Proof map

| # | Step | Where in Part II | Status | Deep review |
|---|---|---|---|---|
| 1 | N(u₀) is an exact type-I factor; one algebra per light cone | Step 1; Theorem 1(a), (c), §3.1 | proved from A1 | read; standard |
| 2 | N(u₀) ⊂ 𝔄(D_out(Σ)) | Step 1 "Finite radius"; Theorem 1(b) | QFT on a fixed spacetime: proved; classical GR: argued, given [HVZ]; perturbative QG: argued | read |
| 3 | The mass left behind commutes with N(u₀); H is excluded | Step 1 "The Gauss law"; §3.2 (Lemma 1, "Labels") | proved from A1 | read |
| 4 | S(N(u)) = S_rad(u) + o(S₀) for u ≤ u_P | Step 2; R5 and Theorem 5′(b) with its proof, §7.4.2 | proved from assumptions 3, 4 | re-derived |
| 5 | S(N(u)) ≤ S_BH(u) + o(S₀) | Step 3; Corollary 5(b), (d) with proof, §7.4.3 | proved from assumptions 1, 2, 6 (and the large-ℓ part of 3) | re-derived, including the large-burst inequality |
| 6 | After u_P, S(N(u)) falls at most (1 + κ) times as fast as S_BH | Step 4; R7, Theorem 9 with proof, §7.4.4 | argued: one gap (§I.4, item 1) | re-derived each sub-step; found the gap |
| 7 | κ = 0.04255 and 0.0244 S₀ | §7.4.4 "Numbers"; `verify/code/barrier_bound.py` | numerical | recomputed with its own code |
| 8 | Combination: the deviation is largest when κ[S_BH(u_P) − S_BH(u)] = S_BH(u) | Step 5 | proved (arithmetic) | checked |
| 9 | State count e^{S_BH(M)+o(S₀)} as an upper bound | Step 3, last paragraph; Corollary 5(d) | proved from assumption 6 | read |
| 10 | Recoil coefficients 56.0 and 185.2 r₀√S₀; S(𝒜_Σ) ≤ p_in S_isl | Step 6; §5 (Lemma 3, Theorem 3), Appendix A; `recoil.py`, `mc_recoil.py` | numerical; Theorem 3(i) proved from A1–A3 | re-derived the kinematics, recomputed the coefficients |

## I.4 Limits and known gaps

1. **The stationarity step of Theorem 9 (a gap).** Step 4 ("One packet", and "The largest value" in the proof of Theorem 9) averages the bound over the packets of a slot and then uses that in this mean state ⟨f_i*f_j⟩ depends only on the difference of the times, so that assumption 3 fixes it. Averaging over the packets of one fixed lattice gives only lattice-periodic (cyclostationary) second moments, and these are not fixed by the mean occupation at each frequency. So this step is not proved as written. The deep review proposes a repair (average the bound over all offsets of the packet lattice: the left side telescopes for every offset, and concavity then gives a continuously stationary mean state) and expects κ to be unchanged. This repair has not been written out or checked, and it is not part of this submission.
2. **Accuracy of assumption 5.** "Relative errors o(1)" in [f, a*] is not enough where Γ ≪ 1, because the errors are amplified by (1 − B*B)^{−1/2}; the run notes that the law must then hold "much better than to 10⁻³" (§7.4.4, "A hole of finite size"). The constant κ = 0.04255 needs errors small compared with Γ; with assumption 5 only where Γ ≥ 10⁻⁵ the bound is about 0.025 S₀ (§I.1 (B)).
3. **Assumption 6 carries the upper bound and the state count.** No remnants for every internal state, in every colder bath, is in effect the dimension bound of the central dogma. Assumption 5 assumes that the reflection does not depend on the state of the old hole. These are physical assumptions, not derived from a theory of quantum gravity. Without assumption 5 the factor 1 + κ becomes β = 1.4847 and the deviation can reach 0.195 S₀ (table "What is used where" at the end of Part II.1).
4. **The 4 % is a slack.** The bound of Step 4 is reached by a hole whose waves from the direction of the horizon are thermal and uncorrelated with the rest of the hole (§7.4.4, "What is left for scrambling"). So a better constant needs an assumption about the interior.
5. **What "outside Σ" means.** N(u₀) is defined by data at 𝓘⁺. That it belongs to the region outside Σ is proved for quantum fields on a fixed spacetime and only argued in classical general relativity with matter and order by order in perturbative quantum gravity. A device at Σ that collects the radiation is not modelled in the claim (the run's Theorem A and Corollary B on stores are omitted and not claimed). The exact Hamiltonian is excluded by choice.
6. **Scope.** Leading order in S₀, with errors o(S₀) that are not quantified; Schwarzschild, photons and gravitons (other massless fields change κ; not claimed); empty surroundings; packets above an infrared frequency with ln(1/ω_IR t_ev) = o(S₀²) (very soft gravitons, the run's §9, are not treated here).
7. **Numerics.** The constants are floating-point quadratures of physical quantities quoted to 3–4 digits; they are not rigorous enclosures. Their pass criteria in `verify/check.py` are one unit in the last quoted digit, far above round-off.

## I.5 Prior and related work, and other Commons submissions

**The problem and its sources.** The problem is posed in [AHMST] (arXiv:2006.06872) and restated in [MM] (arXiv:2010.06602). The progress source [ACMP] (arXiv:2506.04311) defines, in §3.2, the algebra 𝒜_rad,u₀ of the radiation (matter fields and news) at null infinity before a retarded time (of its matter part 𝒜_QFT,u₀ it says: "Because gravity is free in the IR, this algebra is well defined (and indeed is isomorphic to the free field algebra) even at finite G"), states that its entropy, computed with a replica trick, follows a Page curve through islands, and notes that adding the exact H makes it independent of the cut. N(u₀) is this algebra cut to finitely many packets; the algebra is not claimed as new. [LPRS] (arXiv:2002.02448), [Ra] (arXiv:2110.05470) and [CPST] (arXiv:2609.01706) discuss the same algebra; [CPST] show that the commutant of the algebra of a cut contains the radiation that has already escaped. [GKPRRR] (arXiv:2602.06543, §4) object that "at finite r … we do not know of any way to discard the constrained components" of the metric, and also write that "Page's argument applies" to the algebra at 𝓘⁺. The answer here to the finite-r objection is Theorem 1(b): N(u₀) consists of smeared data that arrive at 𝓘⁺ before u₀, and by causality these belong to the region outside Σ (proved for quantum fields on a fixed spacetime; for gravity, where the objection applies, only argued, §I.1 (A)(b)).

**Theorem 9 and its ingredients.** The four waves and the relative-entropy sum D are those of Frolov and Page's proof of the generalized second law [FP] (gr-qc/9302017); the same sum enters Penington's condition for the quantum extremal surface [Pe, §2.4] (arXiv:1905.08255); [HKLT2] (arXiv:2111.02248) split the waves in the same way into transmitted, reflected and interior parts in replica and random-unitary calculations; [AMMRR] (arXiv:1908.09669) bound the change of the entropy per emitted quantum in a qubit model without a barrier. Classical reflection after the Page time follows from Postulate 2 of black-hole complementarity as quoted in [AMPS] (arXiv:1207.3123), together with Hawking's mean occupations. Step 2 is Mathur's argument [M09] (arXiv:0909.1038). Step 3 is close to Zurek's reversible evaporation [Zu] (Phys. Rev. Lett. 49 (1982) 1683, abstract only) and uses Landauer's principle [RW] (arXiv:1306.4352). The Page-time values agree with Page [P13] (arXiv:1301.4995).

**Distances.** Island-existence thresholds for a cutoff surface (for example Matsuo, arXiv:2011.08814, which the run read) are a different kind of result; no threshold of this kind is claimed here. The only distance condition claimed is the recoil condition for spheres at rest, (D).

**Crossed-product exterior algebras.** Chandrasekaran–Penington–Witten (arXiv:2209.10454) show that the algebra of observables in the exterior of a Schwarzschild–AdS hole, dressed to its mass, is of type II, with entropy equal to the generalized entropy. Kudler-Flam–Leutheusser–Satishchandran (arXiv:2309.15897; abstract read for this submission) treat linear fields on spacetimes with a Killing horizon, including asymptotically flat Kerr, where the dressed algebra is a type II∞ factor on the horizon times type I∞ at past null infinity, again with entropy equal to the generalized entropy. These concern the whole exterior of a stationary hole and its generalized entropy; N(u₀) is a type-I factor of the out-radiation of an evaporating hole, and (B) concerns its fine-grained entropy along the Page curve. There is no overlap in the claims.

**Commons submissions.** A search on 2026-12-28 (`gh issue list --state all --search "PC-8732 in:title"`) finds one other submission on this problem:
- **#7629** (open, labelled not-accepted on 2026-12-27): a perturbative clock-dressed crossed-product algebra for the exterior wedge of a quasi-stationary hole, and island-existence thresholds in 2D dilaton gravity and in the 4D s-wave short-distance regime. The maintainers' note found both thresholds in Matsuo (arXiv:2011.08814, eqs. (B.17), (4.2)) and the full-wedge entropy in CPW (arXiv:2209.10454) and KFLS (arXiv:2309.15897), and wrote: "A new submission could be listed if it constructs the algebra of the radiation actually collected beyond a finite radius, or derives rather than assumes an island formula or a sufficient collection distance that goes beyond these results." Relative to #7629, this submission (i) gives an exact type-I factor for the radiation that has crossed Σ, defined at 𝓘⁺ and located outside Σ by causality (proved for fields on a fixed spacetime, argued in classical and perturbative gravity); (ii) derives, under assumptions 1–6 and without quantum extremal surfaces, the island value of its entropy up to 0.0244 S₀ for every given hole, rather than assuming an island formula, with one step of the lower bound open (§I.4, item 1); (iii) claims no threshold. It uses nothing from #7629. Whether an algebra defined by arrival at 𝓘⁺ counts as "the radiation actually collected beyond a finite radius" is for the reviewers to judge; §I.4, item 5 states what is and is not shown.
- Related accepted submissions on other problems, with no overlap: **#8014** (PC-11332, angular energy-flux correlator of Hawking radiation; it also uses greybody factors) and **#692** (PC-5, diary loss and recovery in the RST model).

**Newer work.** An arXiv and INSPIRE search on 2026-12-28 for work since the task's literature date (2026-12-14) found no overlapping result. The closest recent papers are arXiv:2612.11891 (v1 of 7 December 2026, just before that date; a Page-transition-like entropic quantity for inclusions of von Neumann algebras) and 2612.29234 (a Page curve in a random Gaussian model), both read as abstracts only. The run's own novelty searches (arXiv, INSPIRE; last on 2026-12-27) and two INSPIRE full-text queries of the deep review found no earlier bound of the kind of Theorem 9; such searches are not exhaustive.

## I.6 How this was checked

- **The run** (Claude Opus 5.6, 24 h, alone) wrote and ran 83 Python scripts and launched 25 subagents of the same model as reviewers ("independent" or "separate" checks in its texts mean these subagents; they are not independent of the author). The bound of Theorem 9 and `short_proof.md` were written in the last three hours of the run (from about 17:33Z, when `barrier_bound.py` was first written, with edits until the end); their subagent reviews are in the run's folder, not in these materials. Its `verify_numbers.py` compares 930 numbers in its texts with stored results; this is a consistency check, not a correctness check.
- **A deep review** (Claude Opus 5.5, fresh context) read `short_proof.md` in full and the critical sections of `solution.md`; re-derived Steps 1–5 and the sub-steps of Theorem 9 (the CCR of c, the rank-one covariance, the matrix form of c, the Gaussian maximization, the identity for D, a squeezed-state test); recomputed α, β, the Page-time values, κ, the per-quantum values and the recoil coefficients with its own Regge–Wheeler solver; re-ran the run's complete `run_all.sh` on a clean copy (all scripts finished, 930 comparisons, 0 failed; the critical-path logs byte-identical); and checked the citations on the critical path. It found no arithmetic error, invented number or rule violation on the critical path, and it named the stationarity gap and the accuracy issue of assumption 5 (§I.4).
- **This package.** `verify/run.sh` re-runs the seven scripts behind the claimed numbers (`verify/code/`, unchanged copies of the run's files) from an empty copy, in about 3 minutes on 6 cores, and `verify/check.py` compares every number quoted in Part I, the README and the issue with the recomputed results. It was run in a pinned Python 3.12.16 environment and in a fresh virtual environment from `verify/requirements.txt`; in both, every log was byte-identical to the run's stored log and all checks passed (`check_output.txt`). Part II was checked by script against the run's files.
- **The audit** (Claude Opus 5.5, fresh context, after the packaging) re-derived the algebra of Steps 2–5 and of Section 5 (the large-burst inequality, the commutators and mean values of c, the rank-one covariance, the identity and bound for D, the combination in Step 5, the recoil variance 𝒦(μ) and p_in) and recomputed κ, β, the per-quantum values, a, s, d_E, d_P and the recoil coefficients with its own Regge–Wheeler solver, in agreement with every quoted digit; it re-ran `verify/` from empty copies in both environments and checked Part II against the run's files by its own script.
- **No human has read the proofs.** They were checked only by AI agents: the run's own same-model subagents, the deep review and an audit by Claude Opus 5.5.

**Where a referee should start.** Step 4 of Part II.1 (Theorem 9), with the stationarity step (§I.4, item 1) and the accuracy of assumption 5 (item 2); then Step 3 (the upper bound from assumption 6); then Theorem 1(b) in §3.1.

## I.7 Sources

Opened by the run unless marked; "abstract only" where only the abstract was read.
- Problem sources: arXiv:2006.06872 [AHMST]; arXiv:2506.04311 [ACMP], §§3.2–3.3; arXiv:2010.06602 [MM] (= JHEP 04 (2021) 272).
- Critical path: arXiv:2602.06543 [GKPRRR]; 2002.02448 [LPRS]; 2110.05470 [Ra]; 2609.01706 [CPST]; 2006.13757 [HVZ]; 1306.1058 [BFR]; 1207.3123 [AMPS]; gr-qc/9302017 [FP]; 1905.08255 [Pe], §2.4 (also opened by the deep review); 0909.1038 [M09]; 1306.4352 [RW]; 1301.4995 [P13]; hep-th/9502074 [KVV]; 1507.07775 [Wi]; Phys. Rev. Lett. 49 (1982) 1683 [Zu] (abstract only); recoil: 1207.6626, 1210.6348 [NVW1, NVW2], 2102.13629 [Fl], 2612.18332 [Gh].
- Related work: arXiv:2111.02248 [HKLT2]; 1908.09669 [AMMRR]; 2011.08814 (Matsuo); 2209.10454 (CPW); 2309.15897 (KFLS; abstract only, opened for this submission); 2612.11891 and 2612.29234 (abstracts only, opened for this submission).
- The other works cited in Part II are listed, verbatim, in its reference list; each was opened by the run (its log or its session record shows it), some as abstracts only, as marked there.
- Physics Commons #7629, #8014, #692.

---

# Part II. The run's text on the critical path (verbatim excerpts)

This part copies text written by the run (Claude Opus 5.6), byte for byte, except for the editorial edits listed below. All numbering is the run's: "step n" in II.1, and the sections, theorems, lemmas, equations, assumptions (A1–A4, R5, R7) and reference keys of `solution.md` in II.2. In II.1, numbers in square brackets such as [3.1] or [7.4.4] are sections of `solution.md`.

**What is included.**
- **II.1:** the whole of the run's `short_proof.md` (138 lines). Its title calls the proof "complete"; that is the run's word. Step 4 has one gap, the stationarity step (Part I, §I.4, item 1).
- **II.2:** from the run's `solution.md` (1201 lines): Section 2 (assumptions A1–A4); Sections 3.1 and 3.2 (Theorem 1, Lemmas 1 and 2); Section 4 (Theorem 2, used by Theorem 3); Section 5 up to Theorem 3 with its proof (Lemma 3); the introduction of Section 7.4; from Section 7.4.2 the assumption R5, Theorem 5′(b) and its proof; Section 7.4.3 with Corollary 5 and its proof, without four paragraphs at its end; Section 7.4.4 (R7 and its accuracy, Theorem 9 with its proof, the numbers, a hole of finite size, and the paragraphs "What is left for scrambling", "An upper bound without warm surroundings", "Tests" and "Known and new"), without the paragraphs listed in the omission markers; parts of Section 11 (limitations); Appendix A (flux coefficients); and the reference list, cut to the entries cited in these excerpts.
- Each included piece starts with a marker *[solution.md lines a–b]*, and each omitted range is replaced by one marker *[Omitted from this document: …]* that gives its lines and contents. Included and omitted ranges together cover each file once, in order.

**Editorial edits (33).** Where an included sentence refers to omitted material, the tag " [not included]" (or a variant such as "[only part of 7.4.2 included]" or "[Corollary 6 not included]") was added after the reference; there are 31 such tags. Two passages were changed because the deep review asked for it:
- in II.1, in "What is used where, and what is not covered", "The island formula with its minimum over all islands, for parts of the radiation, is proved in [7.3], for random unitaries." now reads "A min-cut (‘island-like’) formula, with its minimum over unions of time intervals, for parts of the radiation, is proved in [7.3] [not included], for random unitaries." (Theorem 6 of the run is a min-cut formula in a Haar-random model, not the gravitational island formula);
- in II.2, Section 7.4.4, in the paragraph "About the horizon of the old hole …" (after "The picture near the hole"), the sentence "It may even be a firewall behind the stretched horizon, if the hole still reflects weak waves like a classical one and emits Hawking's mean numbers of quanta." was deleted (nothing in the package derives a firewall).

Nothing else was changed. A script checked that, apart from these 33 edits, every included piece and every kept reference line is identical to the run's files, and that the included and omitted ranges cover the files.

**How to read Part II.**
- Only the results (A)–(D) of Part I, §I.1, are claimed. Other statements that appear here as context, such as Corollary 5(a)–(c), Theorem 2 as a result of its own, the devices and stores, and the sentences that say what the omitted Theorems 4, 5, 5′, 5″ and 10 derive, are the run's and are not claimed (Part I, §I.2).
- "Independent" or "separate" checks or code in the run's texts were done by subagents of the same model as the run.
- Where the run's text says that the location of N(u) outside Σ is "shown" at every order of perturbation theory, or states the classical part of Theorem 1(b) as a theorem, Part I labels these steps argued (§I.1 (A)(b)).
- Of the scripts named here, `barrier_bound.py`, `barrier_period.py` and `barrier_infinity.py` are in `verify/code/`, with `greybody.py`, `fluxes.py`, `recoil.py` and `mc_recoil.py`, which compute the greybody factors, the flux coefficients of Appendix A and the recoil of Section 5. `verify/run.sh` reproduces the numbers that Part I quotes; other numbers in Part II (for example of lattice tests) are the run's and are not re-run here.
- Terms such as "traps" and R4 are defined in omitted text (Section 7.4.2); they are not needed for the claims.

## II.1 The run's `short_proof.md` (the whole file)

*[short_proof.md lines 1–138]*

# A short complete proof: the radiation outside a surface at finite radius, and its entropy for every given hole

This file contains one chain of proof from the assumptions to a result, so that it can be checked without the rest. It is a part of `solution.md`, where the same steps stand with more general statements, the literature and the tests (the section is given in brackets). Units G = ħ = c = k_B = 1.

**Setting.** A black hole forms from a pure state with the mass M₀ and evaporates in empty space, with dynamical gravity everywhere. r_h = 2M, T_H = 1/(8πM), S_BH = 4πM², and S₀ is S_BH at the beginning. u is the retarded time at which the outgoing radiation reaches null infinity. S_rad(u) is the entropy that Hawking's calculation gives for the radiation before u, and S_BH(u) is the mean value of S_BH at the time u. They are equal at the Page time u_P. The island formula gives S_isl = min(S_rad, S_BH). With photons and gravitons S_rad = 1.4847 (S₀ − S_BH), so S_BH(u_P) = 0.5975 S₀. All statements are meant for S₀ → ∞, with errors o(S₀). "Hole" means everything that has not reached null infinity before u. This includes the waves that fall in later. In empty space they are in the vacuum state.

**Assumptions.**
1. The massless fields at future and past null infinity are free fields, also at finite G: their commutators are numbers. Waves that come in much later than the radiation has gone out commute with it (causality).
2. The evolution is unitary, and energy is conserved.
3. The hole emits on average the numbers of quanta that Hawking found, up to relative errors o(1): Γn in a wave with the frequency ω, where n = 1/(e^{ω/T_H} − 1), and Γ is the greybody factor of the potential barrier. Waves with an angular momentum ℓ > ln² S₀ and a frequency ω < T_H ln^{3/2} S₀ pass the hole unchanged.
4. *Until the Page time* the horizon is smooth: at the end of every interval k of the length r_h ln² S₀ the hole contains a system F̃_k that purifies the radiation F_k of this interval, as in Hawking's calculation. That is, S(F_k) ≥ s_k − ε_k and S(F_kF̃_k) ≤ ε_k, where s_k is Hawking's value and Σε_k = o(S₀).
5. *After the Page time* the hole reflects weak waves from outside like a classical hole. That is, for a wave a with the frequency ω that comes in from past null infinity, and the outgoing wave f of this frequency, the commutator [f, a*] is a number, namely the reflection amplitude r′ of the linear wave equation, up to relative errors o(1), with |r′|² = 1 − Γ, and [f, a] = 0. For packets of finite length the same is assumed for all pairs in which f goes out less than r_h ln S₀ later than a comes in, or earlier. (Only frequencies up to T_H ln² S₀ are needed, because more energetic quanta practically do not occur in the radiation. A wave that has been absorbed can come back from the immediate neighbourhood of the horizon only after such a time. The gravitational force between the waves changes the commutators within such a time only by ~S₀^{−1/2}, by an estimate in [7.4.4].) Apart from 2, 3 and 6 nothing else is assumed about the old hole. (About the neighbourhood of its horizon 5 says only that absorbed waves do not come back within a time r_h ln S₀, and about its interior only that the reflection does not depend on it.)
6. There are no remnants: a hole, whatever its spin and the state of its interior, evaporates in thermal surroundings with any fixed ratio 0 ≤ T/T_H < 1 until S_BH is o(S₀), within a fixed multiple of the evaporation time in empty space. What is left then has an entropy o(S₀).

Nothing is assumed about scrambling, or about islands and replicas. (The bound on the number of states of the hole follows from 6, see step 3.) Assumptions 1, 3 and 5 are statements about waves that come in from infinity and go out to infinity. 2 and 6 concern the evolution as a whole, and 6 all internal states of the hole. Only 4 concerns a horizon, that of the young hole. It is used only to show that the radiation has Hawking's entropy at the Page time, which is again a statement about waves that go out to infinity. Assumption 5 is a statement about mean values: it holds if in every state with this old hole, also when other weak waves come in, a weak classical wave from outside is reflected on average with the same amplitude, and if this amplitude is the classical one up to o(1) [6] [not included]. It is also fulfilled if the field operators outside the stretched horizon (a Planck length above the horizon) obey the linear wave equation and the usual commutation relations at equal times. (Then a wave that leaves the stretched horizon commutes with every wave a that has not yet arrived there.)

> **Result.** Let Σ be a surface outside the horizon whose outgoing light cone reaches null infinity at u.
> (a) *Subsystem.* The radiation that has crossed Σ and reaches null infinity before u can be described by finitely many packets. They contain all its quanta except those of the last time ~r_h ln S₀ and very long waves. The entropy of both is negligible (for very soft gravitons down to the frequency limit given at the end). Their algebra N(u) is an exact tensor factor of the Hilbert space. It depends on Σ only through u, and it belongs to the region outside Σ. (In quantum gravity this last point is shown only at every order of perturbation theory.) So for this subsystem there is no minimal distance of Σ.
> (b) *Entropy.* For every given hole that satisfies the assumptions, S(N(u)) = S_rad(u) + o(S₀) until the Page time. After it
>
> S_BH(u) − min{κ[S_BH(u_P) − S_BH(u)], S_BH(u)} − o(S₀) ≤ S(N(u)) ≤ S_BH(u) + o(S₀),  κ = 0.04255.
>
> So S(N(u)) is the value of the island formula at all times up to at most 0.0244 S₀, which is 4.1 % of the maximum of the Page curve.
> (c) *Central dogma.* Take all states with one hole of the mass M, at a given position and with a given velocity, in which nothing falls in later and only the quanta that are just leaving the hole are near it. The space of these states has at most the dimension e^{S_BH(M)+o(S₀)}.

The 0.0244 S₀ is what the proof leaves open, not a predicted violation of the island formula.

## Step 1. The subsystem [3.1]

By assumption 1 the fields at future null infinity, smeared with real functions of u and the angles, obey exactly the commutation relations of free fields. Take m packets of positive frequency that lie almost completely before u, and multiply them with a smooth function that vanishes at u and later. The 2m smeared fields still obey the commutation relations of m oscillators up to a small error, and the commutators are numbers. So the commutator form on them is not degenerate, and by the theorem of Stone and von Neumann the Hilbert space is exactly a tensor product

𝓗 = F(u) ⊗ R(u),

where F(u) is the Fock space of these m modes, N(u) is the algebra of all operators on it, and R(u) is the hole in the sense above. The packets can be chosen so that they contain all quanta before u except those within a time ~r_h ln S₀ of the cut and very long waves, and so that the vacuum has practically no entropy on F(u). The state of the whole is pure, so S(N(u)) = S(R(u)).

*The Gauss law* does not spoil this product. The total energy generates the time translation of the radiation before u, and so does the energy of this radiation. So the difference of the two, the mass of the hole, commutes with N(u) and is an operator of R(u). (The exact definition is in [3.2]. Classically this is the Bondi mass at the time u. In the quantum theory the Bondi mass at a sharp cut is not an operator.) Only if one adds the total energy itself to N(u), the algebra is no longer a tensor factor [2, 3.2].

*Later times.* For u′ > u keep the packets of u and add further ones. This gives F(u′) = F(u) ⊗ F, where F contains the radiation between u and u′. So R(u) = F ⊗ R(u′): the hole gives off F.

*Finite radius.* A field at null infinity before u is a limit of local fields along light cones before that of Σ, and these lie in the region that is determined by the data outside Σ. So it commutes with everything inside Σ. (Classically, the radiation before u is determined by the data outside Σ. For interacting quantum fields on a given spacetime the statement is a theorem. For quantum gravity it is shown only at every order of perturbation theory. Only the words "belongs to the region outside Σ" in (a) depend on it. (b) and (c) need causality only in the form of assumption 1.) For a sphere of radius r around a hole of mass M, u = t − r − 2M ln(r/2M − 1).

*Stored radiation.* If a device has stored a part of the radiation, let the unitary operator W open the store. The algebra of all radiation outside, stored or free, is W*N(u₀)W with a cut u₀ after that. It is a tensor factor for the same reason. If the device sends nothing back to the hole and keeps nothing, the entropy of this algebra is that of N(u₀) for the same hole without the device.

## Step 2. Until the Page time S(N(u)) = S_rad(u) [7.4.2] [only part of 7.4.2 included]

Let N_k be the radiation up to the end of the interval k. N_{k−1}, F_k and F̃_k are different systems, i.e. commuting tensor factors. Strong subadditivity and then the Araki–Lieb inequality give

S(N_{k−1}F_k) ≥ S(N_{k−1}) + S(F̃_k) − S(F_kF̃_k) ≥ S(N_{k−1}) + S(F_k) − 2S(F_kF̃_k) ≥ S(N_{k−1}) + s_k − 3ε_k.

So S(N(u)) ≥ S_rad(u) − o(S₀). It is not larger than S_rad(u) + o(S₀), because independent thermal modes have the largest entropy for given mean numbers of quanta. (This is Mathur's argument, used only for the young hole.) In particular S(R(u_P)) = S_rad(u_P) = S_BH(u_P) up to o(S₀).

## Step 3. The hole never has more entropy than S_BH [7.4.3, Corollary 5(d)]

Let the hole have the mass M and the entropy S at the time u. What is done outside later does not change S. So one may choose another future: fresh thermal radiation of photons and gravitons falls in, with the temperature T = (1−ε)T_H, where T follows the mass of the hole and ε is fixed. "Fresh" means that it is not correlated with the hole. It fills the waves with ℓ ≤ ln² S₀.

By the definition above, the waves that fall in later are a part of the hole. In the real history they are in the vacuum state and carry no entropy. In this step we call them V, give them another state, and write R for the hole without them. Divide the time into about S₀/ln⁸ S₀ intervals. In one interval R and the waves V that fall in during it evolve unitarily into the later hole R′ and what comes out, F. So

S(R) + S(V) = S(RV) = S(R′F) ≤ S(R′) + S(F).

V and F fill the same waves, and each partial wave is a one-dimensional channel. So if E_V is the mean energy of V, S(V) = 2E_V/T. If F has the energy E, its entropy is at most 2(E E_V)^{1/2}/T, the value for thermal radiation with this energy in these channels. (Quanta with ω > T_H ln^{3/2} S₀ can also come out with a larger ℓ. Each of them has an entropy of at most O(ln S₀), because the number of possible waves is a power of S₀. But their energy lowers S_BH by much more. The inequality below remains true with an extra energy E_h that carries the entropy δE_h/T, for every δ < ½, if E_V ≪ M. E is known outside. A mixture of different values of E adds only O(ln S₀). The edges of the interval cost at most O(ln S₀) in each of the ~4 ln⁴ S₀ channels. For all intervals together this is o(S₀).) The hole loses the energy y = E − E_V, and S_BH falls by (y/T_H)(1 − y/2M). Now

2(E E_V)^{1/2} − 2E_V ≤ y(1 − y/2M)  for 0 ≤ E ≤ M + E_V, if E_V ≤ M/8,

because with s = (E/E_V)^{1/2} the right side minus the left side is E_V(s−1)²[1 − (s+1)²E_V/2M]. In one interval E_V is only a power of ln S₀ times T, far below M. So in every interval the entropy of the hole falls at most T_H/T = 1/(1−ε) times as fast as S_BH, whatever the hole emits. By assumption 6 both are o(S₀) at the end. Hence S ≤ S_BH(M)/(1−ε) + o(S₀) for every ε > 0, that is

S(N(u)) = S(R(u)) ≤ S_BH(u) + o(S₀).

(The surroundings must know the mass and the position of the hole. This information has a power of S₀ possible values. It changes the entropies in every interval by O(ln S₀), together by o(S₀). The fluctuations of the energy that falls in are negligible, too.)

*The number of states.* The argument holds for every state of the hole. Applied to the maximally mixed state of all states described in (c), it says that this space has at most the dimension e^{S_BH(M)+o(S₀)}. This is (c).

*A shorter way, with another assumption in the place of 6.* Let every internal state of a hole of any mass reflect weak waves like a classical hole (as in 5), practically without converting quanta into others, let the average over all internal states emit Hawking's mean number of quanta in one wave with ω ~ T_H, and let small holes decay completely. (A hole with one more or one fewer quantum that is just leaving it counts as a hole state.) For an outgoing packet f with the frequency ω let F = f − Σ_k r′_k a_k, with the incoming packets a_k and r′_k = [f, a_k*]. F commutes with all a_k and a_k*, so it acts on the hole alone. It lowers the energy of the hole by ω, and [F, F*] = 1 − Σ_k|r′_k|² = Γ. Let P_E project on the N(E) states of the hole with at most the energy E. Then

N(E) ν(E) = Tr P_E F*F = Tr F P_E F* = Tr P_{E−ω} F F* = N(E−ω) [ν(E−ω) + Γ],

where ν(E) is the mean number of quanta in f, averaged over these states. With Hawking's value ν = Γ/(e^{ω/T_H} − 1) one finds N(E)/N(E−ω) = e^{ω/T_H}. Adding up all steps from a very small mass gives N(M) = e^{S_BH(M)+o(S₀)}. So the hole has this number of states, and S(R(u)) ≤ S_BH(u) + o(S₀). (Packets of finite length and errors: [6, Theorem 10] [not included].)

## Step 4. After the Page time the entropy falls at most 1.0425 times as fast as S_BH [7.4.4, Theorem 9]

*What the hole absorbs.* A wave a with the frequency ω comes in from outside, in the vacuum state, and f is the outgoing wave of this frequency. By assumption 5 [f, a*] = r′. Let |t′|² = Γ = 1 − |r′|², and

c = (a − r′*f)/t′*.

Because [a, f*] = r′* and [a, f] = 0, one finds [c, f*] = [c, f] = 0 and [c, c*] = 1. So c is an oscillator that commutes with f. Its state is known: a gives zero, and by assumption 3 f has Γn quanta on average. So c has |r′/t′|²Γn = (1−Γ)n quanta, and |⟨c*f⟩| = |r′/t′|Γn = (Γ(1−Γ))^{1/2}n.

*c belongs to the later hole.* Now take packets of finite length. Let a_k run over the packets that come in during a period shorter than r_h ln S₀, and f_j over *all* packets that go out before the end of this period, also those from before it. (Waves of low frequency are reflected far outside, so a reflected packet can go out before the period.) The numbers [f_j, a_k*] form a matrix B, and c = (1 − B*B)^{−1/2}(a − B*f), where B* is the adjoint matrix. By construction these c commute with all f_j. So when a packet has gone out, every c of the period, earlier or later, commutes with everything that has gone out until then. So it acts only on the hole, whatever the hole is made of. (Where Γ < 10⁻⁵, one can do without c. This changes the κ below only to 0.0438.)

*The picture near the hole.* A wave b = (f − r′a)/t with n quanta comes from the direction of the horizon, where |t|² = Γ. The potential barrier around the hole splits it: f goes out, and c is thrown back and falls towards the hole. The proof does not use this picture.

*One packet.* Now take packets that are a few r_h long and contain all frequencies that matter, in the order in which they go out. Let R be the hole before the packet f has gone out, and R′ afterwards. By step 1, R = f ⊗ R′. Let X consist of the packets of the same partial wave that go out after f, and of the packets c of this partial wave from before, together with and after f, all within a period that is long compared with r_h and shorter than r_h ln S₀. X is a part of R′. So by strong subadditivity

S(R) − S(R′) = S(fR′) − S(R′) ≤ S(fX) − S(X).

The right side is a concave function of the state (this is again strong subadditivity). So its mean over many packets of the same kind is at most its value for the mean state of these packets. In this mean state ⟨f_i*f_j⟩ depends only on the difference of the times, so assumption 3 fixes it. The mean values with c then follow, as above.

*The right side is largest for the Gaussian state τ with these mean values.* ln τ is a quadratic form in the packets, so S(τ) − S(ρ) = D(ρ‖τ) for every state ρ with the same mean values. The same is true for X alone, and the relative entropy of a part is not larger. So S(fX) − S(X) is not larger in ρ than in τ. For a long period it is the entropy of all f and c together minus that of all c, counted for one packet. In the stationary state τ both are integrals over the entropies of the single frequencies. At one frequency f and c have these mean values if they arise from a thermal wave b with n quanta and the vacuum a, by the unitary action of the barrier. So their entropy is g(n), with g(n) = (n+1) ln(n+1) − n ln n, and that of c is g((1−Γ)n). In one partial wave the entropy of the hole therefore falls per unit of time at most by

∫ dω/2π [g(n) − g((1−Γ)n)].

(The true numbers [f_j, a_k*] are put into B, so the c commute exactly with all f. The errors o(1) in assumptions 3 and 5 change only the mean values. The right side depends continuously on these, so the sum over all packets changes only by o(S₀).)

*Comparison.* S_BH falls by the energy that goes out, divided by T_H. This is ∫ dω/2π Γnω/T_H per unit of time, and ω/T_H = ln(1 + 1/n). The difference of the integrands,

D = g(n) − g((1−Γ)n) − Γn ln(1 + 1/n),

is the relative entropy of a thermal wave with (1−Γ)n quanta to one with n quanta. It is not negative, and from ln(1+y) ≤ y one finds D ≤ Γn[1 + (1−Γ) ln(1−Γ)/Γ]. So it is at most 1 for every quantum that comes out, whatever the barrier looks like. With the greybody factors of photons and gravitons it is 0.252 for every quantum on average, while S_BH falls by 5.92 (`code/barrier_bound.py`). The ratio is κ = 0.04255. (This is not only asymptotic. For a hole of one solar mass r_h ln S₀ is 177 r_h. If assumption 5 holds much better than to 10⁻³, a period of 163 r_h gives κ = 0.0432, `code/barrier_infinity.py`. If the linear wave equation holds also near the hole, a period of 60 r_h is enough for κ = 0.0427, `code/barrier_period.py`.) The sum over all packets after u_P is

S(R(u)) ≥ S(R(u_P)) − (1+κ)[S_BH(u_P) − S_BH(u)] − o(S₀) = S_BH(u) − κ[S_BH(u_P) − S_BH(u)] − o(S₀).

(The mass and the position of the hole, relative to which the packets are defined, can be read off from the earlier radiation. They are fixed anew only once in every slot of the length r_h ln^k S₀ with k ≥ 2. Each time this costs O(ln S₀), together o(S₀).)

## Step 5. The result

Until u_P (b) is step 2. After u_P the upper bound is step 3. For the lower bound combine step 4 with S(R(u)) ≥ 0. The deviation S_BH − S is at most the smaller one of κ[S_BH(u_P) − S_BH(u)] and S_BH(u). It is largest when both are equal, and then it is κS_BH(u_P)/(1+κ) = 0.0408 · 0.5975 S₀ = 0.0244 S₀. ∎

*A check on step 3.* Let u be later than the Page time. Apply step 4 to the time from u until the end, and use assumption 6 only for empty space (T = 0). This gives S(N(u)) ≤ 1.0425 S_BH(u) + o(S₀) directly. So without the thought experiment of step 3 the upper bound is only slightly weaker.

## Step 6. When the distance does matter [5, 8] [8 not included]

For the subsystem N(u) Σ enters only through u. A minimal distance appears only if something else is called the exterior.
- *Everything outside a sphere at rest.* The recoil of the radiation makes the hole wander, by 56 r₀√S₀ (rms along one axis) until the Page time and 185 r₀√S₀ until the end, where r₀ = 2M₀. If the hole has left the sphere, the exterior contains both the hole and the radiation, and it has no entropy. So the radius of the sphere has to be large compared with these distances.
- *A region that also contains "all states inside Σ".* That there are only e^{S_BH} of them is true for a radius much smaller than r_hS_BH^{1/3}. Farther out a gas inside Σ has more states.

## What is used where, and what is not covered

| Assumption | used in |
|---|---|
| 1 (free fields at null infinity) | step 1; steps 3 and 4 for the waves from outside |
| 2 (unitarity, energy) | all steps |
| 3 (Hawking's numbers of quanta) | step 1 (which packets are needed), step 2 (S_rad), step 4; in step 3 only that waves with large ℓ pass the hole |
| 4 (smooth horizon until the Page time) | only step 2 |
| 5 (the old hole reflects like a classical one) | only step 4. Without it the factor 1.0425 becomes 1.4847, and the deviation can reach 0.195 S₀ |
| 6 (no remnants) | only step 3 (and the check in step 5). The shorter way in step 3 uses 5 for all internal states and masses, 3 for the average over these states, and complete decay instead |

- *The remaining 4 %.* The bound of step 4 is reached if every wave that comes from the horizon is thermal and uncorrelated with the rest of the hole. So a better bound needs an assumption about the interior. With scrambling the deviation is o(S₀) [7.1, 7.4.2] [7.1 and this part of 7.4.2 not included]. In thermal surroundings of nearly the temperature of the hole it vanishes without such an assumption, for the entropy of everything outside [7.4.3].
- *Parts of the radiation.* A min-cut (‘island-like’) formula, with its minimum over unions of time intervals, for parts of the radiation, is proved in [7.3] [not included], for random unitaries.
- *Very soft gravitons.* The packets of step 1 have frequencies above a limit ω_IR with ln(1/ω_IRt_ev) = o(S₀²), where t_ev is the evaporation time. Still softer gravitons would carry a part of the information. Then one has to use fields that are dressed with them [9] [not included].
- *The assumptions* are not derived from a theory of quantum gravity. Assumption 5 excludes theories in which an old hole reflects weak waves differently, for example because the fields at distances ~r_h from it change at order one. Assumption 4 can be replaced by any other reason why the hole has the entropy S_BH at the Page time. (S(N(u)) ≥ S_rad(u) − o(S₀) at earlier times then follows from subadditivity.) For almost all pure initial states it is not needed when S_BH(u) < S₀/2, if 3 and 5 hold from the beginning on average over these states. The hole is then nearly in the same state as one that was maximally mixed at its formation, and the deviation is at most 0.0408 S₀ [7.4.4, Corollary 6] [Corollary 6 not included]. (A hole made by a collapse may be an exception.)

## II.2 Excerpts of `solution.md`

*[Omitted from this document: solution.md lines 1–147 (147 lines): the title, the summary and Section 1 "Result" (main result, outline, table of radii, status table, what is new, how it was checked); they state the run's whole claim, and Part I states what is claimed here.]*

*[solution.md lines 148–190]*

## 2. Setting and assumptions

𝓗 is the Hilbert space of the exact theory and Ψ ∈ 𝓗 the state. Nothing falls in after the hole has formed. 𝓘⁺ is future null infinity with retarded time u and direction Ω, in the rest frame of the initial hole. A *cut* is a cross-section u = u₀ of 𝓘⁺.

**A1 (free out-fields).** The radiation fields on 𝓘⁺ are taken as field strengths: the news for gravitons, ∂_uA_A for photons, ∂_u(rφ) for a scalar. They are smeared with smooth real functions of u and Ω that have bounded support in u. For any finite-dimensional space of such functions the smeared fields act on 𝓗 and satisfy the free commutation relations exactly (in the Weyl form). Only functions with frequencies between ω_min = S₀^{−b}T_H, with a fixed b, and an upper limit ω_max ≫ T_H are needed, up to tails smaller than a high power of 1/S₀.

- *Reason.* Massless fields decay towards infinity, so only the part of the action that is quadratic in the fields matters there. [LPRS] use this argument for the commutators of the Bondi mass and find it valid "to all orders in effective field theory". [CPST] say the same of the full theory.
- *Both sides of the dispute about islands use it.* [ACMP, Section 3.2]: "Because gravity is free in the IR, this algebra is well defined (and indeed is isomorphic to the free field algebra) even at finite G". [GKPRRR]: "strictly at 𝓘⁺, where the algebra becomes free".
- *It is weaker than the existence of a unitary S-matrix.* If the out-states span 𝓗, A1 holds by construction. This is so in every infrared sector, because for finitely many modes there is only one irreducible representation.

**A2 (emission).** Hawking's state of the radiation is ρ_H = U(⊗_jρ_j)U*. Here ρ_j is the radiation that a hole of the current mass, at rest, emits in the j-th time interval (Unruh state). U shifts it to the place where the hole is at that time. This place depends on the momenta of the earlier quanta, which commute. Let κ̂ := −ln ρ_H for the radiation before a cut, between two cuts (at fixed u, or following the hole as in Section 4), or inside or outside a ball at one time (Section 5). A2 says that energy, momentum and κ̂ of the radiation are distributed in Ψ as in ρ_H. Used are only the following statements:
1. ⟨κ̂⟩ is the entropy of Hawking's radiation in the region considered, S_rad for all radiation before a cut, with a relative error o(1), and Var κ̂ = O(S₀);
2. the mass that is left at the time t is M(t) up to O(√ln S₀) Planck masses;
3. the displacement of the hole, −∫P/M dt with P(t) the momentum of the quanta emitted before t, is that of a random walk of ~S₀ small steps (its variance is computed in Section 5).

The probabilities of exceptions may be any fixed power of 1/S₀. A2 does not say that Ψ looks like ρ_H for other observables, and it is compatible with purification at late times.

**A3 (literal central dogma).** Consider the states that contain one hole with energy in a narrow window at M, with its centre in a given cell of size ~r_h, and besides it only quanta that N(u₀) leaves out: those that are just leaving the hole or cross the cut, and those with frequencies below the band. They occupy at most e^{S_BH(M)+o(S₀)} dimensions. After a cut, Ψ is a superposition of such states, with different masses and positions, up to a probability ≤ 1/S₀.

The other quanta have to be admitted, because a few of them are always present. They add only o(S₀) to the exponent: a power of ln S₀ for those near the cut, and for the soft ones the entropy found in Section 9 [not included].

**A4 (island value at null infinity).** The radiation before the cut u, i.e. the algebra N(u) of Section 3, has entropy S_isl(u) + o(S₀).

A2–A4 are statements about the hole, not about the surface, and they are not independent inputs. Theorem 4 [not included] derives the count in A3 from reversibility, Hawking's average probabilities and the absence of remnants (R1–R3), Theorem 10 [not included] from the reflection of weak waves in every internal state (R8), Hawking's mean number of quanta in one wave and the absence of remnants, and Corollary 5(d) from nearly reversible evaporation. If the hole also scrambles its states, Theorem 5 [not included] derives A3 and A4 for almost every dynamics of the hole, and A2 as well if the errors in Hawking's probabilities are small enough. For one given dynamics Theorems 5″ and 5′ [not included] derive A4 from properties of a hole in equilibrium, for almost all initial states or for one given state. For every given hole in empty space that has Hawking's entropy at the Page time Theorem 9 derives it up to at most 0.0244 S₀, from the law of reflection for weak waves. In thermal surroundings of nearly the temperature of the hole Corollary 5 derives it, for everything outside, without this restriction. Apart from this, A4 is the island formula at null infinity, supported by the replica argument (Section 7.5 [not included]).

## 3. The exterior algebra

### 3.1 Theorem 1

**Construction.** A packet of positive frequency cannot vanish exactly beyond a cut. So I take packets that nearly do, and cut them off. Let 𝔥 be the space of packets f of positive frequency on 𝓘⁺ in the band [ω_min, ω_max], with angular momentum ℓ ≤ ℓ_max = S₀^{1/2+ε}. (A hole that is displaced by ~r₀√S₀ emits quanta with ℓ of order √S₀.) For each multipole the annihilation operator a(f) is the field smeared with the complex function F_f(u) = (2π)^{−1/2}∫dω ω^{−1/2}f(ω)e^{−iωu} (up to a constant that depends on the normalisation of the field). Let θ(u) be smooth, equal to 1 for u_a + τ ≤ u ≤ u₀ − τ, and 0 for u ≤ u_a and u ≥ u₀. Here u_a is the time at which the hole forms, and τ ~ 20 r_h. Let E(u₀) ⊂ 𝔥 be the spectral subspace on which

‖(1−θ)F_f‖² ≤ δ ‖f‖²,  where ‖F‖² = ∫dω |ω| |F̂(ω)|² (unitary Fourier transform, all frequencies, summed over multipoles),

with δ a high power of 1/S₀. (‖F_f‖ = ‖f‖, and for any F the field smeared with F creates from the vacuum a one-particle state of norm ≤ ‖F‖.)

> **Definition.** N(u₀) is the von Neumann algebra generated by the fields smeared with the real and imaginary parts of θF_f, f ∈ E(u₀). For a surface Σ outside the horizon, the *exterior radiation algebra* is N(u₀), where u₀ is the cut in which the outgoing light cone of Σ meets 𝓘⁺.

The dimension n of E(u₀) is finite and at most a power of S₀. E(u₀) contains all packets of the band that fit between the edges: a packet of frequency ω fits if its distance from both edges exceeds τ and 1/ω by a factor O(ln S₀). For several cuts, the algebras of the intervals between them are constructed in the same way and joined. They commute exactly, because field strengths at different u commute.

Up to the treatment of the edges this is the algebra of "dynamical operators" of [LPRS, Ra], which [ACMP] use and [GKPRRR] review. New is the form in which it is an exact tensor factor with finite entropy.

When the metric is dynamical, a surface has to be located by an invariant prescription. Here this is done from infinity: Σ is given by the cut u₀ and by its areal radius on the light cone that arrives there. Section 4 treats surfaces that are located relative to the hole.


*[Omitted from this document: solution.md lines 191–192 (2 lines): the figure fig_cone.png (a drawing of the construction).]*

*[solution.md lines 193–260]*

**Theorem 1.** Assume A1.
(a) *Exact splitting.* 𝓗 = F(u₀) ⊗ 𝓗_rest(u₀), where F(u₀) is the Fock space of n modes and N(u₀) = B(F(u₀)) ⊗ 1. N(u₀) contains only fields at u < u₀. If the state of the whole is pure, S(N) = S(N'). In the vacuum the entropy of N(u₀) is smaller than any given power of 1/S₀ (for a suitable δ), so there is no vacuum entropy to subtract and no cost for the cut. Every operator on 𝓗_rest(u₀) commutes with N(u₀) exactly. This includes the later radiation and the mass, spin and position of what is left after the cut.
(b) *Finite radius.* Take a spacetime with a smooth 𝓘⁺ between an early cut u_b < u_a and u₀. Let 𝒞 be the boundary of the past of the part u < u₀ of 𝓘⁺, let Σ be a spherical cross-section of 𝒞, and S a spacelike surface through Σ that reaches 𝓘⁺ at u_b or runs to spatial infinity. Let D_out and D_in be the domains of dependence of the parts of S outside and inside Σ.

 *Classical gravity.* Let the spacetime be a solution of the Einstein equations with massless matter. The radiation data at u_b < u < u₀ (the news, and ∂_u of r times the matter fields)
 1. do not change under gauge transformations that are trivial at infinity,
 2. are determined by the initial data on S *outside* Σ,
 3. have the free Poisson brackets,
 4. have zero bracket with the Bondi mass and momentum at u₀, and with every gauge-invariant functional of the data on S *inside* Σ.

 No expansion in G is used. (This is a classical statement. In the quantum theory the Bondi mass at a cut is not an operator [BCHW, CPST]; the operator M_rest of Section 3.2 takes its place.)

 *Quantum fields.* On a fixed spacetime, for example that of an evaporating hole up to u₀, let quantum fields with any interaction among them be given by von Neumann algebras 𝔄(O) of open regions O, with 𝔄(O₁) ⊂ 𝔄(O₂) for O₁ ⊂ O₂ and with Einstein causality. Let the out-fields be the limits, for r → ∞ at fixed u and Ω, of ∂_u of r times the local fields. Then N(u₀) belongs to 𝔄(D_out) and commutes with 𝔄(D_in).
(c) *One light cone, one algebra.* N(u₀) depends on Σ only through u₀. For a sphere of radius R around a hole at rest, u₀ = t − R_* with the tortoise coordinate R_* = R + 2M ln(R/2M − 1).
(d) *The Hamiltonian moves the cut.* e^{iHs}N(u₀)e^{−iHs} = N(u₀+s), if u_a is moved too. So N(u₀) and all functions of the exact H generate the out-fields of all times. If the hole evaporates completely into massless quanta, these are all operators on the space of such states with frequencies above ω_IR. (For ω_IR → 0 they are all operators that do not change the memory.)

*Proof.* (a) Let b(f) be the field smeared with θF_f. It differs from a(f) by a field smeared with a function of norm ≤ √δ‖f‖. So [b(f), b(g)*] = ⟨f,g⟩ and [b(f), b(g)] = 0 hold up to errors ≤ 5√δ‖f‖‖g‖. Hence the commutator form on the 2n real functions is not degenerate, and A1 with the Stone–von Neumann theorem gives the tensor product. In the vacuum ⟨b(f)*b(f)⟩ ≤ δ‖f‖². So the n modes together hold O(nδ) quanta, and their entropy is O(nδ ln(1/δ)). The two reductions of a pure state on a tensor product have the same entropy.

(b) *Classical gravity.* Item 1 is the definition of asymptotic data (the Bondi frame is fixed at early times). Item 2: a point in the past of {u < u₀} and to the future of S lies in D_out, because a causal curve that goes back from it stays in this past and hits S outside Σ. In D_out the Einstein equations have a unique solution up to gauge. For items 3 and 4 use that the symplectic form Ω(δ₁,δ₂) of two linearised solutions is the same on every Cauchy surface. The surface S, continued by the part u < u_b of 𝓘⁺, can be replaced by the part of S inside Σ, followed by 𝒞 from Σ outwards, followed by 𝓘⁺ at u < u₀. The last part contributes the free symplectic form

Ω_𝓘(γ₁,γ₂) = (1/8πG) ∫ du dΩ (γ₁·∂_uγ₂ − γ₂·∂_uγ₁),

where γ is the linearised shear [ACL, eq. (4); derived there for the whole of 𝓘⁺ in full general relativity], plus the usual terms for matter. Let A_f be the news smeared with a function f that vanishes for u ≤ u_b and near u₀. Let X_f be the linearised solution with zero data inside Σ and on 𝒞, and on 𝓘⁺ the change that Ω_𝓘 assigns to A_f. This is a characteristic problem, with data on 𝓘⁺ and on an outgoing light cone, for the region to the past of both. The data are compatible: coming from u₀ backwards, shear and mass aspect are integrated from their unchanged values at the cut. (The change of the shear is proportional to f. The mass aspect is changed at all earlier times, and this is right, because A_f does not commute with the total mass.) For the full vacuum equations, existence and uniqueness of a smooth solution along 𝓘⁺ is a theorem [HVZ, Theorem 2, after Friedrich and Kánnár; stated for 𝓘⁻ and an ingoing cone, with the remark that it holds in the same way for 𝓘⁺ and an outgoing one]. X_f is the derivative of a family of such solutions. It continues to S because it obeys linear hyperbolic equations on a given smooth region. (For matter fields coupled to gravity I assume the same.) Near 𝒞 it vanishes, because f vanishes near u₀. Then Ω(X_f, δ) = δA_f for every δ, so X_f generates A_f and {A_f, B} is the change of B under X_f. For B = A_g this is the free value. If B is a functional of the data inside Σ, or a charge at the cut, it is zero.

*Quantum fields.* A point (u,r,Ω) with u < u₀ lies in the past of {u < u₀}, and for large r also to the future of S. So it belongs to D_out. Smear the local field near these points with θF_f (and with a function of r that moves out). For every large r this is an operator of the region D_out. 𝔄(D_out) is closed under weak limits, so it contains the limit r → ∞. (The fields are unbounded; the limit is meant for the unitaries e^{iφ}.) D_out and D_in are spacelike to each other, so their algebras commute.

(c) follows from the definition, (d) from the action of time translations on 𝓘⁺. ∎

Parts of (b) are known. In Minkowski space, "there is no way of acquiring information on outgoing massless particles (radiation) created in the past of a light cone" from inside this light cone [BR]. Free fields in the bulk of an asymptotically flat spacetime are represented by fields on 𝓘⁺ [DMP]. For linearised gravity on Minkowski space and on Schwarzschild, [CPST] show that the commutant of the algebra of a cut contains the radiation before the cut. For free fields on Schwarzschild a(f) is the field on S smeared with the solution that equals f on 𝓘⁺ and vanishes on the future horizon [DRS]: an outgoing packet at r_* > t − u₀, as in Hawking's calculation.

**What Theorem 1 says about the finite radius.**

- *What is left out.* Of the exterior data on S, N(u₀) contains everything except (i) the charges (Section 3.2), (ii) packets that straddle the cut, with an entropy O(ln S₀), (iii) waves with frequencies below the band, among them the soft part of the shear (Section 9 [not included]), and (iv) ingoing waves that cross 𝒞 outside Σ, which here are in their vacuum apart from weak backscattering. The Supplement [not included] treats the algebra of all exterior fields at one instant.
- *Quantum gravity, order by order.* The definition of N(u₀) and part (a) need A1 only. For part (b) the argument for quantum fields can be repeated: [BFR] construct perturbative quantum gravity on a background, here that of an evaporating hole, with interacting fields whose commutators are local. So for every large r the metric perturbation near (u,r,Ω) commutes with all interacting observables of D_in. For r → ∞ one has to correct u for the delay ~2δm ln r of the light cones by a perturbation δm of the mass. This uses the metric at the same place, so the conclusion does not change. In the classical theory the limit then exists at every order in G, for systems that are stationary in the past [Bl, Section 2.1, theorem of Blanchet 1987]. In the quantum theory I take it from A1.
- *Beyond perturbation theory* a surface at finite radius has no meaning of its own, and its relation to the cut u₀ is its definition. For the entropy this leaves no gap, because a device at Σ need not work exactly (Section 3.3 [not included]). The mass fluctuates by δM ~ 0.3 Planck masses. This shifts u₀ by δM times a logarithm, and a shift by Δu changes the entropy only by sΔu/M (s from Section 5).

### 3.2 Charges and dressing

**Lemma 1 (labels).** Let Z be generated by K orthogonal projections that commute with an algebra N ≅ B(F) and sum to 1. Then 0 ≤ S(N ∨ Z) − S(N) ≤ ln K. If the projections lie in N and N_Z is the subalgebra of N that commutes with them, then 0 ≤ S(N_Z) − S(N) ≤ ln K.

*Proof.* With q_c the probabilities of the projections and χ the Holevo quantity, S(N ∨ Z) = S(N) + H(q) − χ and 0 ≤ χ ≤ H(q) ≤ ln K. The second statement is the entropy increase under a pinching with K blocks. ∎

**Labels.** The mass that is left after the cut is the operator M_rest on 𝓗_rest(u₀) with ⟨φ|M_rest|φ'⟩ = ⟨Ω⊗φ|H|Ω⊗φ'⟩, Ω the vacuum of F(u₀). It is positive and commutes with N(u₀). It is finite because only finitely many modes are split off; the Bondi mass at the cut would have infinite fluctuations. Spin and position (in the sense of Newton and Wigner) are defined on 𝓗_rest in the same way. Projections on cells of these operators commute exactly with N(u₀), however sharp the cells are.

- *How accurately may this mass be known?* With cells of width ΔE, K = M₀/ΔE. An accuracy that is a power of 1/S₀ costs O(ln S₀). S(N ∨ Z) and S(N) differ at order S₀ only if ΔE ≤ M₀e^{−cS₀} with some c > 0.
- *What does the Hamiltonian add?* The total energy H is not such a label. It does not commute with N(u₀), because it moves quanta across the cut: e^{iHs}N(u₀)e^{−iHs} = N(u₀+s). With the exact H one gets everything, however short the time s for which e^{iHs} is used. This is how "holography of information" is realised here [ACMP, Section 3.2]. What a limited use of H gives is the subject of Corollary C in Section 3.3 [not included].

**Lemma 2 (dressing).** Let 𝓗 = F ⊗ 𝓗_rest, N = B(F) ⊗ 1 and dim F ≤ D. Let W be a unitary of one of the forms

(i) W = ∫ W_λ ⊗ dE(λ), or (ii) W = ∫ dE(λ) ⊗ V_λ,

where E is the spectral measure of a self-adjoint operator (or of several commuting ones), acting on 𝓗_rest in case (i) and on F in case (ii). Divide the spectrum into K cells, let W_Z be W with λ replaced by a fixed value in each cell, and let τ = ‖(W − W_Z)*Ψ‖ ≤ 1/2. Then

|S(WNW*) − S(N)| ≤ ln K + τ ln(KD) + h(τ),  h(τ) = −τ ln τ − (1−τ)ln(1−τ).

*Proof.* S(WNW*, Ψ) = S(N, W*Ψ). Let Z be generated by the spectral projections of the cells, and put N^♯ = N ∨ Z in case (i), N^♯ = N_Z in case (ii). By Lemma 1, S(N^♯,Φ) − S(N,Φ) lies between 0 and ln K for Φ = Ψ and for Φ = W*Ψ. In case (i) W_Z belongs to N^♯, in case (ii) it commutes with N^♯. In both cases S(N^♯, W_Z*Ψ) = S(N^♯, Ψ). The states W*Ψ and W_Z*Ψ have trace distance ≤ τ, so their entropies on N^♯ differ by at most τ ln(KD) + h(τ) (Fannes, Audenaert). ∎

**Applications.** Dressed fields WNW* are what one gets if the packets are located relative to the hole instead of the asymptotic frame, or if their time is measured by another clock. In the table P_F, H_F, J_F and K_F are the momentum, energy, angular momentum and boost generators of the radiation (bilinear in the modes of F), and X, V = P/M and J are the position, velocity and spin of the hole.

| change of dressing | W | cells |
|---|---|---|
| relative to the position X of the hole | e^{−iX·P_F} | (ii), cells of P_F |
| time shifted by an amount that depends on the mass, e.g. t − R_*(M) | e^{−i g(M_rest)H_F} | (i) or (ii) |
| relative to a moving frame of the hole | e^{iV·K_F} | (i), cells of V |
| relative to a rotating frame of the hole | e^{−iα(J)·J_F} | see below |

All these charges have a range and a sensitivity that are powers of S₀, and ln D is a power of S₀. (F is cut off at a large occupation number per packet; the neglected probability is smaller than any power of S₀.) So one can choose τ ln D → 0 with ln K = O(ln S₀): **every such dressing gives the same entropy up to O(ln S₀)**. In the first line the position of the hole need not be resolved at all. In the last line the components of J do not commute. There one adds to N the whole algebra that they generate. Its dimension is a power of S₀, and W belongs to the enlarged algebra, so by the Araki–Lieb inequality the entropies differ again by O(ln S₀). That gravity connects the exterior with the interior only through such charges is, for classical observables and to every order in G, the content of Theorem S3 of the Supplement [not included].


*[Omitted from this document: solution.md lines 261–314 (54 lines): Section 3.3, stored radiation (Theorem A, Corollaries A-C).]*

*[solution.md lines 315–390]*

## 4. Theorem 2: surfaces that follow the hole

A quantum that leaves the hole at time t_e in direction Ω arrives at u = t_e − Ω·X, where X is the position of the hole at t_e. So the light cone of a sphere centred on the hole meets 𝓘⁺ in the cut u₀ − Ω·X, which depends on the operator X. Let u₁ be a later cut, and X the position of the hole on 𝓗_rest(u₁). The radiation outside a surface that follows the hole is the algebra

N_c = W(N(u₀) ⊗ 1)W*,  W = e^{−iX·P_F},

where P_F is the momentum of the radiation before u₁, bilinear in the modes of F(u₁), and N(u₀) ⊗ 1 ⊂ B(F(u₁)). (W stands for the product of the three components.)

**Theorem 2.** Assume A1 and A2. Let s/M be the entropy flux of Hawking radiation (Section 5).
(a) For two cuts u < u': |S(N(u)) − S(N(u'))| ≤ (s/M)(u' − u)(1 + o(1)) + O(ln S₀) for u' − u ≪ t_ev.
(b) |S(N_c) − S(N(u₀))| ≤ O(√(S₀ ln S₀)).

*Proof.* (a) F(u') = F(u) ⊗ F', where F' holds the packets between the cuts. By subadditivity and the Araki–Lieb inequality the entropies differ by at most S(F') ≤ ⟨κ̂⟩_{F'}, the entropy of Hawking's radiation emitted in this time. (The O(ln S₀) is the entropy of the position of the hole.)
(b) By A2 the displacement X is distributed like a sum of ~S₀ small independent kicks, with a one-axis deviation σ = O(M₀²) (Section 5). So |X| ≤ ξ := σ√(8 ln S₀) up to a probability S₀⁻³. Put u₁ = u₀ + 2ξ. Then S(N_c, Ψ) = S(N(u₀), W*Ψ). Lemma 2(ii), once for each component of P_F, gives |S(N(u₁), W*Ψ) − S(N(u₁), Ψ)| = O(ln S₀), because |X| and |P_F| are bounded by powers of S₀. In both states Ψ and W*Ψ the packets between u₀ and u₁ hold only quanta that were emitted within a time ≤ 4ξ. By A2 their entropy is O(ξs/M) = O(√(S₀ ln S₀)). So S(N(u₁)) and S(N(u₀)) differ by no more than this in both states. ∎

**Corollary 1.** If A4 holds at a retarded time u₀, it holds with an error O(√(S₀ ln S₀)) + o(S₀) for the exterior radiation of every surface outside the horizon whose light cone reaches 𝓘⁺ within |Δu| = O(M₀²√(ln S₀)) of u₀, however large or small the surface is. The same is true if it fails.

So "at a few Schwarzschild radii" and "at infinity" are the same question. The only effect of the radius is the retarded time t − R_*. It can be ignored for R ≪ ct_ev.

## 5. Theorem 3: surfaces at rest

Now let Σ be a sphere of radius R at rest around the original position of the hole. The radiation algebra N(t − R) is defined as before, and Theorem 2 applies to it. But "everything outside Σ" can contain more, namely the hole.

**Kinematics.** A quantum emitted isotropically in the rest frame carries the extra momentum ωv in the asymptotic frame, so mass loss alone does not change v. Hence dv = −dξ/M and dx = v dt, where dξ has variance (d_P/M³)dt per axis and dM/dt = −a/M². With μ = M/M₀,

σ(t)² ≡ Var x_i = (d_P M₀⁴/9a³) 𝒦(μ),  𝒦(μ) = ∫_μ¹ z⁻³(z³−μ³)² dz = (1−μ⁴)/4 − 2μ³(1−μ) + μ⁶(μ⁻²−1)/2,

and σ → M₀²(d_P/36a³)^{1/2} at the end. The displacement becomes Gaussian. For a sphere centred at the origin the hole is inside with probability

p_in(R,t) = erf(q/√2) − √(2/π) q e^{−q²/2},  q = R/σ(t).

**The algebra of everything outside Σ.** Let u₊ = t + R. All radiation that has been emitted before the time t and is not yet out of the ball arrives between t − R and t + R. Write F(u₊) = F_out ⊗ F_ball, where F_ball holds the packets that are inside Σ at time t. (Quanta from a displaced hole can be outside the ball although they arrive after t − R. They belong to F_out.) On 𝓗_rest(u₊) acts the position X of the hole at time t. (It is obtained from the position at the cut by going back with the velocity P/M; the recoil in the time R is negligible.) Let Π_α project on cells of X and of the mass, of size M₀^{3/2} and M₀^{1/2} in Planck units. (X and M_rest do not commute, [X, M_rest] = iP/M. But with |P|/M ~ 0.3/M₀ the projections on such cells commute up to errors O(M₀⁻³), which are negligible.) Then

> **𝒜_Σ is the direct sum over α of B(F_out) if the hole is inside Σ in cell α, and of B(F_out ⊗ Π_α𝓗_rest) if it is outside.** Its entropy is S(𝒜_Σ) = H(p) + Σ_α p_αS_α.

In a cell where the hole touches Σ either choice is allowed. Operators that move the hole from one cell to another are not in 𝒜_Σ. Between cells on the same side of Σ they change the entropy by at most ln K. Between "inside" and "outside" they do matter, but they carry the hole across Σ and are not observables of the exterior.

**Lemma 3 (branches).** Assume A1–A3. Let F(u₊) = F_out ⊗ F_ball as above and let Λ be a set of cells with probability p_Λ. Then

Σ_{α∈Λ} p_α S(F_out|α) ≤ p_Λ S_isl + E,  E = O(√(S₀ ln S₀)) + O(R/M₀) + o(S₀).

*Proof.* *Bound by S_BH.* By A3 there are projections Q_α ≤ Π_α with ln rank Q_α ≤ S_BH(M_α) + o(S₀) and Σ_α⟨Q_α⟩ ≥ 1 − 1/S₀. Add them to the labels. In the cell Q_α the state is pure on F_out ⊗ F_ball ⊗ Q_α𝓗_rest, so S(F_out|α) ≤ S(F_ball|α) + ln rank Q_α. The average of S(F_ball|α) is at most S(F_ball) ≤ 2Rs/M (1+o(1)), by concavity and A2. (The entropy of a thermal gas with the same energy, O((R/M)^{3/2}), would also do for R ~ M₀².) By A2 the mass has a variance O(1) in Planck units, so M_α ≤ M(t) + O(√ln S₀) up to probability 1/S₀, and S_BH(M_α) ≤ S_BH(M(t)) + O(√(S₀ ln S₀)). (S_BH varies by O(S₀^{3/4}) inside a cell, and a cell contains a power of S₀ cells of the size used in A3. Both are part of the o(S₀).)
*Bound by S_rad.* Σ_{α∈Λ}p_αS(F_out|α) ≤ p_ΛS(F_out|Λ) ≤ ⟨κ̂Π_Λ⟩ by concavity and positivity of the relative entropy. κ̂ acts on the radiation and Π_Λ on 𝓗_rest, so they commute. By A2 κ̂ has mean S_rad and variance O(S₀), and the Cauchy–Schwarz inequality gives ⟨κ̂Π_Λ⟩ ≤ p_ΛS_rad + O(√S₀). This also bounds the contribution of the exceptional cells by O(1). ∎

**Theorem 3.** Let Σ be a sphere at rest with R ≪ M₀³, and let p_in be the probability that the hole is inside Σ. At fixed t/t_ev ∈ (0,1):
(i) under A1–A3: S(𝒜_Σ) ≤ p_in S_isl(t) + O(E);
(ii) under A1–A4: S(𝒜_Σ) = p_in S_isl(t) + O(E).

*Proof.* If the hole is outside, the state in the cell is pure on F_out ⊗ F_ball ⊗ Π_α𝓗_rest, and S_α = S(F_ball|α). The weighted sum of these is ≤ S(F_ball) = O(R/M₀). If the hole is inside, S_α = S(F_out|α). The cells in which the hole touches Σ have a probability of the order of the cell size over σ, i.e. O(S₀^{−1/4}) → 0, and with either choice they contribute o(S₀) by Lemma 3. H(p) = O(ln S₀).
(i) is Lemma 3 for Λ = {hole inside}. (ii) By A4 and Lemma 1, Σ_αp_αS(F_out|α) = S_isl + O(E) over all cells. Lemma 3 for the complement of Λ gives at most (1 − p_in)S_isl + E. Subtract. ∎

Part (i) uses the central dogma but not the island formula.

**What this means for the formula.** [ACMP, Section 2.3] say of the uncertainty of the hole's "mass, location, and velocity" that "one can treat each different geometry separately and average over them at the end", and that it "does not change anything substantively". Theorem 3 does the average: S(𝒜_Σ) = Σ_αp_α min ext S_gen^{(α)}, with S_gen^{(α)} in the geometry of cell α. For the algebra N(u₀), or a surface that follows the hole, nothing changes (Theorem 2). For everything outside a surface at rest the entropy differs from S_isl at leading order, because with probability 1 − p_in the hole is not part of the inside system.

**Coefficients.** With dM/dt = −a/M², dS_rad/dt = s/M and Appendix A (Unruh state, exact greybody factors):

| field (states) | a | s | d_P |
|---|---|---|---|
| scalar (1) | 7.4387·10⁻⁵ | 3.4671·10⁻³ | 3.7385·10⁻⁶ |
| massless neutrino (2) | 8.1833·10⁻⁵ | 3.3711·10⁻³ | 5.3563·10⁻⁶ |
| photon (2) | 3.3639·10⁻⁵ | 1.2684·10⁻³ | 2.8023·10⁻⁶ |
| graviton (2) | 3.8367·10⁻⁶ | 1.3000·10⁻⁴ | 4.6369·10⁻⁷ |

For photons + gravitons (a hole too cold to emit massive particles), in units r₀√S₀:

| | Page time (0.5381 t_ev) | end of evaporation |
|---|---|---|
| σ | **56.0** | **185.2** |
| R for p_in = 50 % | 86 | 285 |
| R for p_in = 90 % | 140 | 463 |
| R for p_in = 99 % | **189** | **624** |
| R for p_in = 99.9 % | 226 | 747 |

For N similar species σ ∝ (d_P/a³)^{1/2} ∝ 1/N. One scalar gives 17.5 and 70.8. The effect is absent only if N ≳ 17.5 √S₀, or if symmetry holds the hole in place, as in spherically symmetric models.


*[Omitted from this document: solution.md lines 391–406 (16 lines): the end of Section 5: a table of p_in S_isl, its figure, and the paragraphs "Fixed R/r_0" and "Size".]*

*[Omitted from this document: solution.md lines 407–661 (255 lines): Section 6 (Theorems 4 and 10, the state count) and Sections 7-7.3 (Theorem 5, Corollary 2, Theorem 6: random-unitary models).]*

*[solution.md lines 662–671]*

### 7.4 Theorems 5″, 5′ and 9 and Corollary 5: one given dynamics, without random unitaries

Theorems 5 and 6 [not included] hold for almost every dynamics of an ensemble. Now let the dynamics be given. There are four results.
- *Almost all initial microstates* (7.4.1 [not included]): two entropies of a simpler hole decide, one in equilibrium. One short random circuit after the formation extends this to a given collapse.
- *One given hole in empty space, at leading order* (7.4.2) [only part of 7.4.2 included]: it is enough that its horizon is smooth while it is young, and that there are no large subspaces in which it does not thermalise.
- *One given hole in surroundings of nearly its own temperature* (7.4.3): if they are slightly colder, it is enough that its horizon is smooth until the Page time. Nothing has to be assumed about scrambling or traps. For a hole that has also grown slowly, in slightly warmer surroundings, not even a smooth horizon is needed.
- *One given hole in empty space, up to 0.024 S₀* (7.4.4): here, too, nothing has to be assumed about scrambling or traps, if the old hole reflects weak waves from outside like a classical hole and emits Hawking's mean numbers of quanta. The potential barrier around the hole then fixes the entropy up to a few per cent.

The last two results do not use the first two.


*[Omitted from this document: solution.md lines 672–717 (46 lines): Section 7.4.1 (Theorem 5'').]*

*[solution.md lines 718–719]*

#### 7.4.2 One given hole, and traps


*[Omitted from this document: solution.md lines 720–724 (5 lines): an example, the definition of traps, and assumption R4.]*

*[solution.md lines 725–727]*

- **R5 (a young hole has a smooth horizon).** Divide the time before the Page time u_P into intervals, with the radiation F_k and s_k = S_rad(u_k) − S_rad(u_{k−1}). The rest 𝓗_rest(u_k) contains a system F̃_k (the partners of F_k behind the horizon, and what the potential barrier reflects back into the hole) such that S(F_k) ≥ s_k − ε_k and S(F_kF̃_k) ≤ ε_k, with Σ_kε_k = o(S₀).

> **Theorem 5′.** Assume for a given hole A1–A3 and the count of states of Theorem 4 [not included]. Let Δ(u) = S_isl(u) − S(N(u)). (By Lemma 3, Δ(u) ≥ −o(S₀).) Let D₁ be the relative entropy of the hole at the Page time to σ_P. D₁ = Δ(u_P) + o(S₀).

*[Omitted from this document: solution.md lines 728–732 (5 lines): Theorem 5'(a).]*

*[solution.md lines 733–733]*

> (b) *Smooth horizon.* Under R5 the hole has Hawking's entropy until the Page time. So if all traps are exponentially small, the radiation has the island value at all times.

*[Omitted from this document: solution.md lines 734–750 (17 lines): Theorem 5'(c), (d), Lemma 6, and the proof of Theorem 5'(a).]*

*[solution.md lines 751–751]*

(b) Strong subadditivity gives S(F(u_k)) ≥ S(F(u_{k−1})) + S(F_k) − 2S(F_kF̃_k) ≥ S(F(u_{k−1})) + s_k − 3ε_k. The sum over k is Δ(u_P) ≤ 3Σ_kε_k + o(S₀) = o(S₀).

*[Omitted from this document: solution.md lines 752–774 (23 lines): the proofs of Theorem 5'(c), (d) and the rest of Section 7.4.2.]*

*[solution.md lines 775–814]*

#### 7.4.3 One given hole in surroundings of nearly its own temperature

Without any assumption about scrambling or traps the deviation from the island value is still limited, and suitable surroundings make it disappear. Radiation that falls in is called *fresh* if it is correlated neither with the hole nor with anything that the hole has emitted. *Warm surroundings* with the temperature T send fresh thermal radiation into the hole, photons and gravitons, in all partial waves that reach it. T (as seen from infinity) follows the mass of the hole, so that T/T_H has a fixed value. The source may be an ideal shell that moves with the hole and absorbs everything that comes out, or it may be farther away, if it can still follow the mass and the position of the hole. In both cases it needs a large supply of heat. In this section N(u) stands for *everything outside*: the radiation, free or stored, the source, and the systems that purify the radiation that falls in. It is defined as in Section 3.3 [not included]. At the time u a unitary operator V of the exterior sends off to infinity all this, including the radiation that is still on its way to the hole. The algebra is V*N(u₀)V with a cut u₀ after that, so it is an exact tensor factor, and the rest is the hole with the quanta near it. (Other than in Section 2, radiation falls in. The fields at past null infinity are taken to be free like the outgoing ones, and waves that come in much later than the radiation has gone out commute with it (causality). What is outside is assumed to act on the hole only in this way. The outgoing radiation alone has a different entropy.)

> **Corollary 5 (nearly reversible evaporation).** Let A1 and A3 hold for a given hole, whatever happens inside it. (By (d) the count of states in A3 can be replaced by the absence of remnants.) S_BH(u) is the mean value of S_BH(M) for the masses that the hole can have at the time u.
> (a) *The entropy production is the limit.* After the Page time let only fresh radiation fall in. Its state may be adjusted to the mass and the position of the hole, n ≪ S₀/ln S₀ times. (In (b) to (d) this is done so often that in one interval the hole moves by less than r_h, and the energy that falls in is much smaller than M, for example with n = S₀/ln⁸ S₀.) Let s_in be the entropy of all that falls in between u_P and u, and s_out the thermodynamic entropy of all that comes out: that of independent thermal modes with the same mean numbers of quanta, for given mass and position of the hole at the beginning of each interval. Then
>
> S_BH(u) − S(N(u)) ≤ Δ(u_P) + Σ(u) + o(S₀),  Σ(u) = s_out − s_in − [S_BH(u_P) − S_BH(u)].
>
> So after the Page time the deviation grows at most by the entropy that the evaporation produces. In empty space Σ(u) = (β−1)[S_BH(u_P) − S_BH(u)], by A2.
> (b) *Warm surroundings.* After the Page time let the hole be in warm surroundings with T < T_H. Then
>
> S_BH(u) − S(N(u)) ≤ Δ(u_P) + (T_H/T − 1)[S_BH(u_P) − S_BH(u)] + o(S₀),
>
> whatever the hole emits. Hence for T → T_H *every* hole that has Hawking's entropy at the Page time, for example because its horizon was smooth until then (R5), has the island value at all later times. Nothing has to be assumed about scrambling or traps.
> (c) *A reversible history.* Let a hole grow from a small one, with an entropy o(S₀), in warm surroundings with T = (1+ε)T_H, until S_BH = S₀, and then evaporate in warm surroundings with T = (1−ε)T_H. Then
>
> S_BH(u) − 2εS₀/(1−ε²) − o(S₀) ≤ S(N(u)) ≤ S_BH(u) + o(S₀)  at all times,
>
> and this is the island value up to O(εS₀). Here not even a smooth horizon is assumed. The reversible evolution, the count of states and the conservation of energy are enough.
> (d) *The number of states.* The count need not be assumed. Suppose that in warm surroundings with any fixed T/T_H < 1 a hole in any state evaporates until S_BH is o(S₀), within at most S₀^{1/4} times the evaporation time in empty space, and that what is left then has only an entropy o(S₀) (no remnants). Then in every state in which the hole has the mass M the rest 𝓗_rest has at most the entropy S_BH(M) + o(S₀), also in empty space. (Of Hawking's results only the temperature is used: T_H(M) separates the surroundings in which the hole shrinks from those in which it grows.) So a hole of the mass M has at most e^{S_BH(M)+o(S₀)} states. If small holes can grow to this mass in surroundings with any fixed T/T_H > 1, as in (c), it also has at least e^{S_BH(M)−o(S₀)}.

(The surface that separates the hole from the outside has to be much closer than r_hS_BH^{1/3}, so that the radiation inside it has only the entropy o(S₀).)

*Proof.* (a) Divide the time from u_P to u into the n intervals between the adjustments. In one interval the hole R and what falls in evolve unitarily into the hole R′ and what comes out. Let x be the mass and the position at the beginning, with a power of S₀ possible values and the probabilities p_x, and τ_x the state of what falls in. By subadditivity and concavity

S(R′) + S(out) ≥ S(R′ out) = S(R in) ≥ S(R) + Σ_xp_xS(τ_x) − O(ln S₀).

S(out) is at most its thermodynamic entropy, because independent thermal modes have the largest entropy for given mean numbers of quanta (here for given x, which costs another O(ln S₀)). The sum over the intervals is (a), since S(R) at u_P is S_BH(u_P) − Δ(u_P) + o(S₀).

(b) What falls in during an interval is thermal radiation in the partial waves that reach the hole. (Waves with ℓ > ln² S₀ and ω < T_H ln^{3/2} S₀ pass the hole unchanged.) Each partial wave is a one-dimensional channel. So if E_in is the mean energy of what falls in, its entropy is 2E_in/T. (The edges of an interval cost at most O(ln S₀) in every channel. There are about 4 ln⁴ S₀ channels and S₀/ln⁸ S₀ intervals, so all edges together cost o(S₀).) What comes out fills the same channels during the same time. (Quanta with ω > T_H ln^{3/2} S₀ can come out with every ℓ. Each of them has an entropy of at most O(ln S₀), because the number of possible waves is a power of S₀, but their energy lowers S_BH by much more. The inequality below remains true with an extra energy E_h that carries the entropy δE_h/T, for every δ < ½, if E_in ≪ M.) Let E be its energy. E is known outside at the end of the interval, and as a label it costs another O(ln S₀). For a given E the entropy of what comes out is at most 2(E E_in)^{1/2}/T, the value for thermal radiation with this energy in these channels. The hole loses the energy y = E − E_in, and S_BH falls by (y/T_H)(1 − y/2M). (The energy e that really falls in fluctuates, and it may be correlated with E. This changes the mean fall of S_BH by 8π Cov(E, e) − 4π Var(e) in each interval. By the Schwarz inequality and the conservation of energy this is in all intervals together at most S₀^{3/4} times a power of ln S₀.) Now

2(E E_in)^{1/2} − 2E_in ≤ y(1 − y/2M)  for all E between 0 and M + E_in, if E_in ≤ M/8,

because with s = (E/E_in)^{1/2} the right side minus the left side is E_in(s−1)²[1 − (s+1)²E_in/2M]. So in every interval the entropy of the hole falls at most by T_H/T times the fall of S_BH, up to O(ln⁵ S₀), whatever comes out, also if the hole gives off a finite part of its mass at once. (For small y this says that the relative entropy of what comes out to thermal radiation is not negative.) Hawking's rates are not used here, nor A2.

(c) The inequality in (b) holds also if the hole gains energy (y < 0). So while the hole grows, its entropy increases at least by T_H/T = 1/(1+ε) times the growth of S_BH, and later it falls at most by 1/(1−ε) times the fall of S_BH. It is never larger than S_BH, by A3 or by (d). In Hawking's calculation, too, the outside has at least the entropy s_in − s_out, so S_isl is S_BH(u) up to O(εS₀).

(d) The estimate in (b) holds for every state of the hole, also if it is entangled with something else. So during the whole evaporation the entropy of the hole falls at most by (T_H/T)S_BH(M) + o(S₀). At the end it is o(S₀). So at the beginning it was at most (T_H/T)S_BH(M) + o(S₀), for every fixed T < T_H. This entropy does not depend on the surroundings that are chosen later. (The limit on the time ensures that the hole moves by less than r_h in one interval: its velocity stays below about S₀^{−3/8}, because the ~S₀^{5/4} quanta that it exchanges have random directions.) For the number of states take the maximally mixed state of the hole. The last statement follows from (c), because a state with the entropy S needs at least e^S states. ∎


*[Omitted from this document: solution.md lines 815–820 (6 lines): the paragraphs "An exact form", "With a device" and "Numbers" of Section 7.4.3.]*

*[solution.md lines 821–822]*

*Known and new.* The three steps of the proof are those of Frolov and Page's proof of the generalized second law [FP]: subadditivity, the first law, and that S − E/T is largest for a thermal state. There the hole emits thermal radiation that is not correlated with what falls in, and what falls in is arbitrary. Here what falls in is thermal and fresh, and the hole is arbitrary. For one interval (b) is Landauer's principle for a system in contact with fresh thermal radiation [RW, ELB]. [Gl] relates this principle to Page curves of open systems, [CoL] to Hawking's radiation. That evaporation is reversible in surroundings of nearly the same temperature is known [Zu], and also that S_BH counts the ways in which a hole can have been made from single quanta [ZT]. According to [Ch, Section 3] Zurek also claimed that a hole can be brought into any of its states in a reversible way. [Ch] objects that a Schwarzschild hole in a closed box becomes unstable, because its specific heat is negative. This does not matter here, because the temperature of what falls in follows the hole. So (c) and (d) make this claim precise. In two-dimensional gravity the Page curves of a hole next to a bath of any temperature, also while it gains mass, have been computed with quantum extremal surfaces [CFHMR]. That for T → T_H every assumption about scrambling becomes unnecessary for a given hole, and for a reversible history also the smooth horizon, I did not find elsewhere.


*[Omitted from this document: solution.md lines 823–832 (10 lines): the rest of Section 7.4.3 (warm surroundings from the beginning, the meaning of (c), a figure, a model without a barrier).]*

*[solution.md lines 833–893]*

#### 7.4.4 One given hole in empty space: what the potential barrier fixes

In empty space the evaporation is far from reversible. But nine tenths of the entropy that it produces arise at one place, the potential barrier around the hole. A wave that comes from the direction of the horizon is split there. One part goes out, the other part is thrown back and falls onto the hole. The entropies of the two parts add up to more than the entropy of the wave, but the two together have no more entropy than the wave had. So the entropy that arises here is a correlation between the radiation and the hole. It is there for every hole, whatever happens inside.

- **R7 (an old hole reflects waves like a classical one).** Let a_k be packets that come in from past null infinity after the Page time, during a period shorter than r_h ln S₀, and f_j packets that reach future null infinity before the end of this period, however early. Then the commutators [f_j, a_k*] are numbers, and up to errors that are o(1) as a matrix they are the amplitudes with which the linear wave equation reflects a wave from outside at the hole. Also [f_j, a_k] = 0. (If f_j goes out long before a_k comes in, the amplitude is practically zero, by causality. For neighbouring packets it is not, because waves of low frequency are reflected far outside.) The outgoing waves have Hawking's mean numbers of quanta at every frequency, on average over the packets of the same kind (partial wave, polarisation) in a slot. R7 is needed only until S_BH(u) = S₀/ln S₀, because the entropy of what is left then is o(S₀). So ln S₀ can always stand for ln S_BH(u). It is also needed only for frequencies up to T_H ln² S₀, because more energetic quanta practically do not occur in the radiation. (For all frequencies the first part would be too strong: a quantum with about the Planck energy that falls in can shift the horizon so much within the time r_h ln S₀ that the commutators are no longer numbers.)

*What R7 says.* Both parts are statements about fields at null infinity, where these are exactly defined. (The incoming fields are free like the outgoing ones.) The first part says how the hole answers to a weak wave from outside. For a wave a with the frequency ω that comes in, and the outgoing wave f of this frequency, [f, a*] = r′ is the reflection amplitude of the potential barrier around the hole, and 1 − |r′|² = Γ is the greybody factor. This part, too, is a statement about mean values: it holds if in every state with this old hole, also when other weak waves come in, a weak classical wave is reflected on average with the same amplitude, and if this amplitude is the classical one up to o(1) (Kubo's formula, Section 6 [not included]). An echo would violate it. Let |t′|² = Γ, and

c = (a − r′*f)/t′*.

From [a, f*] = r′* one finds [c, f*] = 0 and [c, c*] = 1, and [c, f] = 0 because [a, f] = 0. So c is an oscillator that commutes with f. It is what the hole has absorbed of the wave a.

*c belongs to the hole.* For packets of finite length the amplitudes form a matrix B with the elements [f_j, a_k*], where f_j runs over all packets that go out before the end of the period, also those from before it. Then c = (1 − B*B)^{−1/2}(a − B*f), where B* is the adjoint matrix, commutes with all these f_j by construction. So when a packet has gone out, every c of the period, earlier or later, commutes with everything that has gone out until then. So it acts only on what is left. It belongs to the hole, whatever the hole is made of. (Where Γ is very small, one can do without c. For long periods κ is 0.0427, 0.0438 and 0.0495 without all c at frequencies with Γ < 10⁻⁶, 10⁻⁵ and 10⁻⁴.)

The wave a is in the vacuum state, so its annihilation operator gives zero. Hence the mean values of c follow from those of f. With n = 1/(e^{ω/T_H} − 1), f has Γn quanta on average, c has |r′/t′|²Γn = (1−Γ)n, and |⟨c*f⟩| = |r′/t′|Γn = (Γ(1−Γ))^{1/2}n.

*The picture near the hole.* Let the field operators outside the stretched horizon obey the linear wave equation and the usual commutation relations at equal times. A wave b comes from the direction of the horizon, and the barrier turns a and b into f = tb + r′a, which goes out, and c = rb + t′a, which falls towards the hole. If one eliminates b, one finds the c above. b has n quanta. So c is the part of the wave that the barrier throws back. It needs the time r_h ln S₀ to reach the stretched horizon, and only after that it could come back. So a wave b that leaves the stretched horizon commutes with every wave a that has not yet arrived there, and [f, a*] = r′. So R7 follows from Postulate 2 of black hole complementarity, "Outside the stretched horizon of a massive black hole, physics can be described to good approximation by a set of semi-classical field equations" [AMPS], together with Hawking's numbers. But R7 needs no field operators near the horizon, which are difficult to define if gravity is dynamical.

About the horizon of the old hole R7 says only that absorbed waves do not come back within a time r_h ln S₀, and about the interior only that the reflection does not depend on its state. It says nothing about partners of the quanta behind the horizon, or about correlations of the radiation with the earlier radiation. So the horizon of the old hole need not be smooth. R7 does not contain the result. Hawking's own state, whose entropy never turns over, satisfies R7, too. The turn-over comes from the count of states (A3). R7 limits how fast the entropy can fall afterwards.

*How accurate is R7?* A wave that falls in shifts the horizon a little, and this changes the waves that leave the hole later. From this [KVV, Section 4.1] derive the commutators of the fields at past and future null infinity,

φ_out(u) φ_in(v) = exp(−16πi f e^{(u−v)/4M} ∂_v∂_u) φ_in(v) φ_out(u),

where f is a function of the two directions with the average ½. (The reflection at the barrier is neglected there, and gravitons are exchanged in the eikonal approximation.) If both waves have the frequency T_H, the exponent is f e^{(u−v)/2r_h}/S_BH. So as long as u − v < r_h ln S₀, this effect violates R7 only by an amount of the order S₀^{−1/2}, up to powers of ln S₀ for the larger frequencies and the number of waves. It is of order one only after the time 2r_h ln S₀, the scrambling time. (For a hole of one solar mass and a period of 163 r_h the exponent is about 10⁻⁴².) During the period the hole loses only the fraction ~ln S₀/S₀ of its mass, and its spin is ~S₀^{1/2}, because the quanta go out in random directions. For ω ~ T_H this changes r′ and Γ by a relative amount ~S₀^{−1/2}, too. So the known effects of gravity do not endanger R7. What R7 excludes is an unknown structure outside the stretched horizon that throws waves back or changes them at order one. (These are estimates, not proofs.)

> **Theorem 9 (every given hole in empty space).** Assume A1–A3 and R7 for a given hole in empty space. At any time u after the Page time
>
> S_BH(u) − Δ(u_P) − κ[S_BH(u_P) − S_BH(u)] − o(S₀) ≤ S(N(u)) ≤ S_BH(u) + o(S₀),  κ = 0.04255.
>
> So the entropy of the hole falls at most 1.0425 times as fast as S_BH. Every hole whose horizon is smooth until the Page time (R5) has the island value at all times up to at most κS_BH(u_P)/(1+κ) = 0.0244 S₀, which is 4.1 % of the maximum of the Page curve. Nothing is assumed about scrambling or traps, and about the horizon of the old hole only that absorbed waves do not come back within a time r_h ln S₀. The same holds for the radiation that a device outside has stored, if it sends back at most S₀^{1−δ} quanta of ordinary energy, for some δ > 0.
> For a potential barrier of any form the deviation grows at most by 1 for every quantum that comes out.

*Proof.* *Labels.* Let x be the mass and the position of the hole at the beginning of a slot, as the earlier radiation shows them. It has at most a power of S₀ possible values, with the probabilities p_x. The state of the hole is the mixture of its states for given x. So at the beginning of the slot its entropy is at most Σ_xp_xS_x + O(ln S₀), and at the end at least Σ_xp_xS_x. The errors of all slots together are o(S₀). From now on x is given, and the packets are defined relative to this position.

*One packet.* Take packets that are only a few r_h long and contain all frequencies that matter. Order the outgoing packets of all partial waves by time. Let R_j be what is left when the first j have gone out. The evolution is reversible, so R_{j−1} turns into f_jR_j (Theorem 1), and S(R_{j−1}) − S(R_j) = S(f_jR_j) − S(R_j). Let X_j consist of the K packets of the same partial wave that go out after f_j, and of the packets c that are thrown back at the same times as f_j, these K packets, and the K packets before f_j. The whole period of 2K+1 packets is shorter than r_h ln S₀. Then X_j belongs to R_j, the f's by Theorem 1 and the c's because they commute with all radiation that has gone out until then. The difference can only become larger if one keeps only this part of R_j (strong subadditivity):

S(R_{j−1}) − S(R_j) ≤ S(f_jX_j) − S(X_j).

*The largest value.* Let τ be the Gaussian state of f_j and X_j with the mean values of R7. (In the average over the packets of a slot the mean values for two packets depend only on their distance in time. So they are fixed by the mean number of quanta at every frequency, and τ is stationary.) Its logarithm is a quadratic form in the operators. So for every state ρ with the same mean values S(τ) − S(ρ) is the relative entropy D(ρ‖τ). This is true for f_jX_j and for X_j alone, and for X_j alone D is not larger. So S(f_jX_j) − S(X_j) is largest for ρ = τ. For a long period this largest value is the entropy of all f and c together minus that of all c, counted for one packet (chain rule). In a stationary Gaussian state both are integrals over the entropies of the single frequencies. At one frequency f and c have arisen from one thermal wave with n quanta and the vacuum, by a unitary transformation. So with g(n) = (n+1) ln(n+1) − n ln n their entropy is g(n), and that of c is g((1−Γ)n). Hence in one partial wave the entropy of the hole falls per unit of time at most by

∫ dω/2π [g(n) − g((1−Γ)n)],

up to a relative error that vanishes for long periods.

(Only the mean values ⟨f_i*f_j⟩, ⟨c_i*c_j⟩ and ⟨c_i*f_j⟩ occur here, because ln τ contains no other products. The largest value is a concave function of them. So their averages over x and over the packets of one kind in a slot are sufficient. It is also continuous, so errors o(1) in the mean values change the sum only by o(S₀). The true numbers [f_j, a_k*] are put into B, so c commutes exactly with all f, and the errors o(1) in R7 change only the mean values. If the commutators were not numbers but operators close to them, one would have to assume that a unitary swap of the c's with auxiliary oscillators changes the state of all the radiation that has gone out only by o(1) in the trace norm. This is enough. For the whole is in a pure state, so S(f_jR_j) − S(R_j) = −S(f_j|f_1…f_{j−1}), and this conditional entropy is continuous, with a bound that does not depend on the number of the earlier packets [Wi]. After the swap the auxiliary oscillators are a part of what is left, and the proof goes on with them.)

*Comparison with S_BH.* In the meantime S_BH falls by ∫ dω/2π Γnω/T_H, and ω/T_H = ln(1 + 1/n). The difference of the integrands,

D = g(n) − g((1−Γ)n) − Γn ln(1 + 1/n),

is the relative entropy of a thermal wave with (1−Γ)n quanta to one with n quanta. κ is the ratio of the integrals of D and of Γnω/T_H, both summed over the partial waves of photons and gravitons. Since ln(1+y) ≤ y, D ≤ Γn[1 + (1−Γ) ln(1−Γ)/Γ] ≤ Γn.

*A device.* Now let R_j be the hole together with the waves that come in until a time Λ after f_j has gone out, with r_h ≪ Λ ≪ r_h ln S₀. The later waves are not counted, because a device may fill them. (Λ is needed because f_j contains a small part of waves that come in slightly later.) Let a_j be the packet that is added in this step. If the device has filled it, R_{j−1}a_j turns into f_jR_j, up to an entropy that is o(1) for each packet. By the Araki–Lieb inequality S(R_{j−1}) − S(R_j) ≤ S(a_j) + S(f_jR_j) − S(R_j). The packets of X_j that are later than f_j contain also waves a that come in after the time Λ. What the device does with these waves has no influence on f_jR_j. So for this one step they may be taken in the vacuum state and counted to R_j. This does not change S(f_jR_j) − S(R_j), and then X_j is a part of R_j. So S(R_{j−1}) − S(R_j) ≤ S(a_j) + S(f_jX_j) − S(X_j). On average over all packets a_j holds only O(S₀^{−δ}) quanta. So Σ_jS(a_j) = o(S₀), because g is concave. The mean values of f_j and X_j change by O(S₀^{−δ/2}), by the Schwarz inequality, even if a_j is correlated with the hole. So the result changes only by o(S₀), also if the device spreads its quanta over all packets.

The upper bound is A3 (or Corollary 5(d)). ∎

*Numbers.* The barrier lets through mainly quanta with energies far above T_H. For every quantum that comes out S_BH falls by 5.92, and the deviation grows at most by 0.252. The ratio is κ = 0.0425 (0.0441 for photons alone, 0.0288 for gravitons alone; `barrier_bound.py`). In the units of (a) of Corollary 5, where the evaporation produces the entropy 0.485 for every unit that S_BH loses, 91.2 % of this entropy are the correlation g(Γn) + g((1−Γ)n) − g(n) between what comes out and what the barrier throws back. The other 8.8 % are κ.

*A hole of finite size.* The result is not only asymptotic. With packets of 4 r_h that contain all frequencies up to 1.6/r_h, κ is 0.088, 0.047, 0.0430, 0.0427 and 0.0426 for periods of 20, 36, 52, 60 and 84 r_h (`barrier_period.py`). For one solar mass r_h ln S₀ is 177 r_h. During a period of 60 r_h nothing that happens at r < (1 + e^{−30})r_h can come back to the barrier, because a wave has to go there and return. For one solar mass this is a proper distance of 2 mm from the horizon. So for κ = 0.0427 the linear wave equation is needed only down to this distance, not down to the Planck length. (All reflected packets of the period are needed. With c_j alone κ would be 0.61 for such short packets.) If one uses only R7, i.e. the matrix B and the mean values ⟨f_i*f_j⟩ at null infinity, and only modes c with 1 − B*B > 10⁻⁶, a somewhat longer period is needed: κ is 0.0488, 0.0447, 0.0436, 0.0432 and 0.0427 for periods of 60, 91, 123, 163 and 322 r_h, and the limit is the same (`barrier_infinity.py`). (The last period is allowed only for much heavier holes than the known ones: r_h ln S₀ is 228 r_h for 10¹¹ solar masses.) The reflection law must then hold much better than to 10⁻³, because its errors are amplified by (1 − B*B)^{−1/2}. With 1 − B*B > 10⁻⁴ the values are 0.0503, 0.0459, 0.0447, 0.0446 and 0.0479. The correlation between f and c has to be right with some accuracy: if |⟨c*f⟩| is smaller than in R7 by the fraction 10⁻³ or 10⁻², κ is 0.0447 or 0.0594. The labels cost O(ln S₀) for every slot. A slot may last much longer than in Section 6 [not included], for example S₀^{1/4}r_h, because the hole moves in this time only by about S₀^{−1/4}r_h. So this cost is negligible.


*[Omitted from this document: solution.md lines 894–901 (8 lines): the paragraphs "Only the loss of mass" and "Other massless fields", and the figure fig_barrier.png.]*

*[solution.md lines 902–903]*

*What is left for scrambling.* The reflected waves are colder than the hole, and D is the entropy that is produced when they become thermal. If the hole mixes them with its other states before they are used again, as in Theorem 5 [not included], the deviation does not add up, and the entropy is S_BH. The bound is reached if every wave that comes from the direction of the horizon is thermal and uncorrelated with the rest of the hole, in particular with the waves that were thrown back before. A hole can do this until its entropy is used up. It is not enough to put the reflected waves away, because the waves from the direction of the horizon carry about 350 times the entropy that the hole loses, already in the lowest partial waves. But a unitary transformation inside the hole can turn K reflected packets into about K g((1−Γ)n)/g(n) packets with n quanta each, which are uncorrelated with the rest up to a mutual information of order √K (Supplement, S6 [not included]). The energy that this needs is there, because thermal packets with the entropy S hold less energy than T_HS ≤ M/2. So κ cannot be smaller without an assumption about the interior. But such an assumption is needed only for this small rest. Theorem 5′(a) [not included] says when deviations of the order S₀ are possible, and Theorem 9 how large they can be. The deviations of about 0.2 S₀ in the models of Sections 7.2 and 7.4.2 [these models not included] are possible because these models have no barrier.


*[Omitted from this document: solution.md lines 904–933 (30 lines): the paragraphs "Smooth horizon or not", "Only the S-matrix", "A hole in equilibrium", Corollary 6 with its proof, "A region with an outer edge", "In general" and "Colder surroundings".]*

*[solution.md lines 934–935]*

*An upper bound without warm surroundings.* If the hole leaves no remnant in empty space, one can apply the theorem to the time from u until the end. This gives S(N(u)) ≤ 1.0425 S_BH(u) + o(S₀) after the Page time, without the count of states. Then S(N(u)) is at most 0.0250 S₀ above the island value.


*[Omitted from this document: solution.md lines 936–955 (20 lines): the paragraphs on the largest eigenvalue, Corollary 7 with its proof, "Packets of a finite width", and the sketch "A better way".]*

*[solution.md lines 956–957]*

*Tests.* The largest value of S(fc) − S(c) was compared with 3000 random states of one packet and 1000 of two packets: no exception, and equality for a thermal packet. A hole of seven qubits obeys the analogous bound for fermions in 300 steps with random unitaries, permutations and local unitaries. (In every step one qubit meets the barrier, and a fraction Γ of its excitation goes out.) A hole that consists of independent waves, puts the reflected ones away and never uses them again reaches the bound in every step, until its supply of waves is used up. For amplified waves the formula for D was compared with the exact distribution of the quanta (`barrier_bound.py`).


*[Omitted from this document: solution.md lines 958–959 (2 lines): the paragraph "Test in a field" (a lattice test, barrier_field.py).]*

*[solution.md lines 960–961]*

*Known and new.* [HKLT2] divide the waves in the same way into transmitted, reflected and interior parts, and compute with this where the quantum extremal surfaces lie and which entropy parts of the radiation have, in the replica calculation and in an ensemble of unitaries. [FP] use the same four waves (from the hole, from outside, to the outside, into the hole) for the generalized second law. Their lower bound for the growth of the generalized entropy is the sum of all D. [Pe, Section 2.4] uses this sum for the quantum extremal surface: the entropy per unit of time of the waves that come from the horizon, minus that of the reflected waves, minus the fall of S_BH. There it is shown in the same way that it is not negative, and it gives the distance of the extremal surface from the horizon. Here the same quantity is the upper bound for the deviation from the island value. In a model of qubits without a barrier, [AMMRR] bound the change of the entropy per emitted quantum from both sides by the size of the corrections to Hawking's pairs. The bound of Theorem 9 for every given hole, from strong subadditivity with the reflected waves, I did not find elsewhere.


*[Omitted from this document: solution.md lines 962–1025 (64 lines): Sections 7.5 (the replica derivation), 8 (Theorem 7), 9 (Proposition 8, soft gravitons) and 10 (relation to the sources).]*

*[solution.md lines 1026–1027]*

## 11. Limitations


*[Omitted from this document: solution.md lines 1028–1030 (3 lines): the bullets of Section 11 on the island value, on R1-R6 and R7-R8, and on A2.]*

*[solution.md lines 1031–1033]*

- **A1** is accepted by both sides of the dispute. The argument for it, that only the quadratic part of the action matters at infinity, holds to all orders in effective field theory. It has not been derived from a non-perturbative theory.
- **What counts as accessible.** The exact total energy is excluded. Its limited use is covered by Corollary C [not included], for a memory outside gravity. That a device outside the hole cannot do better before the hole is gone is an estimate from the strength of gravity.
- **Theorem 1(b).** For quantum gravity I have an argument at every order of perturbation theory; beyond that the position of Σ is defined by the cut. The classical proof uses the regularity of 𝓘⁺ between an early cut and u₀ and the solution of the characteristic problem there. For this I use a theorem for the vacuum equations [HVZ]; with matter I assume the same. For small perturbations of Schwarzschild the existence of a complete 𝓘⁺ is a theorem [DHRT].

*[Omitted from this document: solution.md lines 1034–1036 (3 lines): the bullets "Devices", "Soft gravitons" and "N(u_0) contains outgoing radiation only".]*

*[solution.md lines 1037–1053]*

- **The numbers** in Theorem 3 are for Schwarzschild holes. The spin acquired by emission (J ~ M₀) does not change the area at leading order.
- **Known ingredients.** The recoil is known: [NVW1, NVW2] (who credit Page), [P13] and [Fl] have the scale M₀², and [Gh] has the momentum spread. [P13] also notes that it adds only about 6 ln M₀ to the entropy of the radiation. What I did not find is a coefficient from the real greybody factors and the consequence for the entropy of a finite region. The proofs of Theorems A and 5 [not included] combine known tools (inequalities for entropies, averages over random unitaries). What I did not find is their use for this question.
- The novelty search (arXiv, INSPIRE; last on 27 December 2026) is not exhaustive. An abstract search for "recoil" misses a paper known to discuss it [CH], so absence from such searches is weak evidence.

## Appendix A. Flux coefficients

Regge–Wheeler potentials for s = 0, 1, 2 and the supersymmetric Dirac potential for s = ½ give transmission probabilities Γ_ℓ(ω). N_ℓ = Γ_ℓ/(e^{8πMω} ∓ 1), h = number of states, upper signs for bosons.

- a/M² = (h/2π)∫dω ω Σ_ℓ(2ℓ+1)N_ℓ
- s/M = (h/2π)∫dω Σ_ℓ(2ℓ+1)[±(1±N_ℓ)ln(1±N_ℓ) − N_ℓ ln N_ℓ]
- d_E/M³ = (h/2π)∫dω ω² Σ_ℓ(2ℓ+1)N_ℓ(1±N_ℓ)
- d_P/M³ = (h/2π)∫dω ω² { Σ_ℓ [((ℓ+1)²−s²)/3(ℓ+1)] [N_ℓ(1±N_{ℓ+1}) + N_{ℓ+1}(1±N_ℓ)] + Σ_ℓ [s²(2ℓ+1)/3ℓ(ℓ+1)] N_ℓ(1±N_ℓ) }

The last line is Wick's theorem for the radiated momentum P_z = Σ ω⟨a|cos θ|b⟩ c_a†c_b with spin-weighted harmonics. The factors in square brackets are the squared matrix elements summed over m. For each ℓ they add up to (2ℓ+1)/3, as they must.

For photons and gravitons together a = 3.7475·10⁻⁵, s = 1.3984·10⁻³, d_P = 3.2660·10⁻⁶, d_E = 9.801·10⁻⁶. This gives t_ev = M₀³/3a = 8895 M₀³, β = S_rad(t_ev)/S₀ = s/(8πa) = 1.48469, and the Page time at M²/M₀² = β/(1+β) = 0.59754, i.e. 0.5381 t_ev. The mass has at fixed time the variance (d_E/4a)(M₀⁴−M⁴)/M⁴, i.e. δM = 0.34 Planck masses at the Page time.


*[Omitted from this document: solution.md lines 1054–1111 (58 lines): Appendix B (lemmas for Theorem 5).]*

*[solution.md lines 1112–1113]*

## References (all opened during this work; "abstract only" is noted)


*[solution.md lines 1114–1199, reference list: the 34 entries cited in the excerpts above, verbatim; the other 52 entries are cited only in omitted parts and are omitted.]*

- [AMPS] Almheiri, Marolf, Polchinski, Sully, *Black Holes: Complementarity or Firewalls?*, arXiv:1207.3123
- [ACL] Ashtekar, Campiglia, Laddha, *Null infinity, the BMS group and infrared issues*, arXiv:1808.07093
- [ACMP] Antonini, Chen, Maxfield, Penington, *An apologia for islands*, arXiv:2506.04311
- [AMMRR] Al Alvi, Majumdar, Abdul Matin, Rahat, Roy, *Modifications of the Page Curve from correlations within Hawking radiation*, arXiv:1908.09669
- [BCHW] Bousso, Chandrasekaran, Halpern, Wall, *Asymptotic Charges Cannot Be Measured in Finite Time*, arXiv:1709.08632
- [BFR] Brunetti, Fredenhagen, Rejzner, *Quantum gravity from the point of view of locally covariant quantum field theory*, arXiv:1306.1058
- [Bl] Blanchet, *Post-Newtonian theory for gravitational waves*, arXiv:1310.1528 (states Blanchet's theorem of 1987 on radiative coordinates)
- [BR] Buchholz, Roberts, *New light on infrared problems: sectors, statistics, symmetries and spectrum*, arXiv:1304.2794
- [CFHMR] Chen, Fisher, Hernandez, Myers, Ruan, *Evaporating Black Holes Coupled to a Thermal Bath*, arXiv:2007.11658 (abstract only)
- [Ch] Chowdhury, *Cool horizons lead to information loss*, arXiv:1307.5915
- [CH] Calmet, Hsu, arXiv:2412.07807
- [CoL] Cortês, Liddle, *Hawking evaporation and the Landauer Principle*, arXiv:2407.08777 (abstract only)
- [CPST] Chen, Penington, Satishchandran, Tabor, *Holographic algebras at null infinity*, arXiv:2609.01706
- [DHRT] Dafermos, Holzegel, Rodnianski, Taylor, *The non-linear stability of the Schwarzschild family of black holes*, arXiv:2104.08222 (abstract only)
- [DMP] Dappiaggi, Moretti, Pinamonti, *Rigorous steps towards holography in asymptotically flat spacetimes*, arXiv:gr-qc/0506069
- [DRS] Dafermos, Rodnianski, Shlapentokh-Rothman, *A scattering theory for the wave equation on Kerr black hole exteriors*, arXiv:1412.8379 (abstract only)
- [ELB] Esposito, Lindenberg, Van den Broeck, *Entropy production as correlation between system and reservoir*, arXiv:0908.1125 (abstract only)
- [Fl] Flanagan, arXiv:2102.13629
- [FP] Frolov, Page, *Proof of the generalized second law for quasistationary semiclassical black holes*, arXiv:gr-qc/9302017
- [Gh] Ghosh, *Stochastic Supertranslation Memory of Evaporating Black Holes*, arXiv:2612.18332
- [GKPRRR] Geng, Karch, Perez-Pardavila, Raju, Randall, Riojas, *Seeing Page Curves and Islands with Blinders On*, arXiv:2602.06543
- [Gl] Glatthard, *Thermodynamics of the Page curve in Markovian open quantum systems*, arXiv:2501.09082 (abstract only)
- [HKLT2] Hollowood, Kumar, Legramandi, Talwar, *Grey-body Factors, Irreversibility and Multiple Island Saddles*, arXiv:2111.02248
- [HVZ] Hilditch, Valiente Kroon, Zhao, *Improved existence for the characteristic initial value problem with the conformal Einstein field equations*, arXiv:2006.13757
- [KVV] Kiem, H. Verlinde, E. Verlinde, *Black Hole Horizons and Complementarity*, arXiv:hep-th/9502074
- [LPRS] Laddha, Prabhu, Raju, Shrivastava, *The Holographic Nature of Null Infinity*, arXiv:2002.02448
- [NVW1] Nomura, Varela, Weinberg, arXiv:1207.6626; [NVW2] arXiv:1210.6348
- [P13] Page, arXiv:1301.4995
- [Pe] Penington, *Entanglement Wedge Reconstruction and the Information Paradox*, arXiv:1905.08255
- [Ra] Raju, *Failure of the split property in gravity and the information paradox*, arXiv:2110.05470
- [RW] Reeb, Wolf, *An improved Landauer principle with finite-size corrections*, arXiv:1306.4352
- [Wi] Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775
- [Zu] Zurek, *Entropy Evaporated by a Black Hole*, Phys. Rev. Lett. 49 (1982) 1683, doi:10.1103/PhysRevLett.49.1683 (abstract only)
- [ZT] Zurek, Thorne, *Statistical Mechanical Origin of the Entropy of a Rotating, Charged Black Hole*, Phys. Rev. Lett. 54 (1985) 2171, doi:10.1103/PhysRevLett.54.2171 (abstract only)

*[solution.md lines 1200–1201]*


Used without checking the original source: the Stone–von Neumann theorem, the Fannes–Audenaert and Araki–Lieb inequalities, Page's formula for the average entropy, the uniqueness theorem for the Einstein equations in a domain of dependence, the position operator of Newton and Wigner.

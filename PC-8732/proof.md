# PC-8732 · Radiation that has crossed a surface outside the horizon as an exact tensor factor, and a 4 % bound on the Page curve of every given Schwarzschild hole from reflection at the potential barrier (partial result, under stated assumptions)

# Part I. Statements, status of each step, limits, related work and checks

This document belongs to a Physics Commons submission on PC-8732 (Hawking-radiation entropy at a finite radius with dynamical gravity).
- **Part I** was written for this submission.
- **Part II** copies, verbatim, the parts of the run's write-up on which the claimed results depend: the whole of the run's `short_proof.md`, and excerpts of its `solution.md` with the run's own section, theorem and equation numbers. Its head lists the 33 editorial edits of the first version (31 tags " [not included]" at references to omitted material, and two passages of wording that the deep review asked to remove or correct), the later changes for the stationarity step, and every omitted range. II.3, the stationarity step written out, is not the run's text.

In Part I, "Step n" refers to `short_proof.md` (Part II.1), and "§", "Theorem", "Corollary", "Lemma" and A1–A4, R5, R7 refer to `solution.md` (Part II.2). Units G = ħ = c = k_B = 1. S₀ = 4πM₀² is the initial Bekenstein–Hawking entropy, r₀ = 2M₀, S_rad(u) is Hawking's semiclassical entropy of the radiation that reaches null infinity 𝓘⁺ before the retarded time u, S_BH(u) is the mean value of S_BH at u, and u_P is the Page time, where the two are equal. All statements are for S₀ → ∞, with errors o(S₀).

**Claim type: partial result.** The result is conditional on physical assumptions about the hole that are not derived from a theory of quantum gravity, and the entropy statement is approximate at leading order (within 4.1 % of the maximum of the Page curve). **The proofs were checked only by AI agents** (the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, by its own scripts, by fresh-context subagents of the model that wrote it, Claude Opus 5.6, and by an audit of revision 1 by Claude Opus 5.5); no human has read them.

## I.1 What is claimed

**Setting.** A Schwarzschild black hole forms from a pure state in asymptotically flat four-dimensional space and evaporates into empty space, radiating photons and gravitons. Gravity is dynamical everywhere; there is no bath and no rigid region. Σ is a surface outside the horizon, and u₀ is the retarded time at which its outgoing light cone reaches 𝓘⁺.

**Assumptions** (exact wording: Step "Assumptions", Part II.1, and A1–A3, R5, R7 in §§2, 7.4.2 and 7.4.4):
1. *Free fields at null infinity (A1).* The massless out-fields (and, where waves come in, the in-fields) at 𝓘^± obey the free commutation relations exactly, in the Weyl form, also at finite G; waves that come in much later than the radiation has gone out commute with it.
2. *Unitarity* and conservation of energy.
3. *Hawking's mean occupations.* The hole emits on average Γn quanta in a wave of frequency ω (n = 1/(e^{ω/T_H} − 1), Γ the greybody factor), up to relative errors o(1); waves with ℓ > ln²S₀ and ω < T_H ln^{3/2}S₀ pass unchanged.
4. *Smooth young horizon (R5).* Until u_P every emission interval is purified by a partner system inside the hole, with total error o(S₀).
5. *Classical reflection after the Page time (R7).* For in-packets a and out-packets f within r_h ln S₀ of each other, [f, a*] is a c-number equal to the reflection amplitude r′ of the Regge–Wheeler barrier, and [f, a] = 0. The reflection is assumed to be the same in every state of the old hole.
6. *No remnants.* Every state of the hole, in thermal surroundings with any fixed ratio 0 ≤ T/T_H < 1, evaporates to S_BH = o(S₀) within a fixed multiple of its evaporation time, leaving entropy o(S₀).

Nothing is assumed about scrambling, islands or replicas, and no quantum extremal surface is computed. Assumption 6 is strong: applied to every internal state, it is in effect the dimension bound of the central dogma (see (C) and §I.4). In `solution.md` Theorems 3 and 9 are stated under its A1–A3 (A2: the emitted energy, momentum and entropy are distributed as in Hawking's state; A3: the dimension bound); `short_proof.md` gives the chain of (B) and (C) under assumptions 1–6, where the dimension bound is not assumed but obtained from assumption 6 (Corollary 5(d)). For the lower bound after the Page time it needs in addition statements 2 and 3 of A2: the mass and the recoil of the hole fluctuate as in Hawking's calculation. Assumptions 3 and 5 are used in a restated form, for packets that are placed relative to the hole, and assumption 5 only up to errors that vanish for S₀ → ∞ (II.3, section 1); this restatement is a change of the hypotheses (§I.4, item 8).

**(A) The subsystem (Theorem 1; Step 1).** Given assumption 1, a finite set of packets of the out-radiation before u₀, cut off smoothly at u₀, generates a type-I factor N(u₀): 𝓗 = F(u₀) ⊗ 𝓗_rest(u₀), with F(u₀) the Fock space of these modes and N(u₀) = B(F(u₀)) ⊗ 1. It contains all quanta before u₀ except those within a time ~r_h ln S₀ of the cut and very soft ones, and its vacuum entropy is negligible. N(u₀) is the algebra 𝒜_rad,u₀ of [ACMP, §3.2] (arXiv:2506.04311), see also [LPRS, Ra, GKPRRR], restricted to finitely many packets; new here are only its type-I form and its location outside Σ. The exact total Hamiltonian H is excluded by choice, as in [ACMP]; this is the truncation that [GKPRRR] call physically unnatural (with H the exterior contains everything, Theorem 1(d), §3.2).
- (a) *Exact factor, depending on Σ only through u₀:* **proved** from assumption 1 (Stone–von Neumann; the cutoff error in the commutators is ≤ 5√δ).
- (b) *N(u₀) belongs to the region D_out(Σ) outside Σ and commutes with everything inside Σ:* for quantum fields with any interaction on a fixed spacetime, **proved** from isotony and Einstein causality; in classical general relativity with massless matter, **argued**, conditional on the existence theorem for the characteristic problem of [HVZ, Theorem 2] (stated there for the vacuum equations; the extension to matter is assumed); in perturbative quantum gravity, **argued** order by order, given assumption 1 at each order and the locality of [BFR].
- So the subsystem needs no minimal distance of Σ, **by construction**: it is defined by where the radiation arrives at 𝓘⁺, and Σ enters only through u₀ (u₀ = t − R_* for a sphere of radius R around a hole at rest).

**(B) Its entropy for every given hole (Steps 2–5; Theorem 9 and Corollary 5(d)).** Under assumptions 1–6 (and, for the lower bound after u_P, with assumptions 3 and 5 as restated in II.3, section 1, and statements 2 and 3 of A2), for photons and gravitons,

  S(N(u)) = S_rad(u) + o(S₀) for u ≤ u_P, and for u > u_P

  S_BH(u) − min{κ[S_BH(u_P) − S_BH(u)], S_BH(u)} − o(S₀) ≤ S(N(u)) ≤ S_BH(u) + o(S₀),  κ = 0.04255.

Hence |S(N(u)) − min(S_rad, S_BH)| ≤ κS_BH(u_P)/(1 + κ) + o(S₀) = 0.0244 S₀ + o(S₀) at all times, 4.1 % of the maximum S_BH(u_P) = 0.5975 S₀ of the Page curve. The 0.0244 S₀ is what the proof leaves open, not a predicted violation of the island value.
- *Up to u_P* (Step 2): **proved**, from assumptions 3 and 4 (strong subadditivity and Araki–Lieb; this is Mathur's argument [M09], used only for the young hole).
- *Upper bound* (Step 3, Corollary 5(b), (d)): **proved**, from assumptions 1, 2 and 6 (and, of assumption 3, only that waves with large ℓ pass the hole) (subadditivity, the entropy of thermal radiation in one-dimensional channels, and the inequality 2(EE_V)^{1/2} − 2E_V ≤ y(1 − y/2M) for E_V ≤ M/8). This is close to Zurek's reversible evaporation [Zu] and to the three steps of Frolov and Page's proof of the generalized second law [FP].
- *Lower bound after u_P* (Step 4, Theorem 9): **proved**, for S₀ → ∞, from assumptions 1–3 and 5, with 3 and 5 as restated in II.3, section 1 (a change of the hypotheses, §I.4, item 8), and statements 2 and 3 of A2 (and, for the value at u_P, Step 2). The stationarity step, which was a gap in the first version, is written out in II.3: the bound is averaged over all offsets of the packet lattice, and assumption 3 then fixes the averaged second moments. The proof has been checked only by AI agents. Its key point is that the part c of each incoming wave that the barrier lets through acts on the hole, whatever the interior is, so the hole's entropy falls per packet at most by S(fX) − S(X) with X ∋ c, and the Gaussian state maximizes this. Per quantum that comes out, S_BH falls by 5.92 and the deviation can grow by at most 0.252 (at most 1 for any barrier). The same relative-entropy sum appears in [FP] (as the entropy production of the generalized second law) and in [Pe, §2.4] (in the condition for the quantum extremal surface); its use as a lower bound on the fine-grained entropy of every given hole is, as far as the run and the deep review found, new.
- *κ = 0.04255* (photons alone 0.0441, gravitons alone 0.0288): **numerical** (floating-point quadrature over numerically integrated Regge–Wheeler greybody factors, two quadratures and a second grid; not an interval enclosure). The deep review recomputed κ, β and the Page-time values with its own greybody solver and found agreement to the printed digits.
- *Accuracy of assumption 5 where Γ is small.* For the asymptotic statement it is enough that the errors in assumption 5 are o(1), as R7 says: the commutators may differ from the amplitudes of the linear wave equation by a matrix ε₅ = o(1), and they need not be exactly numbers, if the state and the second moments of the radiation differ only by δ₅ = o(1) from those for commutators that are numbers. For the packets that went out long before, causality (assumption 1) is used. The packets c are used only where Γ is above a fixed number q, the errors enter as ε₅/q and δ₅/q, and q → 0 is taken after S₀ → ∞ (II.3, section 11). For a hole of given size the errors have to be small compared with the smallest Γ at which the packets c are used, because they are amplified by (1 − B*B)^{−1/2}. If the packets c are not used at frequencies with Γ < 10⁻⁵, the run's computation gives κ = 0.0438 (`barrier_infinity.py`) and the bound becomes about 0.025 S₀ (4.2 % of the maximum). II.3 covers this case (2q = 10⁻⁵ is then kept fixed, and the first integrand of (8.3) is left out where Γ < 2q; section 11), but it uses assumption 5 for packets a_k that contain all frequencies of their band. If assumption 5, too, is assumed only at frequencies with Γ ≥ 10⁻⁵, the same number is **numerical** and not proved: the a_k would have to be replaced by packets without the other frequencies, and this is not worked out.
- *Finite holes:* for packets of finite length the run finds κ = 0.0432 for a period of 163 r_h from the fields at null infinity alone (`barrier_infinity.py`), and κ = 0.0427 for 60 r_h if the linear wave equation holds near the hole (`barrier_period.py`); for a solar-mass hole r_h ln S₀ is 177 r_h. **Numerical**; not part of the asymptotic claim. The error bounds of II.3 are useful only for very long periods (II.3, section 12), and they prove nothing about these numbers.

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
| 6 | After u_P, S(N(u)) falls at most (1 + κ) times as fast as S_BH | Step 4; R7, Theorem 9 with proof, §7.4.4; the stationarity step in II.3 | proved from assumptions 1–3, 5 (3 and 5 as restated in II.3, section 1, §I.4, item 8) and A2 (statements 2 and 3), up to o(S₀) | re-derived each sub-step of the first version; found the gap that II.3 closes (II.3 itself was not seen by the deep review) |
| 7 | κ = 0.04255 and 0.0244 S₀ | §7.4.4 "Numbers"; `verify/code/barrier_bound.py` | numerical | recomputed with its own code |
| 8 | Combination: the deviation is largest when κ[S_BH(u_P) − S_BH(u)] = S_BH(u) | Step 5 | proved (arithmetic) | checked |
| 9 | State count e^{S_BH(M)+o(S₀)} as an upper bound | Step 3, last paragraph; Corollary 5(d) | proved from assumption 6 | read |
| 10 | Recoil coefficients 56.0 and 185.2 r₀√S₀; S(𝒜_Σ) ≤ p_in S_isl | Step 6; §5 (Lemma 3, Theorem 3), Appendix A; `recoil.py`, `mc_recoil.py` | numerical; Theorem 3(i) proved from A1–A3 | re-derived the kinematics, recomputed the coefficients |

## I.4 Limits and known gaps

1. **The stationarity step of Theorem 9 (closed).** In the first version Step 4 averaged the bound over the packets of one lattice and then used that ⟨f_i*f_j⟩ depends only on the difference of the times. This does not follow, because the average over one lattice leaves the terms with ω − ω′ = 2πk/T. II.3 averages also over all offsets of the lattice. The fall of the entropy of the hole in a slot does not depend on them. The average is then an integral over translations in time, over the length of a slot. The bound does not decrease when the second moments increase, so this integral may be extended to all times. Then only the terms ω = ω′ remain, which assumption 3 gives. II.3 bounds every error term explicitly, in terms of S₀, the parameters of the packets and the errors in assumptions 3 and 5; together they are o(S₀). The constant is unchanged. What remains is the rate: κ holds in the limit S₀ → ∞, and these bounds are far too weak for real holes.
2. **Accuracy of assumption 5.** "Relative errors o(1)" in [f, a*] is not enough for a hole of given size where Γ ≪ 1, because the errors are amplified by (1 − B*B)^{−1/2}; the run notes that the law must then hold "much better than to 10⁻³" (§7.4.4, "A hole of finite size"). For S₀ → ∞ errors that are o(1) are enough for κ = 0.04255, together with causality for the packets that went out long before. The commutators need not be exactly numbers, if the radiation has, up to o(1), the state and the second moments that belong to numbers (II.3, sections 1 and 11). For a hole of given size they have to be small compared with the smallest Γ that is used. With the packets c only where Γ ≥ 10⁻⁵ the bound is about 0.025 S₀; if assumption 5, too, is assumed only there, this number is numerical and not proved (§I.1 (B)).
3. **Assumption 6 carries the upper bound and the state count.** No remnants for every internal state, in every colder bath, is in effect the dimension bound of the central dogma. Assumption 5 assumes that the reflection does not depend on the state of the old hole. These are physical assumptions, not derived from a theory of quantum gravity. Without assumption 5 the factor 1 + κ becomes β = 1.4847 and the deviation can reach 0.195 S₀ (table "What is used where" at the end of Part II.1).
4. **The 4 % is a slack.** The bound of Step 4 is reached by a hole whose waves from the direction of the horizon are thermal and uncorrelated with the rest of the hole (§7.4.4, "What is left for scrambling"). So a better constant needs an assumption about the interior.
5. **What "outside Σ" means.** N(u₀) is defined by data at 𝓘⁺. That it belongs to the region outside Σ is proved for quantum fields on a fixed spacetime and only argued in classical general relativity with matter and order by order in perturbative quantum gravity. A device at Σ that collects the radiation is not modelled in the claim (the run's Theorem A and Corollary B on stores are omitted and not claimed). The exact Hamiltonian is excluded by choice.
6. **Scope.** Leading order in S₀, with errors o(S₀); for Step 4 they are bounded in terms of S₀ and the errors in assumptions 3 and 5 (II.3, section 11), but how fast those errors vanish is not assumed; elsewhere they are not quantified; Schwarzschild, photons and gravitons (other massless fields change κ; not claimed); empty surroundings; packets above an infrared frequency with ln(1/ω_IR t_ev) = o(S₀²) (very soft gravitons, the run's §9, are not treated here).
7. **Numerics.** The constants are floating-point quadratures of physical quantities quoted to 3–4 digits; they are not rigorous enclosures. Their pass criteria in `verify/check.py` are one unit in the last quoted digit, far above round-off.
8. **Form of assumptions 3 and 5 in Step 4.** II.3 uses them for packets placed relative to the recoiling hole, in the form (3a)–(3d) and (5) of II.3, section 1; (5) allows commutators [f, a*] that are not exactly numbers, up to an error δ₅ in the state and the second moments of the radiation. II.3 reads off the place and the velocity of the hole after each slot, which costs no entropy. For these labels the form is an assumption: it is what assumptions 3 and 5 mean for a hole that moves and whose place is known, not the wording of R7; δ₅ → 0 is part of this assumption (II.3, section 1, estimates δ₅ at about S₀^{−1/10} but does not prove it), and position and momentum of what is left are taken as an exact canonical pair (II.3, section 10, and section 13, "used but not shown"). If place and velocity are read off from the earlier radiation, as the first version did with the place, the form follows from R7 and the causality bound (1.3), with a negligible δ₅, if R7 is read for each value of the label, on the smallest space that contains that state (as the first version reads it), and applied during whole slots of about S₀^{3/5} r₀, longer than the slots of the first version; this costs an extra O(S₀^{2/5} ln S₀). The bound is proved for both kinds of labels (II.3, sections 1 and 10), from these restated assumptions; a referee may regard the restatement as a change of assumptions 3 and 5.

## I.5 Prior and related work, and other Commons submissions

**The problem and its sources.** The problem is posed in [AHMST] (arXiv:2006.06872) and restated in [MM] (arXiv:2010.06602). The progress source [ACMP] (arXiv:2506.04311) defines, in §3.2, the algebra 𝒜_rad,u₀ of the radiation (matter fields and news) at null infinity before a retarded time (of its matter part 𝒜_QFT,u₀ it says: "Because gravity is free in the IR, this algebra is well defined (and indeed is isomorphic to the free field algebra) even at finite G"), states that its entropy, computed with a replica trick, follows a Page curve through islands, and notes that adding the exact H makes it independent of the cut. N(u₀) is this algebra cut to finitely many packets; the algebra is not claimed as new. [LPRS] (arXiv:2002.02448), [Ra] (arXiv:2110.05470) and [CPST] (arXiv:2609.01706) discuss the same algebra; [CPST] show that the commutant of the algebra of a cut contains the radiation that has already escaped. [GKPRRR] (arXiv:2602.06543, §4) object that "at finite r … we do not know of any way to discard the constrained components" of the metric, and also write that "Page's argument applies" to the algebra at 𝓘⁺. The answer here to the finite-r objection is Theorem 1(b): N(u₀) consists of smeared data that arrive at 𝓘⁺ before u₀, and by causality these belong to the region outside Σ (proved for quantum fields on a fixed spacetime; for gravity, where the objection applies, only argued, §I.1 (A)(b)).

**Theorem 9 and its ingredients.** The four waves and the relative-entropy sum D are those of Frolov and Page's proof of the generalized second law [FP] (gr-qc/9302017); the same sum enters Penington's condition for the quantum extremal surface [Pe, §2.4] (arXiv:1905.08255); [HKLT2] (arXiv:2111.02248) split the waves in the same way into transmitted, reflected and interior parts in replica and random-unitary calculations; [AMMRR] (arXiv:1908.09669) bound the change of the entropy per emitted quantum in a qubit model without a barrier. Classical reflection after the Page time follows from Postulate 2 of black-hole complementarity as quoted in [AMPS] (arXiv:1207.3123), together with Hawking's mean occupations. Step 2 is Mathur's argument [M09] (arXiv:0909.1038). Step 3 is close to Zurek's reversible evaporation [Zu] (Phys. Rev. Lett. 49 (1982) 1683, abstract only) and uses Landauer's principle [RW] (arXiv:1306.4352). The Page-time values agree with Page [P13] (arXiv:1301.4995).

**Distances.** Island-existence thresholds for a cutoff surface (for example Matsuo, arXiv:2011.08814, which the run read) are a different kind of result; no threshold of this kind is claimed here. The only distance condition claimed is the recoil condition for spheres at rest, (D).

**Crossed-product exterior algebras.** Chandrasekaran–Penington–Witten (arXiv:2209.10454) show that the algebra of observables in the exterior of a Schwarzschild–AdS hole, dressed to its mass, is of type II, with entropy equal to the generalized entropy. Kudler-Flam–Leutheusser–Satishchandran (arXiv:2309.15897; abstract read for this submission) treat linear fields on spacetimes with a Killing horizon, including asymptotically flat Kerr, where the dressed algebra is a type II∞ factor on the horizon times type I∞ at past null infinity, again with entropy equal to the generalized entropy. These concern the whole exterior of a stationary hole and its generalized entropy; N(u₀) is a type-I factor of the out-radiation of an evaporating hole, and (B) concerns its fine-grained entropy along the Page curve. There is no overlap in the claims.

**Commons submissions.** A search on 2026-12-28 (`gh issue list --state all --search "PC-8732 in:title"`) finds one other submission on this problem:
- **#7629** (open, labelled not-accepted on 2026-12-27): a perturbative clock-dressed crossed-product algebra for the exterior wedge of a quasi-stationary hole, and island-existence thresholds in 2D dilaton gravity and in the 4D s-wave short-distance regime. The maintainers' note found both thresholds in Matsuo (arXiv:2011.08814, eqs. (B.17), (4.2)) and the full-wedge entropy in CPW (arXiv:2209.10454) and KFLS (arXiv:2309.15897), and wrote: "A new submission could be listed if it constructs the algebra of the radiation actually collected beyond a finite radius, or derives rather than assumes an island formula or a sufficient collection distance that goes beyond these results." Relative to #7629, this submission (i) gives an exact type-I factor for the radiation that has crossed Σ, defined at 𝓘⁺ and located outside Σ by causality (proved for fields on a fixed spacetime, argued in classical and perturbative gravity); (ii) derives, under assumptions 1–6 (and, after the Page time, statements 2 and 3 of A2) and without quantum extremal surfaces, the island value of its entropy up to 0.0244 S₀ for every given hole, rather than assuming an island formula; (iii) claims no threshold. It uses nothing from #7629. Whether an algebra defined by arrival at 𝓘⁺ counts as "the radiation actually collected beyond a finite radius" is for the reviewers to judge; §I.4, item 5 states what is and is not shown.
- Related accepted submissions on other problems, with no overlap: **#8014** (PC-11332, angular energy-flux correlator of Hawking radiation; it also uses greybody factors) and **#692** (PC-5, diary loss and recovery in the RST model).

**Newer work.** An arXiv and INSPIRE search on 2026-12-28 for work since the task's literature date (2026-12-14) found no overlapping result. The closest recent papers are arXiv:2612.11891 (v1 of 7 December 2026, just before that date; a Page-transition-like entropic quantity for inclusions of von Neumann algebras) and 2612.29234 (a Page curve in a random Gaussian model), both read as abstracts only. The run's own novelty searches (arXiv, INSPIRE; last on 2026-12-27) and two INSPIRE full-text queries of the deep review found no earlier bound of the kind of Theorem 9; such searches are not exhaustive.

## I.6 How this was checked

- **The run** (Claude Opus 5.6, 24 h, alone) wrote and ran 83 Python scripts and launched 25 subagents of the same model as reviewers ("independent" or "separate" checks in its texts mean these subagents; they are not independent of the author). The bound of Theorem 9 and `short_proof.md` were written in the last three hours of the run (from about 17:33Z, when `barrier_bound.py` was first written, with edits until the end); their subagent reviews are in the run's folder, not in these materials. Its `verify_numbers.py` compares 930 numbers in its texts with stored results; this is a consistency check, not a correctness check.
- **A deep review** (Claude Opus 5.5, fresh context) read `short_proof.md` in full and the critical sections of `solution.md`; re-derived Steps 1–5 and the sub-steps of Theorem 9 (the CCR of c, the rank-one covariance, the matrix form of c, the Gaussian maximization, the identity for D, a squeezed-state test); recomputed α, β, the Page-time values, κ, the per-quantum values and the recoil coefficients with its own Regge–Wheeler solver; re-ran the run's complete `run_all.sh` on a clean copy (all scripts finished, 930 comparisons, 0 failed; the critical-path logs byte-identical); and checked the citations on the critical path. It found no arithmetic error, invented number or rule violation on the critical path, and it named the stationarity gap and the accuracy issue of assumption 5 (§I.4).
- **This package.** `verify/run.sh` re-runs the seven scripts behind the claimed numbers (`verify/code/`, unchanged copies of the run's files) from an empty copy, in about 3 minutes on 6 cores, and `verify/check.py` compares every number quoted in Part I, the README and the issue with the recomputed results. It was run in a pinned Python 3.12.16 environment and in a fresh virtual environment from `verify/requirements.txt`; in both, every log was byte-identical to the run's stored log and all checks passed (`check_output.txt`). II.1 and II.2 were checked by script against the run's files before the changes for the stationarity step.
- **The audit** (Claude Opus 5.5, fresh context, after the packaging) re-derived the algebra of Steps 2–5 and of Section 5 (the large-burst inequality, the commutators and mean values of c, the rank-one covariance, the identity and bound for D, the combination in Step 5, the recoil variance 𝒦(μ) and p_in) and recomputed κ, β, the per-quantum values, a, s, d_E, d_P and the recoil coefficients with its own Regge–Wheeler solver, in agreement with every quoted digit; it re-ran `verify/` from empty copies in both environments and checked II.1 and II.2 of the first version against the run's files by its own script.
- **The stationarity step** (II.3, with the changes that go with it in Part I, II.1 and II.2) was written later, by Claude Opus 5.6, after the maintainers' request in #11439. Its scripts (`revision1/checks/run.sh`) check the identities with computer algebra, the general inequalities (Lemmas A, C and D, and (2.7), (3.2), (4.5), (7.3), (8.1) to (8.3), (9.2) and (9.3)) on random cases, and the chain of inequalities for one slot (sections 3 to 9) in an exactly solvable hole with the real barrier and an emission that is not stationary. The label and the sum over the slots (section 10) are tested only on random states of small systems, the place of the hole relative to the label in a classical simulation of the recoil, the waves that straddle a cut only for one partial wave in a discrete model, and the assumptions not at all. It was attacked by reviewers of the same model with a fresh context, whose objections led to corrections (16 reports in 12 rounds, with a summary, in `revision1/reviews/`). In preparing revision 1, Claude Code agents (Claude Opus 5.5), supervised by the human, checked by script that the changed Part I, II.1 and II.2 follow from the first version, `revision1/changes.md` and `revision1/step4_stationarity.md`, and re-ran these scripts from an empty copy (all passed); they did not referee II.3. An audit of revision 1 (Claude Opus 5.5, fresh context) then re-derived the inequalities of II.3, sections 3 to 11, from the assumptions as restated in its section 1, re-ran these scripts and checked the five references of II.3; it did not re-derive the physical estimates of sections 1 and 10. No human has read it.
- **No human has read the proofs.** They were checked only by AI agents: the run's own same-model subagents, the deep review and an audit by Claude Opus 5.5; II.3, the stationarity step, by its own scripts, by fresh-context subagents of the model that wrote it, Claude Opus 5.6, and by an audit of revision 1 by Claude Opus 5.5.

**Where a referee should start.** Step 4 of Part II.1 (Theorem 9), with II.3 (sections 1, 4, 6, 9 and 10) and the accuracy of assumption 5 (§I.4, item 2); then Step 3 (the upper bound from assumption 6); then Theorem 1(b) in §3.1.

## I.7 Sources

Opened by the run unless marked; "abstract only" where only the abstract was read.
- Problem sources: arXiv:2006.06872 [AHMST]; arXiv:2506.04311 [ACMP], §§3.2–3.3; arXiv:2010.06602 [MM] (= JHEP 04 (2021) 272).
- Critical path: arXiv:2602.06543 [GKPRRR]; 2002.02448 [LPRS]; 2110.05470 [Ra]; 2609.01706 [CPST]; 2006.13757 [HVZ]; 1306.1058 [BFR]; 1207.3123 [AMPS]; gr-qc/9302017 [FP]; 1905.08255 [Pe], §2.4 (also opened by the deep review); 0909.1038 [M09]; 1306.4352 [RW]; 1301.4995 [P13]; hep-th/9502074 [KVV]; 1507.07775 [Wi]; Phys. Rev. Lett. 49 (1982) 1683 [Zu] (abstract only); recoil: 1207.6626, 1210.6348 [NVW1, NVW2], 2102.13629 [Fl], 2612.18332 [Gh].
- Related work: arXiv:2111.02248 [HKLT2]; 1908.09669 [AMMRR]; 2011.08814 (Matsuo); 2209.10454 (CPW); 2309.15897 (KFLS; abstract only, opened for this submission); 2612.11891 and 2612.29234 (abstracts only, opened for this submission).
- The other works cited in II.1 and II.2 are listed, verbatim, in the reference list of Part II; each was opened by the run (its log or its session record shows it), some as abstracts only, as marked there. The works cited in II.3 are listed at the end of its section 13. They were opened when II.3 was written (arXiv:math/0204049, 1505.05586, quant-ph/0205064, quant-ph/0509154, and 1507.07775 once more).
- Physics Commons #7629, #8014, #692.

---

# Part II. The run's text on the critical path (excerpts, verbatim except for the changes listed below), and the stationarity step

II.1, II.2 and the reference list copy text written by the run (Claude Opus 5.6), byte for byte, except for the editorial edits and the later changes for the stationarity step, which are listed below. II.3 is not part of the run's text. All numbering is the run's: "step n" in II.1, and the sections, theorems, lemmas, equations, assumptions (A1–A4, R5, R7) and reference keys of `solution.md` in II.2. In II.1, numbers in square brackets such as [3.1] or [7.4.4] are sections of `solution.md`.

**What is included.**
- **II.1:** the whole of the run's `short_proof.md` (138 lines). Its title calls the proof "complete"; that is the run's word. In Step 4 the paragraphs on one packet and on the largest value were replaced, because they had a gap, the stationarity step (Part I, §I.4, item 1).
- **II.2:** from the run's `solution.md` (1201 lines): Section 2 (assumptions A1–A4); Sections 3.1 and 3.2 (Theorem 1, Lemmas 1 and 2); Section 4 (Theorem 2, used by Theorem 3); Section 5 up to Theorem 3 with its proof (Lemma 3); the introduction of Section 7.4; from Section 7.4.2 the assumption R5, Theorem 5′(b) and its proof; Section 7.4.3 with Corollary 5 and its proof, without four paragraphs at its end; Section 7.4.4 (R7 and its accuracy, Theorem 9 with its proof, the numbers, a hole of finite size, and the paragraphs "What is left for scrambling", "An upper bound without warm surroundings", "Tests" and "Known and new"), without the paragraphs listed in the omission markers; parts of Section 11 (limitations); Appendix A (flux coefficients); and the reference list, cut to the entries cited in these excerpts.
- **II.3:** the stationarity step, written out later (Part I, §I.6). It is not part of the run's text.
- Each included piece starts with a marker *[solution.md lines a–b]*, and each omitted range is replaced by one marker *[Omitted from this document: …]* that gives its lines and contents. Included and omitted ranges together cover each file once, in order.

**Editorial edits (33).** Where an included sentence refers to omitted material, the tag " [not included]" (or a variant such as "[only part of 7.4.2 included]" or "[Corollary 6 not included]") was added after the reference; there are 31 such tags. Two passages were changed because the deep review asked for it:
- in II.1, in "What is used where, and what is not covered", "The island formula with its minimum over all islands, for parts of the radiation, is proved in [7.3], for random unitaries." now reads "A min-cut (‘island-like’) formula, with its minimum over unions of time intervals, for parts of the radiation, is proved in [7.3] [not included], for random unitaries." (Theorem 6 of the run is a min-cut formula in a Haar-random model, not the gravitational island formula);
- in II.2, Section 7.4.4, in the paragraph "About the horizon of the old hole …" (after "The picture near the hole"), the sentence "It may even be a firewall behind the stretched horizon, if the hole still reflects weak waves like a classical one and emits Hawking's mean numbers of quanta." was deleted (nothing in the package derives a firewall).

In the first version nothing else was changed. A script checked that, apart from these 33 edits, every included piece and every kept reference line was identical to the run's files, and that the included and omitted ranges cover the files.

**Later changes for the stationarity step (II.3).** In II.1: additions to the assumptions and one changed sentence in assumption 5; one remark added to the first paragraph; in Step 4 one remark added to "*c belongs to the later hole.*", the paragraphs on one packet and on the largest value replaced (with the paragraph in brackets after them), the first sentence in brackets of "*Comparison.*" changed, and the last paragraph in brackets replaced; in Step 5 one remark added to "*A check on step 3.*"; one row added to the table "What is used where". In II.2, §2: one remark added to A2. In II.2, §7.4.4: one remark added to R7 and one to "*c belongs to the hole.*"; the sentence on devices in Theorem 9 put in brackets; in the proof "*Labels.*", "*One packet.*" and "*The largest value.*" replaced (with the paragraph in brackets after them), and one remark added to "*A device.*"; after the proof, in "*A hole of finite size.*", the first sentence and the last ones, on the cost of the labels, replaced, and one reference added to "*An upper bound without warm surroundings.*". II.3 is the run's `revision/step4_stationarity.md` (in these materials `revision1/step4_stationarity.md`), with its two folder names `revision/` written `revision1/`.

**How to read Part II.**
- Only the results (A)–(D) of Part I, §I.1, are claimed. Other statements that appear here as context, such as Corollary 5(a)–(c), Theorem 2 as a result of its own, the devices and stores, and the sentences that say what the omitted Theorems 4, 5, 5′, 5″ and 10 derive, are the run's and are not claimed (Part I, §I.2).
- "Independent" or "separate" checks or code in the run's texts were done by subagents of the same model as the run.
- Where the run's text says that the location of N(u) outside Σ is "shown" at every order of perturbation theory, or states the classical part of Theorem 1(b) as a theorem, Part I labels these steps argued (§I.1 (A)(b)).
- Of the scripts named here, `barrier_bound.py`, `barrier_period.py` and `barrier_infinity.py` are in `verify/code/`, with `greybody.py`, `fluxes.py`, `recoil.py` and `mc_recoil.py`, which compute the greybody factors, the flux coefficients of Appendix A and the recoil of Section 5. `verify/run.sh` reproduces the numbers that Part I quotes; other numbers in II.1 and II.2 (for example of lattice tests) are the run's and are not re-run here. The numbers of II.3 are computed by its own scripts (`revision1/checks/run.sh`).
- Terms such as "traps" and R4 are defined in omitted text (Section 7.4.2); they are not needed for the claims.

## II.1 The run's `short_proof.md` (the whole file)

*[short_proof.md lines 1–138]*

# A short complete proof: the radiation outside a surface at finite radius, and its entropy for every given hole

This file contains one chain of proof from the assumptions to a result, so that it can be checked without the rest. (This is no longer so for step 4: the exact definition of its packets and the bounds for its errors are in II.3.) It is a part of `solution.md`, where the same steps stand with more general statements, the literature and the tests (the section is given in brackets). Units G = ħ = c = k_B = 1.

**Setting.** A black hole forms from a pure state with the mass M₀ and evaporates in empty space, with dynamical gravity everywhere. r_h = 2M, T_H = 1/(8πM), S_BH = 4πM², and S₀ is S_BH at the beginning. u is the retarded time at which the outgoing radiation reaches null infinity. S_rad(u) is the entropy that Hawking's calculation gives for the radiation before u, and S_BH(u) is the mean value of S_BH at the time u. They are equal at the Page time u_P. The island formula gives S_isl = min(S_rad, S_BH). With photons and gravitons S_rad = 1.4847 (S₀ − S_BH), so S_BH(u_P) = 0.5975 S₀. All statements are meant for S₀ → ∞, with errors o(S₀). "Hole" means everything that has not reached null infinity before u. This includes the waves that fall in later. In empty space they are in the vacuum state.

**Assumptions.**
1. The massless fields at future and past null infinity are free fields, also at finite G: their commutators are numbers. Waves that come in much later than the radiation has gone out commute with it (causality).
2. The evolution is unitary, and energy is conserved.
3. The hole emits on average the numbers of quanta that Hawking found, up to relative errors o(1): Γn in a wave with the frequency ω, where n = 1/(e^{ω/T_H} − 1), and Γ is the greybody factor of the potential barrier. Waves with an angular momentum ℓ > ln² S₀ and a frequency ω < T_H ln^{3/2} S₀ pass the hole unchanged. (Step 4 uses this for packets that are placed relative to the hole, whose place is read off after a slot; see II.3, section 1, (3).)
4. *Until the Page time* the horizon is smooth: at the end of every interval k of the length r_h ln² S₀ the hole contains a system F̃_k that purifies the radiation F_k of this interval, as in Hawking's calculation. That is, S(F_k) ≥ s_k − ε_k and S(F_kF̃_k) ≤ ε_k, where s_k is Hawking's value and Σε_k = o(S₀).
5. *After the Page time* the hole reflects weak waves from outside like a classical hole. That is, for a wave a with the frequency ω that comes in from past null infinity, and the outgoing wave f of this frequency, the commutator [f, a*] is a number, namely the reflection amplitude r′ of the linear wave equation, up to relative errors o(1), with |r′|² = 1 − Γ, and [f, a] = 0. For packets of finite length the same is assumed for all pairs in which f goes out less than r_h ln S₀ later than a comes in, or earlier. (Only frequencies up to T_H ln² S₀ are needed, because more energetic quanta practically do not occur in the radiation. A wave that has been absorbed can come back from the immediate neighbourhood of the horizon only after such a time. The gravitational force between the waves changes the commutators within such a time only by ~S₀^{−1/2}, by an estimate in [7.4.4].) Apart from 2, 3 and 6, and statements 2 and 3 of A2, nothing else is assumed about the old hole. (About the neighbourhood of its horizon 5 says only that absorbed waves do not come back within a time r_h ln S₀, and about its interior only that the reflection does not depend on it.) (The packets are defined relative to the position of the hole. Because the hole recoils, the commutators can be exactly numbers only for a hole that stays at its place. It is enough that the radiation has, up to an error o(1), the state and the second moments that it would have for commutators that are exactly numbers; see II.3, section 1, (5).)
6. There are no remnants: a hole, whatever its spin and the state of its interior, evaporates in thermal surroundings with any fixed ratio 0 ≤ T/T_H < 1 until S_BH is o(S₀), within a fixed multiple of the evaporation time in empty space. What is left then has an entropy o(S₀).

Step 4 uses in addition statements 2 and 3 of A2 [2]: the mass that is left and the displacement of the hole by the recoil fluctuate as in Hawking's calculation (the recoil also in short times). The first is needed because Hawking's numbers depend on the mass, the second to place the packets relative to the hole. (This includes that the hole begins at rest at the origin. Its position and velocity need not be sharp: it is enough that they have no larger values than √S₀ r₀ and 1/√S₀, up to a probability that is much smaller than S₀^{−3}.)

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

*c belongs to the later hole.* Now take packets of finite length. Let a_k run over the packets that come in during a period shorter than r_h ln S₀, and f_j over *all* packets that go out before the end of this period, also those from before it. (Waves of low frequency are reflected far outside, so a reflected packet can go out before the period.) The numbers [f_j, a_k*] form a matrix B, and c = (1 − B*B)^{−1/2}(a − B*f), where B* is the adjoint matrix. By construction these c commute with all f_j. So when a packet has gone out, every c of the period, earlier or later, commutes with everything that has gone out until then. So it acts only on the hole, whatever the hole is made of. (Where Γ < 10⁻⁵, one can do without c. This changes the κ below only to 0.0438.) (This is the exact form of c for given B. In the proof, II.3, the factor (1 − B*B)^{−1/2} is replaced by a smooth cut where Γ is small, so that small errors in B cannot become large.)

*The picture near the hole.* A wave b = (f − r′a)/t with n quanta comes from the direction of the horizon, where |t|² = Γ. The potential barrier around the hole splits it: f goes out, and c is thrown back and falls towards the hole. The proof does not use this picture.

*One period.* Now take packets of finite length. In each of finitely many partial waves there is one packet for every time T = 2π/W, with all frequencies of a band of the width W, whose edges are smooth. (The exact definition is in II.3, section 2.) A period consists of m successive packets and has the length P = mT ≤ ¼ r_h ln S₀. A slot is about S₀^{3/5}r₀ long. Its first period begins at an offset s, which may be chosen freely between 0 and P. Let R be the hole before the packets F of a period have gone out, and R′ afterwards. By step 1, R = F ⊗ R′. Let C be the packets c of this period. By the paragraph "*c belongs to the later hole*" they act on R′. So by strong subadditivity

S(R) − S(R′) = S(FR′) − S(R′) ≤ Σ [S(FC) − S(C)].

The sum runs over the partial waves, and in each term F and C are the packets of one partial wave.

*The average over all offsets.* The sum of the left sides over the periods of a slot is the fall of the entropy of the hole in this slot, apart from the waves that are in no packet, which are bounded separately. This fall does not depend on s. So the right sides may be averaged over the periods and over s. For given second moments ⟨f_i*f_j⟩, ⟨c_i*f_j⟩, ⟨c_i*c_j⟩ the right side is largest for the Gaussian state τ with these second moments: ln τ is a quadratic form in the packets, so S(τ) − S(ρ) = D(ρ‖τ) for every state ρ with the same second moments. The same is true for C alone, and the relative entropy of a part is not larger. This largest value is a concave function of the second moments, and it does not decrease when they increase. So the average is at most the largest value for the averaged second moments. The sum over the periods and the average over s are together an integral over translations in time, over the length of the slot. The second moments are positive matrices for every translation. So this integral may be extended to all times, which can only make the bound larger. In the integral over all times the terms ⟨f(ω)*f(ω′)⟩ with ω ≠ ω′ drop out. For ω = ω′ there remains the mean number of quanta at this frequency, which is Γn by assumption 3. (The average over the packets of one lattice would not be enough. It leaves the terms with ω − ω′ = 2πk/P, and assumption 3 does not fix them.) The second moments with c then follow, as above.

*The value.* For a long period the largest value is the entropy of all f and c together minus that of all c. In the averaged, stationary state both are integrals over the entropies of the single frequencies. At one frequency f and c have these second moments if they arise from a thermal wave b with n quanta and the vacuum a, by the unitary action of the barrier. So their entropy is g(n), with g(n) = (n+1) ln(n+1) − n ln n, and that of c is g((1−Γ)n). In one partial wave the entropy of the hole therefore falls per unit of time at most by

∫ dω/2π [g(n) − g((1−Γ)n)].

(The true numbers [f_j, a_k*] are put into B, so the c commute exactly with all f. The packets c are used only where Γ is above a small number q, which is fixed before S₀ → ∞ and goes to zero afterwards. II.3 bounds all errors: the finite period, the errors in assumptions 3 and 5, among them commutators that are not exactly numbers, the ends of the slots, the waves that straddle a cut there, and the waves that are in no packet. Together they are o(S₀).)

*Comparison.* S_BH falls by the energy that goes out, divided by T_H. This is ∫ dω/2π Γnω/T_H per unit of time, and ω/T_H = ln(1 + 1/n). The difference of the integrands,

D = g(n) − g((1−Γ)n) − Γn ln(1 + 1/n),

is the relative entropy of a thermal wave with (1−Γ)n quanta to one with n quanta. It is not negative, and from ln(1+y) ≤ y one finds D ≤ Γn[1 + (1−Γ) ln(1−Γ)/Γ]. So it is at most 1 for every quantum that comes out, whatever the barrier looks like. With the greybody factors of photons and gravitons it is 0.252 for every quantum on average, while S_BH falls by 5.92 (`code/barrier_bound.py`). The ratio is κ = 0.04255. (The proof is asymptotic. The following numbers are numerical values for the stationary state and one choice of packets, not proved bounds. For a hole of one solar mass r_h ln S₀ is 177 r_h. If assumption 5 holds much better than to 10⁻³, a period of 163 r_h gives κ = 0.0432, `code/barrier_infinity.py`. If the linear wave equation holds also near the hole, a period of 60 r_h is enough for κ = 0.0427, `code/barrier_period.py`.) The sum over all packets after u_P is

S(R(u)) ≥ S(R(u_P)) − (1+κ)[S_BH(u_P) − S_BH(u)] − o(S₀) = S_BH(u) − κ[S_BH(u_P) − S_BH(u)] − o(S₀).

(The place and the velocity of the hole, relative to which the packets are defined, are fixed anew once in every slot of a length of about S₀^{3/5}r₀. They are read off from what is left after the slot, together and as accurately as the uncertainty relation allows. (The cut after which this is done is centred at the hole, so that besides the hole practically nothing is left.) This costs nothing: the entropy of the hole falls in the slot by minus the conditional entropy of the radiation of the slot, given the earlier radiation, and the conditional entropy is a concave function of the state. For the next slot one starts again from the original state. During a slot the hole leaves the straight line that is fixed in this way only by about S₀^{−1/10}r₀, if its recoil fluctuates as in Hawking's calculation (statement 3 of A2), and its mass differs only by a small fraction from its mean value (statement 2). The cuts between the slots are at fixed retarded times. The few waves that straddle a cut have together the entropy o(S₀). Details are in II.3, section 10. One can also read off place and velocity from the earlier radiation, as the first version did with the place. Then all labels together cost O(S₀^{2/5} ln S₀).)

## Step 5. The result

Until u_P (b) is step 2. After u_P the upper bound is step 3. For the lower bound combine step 4 with S(R(u)) ≥ 0. The deviation S_BH − S is at most the smaller one of κ[S_BH(u_P) − S_BH(u)] and S_BH(u). It is largest when both are equal, and then it is κS_BH(u_P)/(1+κ) = 0.0408 · 0.5975 S₀ = 0.0244 S₀. ∎

*A check on step 3.* Let u be later than the Page time. Apply step 4 to the time from u until the end, and use assumption 6 only for empty space (T = 0). This gives S(N(u)) ≤ 1.0425 S_BH(u) + o(S₀) directly. (II.3 proves step 4 for any two times after the Page time as long as S_BH ≥ δS₀, for every fixed δ > 0. The rest of the evaporation adds at most 0.45 δS₀; see (11.3).) So without the thought experiment of step 3 the upper bound is only slightly weaker.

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
| A2 of II.2 (the mass and the recoil of the hole fluctuate as in Hawking's calculation) | step 4: statements 2 and 3, for the mass and the place of the hole; step 6: the recoil |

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
3. the displacement of the hole, −∫P/M dt with P(t) the momentum of the quanta emitted before t, is that of a random walk of ~S₀ small steps (its variance is computed in Section 5). (Step 4 uses statement 3 also for short times: in every time of S₀^{1/10}r₀ or more the hole sends out less than twice the energy that it sends out on average in Hawking's calculation; see II.3, sections 1 and 10.)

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

- **R7 (an old hole reflects waves like a classical one).** Let a_k be packets that come in from past null infinity after the Page time, during a period shorter than r_h ln S₀, and f_j packets that reach future null infinity before the end of this period, however early. Then the commutators [f_j, a_k*] are numbers, and up to errors that are o(1) as a matrix they are the amplitudes with which the linear wave equation reflects a wave from outside at the hole. Also [f_j, a_k] = 0. (If f_j goes out long before a_k comes in, the amplitude is practically zero, by causality. For neighbouring packets it is not, because waves of low frequency are reflected far outside.) The outgoing waves have Hawking's mean numbers of quanta at every frequency, on average over the packets of the same kind (partial wave, polarisation) in a slot. R7 is needed only until S_BH(u) = S₀/ln S₀, because the entropy of what is left then is o(S₀). So ln S₀ can always stand for ln S_BH(u). It is also needed only for frequencies up to T_H ln² S₀, because more energetic quanta practically do not occur in the radiation. (For all frequencies the first part would be too strong: a quantum with about the Planck energy that falls in can shift the horizon so much within the time r_h ln S₀ that the commutators are no longer numbers.) (The packets are defined relative to the position of the hole. Because the hole recoils, the commutators can be exactly numbers only for a hole that stays at its place. What the proof uses is that the radiation has, up to an error o(1), the state and the second moments that it would have for commutators that are exactly numbers. Position and velocity are read off after a slot, and both parts of R7 are used relative to them; see II.3, section 1, (3) and (5). If they are read off from the earlier radiation, R7 is used as it stands here, during a whole slot; II.3, section 10.)

*What R7 says.* Both parts are statements about fields at null infinity, where these are exactly defined. (The incoming fields are free like the outgoing ones.) The first part says how the hole answers to a weak wave from outside. For a wave a with the frequency ω that comes in, and the outgoing wave f of this frequency, [f, a*] = r′ is the reflection amplitude of the potential barrier around the hole, and 1 − |r′|² = Γ is the greybody factor. This part, too, is a statement about mean values: it holds if in every state with this old hole, also when other weak waves come in, a weak classical wave is reflected on average with the same amplitude, and if this amplitude is the classical one up to o(1) (Kubo's formula, Section 6 [not included]). An echo would violate it. Let |t′|² = Γ, and

c = (a − r′*f)/t′*.

From [a, f*] = r′* one finds [c, f*] = 0 and [c, c*] = 1, and [c, f] = 0 because [a, f] = 0. So c is an oscillator that commutes with f. It is what the hole has absorbed of the wave a.

*c belongs to the hole.* For packets of finite length the amplitudes form a matrix B with the elements [f_j, a_k*], where f_j runs over all packets that go out before the end of the period, also those from before it. Then c = (1 − B*B)^{−1/2}(a − B*f), where B* is the adjoint matrix, commutes with all these f_j by construction. So when a packet has gone out, every c of the period, earlier or later, commutes with everything that has gone out until then. So it acts only on what is left. It belongs to the hole, whatever the hole is made of. (Where Γ is very small, one can do without c. For long periods κ is 0.0427, 0.0438 and 0.0495 without all c at frequencies with Γ < 10⁻⁶, 10⁻⁵ and 10⁻⁴.) (This is the exact form of c for given B. In the proof, II.3, the factor (1 − B*B)^{−1/2} is replaced by a smooth cut where Γ is small, so that small errors in B cannot become large.)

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
> So the entropy of the hole falls at most 1.0425 times as fast as S_BH. Every hole whose horizon is smooth until the Page time (R5) has the island value at all times up to at most κS_BH(u_P)/(1+κ) = 0.0244 S₀, which is 4.1 % of the maximum of the Page curve. Nothing is assumed about scrambling or traps, and about the horizon of the old hole only that absorbed waves do not come back within a time r_h ln S₀. [Not claimed, and not redone with II.3: The same holds for the radiation that a device outside has stored, if it sends back at most S₀^{1−δ} quanta of ordinary energy, for some δ > 0.]
> For a potential barrier of any form the deviation grows at most by 1 for every quantum that comes out.

*Proof.* *Labels.* The entropy of the hole is followed through slots with a length between S₀^{3/5}r₀ and 2S₀^{3/5}r₀. The cuts between them are at fixed retarded times. Let E be the radiation before a slot and F that of the slot. The whole is in a pure state, so the entropy of the hole falls in the slot by −S(F|E). Let x be the position and the momentum of the hole after the slot. They are read off from what is left then, together and as accurately as the uncertainty relation allows (with coherent states), after a cut that is centred at the hole, so that besides the hole practically nothing is left. The operators that do this commute with E and F. So the state of E and F is the mixture of its states for given x, and because the conditional entropy is concave, the fall is at most its mean value over x. This label is used only in this slot. For the next one the argument starts again from the original state, so the label costs nothing. From now on x is given, and the packets are defined in the inertial frame in which the hole of this position and momentum is at rest at the origin. By its recoil and by the uncertainty relation the hole leaves the origin of this frame during the slot only by about S₀^{−1/10}r₀. (One can also read off place and velocity from the earlier radiation at the beginning of the slot, as the first version did with the place. This costs O(ln S₀) for every slot, together o(S₀), and R7 is then used as it stands, during the whole slot.) The few waves that straddle a cut have together the entropy o(S₀) (II.3, section 10).

*One period, and the average over all offsets.* See II.3. In short: the packets are those of II.3, section 2. A slot is divided into periods of m packets, beginning at an offset s. For every x and s the entropy of the hole falls in the slot by Σ_p S_x(F_p|R_p) + S_x(G_s|R(u_ν)), where F_p are the packets of the period p, R_p what is left after them, and G_s the waves that are in no packet. The left side does not depend on s. By strong subadditivity S_x(F_p|R_p) ≤ S_x(F_p|C_p) with the packets c of the same period, which commute with all radiation that has gone out until then. This is at most 𝒮(N) = Tr g(N) − Tr g(N_CC), where N is the matrix of the second moments. 𝒮 is concave and does not decrease with N. The average over the periods, over s and over x makes N stationary, up to terms that only make it smaller, and assumption 3 (the second part of R7) gives its value at every frequency (II.3, Lemma B). For a long period one finds the integral over the entropies of the single frequencies (II.3, Lemma C): in one partial wave the entropy of the hole falls per unit of time at most by

∫ dω/2π [g(n) − g((1−Γ)n)].

The errors are bounded in II.3, sections 7 to 10, and are together o(S₀).

(The commutators need not be exactly numbers. S_x(F_p|R_p) = −S_x(F_p|E_p) with the earlier radiation E_p, because the whole is in a pure state, and this conditional entropy is continuous, with a bound that does not depend on the size of E_p [Wi]. So it is enough that the radiation has, up to an error o(1), the state and the second moments that it would have for commutators that are exactly numbers; II.3, sections 1, 3 and 7.)

*Comparison with S_BH.* In the meantime S_BH falls by ∫ dω/2π Γnω/T_H, and ω/T_H = ln(1 + 1/n). The difference of the integrands,

D = g(n) − g((1−Γ)n) − Γn ln(1 + 1/n),

is the relative entropy of a thermal wave with (1−Γ)n quanta to one with n quanta. κ is the ratio of the integrals of D and of Γnω/T_H, both summed over the partial waves of photons and gravitons. Since ln(1+y) ≤ y, D ≤ Γn[1 + (1−Γ) ln(1−Γ)/Γ] ≤ Γn.

[In this paragraph f_j is one packet, and X_j are the packets of the same partial wave that go out after it and the packets c of its period, as in the first version. The statement about devices is not claimed (Part I, §I.2), and it was not redone with II.3.] *A device.* Now let R_j be the hole together with the waves that come in until a time Λ after f_j has gone out, with r_h ≪ Λ ≪ r_h ln S₀. The later waves are not counted, because a device may fill them. (Λ is needed because f_j contains a small part of waves that come in slightly later.) Let a_j be the packet that is added in this step. If the device has filled it, R_{j−1}a_j turns into f_jR_j, up to an entropy that is o(1) for each packet. By the Araki–Lieb inequality S(R_{j−1}) − S(R_j) ≤ S(a_j) + S(f_jR_j) − S(R_j). The packets of X_j that are later than f_j contain also waves a that come in after the time Λ. What the device does with these waves has no influence on f_jR_j. So for this one step they may be taken in the vacuum state and counted to R_j. This does not change S(f_jR_j) − S(R_j), and then X_j is a part of R_j. So S(R_{j−1}) − S(R_j) ≤ S(a_j) + S(f_jX_j) − S(X_j). On average over all packets a_j holds only O(S₀^{−δ}) quanta. So Σ_jS(a_j) = o(S₀), because g is concave. The mean values of f_j and X_j change by O(S₀^{−δ/2}), by the Schwarz inequality, even if a_j is correlated with the hole. So the result changes only by o(S₀), also if the device spreads its quanta over all packets.

The upper bound is A3 (or Corollary 5(d)). ∎

*Numbers.* The barrier lets through mainly quanta with energies far above T_H. For every quantum that comes out S_BH falls by 5.92, and the deviation grows at most by 0.252. The ratio is κ = 0.0425 (0.0441 for photons alone, 0.0288 for gravitons alone; `barrier_bound.py`). In the units of (a) of Corollary 5, where the evaporation produces the entropy 0.485 for every unit that S_BH loses, 91.2 % of this entropy are the correlation g(Γn) + g((1−Γ)n) − g(n) between what comes out and what the barrier throws back. The other 8.8 % are κ.

*A hole of finite size.* The proof is asymptotic. The following numbers are numerical values for the stationary state and one choice of packets. They are not proved bounds, and the error terms of II.3 are not included. With packets of 4 r_h that contain all frequencies up to 1.6/r_h, κ is 0.088, 0.047, 0.0430, 0.0427 and 0.0426 for periods of 20, 36, 52, 60 and 84 r_h (`barrier_period.py`). For one solar mass r_h ln S₀ is 177 r_h. During a period of 60 r_h nothing that happens at r < (1 + e^{−30})r_h can come back to the barrier, because a wave has to go there and return. For one solar mass this is a proper distance of 2 mm from the horizon. So for κ = 0.0427 the linear wave equation is needed only down to this distance, not down to the Planck length. (All reflected packets of the period are needed. With c_j alone κ would be 0.61 for such short packets.) If one uses only R7, i.e. the matrix B and the mean values ⟨f_i*f_j⟩ at null infinity, and only modes c with 1 − B*B > 10⁻⁶, a somewhat longer period is needed: κ is 0.0488, 0.0447, 0.0436, 0.0432 and 0.0427 for periods of 60, 91, 123, 163 and 322 r_h, and the limit is the same (`barrier_infinity.py`). (The last period is allowed only for much heavier holes than the known ones: r_h ln S₀ is 228 r_h for 10¹¹ solar masses.) The reflection law must then hold much better than to 10⁻³, because its errors are amplified by (1 − B*B)^{−1/2}. With 1 − B*B > 10⁻⁴ the values are 0.0503, 0.0459, 0.0447, 0.0446 and 0.0479. The correlation between f and c has to be right with some accuracy: if |⟨c*f⟩| is smaller than in R7 by the fraction 10⁻³ or 10⁻², κ is 0.0447 or 0.0594. The labels cost nothing, because they are read off from what is left after a slot (II.3, section 10).


*[Omitted from this document: solution.md lines 894–901 (8 lines): the paragraphs "Only the loss of mass" and "Other massless fields", and the figure fig_barrier.png.]*

*[solution.md lines 902–903]*

*What is left for scrambling.* The reflected waves are colder than the hole, and D is the entropy that is produced when they become thermal. If the hole mixes them with its other states before they are used again, as in Theorem 5 [not included], the deviation does not add up, and the entropy is S_BH. The bound is reached if every wave that comes from the direction of the horizon is thermal and uncorrelated with the rest of the hole, in particular with the waves that were thrown back before. A hole can do this until its entropy is used up. It is not enough to put the reflected waves away, because the waves from the direction of the horizon carry about 350 times the entropy that the hole loses, already in the lowest partial waves. But a unitary transformation inside the hole can turn K reflected packets into about K g((1−Γ)n)/g(n) packets with n quanta each, which are uncorrelated with the rest up to a mutual information of order √K (Supplement, S6 [not included]). The energy that this needs is there, because thermal packets with the entropy S hold less energy than T_HS ≤ M/2. So κ cannot be smaller without an assumption about the interior. But such an assumption is needed only for this small rest. Theorem 5′(a) [not included] says when deviations of the order S₀ are possible, and Theorem 9 how large they can be. The deviations of about 0.2 S₀ in the models of Sections 7.2 and 7.4.2 [these models not included] are possible because these models have no barrier.


*[Omitted from this document: solution.md lines 904–933 (30 lines): the paragraphs "Smooth horizon or not", "Only the S-matrix", "A hole in equilibrium", Corollary 6 with its proof, "A region with an outer edge", "In general" and "Colder surroundings".]*

*[solution.md lines 934–935]*

*An upper bound without warm surroundings.* If the hole leaves no remnant in empty space, one can apply the theorem to the time from u until the end (II.3, (11.3)). This gives S(N(u)) ≤ 1.0425 S_BH(u) + o(S₀) after the Page time, without the count of states. Then S(N(u)) is at most 0.0250 S₀ above the island value.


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

## II.3 The stationarity step, written out

# The stationarity step of Step 4 and of Theorem 9, written out

This text replaces, in `proof.md`,
- in Part II.1, Step 4: the paragraphs "One packet" and "The right side is largest for the Gaussian state τ with these mean values" (with the paragraph in brackets after it), and the last paragraph, in brackets, on the mass and the position of the hole;
- in Part II.2, §7.4.4, proof of Theorem 9: the paragraphs "One packet" and "The largest value" (with the paragraph in brackets after it), and the paragraph "Labels".

The comparison of D with the fall of S_BH and the constants stay. The paragraphs on c stay as an explanation; the proof uses the packets c of section 4, with a cut where Γ is small instead of the factor (1 − B*B)^{−1/2}. The changes in `proof.md` that follow from this text are listed, with the old wording, in `revision1/changes.md`, and those in Part II also at the head of Part II. *The package*, *Step 4* and *the proof of Theorem 9* mean here the first version of `proof.md`, before these changes. The scripts `checks/…` are in the folder `revision1/checks/`.

Units G = ħ = c = k_B = 1. Notation as in the package: r_h = 2M, T_H = 1/(8πM), n = 1/(e^{ω/T_H} − 1), g(x) = (x+1) ln(x+1) − x ln x, r′ = [f, a*] with |r′|² = 1 − Γ, S₀ = 4πM₀², r₀ = 2M₀, u_P the Page time, R(u) the hole at the time u, N(u) the algebra of the radiation before u. New: N_H = Γn (Hawking's mean number of quanta in an outgoing wave). "Section" and "§", Theorems 1, 2 and 9 and Appendix A refer to `proof.md`; "section" with a small letter refers to this text. A list of symbols is at the end.

## 0. What was missing, and what is proved here

Step 4 bounds the fall of the entropy of the hole, when a packet goes out, by S(fX) − S(X). This is a concave function of the state, so its mean over the packets of a slot is at most its value in the mean state. Step 4 then says that in this mean state ⟨f_i*f_j⟩ depends only on the difference of the times, and that assumption 3 therefore fixes it. With packets on *one* lattice in time (spacing T, or periods of length P) this is not true. The mean over the lattice positions makes the second moments invariant only under shifts by multiples of T (or P). In frequency space ⟨f(ω)*f(ω′)⟩ can then still be different from zero for ω − ω′ = 2πk/T, k ≠ 0, and assumption 3 says nothing about these terms. (Only for packets with sharp band edges, one for every time T in a band of the width 2π/T, no such pair of frequencies lies in the band. The text does not say that this is its basis, and such packets decrease only like 1/t, so that they cannot be separated cleanly in time.)

The repair: the fall of the entropy during a slot does not depend on where the lattice begins. So the bound may be averaged over all offsets s of the lattice. The sum over the lattice positions and the average over the offsets are together an integral over *all* translations in time within the slot (up to its ends), not only over those by multiples of T or P. The second moments are positive matrices, and the bound does not decrease when they increase. So this integral may be extended to all times, beyond the ends of the slot. This leaves only the terms with ω = ω′. These are the mean numbers of quanta at every frequency, which assumption 3 gives (section 6).

The order of the argument: sections 1 and 2 state the assumptions and the packets. Section 3 writes the fall of the entropy in one slot as a sum over periods, for every offset, and bounds each term by strong subadditivity with the reflected packets c, which are constructed in section 4. For given second moments this bound is largest for a Gaussian state, and the largest value is concave and monotone in them (section 5). So the average over the periods and offsets can be taken inside, and it fixes the second moments (section 6, the stationarity step). Sections 7 and 8 bound the errors and evaluate the result for long periods, section 9 bounds the waves that are in no period. Section 10 joins the slots, and section 11 takes the limits and finds the constant.

> **Proposition (one slot).** Let [u_{ν−1}, u_ν] be a slot after the Page time, of the length L (section 1), and let assumptions 1, 2, 3 and 5 and statements 2 and 3 of assumption A2 (mass and recoil of the hole) hold in the form of section 1. Then, for every choice of the parameters in section 2 and of the numbers κ₁ > 0, ε > 0 and b = 0, 1, 2, … in the error terms, for every S₀ above a limit that depends only on these parameters and on how fast the errors in the assumptions vanish, and up to terms that are negligible in the sense of section 1,
>
> S(R(u_{ν−1})) − S(R(u_ν)) ≤ (1+ε₃)(1+κ₁) (L/2π) Σ_α∫dω [g(n) − g((1−Γ_α)n)] + (1+ε₃)(L/2π)[(1+κ₁)Ξ₁ + Ξ₂] + (L/T) Σ_{α∈𝒜} err_α + E_end,  (0.1)
>
> with the explicit error terms (7.4), (8.4), (9.4), (9.5) and (10.4), which are collected in section 11. (κ₁, ε and b may be different for every channel. In front of the sums κ₁ is then the largest of its values.)
>
> **Consequence (lower bound of Theorem 9, constant unchanged).** Under the same assumptions, at every time u after the Page time
>
> S(R(u)) ≥ S(R(u_P)) − (1+κ)[S_BH(u_P) − S_BH(u)] − o(S₀),  κ = 0.04255.  (0.2)

The o(S₀) in (0.2) means: for every δ > 0 there is an S₀(δ) such that the error is at most δS₀ for S₀ > S₀(δ). S₀(δ) depends only on δ, on the rates at which the errors in assumptions 3 and 5 vanish, on the numbers θ_d in (1.3), and on the constants in statements 2 and 3 of A2. *Status:* (0.1) and (0.2) are proved here from the assumptions in the form of section 1; the number κ is a numerical quadrature, as before. (A2 is a hypothesis of Theorem 9 already. Step 4 of II.1 used its statement 3 without naming it, when it said that the position is fixed anew only once in every slot. Its statement 2 is needed here for the mass of the hole, on which Hawking's numbers depend, and its statement 3 to place the packets relative to the hole. Assumptions 3 and 5 are used in the form (3a) to (3d) and (5) of section 1, for packets that are placed relative to the hole. (5) says that the radiation has, up to a small error, the state and the second moments that it would have for commutators that are exactly numbers. If the place and the velocity of the hole are read off from the earlier radiation (the package does this with the place), this form is R7 together with causality, with R7 applied during a whole slot, as the package does. The labels that I prefer are read off after the slot. For them (3a), (3b) and (5) are what assumptions 3 and 5 mean for a hole that moves and whose place is known, and they are assumed in this form. The bound is proved for both kinds of labels, see "The labels of the package" in section 10.)

## 1. The assumptions, in the form in which they are used

A *slot* is a piece [u_{ν−1}, u_ν] of retarded time, in the frame in which the hole was formed at rest at the origin. Its length L lies between S₀^{3/5}r₀ and 2S₀^{3/5}r₀ and is the same for all slots (section 10). The cuts u_ν are fixed; they do not follow the hole. (The recoil moves the hole in the course of time by up to ξ := 524 √(ln S₀) √S₀ r₀, section 10. So the slots have to be much longer than ξ. In the package they are shorter.) M is the mass of the hole at the beginning of the slot in Hawking's calculation, r_h = 2M and T_H = 1/(4πr_h). Only times with S_BH(u) ≥ S₀/50 are considered, because (0.2) is trivial at later times (section 11). S₀ is always so large that ln S₀ ≥ 50. So r_h ≥ r₀/√(ln S₀) in all slots, which is used in some of the bounds.

*Labels.* x stands for the position y and the momentum 𝐩 of *the hole after the slot*. They are read off from what is left when all radiation of the slot has gone out, at a time t_ν between u_ν and u_ν + ξ (section 10; there x has one more, rough component, which is needed only for the exact definition). They are noted together, as accurately as the uncertainty relation allows: the position with the spread S₀^{−1/5}r₀ and the momentum with the spread ½S₀^{1/5}/r₀. p_x is the probability of x (a density; sums over x are integrals). The operators with which x is read off act only on what is left after the slot. So they commute with N(u_ν). For given x the whole is again in a pure state Ψ_x. ⟨…⟩_x and S_x are mean values and entropies in this state. This label costs no entropy, and the next slot starts again from the state without labels (section 10).

*The frame of the hole.* Until the time t_ν the hole moves on the line y + (𝐩/M)(t − t_ν), up to the recoil of the quanta that it still emits. The retarded and the advanced time, the partial waves and the packets of the slot are taken in the inertial frame in which this line is at rest at the origin. I call it the frame x. (Its retarded time differs from the original one in this slot by less than 2ξ, section 10. This is much less than the distance λ := S₀^{11/20}r₀ that the packets keep from the cuts. The vacuum is the same in all inertial frames.)

During the slot the hole leaves the origin of the frame x only by a small distance: by at most 8 S₀^{−1/10}r₀ (rms, along one axis) because of the recoil (statement 3 of assumption A2), and by at most 50 S₀^{−1/5}r₀ because of the uncertainty relation and all smaller effects (section 10). Its mass differs from M by at most ln S₀ Planck masses (statement 2 of assumption A2), a fraction of at most 26 ln S₀/√S₀ of M, and during the slot M falls by less than the fraction S₀^{−2/5}. These small differences are counted to the errors ε₃, ε₅ and δ₅ below. ε₃, ε₅ and δ₅ are the largest values of these errors in all slots, and ε₅ also for all x, all offsets and all periods. For δ₅ the mean value over x, offsets and periods is enough. (Labels with |y| > ξ or |𝐩|/M > 15 √(ln S₀/S₀) have a very small total probability. They are left out, section 10.)

*One-particle functions.* α = (spin, ℓ, m, parity) numbers the partial waves ("channels"). f_α(ω) and a_α(ω), ω > 0, are the annihilation operators of the outgoing and of the incoming waves. For a function ψ of the frequency let

f_α(ψ) = ∫dω ψ(ω)* f_α(ω), so that [f_α(ψ), f_α(χ)*] = ⟨ψ, χ⟩ = ∫dω ψ*χ,  and ψ_t(ω) = e^{iωt}ψ(ω).

ψ_t is the packet ψ, shifted to later times by t. The same for a. I leave out α where it is clear.

*Second moments.* For given x the radiation of the slot has the matrix 𝐆_x of second moments, a positive operator on the one-particle functions:

⟨f(ψ)* f(χ)⟩_x = ⟨χ, 𝐆_x ψ⟩ = ∫∫ dω′dω χ(ω′)* 𝐆_x(ω′, ω) ψ(ω).

It is zero on the functions that do not belong to the slot. *Nothing is assumed about 𝐆_x(ω′, ω) for ω′ ≠ ω:* the emission may be modulated in time, and correlated between different frequencies, in any way.

**(1)** *Free fields, causality.* The commutators of the f among themselves and of the a among themselves are the free ones. The slot adds the modes of a Fock space 𝓕_ν: N(u_ν) = N(u_{ν−1}) ⊗ B(𝓕_ν). (Theorem 1 of the package, for several cuts. 𝓕_ν belongs to the interval between the two cuts. I call the one-particle functions of its modes the functions of the slot. They lie in the slot up to negligible errors, and up to such errors every packet that fits into the slot is among them. The few waves that straddle a cut are in none of the 𝓕_ν. They are taken from the hole at the end, section 10. So in sections 0 to 9 N(u_ν) stands for N(u_P) ⊗ B(𝓕_1) ⊗ … ⊗ B(𝓕_ν), and R(u_ν) for what is left when these modes have gone out.) Waves that come in much later than other waves have gone out commute with them. This is used in (5).

**(2)** *Unitarity.* The whole is in a pure state Ψ, and nothing falls in after the hole has formed: a_α(ψ)Ψ = 0 for all waves that come in later. (For the states Ψ_x this is used only in the form (5).)

**(3)** *Hawking's numbers.* The mean number of quanta per mode at the frequency ω, averaged over the slot and over x, is

N_slot(ω) := (2π/L) Σ_x p_x 𝐆_x(ω, ω).  (1.1)

(𝐆_x(ω,ω)dω is the mean number of quanta in the slot with a frequency in dω, and the slot has (L/2π)dω modes with such a frequency, up to a fraction O(λ/L) at its ends. For every packet ψ of the channel, the mean over all its translates is Σ_x p_x (1/L)∫dt ⟨f(ψ_t)*f(ψ_t)⟩_x = ∫dω |ψ|² N_slot, because ∫dt e^{i(ω−ω′)t} = 2πδ(ω−ω′). Translates that stick out of the slot count here with the part that is inside. So N_slot is a mean number of quanta as in R7: "The outgoing waves have Hawking's mean numbers of quanta at every frequency, on average over the packets of the same kind (partial wave, polarisation) in a slot." The slots of the package are shorter. But if this holds in short slots, it holds in long ones, too, because the hole stays near the origin of the frame x during the whole slot.) Assumption 3 is used in the form (3a) to (3d) below, with ε₃ → 0 for S₀ → ∞. It refers to packets that are placed relative to the hole. R7 does not say how the place of the hole is known. In the package the proof of Theorem 9 takes the place that the earlier radiation shows, and here the place is read off after the slot. The two places are not exactly the same, because the hole recoils during the slot, and Hawking's numbers cannot hold exactly relative to both. So for the labels that are used here (3a) and (3b) are not R7 as the package uses it. They are what assumption 3 ("The hole emits on average the numbers of quanta that Hawking found") means for a hole that moves and whose place is known: with the operators K_x of section 10, which read off x, the average over x of ⟨f(ψ)*f(ψ)⟩_x is the mean value of ∫dx K_x*K_x f(ψ)*f(ψ) in the state Ψ, with ψ taken in the frame x, and this is the number of quanta in a packet that is placed relative to the hole. The form is:
- (3a) N_slot(ω) ≤ (1+ε₃) N_H(ω) in the channels and frequencies of the packets (section 2);
- (3b) Σ_α∫dω h̃_α N_slot ≤ (1+ε₃) Σ_α∫dω h̃_α N_H for the waves that the packets leave out, with the weight h̃_α of section 9, 0 ≤ h̃_α ≤ 3 ln S₀ + 1. (This is (3a), if it holds for all waves. The sum on the right is finite, section 11.)
- (3c) S_BH(u_{ν−1}) − S_BH(u_ν) ≥ (1−ε₃) σ L/r_h with σ := (r_h/2π) Σ_α∫dω Γ_α n ω/T_H = 1.884·10⁻³ (the fall of S_BH by the energy of these quanta).
- (3d) (only for what happens near the cuts, and for the labels that are left out, section 10) The radiation holds fewer than S₀ quanta (in Hawking's calculation 0.17 S₀ in the whole evaporation). As long as S_BH ≥ S₀/50, fewer than √S₀ of them go out in any interval of the length √S₀ r₀ (in Hawking's calculation at most 0.0023 √S₀). (This follows if assumption 3 holds in the short slots of the package.) At most S₀^{1/4} quanta have ω < 2ω₀, ω₀ := S₀^{−1/4}/r₀, or ω > ω₃/2, ω₃ := ln²S₀/(4πr₀). (In Hawking's calculation about 24 quanta have ω < 2ω₀, because N_H falls at least like ω³. Much less than one has ω > ω₃/2: N_H falls like e^{−ω/T_H}, and the rest comes only from the two ends of N(u), where its functions are cut off.) The numbers of quanta are meant in the original frame.

(3a) is needed only for the smeared numbers ∫|ψ|²N_slot of packets ψ that are at most about 2P long, where P is the period of section 2.

*The ends of a slot in the frame x.* The cuts are at fixed times of the original frame. In the frame x their time depends on the direction, by up to 2ξ. So a wave with a small ℓ that is cut there has parts in other channels, also with a large ℓ. And because the functions of a slot are cut off at its ends, it has parts at other frequencies, also at high ones. (For Hawking's radiation these are only about 2·10⁻⁴ quanta with ω > 2/r_h in each slot, but their number decreases only slowly with ω and not like e^{−ω/T_H}.) For such parts N_H is practically zero, and (3a) cannot hold for them alone. But all this concerns only the quanta of the slot that go out less than 4ξ from one of its two ends. By (3d) these are fewer than 5000 √(ln S₀) √S₀ (in Hawking's calculation a fraction of at most 8ξ/L of all quanta). The weight in (3b) is at most 3 ln S₀ + 1, and all quanta of the slot together are of the order S₀^{3/5}. So this adds to ε₃, in (3a) and in (3b), only a constant, which depends on the parameters of section 2, times S₀^{−1/10}(ln S₀)^{3/2}. It vanishes for S₀ → ∞. (The small distance of the hole from the origin of the frame x mixes the channels, too. For Hawking's radiation this concerns only a fraction of the order S₀^{−1/5} of the quanta, and if waves of neighbouring ℓ are correlated, a fraction of the order S₀^{−1/10}. This is a part of ε₃, too.)

**(5)** *Reflection (R7).* Take one x, one offset and one period (section 2). Let f_i, i ∈ 𝓘, be all outgoing packets, in all channels of 𝒜, that go out in the slot later than u_{ν−1} + λ/2 and not later than the last packet of the period, "however early" (R7), and φ_i their one-particle functions. Let a_j, j ∈ J, be the incoming packets that are used for this period in section 4, m successive ones in each channel of 𝒜. (All a_j and the last f_i lie within a time P + k₁T, shorter than r_h ln S₀. λ is defined above, the other letters in section 2.)

R7 says that [f_i, a_j] = 0 and that the [f_i, a_j*] are numbers, "up to errors that are o(1) as a matrix" those of the linear wave equation. As an exact statement this can be true only for a hole that stays at one place. A hole at another place reflects the wave a_j into slightly different waves. So the commutators depend on the position of the hole, and this is an operator. No label can turn it into a number for a whole slot: for a hole of the mass M the positions at two times obey [X̂(t), X̂(t+τ)] = iτ/M. The spin of the hole and the gravitational force between the waves have similar effects. So I assume (5) in a form that allows small operators, as a statement about the state of the radiation:

> An *ideal hole* is a Hilbert space 𝓡° with oscillators f_i (i ∈ 𝓘) and a_j (j ∈ J) for which [f_i, a_j] = 0 and [f_i, a_j*] = B_ij are exactly numbers, with
>
> ‖B − B^lin‖ ≤ ε₅ (norm of the matrix, for the a_j of one channel α),  B^lin_ij = ⟨φ_i, r′_α φ_j⟩ for f_i in the same channel, and 0 for f_i in other channels,  (1.2)
>
> |B_ij| ≤ θ_d, if a_j comes in later than f_i goes out by dT ≥ D₀ := ¼ r_h ln S₀.  (1.3)
>
> (5) For every x, s and period there are an ideal hole and a pure state Ψ° ∈ 𝓗₀ ⊗ 𝓡° with a_jΨ° = 0 that describes the radiation up to a small error δ₅ (𝓗₀ is the Hilbert space of N(u_{ν−1}), and Ψ° has a finite mean number of quanta there, so that all entropies below are finite):
> - (5a) the states ρ° and ρ_x that Ψ° and Ψ_x give to N(u_{ν−1}) together with the f_i, i ∈ 𝓘, have at most the trace distance ½‖ρ° − ρ_x‖₁ ≤ δ₅;
> - (5b) |⟨f(χ)*f(χ)⟩° − ⟨f(χ)*f(χ)⟩_x| ≤ δ₅‖χ‖² for all combinations χ of the φ_i, i ∈ 𝓘.
>
> ε₅ → 0 and δ₅ → 0 for S₀ → ∞. (The error δ₅ may be different for every x, s and period. All bounds below are concave functions of it. So in the results δ₅ stands for its mean value. For a single x one can always reach δ₅ ≤ 1. To see this, take independent oscillators a (in the vacuum state) and b, and let f = B^lin a + (1 − B^linB^lin*)^{1/2} b. This is an ideal hole with the numbers B^lin, and with a suitable Gaussian state of the b the f_i have exactly the second moments that they have in Ψ_x. (1 − B^linB^lin* has an inverse, because the packets are finitely many and |r̂| < 1 at almost every frequency.) So labels x for which the hole is not where it should be add at most their probability to this mean value.)

T is the spacing of the packets. The θ_d are numbers that depend only on the parameters of section 2 and decrease faster than every power of d. (For the explicit bounds let ε₅ ≤ 1/5, which is true for large S₀.)

*Comparison with R7.* R7 says that the commutators are numbers. In the proof of Theorem 9 the packets are placed relative to the hole at the beginning of a slot, "as the earlier radiation" shows it, and R7 is applied during the whole slot, also in slots that last "much longer than in Section 6", "because the hole moves in this time only by about S₀^{−1/4}r_h". In the slots of this text the hole leaves the line that the earlier radiation shows (place and velocity) only by about S₀^{−1/10}r₀. If R7 is applied to them in the same way, (5) follows from it and from the causality in assumption 1, with a negligible δ₅. (If one trusts R7 only in shorter slots, with the place read off anew in each, δ₅ is not negligible but still small, see section 10.) With labels of this kind the proof below gives (0.2), too, with an additional error of only O(S₀^{2/5} ln S₀) (section 10, "The labels of the package"). The labels that I use are read off after the slot, from what is left. They cost no entropy, and A2 shows how accurate they are (section 10). But the operators that read them off commute with the a_j only approximately, and R7 says nothing about this. So for these labels (5) does not follow from R7. It is what R7 means for a hole that moves and whose place is known well enough, and δ₅ stands for what cannot be exact then (it is estimated below). (1.2) is the wording of R7. ε₅ need *not* be small compared with Γ. (1.3) is causality: "Waves that come in much later than the radiation has gone out commute with it" (assumption 1), and "If f_j goes out long before a_k comes in, the amplitude is practically zero, by causality" (R7). R7 alone bounds the errors only as a matrix, which is not enough for the many packets that went out earlier (section 11). (1.3) is a bound and not an exact zero, because packets have tails, and because waves of very low frequency are reflected far outside. For the linear wave equation around a fixed hole it holds with θ_d = |r̂_{−d}|, see (2.4). So τ₁ := Σ_{dT≥D₀}θ_d is smaller than every power of 1/ln S₀, but it need not be smaller than a power of 1/S₀. For this reason the numbers B_ij for *all* earlier packets of the slot are kept in (4.1).

*How large δ₅ should be* (an estimate, which the proof does not use). During the slot the hole is away from the origin of the frame x by a distance ŷ of about S₀^{−1/10}r₀. There it emits and reflects waves that are displaced by ŷ. This changes the state of a quantum with ω ~ 1/r₀ by about |ŷ|/r₀. Only the few quanta (about ln S₀ or less) that go out in the period p or less than D₀ before it matter here: the earlier ones have left before the a_j come in, and in Ψ° they may be as they are in Ψ_x. The operators with which x is read off commute with the a_j only approximately: a quantum that is absorbed changes the momentum of what is left by about 1/r₀ and its position at the time t_ν by about S₀^{−2/5}r₀. Both are about the fraction S₀^{−1/5} of the spread with which x is noted, so this changes the state on average over x by about S₀^{−1/5}. The spin and the gravitational force between the waves change the commutators by about S₀^{−1/2} (§7.4.4 of the package). So δ₅ should vanish like S₀^{−1/10}, up to powers of ln S₀. What the proof needs is only δ₅ → 0.

**(A2)** *Mass and recoil of the hole.* To know the mass and the place of the hole, one needs statements 2 and 3 of assumption A2, statement 3 also for short times. A2 says that "energy, momentum and κ̂ of the radiation are distributed in Ψ as in ρ_H", Hawking's state, also between two cuts. Three things that follow from this are used:
- The mass that is left differs from its mean value by at most ln S₀ Planck masses (statement 2: "up to O(√ln S₀) Planck masses").
- The momentum of the quanta that have gone out until a given time is distributed as in Hawking's calculation, as a random walk with one small step for each quantum, and the displacement of the hole follows from it (statement 3). So its variance in a given time is the one that the package computes in Section 5 and Appendix A.
- In every time of S₀^{1/10}r₀ or more the hole sends out less than twice the energy that it sends out on average in Hawking's calculation. (This is statement 3 for short times, because the energy of a quantum is the size of its step. It is said here explicitly, because the list in Section 2 of the package speaks only of a random walk of ~S₀ steps.)

As in the package, the probability of exceptions may be any fixed power of 1/S₀ (S₀^{−4} for all times together is enough here). The hole begins at rest at the origin. The first of the three things is needed because Hawking's numbers and the reflection amplitudes are taken for the mass M of his calculation (the difference is counted to ε₃, ε₅ and δ₅, see above). The other two are needed only for the label x and for the errors that come from the motion of the hole (section 10).

*Negligible errors.* I call a quantity negligible if, for fixed parameters, it is smaller than every power S₀^{−b} when S₀ is large, or if it can be made smaller than any given power by the choice of the number δ in Section 3.1. The packets below are smooth functions of the frequency with a bounded support, so they decrease faster than every power of the time. At the distance λ/4 they are negligible. So a packet of the frame x that lies at least λ/2 away from the ends of the slot is a function of the slot up to a negligible error (section 10). It is replaced by its projection on the functions of the slot, and the packets are orthonormalised with respect to their commutators, which are numbers by (1). So the f_i are exact oscillators, they commute exactly with N(u_{ν−1}), and all entropies refer to exact modes. Negligible errors remain only in the second moments. The number of modes is at most a power of S₀, so by Lemma A(iii) below these errors change the bounds only negligibly, and I do not write them.

## 2. The packets: band, lattice, periods, offsets

*Parameters.* A finite set 𝒜 of channels; a band ω₁ < ω₂; a roll-off η with 0 < η < min(ω₁, W/4), where W := ω₂ − ω₁; a number q with 0 < q < ½ (reflected packets are used only where 1 − |r′|² is above q). They are fixed numbers in units of 1/r_h, the same for all slots, and do not depend on S₀. Until the end of section 11 they do not change.

*Packets.* Let ϑ(x) be a smooth step that does not decrease, 0 for x ≤ 0 and 1 for x ≥ 1, and

w(ω) = sin[(π/2) ϑ((ω−ω₁+η)/2η)] · cos[(π/2) ϑ((ω−ω₂+η)/2η)],  φ(ω) = W^{−1/2} w(ω),  T := 2π/W.  (2.1)

w is smooth, vanishes outside [ω₁−η, ω₂+η], is 1 on [ω₁+η, ω₂−η], and

Σ_k w²(ω+kW) = 1 for every ω (k runs over the integers; at most two terms are different from 0).  (2.2)

The packets of a channel α ∈ 𝒜 are the functions φ_t(ω) = e^{iωt}φ(ω) at the times t = s + iT with integers i: **one packet for every time T = 2π/W, with all frequencies of the band** (for ω₁ = 0.06/r_h, ω₂ = 2.3/r_h this is T = 2.8 r_h). For every offset s they are exactly orthonormal: because e^{ikWT} = 1,

⟨φ_{s+iT}, φ_{s+jT}⟩ = (1/W)∫dω w² e^{iω(j−i)T} = (1/W)∫_{ω₁}^{ω₂}dω Σ_k w²(ω+kW) e^{iω(j−i)T} = δ_ij.  (2.3)

They decrease faster than every power of time. (Packets with sharp band edges would also be orthonormal, but they decrease only like 1/t.) The price is that at the two edges of the band the packets are not complete (section 9).

*Folding.* For a function 𝔪(ω) let 𝔪̂(ω) := Σ_k w²(ω+kW) 𝔪(ω+kW). It has the period W, so 𝔪̂(ω) = Σ_d 𝔪̂_d e^{iωdT}, and as in (2.3)

⟨φ_{s+iT}, 𝔪 φ_{s+jT}⟩ = 𝔪̂_{i−j}, for every s.  (2.4)

I need r̂ (from r′) and N̂ (from N_H). On [ω₁+η, ω₂−η] they are r′ and Γn themselves. Everywhere |r̂| ≤ 1. The matrix of the linear wave equation is B^lin_ij = r̂_{i−j}. r̂ is smooth, so r̂_d decreases faster than every power of d. The projection on all packets with the offset s is

(Π_s ψ)(ω) = w(ω) Σ_k w(ω+kW) e^{−ikWs} ψ(ω+kW).  (2.5)

*Periods and offsets.* Let m := ⌊r_h ln S₀/(4T)⌋ and P := mT ≤ ¼ r_h ln S₀. A *period* consists of m successive packets of every channel in 𝒜. Let t₀ := u_{ν−1} + λ and n_P := ⌊(L−2λ)/P⌋ − 1. For an **offset** 0 ≤ s < P the period p = 1, …, n_P begins at

t_{p,s} := t₀ + (p−1)P + s,  and its packets are φ_i := φ_{t_{p,s}+iT}, i = 1, …, m.  (2.6)

For every s all these packets are orthonormal and lie between u_{ν−1} + λ and u_ν − λ. The ends of the slot that they do not reach are together at most 2λ + 2P long:

L − 2λ − 2P ≤ n_P P ≤ L − 2λ.  (2.7)

The incoming packets a_j := a(φ_j) have the same functions φ_j = φ_{t_{p,s}+jT}, now as functions of the advanced time.

Two whole numbers k₁ and k₂ = 2k₁ ≤ m/4 grow slowly with S₀, for example k₁ = ⌊√m⌋ (for m ≥ 64). The last k₂ packets of a period are treated more simply than the others, and m′ := m − k₂.

## 3. One slot, one offset

Let x and s be given. Let F_p be the system of the packets f_α(φ_i), α ∈ 𝒜, i = 1…m, of the period p, and R_p what is left when the periods 1…p have gone out: R_p is the commutant of N(u_{ν−1}) and F_1, …, F_p. Then R_0 = R(u_{ν−1}) and R_{p−1} = F_p ⊗ R_p. Let G_s consist of the modes of 𝓕_ν that are in none of the periods. They stay in R_p until the end: R_{n_P} = G_s ⊗ R(u_ν). Since everything is reversible, with S(A|B) := S(AB) − S(B),

S_x(R(u_{ν−1})) − S_x(R(u_ν)) = Σ_p S_x(F_p|R_p) + S_x(G_s|R(u_ν)) ≤ Σ_p S_x(F_p|R_p) + S_x(G_s).  (3.1)

**The left side does not depend on s.** (This is the point of the deep review: the sum telescopes for every offset.)

*From the true hole to the ideal hole.* Let 𝓔_p := N(u_{ν−1}) ⊗ B(F_1) ⊗ … ⊗ B(F_{p−1}) be the radiation that has gone out before the period p. Ψ_x is a pure state. So S_x(F_pR_p) = S_x(𝓔_p) and S_x(R_p) = S_x(𝓔_pF_p), and S_x(F_p|R_p) = −S_x(F_p|𝓔_p). In the same way S°(F_p|R°_p) = −S°(F_p|𝓔_p) in the state Ψ° of (5), where R°_p is the commutant of 𝓔_p and F_p on 𝓗₀ ⊗ 𝓡°. By (5a) the two states of 𝓔_pF_p have at most the trace distance δ₅. The conditional entropy S(F_p|𝓔_p) is continuous, with a bound that does not depend on the size of 𝓔_p [Wi, Meta-Lemma 17]. For the m|𝒜| oscillators of F_p, and with the number of quanta in the place of the energy, it gives

S_x(F_p|R_p) ≤ S°(F_p|R°_p) + 8δ₅ m|𝒜| g(2N̄_p/δ₅) + 4g(δ₅),  N̄_p := δ₅ + (m|𝒜|)^{−1} Σ_{f_i∈F_p} ⟨f_i*f_i⟩_x.  (3.2)

(m|𝒜|N̄_p bounds the mean number of quanta of F_p in both states, by (5b). In the notation of [Wi] take ε = δ₅ and ε′ = 2δ₅. Then δ = δ₅/(1+2δ₅) lies between δ₅/2 and δ₅, and 2ε′ + 4δ ≤ 8δ₅. The largest entropy of m|𝒜| oscillators with at most m|𝒜|N̄_p/δ quanta is m|𝒜| g(N̄_p/δ) ≤ m|𝒜| g(2N̄_p/δ₅). With h₂(y) := −y ln y − (1−y) ln(1−y) ≤ g(y) the two other terms are (1+ε′)h₂(ε′/(1+ε′)) = g(2δ₅) ≤ 2g(δ₅) and 2h₂(δ) ≤ 2g(δ₅). For δ₅ = 0 there is no error. For δ₅ > ½ (3.2) is trivial, because in both states |S(F_p|𝓔_p)| ≤ S(F_p) ≤ m|𝒜| g(N̄_p).)

*Strong subadditivity.* S°(F_p|R°_p) can only become larger if R°_p is replaced by a part of it, or by a part of R°_p and of some oscillators in the vacuum state that are correlated with nothing. It also is at most the sum of the same quantities for the parts of F_p. So for any systems C_{pα} of this kind

S°(F_p|R°_p) ≤ Σ_{α∈𝒜} [ S°(F′_{pα}|C_{pα}) + Σ_{i=m′+1}^{m} S°(f_α(φ_i)) ],  (3.3)

where F′_{pα} consists of the packets i = 1…m′ of the channel α. The C_{pα} are now constructed. (The original text does this for each packet with its neighbours X_j. A whole period at once is the same by the chain rule, and it is simpler, because no packet of the period is in the middle.)

## 4. The reflected packets c of the ideal hole

Take one x, s, p, α, and the ideal hole of (5). Its packets a_j, j = 1−k₁, …, m′+k₁, of the channel α act on 𝓡°, so they commute with N(u_{ν−1}). The set 𝓘 of (5) consists of all packets (β, i) of the lattice, β ∈ 𝒜, i ≤ m (counted from the beginning of the period p; i ≤ 0 are earlier packets), that go out later than u_{ν−1} + λ/2. It contains F_1, …, F_p. (The packets before the period p = 1 are in no period; this does not matter.) The *near* ones, with i > −k₁ − ⌈D₀/T⌉, are called 𝓘₀. Let

d_j := a_j − Σ_{i∈𝓘} B_ij* f_i.  (4.1)

Then [d_j, f_i*] = [a_j, f_i*] − B_ij* = 0 and [d_j, f_i] = 0 for i ∈ 𝓘. So **the d_j commute with N(u_{ν−1}) and F_1, …, F_p: they are operators of R°_p**. Moreover [d_j, d_{j′}] = 0 and [d_j, d_{j′}*] = (1 − B*B)_{jj′}, with (B*B)_{jj′} = Σ_i B_ij* B_ij′.

*Cut in Γ.* The original text multiplies by (1 − B*B)^{−1/2}, which is large where Γ is small. Instead let, for ω₁ ≤ ω ≤ ω₂,

y(ω) := ζ(ω) Γ(ω)^{−1/2},  ζ(ω) := ϑ(Γ(ω)/q − 1) ϑ((ω−ω₁)/η − 1) ϑ((ω₂−ω)/η − 1),  (4.2)

and let y be continued with the period W. ζ is 0 where Γ ≤ q, and at a distance ≤ η from the band edges, where the folded functions mix two frequencies. It is 1 where Γ ≥ 2q and ω₁+2η ≤ ω ≤ ω₂−2η. So wherever y is not zero, r̂ = r′ and 1 − |r̂|² = Γ, and everywhere 0 ≤ (1−|r̂|²)^{1/2} y = ζ ≤ 1 and 0 ≤ y ≤ q^{−1/2}. y is smooth and real: y(ω) = Σ_l y_l e^{−iωlT}, and y_l decreases faster than every power of l. Let

e_k := Σ_{|l|≤k₁} y_l d_{k+l}, k = 1…m′;  c_k := (1+ε′)^{−1/2} e_k + Σ_{k′} D_{kk′} v_{k′}.  (4.3)

Here v_1, …, v_{m′} are auxiliary oscillators in the vacuum state, DD* := 1 − C/(1+ε′) with C_{kk′} := [e_k, e_{k′}*], and ε′ is the number in (4.5). This is possible if C ≤ 1 + ε′. Then [c_k, c_{k′}*] = δ_{kk′} and [c_k, c_{k′}] = 0 hold exactly, whatever B is, and the system C_{pα} of these oscillators is of the kind allowed in (3.3).

*Proof of C ≤ 1 + ε′.* For numbers z_1…z_{m′} let z(ω) := Σ_k z_k* e^{iωkT} and γ_j := Σ_k z_k* y_{j−k}* (sum over |j−k| ≤ k₁), so that Σ_j γ_j e^{iωjT} = y_{(k₁)}(ω) z(ω) with y_{(k₁)} = Σ_{|l|≤k₁} y_l* e^{iωlT} (this is y up to the terms with |l| > k₁). Then

Σ_{kk′} z_k C_{kk′} z_{k′}* = ‖γ‖² − ‖Bγ‖².

If B were r̂_{i−j} with *all* rows i, this would be (1/W)∫(1−|r̂|²)|y_{(k₁)}|²|z|²dω ≤ (1+τ_y)² ‖z‖², because (1−|r̂|²)^{1/2} y = ζ ≤ 1 and (1−|r̂|²)^{1/2} ≤ 1. With the tails

τ_y := Σ_{|l|>k₁} |y_l|,  τ_r := Σ_{|d|>k₀} |r̂_d|,  k₀ := min(k₂ − k₁, ⌈D₀/T⌉),  ‖y‖₁ := Σ_l |y_l|,  (4.4)

the rows that are not in 𝓘₀ (i > m, or i ≤ −k₁−⌈D₀/T⌉) contribute at most τ_r²‖γ‖², since for them |i−j| > k₀. The difference between B and B^lin changes ‖Bγ‖² by at most 2ε₅‖γ‖² downwards, and the rows of B in 𝓘 that are not near only increase it. And ‖γ‖ ≤ (q^{−1/2}+τ_y)‖z‖. So C ≤ 1 + ε′ with

ε′ := (1+τ_y)² − 1 + (q^{−1/2}+τ_y)² (τ_r² + 2ε₅). ∎  (4.5)

*Second moments with c.* The a_j and the v_k give zero on Ψ°. Hence each c_k acts on Ψ° like a combination of the f_i. If B were r̂_{i−j} with all rows, and without the cut |l| ≤ k₁, (4.1) and (4.3) would give Σ_l y_l* Σ_i r̂_{i−k−l} φ_i = r̂ y φ_k for this combination. So exactly

c_k Ψ° = −f(r̂ y φ_k + δ_k) Ψ°,  k = 1…m′,  (4.6)

where δ_k is the sum of five errors:
- δ_k¹ = ((1+ε′)^{−1/2} − 1) r̂ y φ_k (normalisation);
- δ_k² = (1+ε′)^{−1/2} r̂ (y_{(k₁)} − y) φ_k (tail of y);
- δ_k³ = −(1+ε′)^{−1/2} Σ_{|l|≤k₁} y_l* Σ_{i∉𝓘₀} r̂_{i−k−l} φ_i (rows that are not near);
- δ_k⁴ = (1+ε′)^{−1/2} Σ_{|l|≤k₁} y_l* Σ_{(β,i)∈𝓘₀} (B − B^lin)_{(β,i),k+l} φ_{β,i} (accuracy of assumption 5);
- δ_k⁵ = (1+ε′)^{−1/2} Σ_{|l|≤k₁} y_l* Σ_{(β,i)∈𝓘∖𝓘₀} B_{(β,i),k+l} φ_{β,i} (commutators with the packets that went out more than D₀ before).

## 5. Three facts about second moments and entropies

Let F and C be systems of finitely many oscillators z_μ, and N the positive matrix N_{μ′μ} = ⟨z_μ* z_{μ′}⟩, with the part N_CC that belongs to C. Let

𝒮(N) := Tr g(N) − Tr g(N_CC).

**Lemma A.**
- (i) For every state with these second moments S(F|C) = S(FC) − S(C) ≤ 𝒮(N).
- (ii) 𝒮 is a concave function of N, it does not decrease when N increases (N ≤ N′ as matrices), and 𝒮(λN) ≤ λ𝒮(N) for λ ≥ 1.
- (iii) 𝒮(N+N′) ≤ 𝒮(N) + Tr g(N′) for positive N′, and Tr g(N′) ≤ d g(Tr N′/d) if N′ acts on d dimensions.

*Proof.* (i) This is the argument of the original text. (That Gaussian states have the largest conditional entropy for given second moments is known; see [WGC] and the paper of Eisert and Wolf quoted there.) Let τ be the Gaussian state with −ln τ = Σ_{μμ′} [ln(1+N^{−1})]_{μμ′} z_μ* z_{μ′} + const. It has the second moments N and the entropy Tr g(N). For every ρ with the same second moments S(τ) − S(ρ) = D(ρ‖τ), and the same holds for C alone with N_CC. The relative entropy of a part is not larger, so S(F|C)_τ − S(F|C)_ρ = D(ρ‖τ) − D(ρ_C‖τ_C) ≥ 0. (Oscillators for which N has the eigenvalue 0 are in the vacuum state in ρ and in τ and can be left out.)
(ii) g(x) = ∫₀¹dϱ ln(1+x/ϱ). So 𝒮(N) = ∫₀¹dϱ [ln det(1+N/ϱ) − ln det(1+N_CC/ϱ)] = ∫₀¹dϱ ln det Σ_ϱ(N), where Σ_ϱ(N) is the Schur complement of the C-part in 1 + N/ϱ. For a vector v of F, ⟨v, Σ_ϱ(N)v⟩ is the minimum over the vectors u of C of ⟨v+u, (1+N/ϱ)(v+u)⟩. This is a minimum of functions that are linear in N and do not decrease with N. So Σ_ϱ(N) is concave and does not decrease, as a matrix, and ln det has the same two properties. The last statement follows from concavity and 𝒮(0) = 0.
(iii) det(1+N+N′) ≤ det(1+N) det(1+N′), because det(1+N+N′)/det(1+N) = det(1+N′^{1/2}(1+N)^{−1}N′^{1/2}) ≤ det(1+N′). And det(1+N_CC+N′_CC) ≥ det(1+N_CC). Insert N/ϱ and N′/ϱ and integrate. The second statement is the concavity of g. ∎

For C = ∅ this says that the entropy of oscillators with the second moments N is at most Tr g(N), and Tr g(N) ≤ Σ_μ g(N_μμ).

## 6. The stationarity step: the average over all offsets

I write ⟨⟨…⟩⟩ for the average over x (with p_x), over the periods p = 1…n_P and over the offsets 0 ≤ s < P (uniformly).

**Lemma B.** Let Z_1, Z_2, … be finitely many fixed one-particle functions with frequencies in the band of the packets, and let N_{μ′μ}(x,t) := ⟨(Z_{μ′})_t, 𝐆_x (Z_μ)_t⟩ be the second moments of these functions, all shifted by the same time t. Then, as matrices,

⟨⟨N(x, t_{p,s})⟩⟩ ≤ (L/n_PP) ∫dω Z_{μ′}(ω)* Z_μ(ω) N_slot(ω) ≤ (1+ε₃)(L/n_PP) ∫dω Z_{μ′}* Z_μ N_H.  (6.1)

*Proof.* When p runs through 1…n_P and s through [0, P), the time t_{p,s} = t₀ + (p−1)P + s runs exactly once through the interval from t₀ to t₀ + n_PP. So

⟨⟨N(x, t_{p,s})⟩⟩ = Σ_x p_x (1/n_PP) ∫_{t₀}^{t₀+n_PP} dt N(x,t).  (6.2)

For every t, N(x,t) is a positive matrix (𝐆_x is positive). So the right side can only become larger if t runs from −∞ to ∞. Then

∫_{−∞}^{∞}dt N_{μ′μ}(x,t) = ∫∫dω′dω Z_{μ′}(ω′)* 𝐆_x(ω′,ω) Z_μ(ω) ∫dt e^{i(ω−ω′)t} = 2π ∫dω Z_{μ′}* Z_μ 𝐆_x(ω,ω).  (6.3)

With (1.1) this is the first inequality. The matrix Z_{μ′}(ω)*Z_μ(ω) is positive for every ω, so (3a) gives the second one. ∎

*What the assumptions fix, and what they need not fix.* In (6.3) all terms 𝐆_x(ω′,ω) with ω′ ≠ ω have dropped out. Assumption 3 is exactly the statement about the terms that remain. Nothing has been assumed about the others. Without the average over s one would have, instead of the integral over t, a sum over t = s + kP. Then Σ_k e^{i(ω−ω′)kP} = (2π/P) Σ_k δ(ω−ω′−2πk/P) leaves also the terms with ω − ω′ = 2πk/P, and these are not fixed by assumption 3. (Example, `checks/check_lattice.py`: if the emission is modulated with the period T of the packets, the bound from one lattice is between 0.97 and 1.03 times the stationary value, depending on s, with the same N_slot. The average over s is below the stationary value.) The inequality in (6.1) goes in the right direction because 𝒮 increases with N. So the ends of the slot, which are missing in (6.2), and the error ε₃ need no two-sided estimate.

*The reference matrix.* Take the 2m′ functions Z_i = e^{iωiT}φ (for the f_i) and Z_{m′+k} = −r̂ y e^{iωkT}φ (for the c_k), i, k = 1…m′, of one channel. By (2.4) the matrix on the right of (6.1) is

N^ref := ∫dω Z_{μ′}* Z_μ N_H = block Toeplitz matrix of m′ × m′ blocks (1/W)∫_{ω₁}^{ω₂}dω e^{iω(j−i)T} 𝖭(ω),
𝖭(ω) = N̂(ω) |v⟩⟨v|,  v = (1, −r̂* y).  (6.4)

It is stationary: it depends only on the difference j − i. Where ζ = 1, N̂ = Γn, r̂ = r′ and y² = 1/Γ. So the only eigenvalue of 𝖭(ω) that is not zero is Γn(1 + (1−Γ)/Γ) = n, and its cc-element is (1−Γ)n. These are the mean values of the original text: a thermal wave b with n quanta, divided by the barrier into f and c.

## 7. The bound for one period, with all errors

For given x, p, s let N° be the matrix of second moments of f_1…f_{m′} and c_1…c_{m′} (one channel) in the state Ψ°. By (4.6) N°_{μ′μ} = ⟨f(Z̃_μ)* f(Z̃_{μ′})⟩° with the functions Z̃_i = (Z_i)_t and Z̃_{m′+k} = (Z_{m′+k})_t − δ_k, where t = t_{p,s}. They are combinations of the φ_i, i ∈ 𝓘. So by (5b), as matrices,

N° ≤ N_{x,p,s} + δ₅ 𝖬,  N_{x,p,s} := ⟨Z̃_{μ′}, 𝐆_x Z̃_μ⟩,  𝖬 := ⟨Z̃_{μ′}, Z̃_μ⟩.

N_{x,p,s} contains the true second moments. And Tr 𝖬 ≤ 2m′/q: the functions Z̃_i have the norm 1, and by (4.1) and (4.3) ‖Z̃_{m′+k}‖² ≤ ‖B‖² Σ_l|y_l|² ≤ (1+ε₅)²/q, because Σ_l|y_l|² = (1/W)∫y²dω ≤ 1/q. (1 + (1+ε₅)²/q ≤ 2/q for q ≤ ½ and ε₅ ≤ 1/5.)

Because of |u+v|² ≤ (1+κ₁)|u|² + (1+1/κ₁)|v|²,

N_{x,p,s} ≤ (1+κ₁) N^Z + (1+1/κ₁) N^δ for every κ₁ > 0,  (7.1)

where N^Z belongs to the functions (Z_μ)_t and N^δ to the δ_k alone. From Lemma A(i), monotonicity (A(ii)) and A(iii), S°(F′_{pα}|C_{pα}) ≤ 𝒮(N°) ≤ 𝒮(N_{x,p,s}) + 2m′ g(δ₅/q). So by concavity, (7.1), A(ii), A(iii) and (6.1)

⟨⟨S°(F′_{pα}|C_{pα})⟩⟩ ≤ (1+κ₁)(1+ε₃)(L/n_PP) 𝒮(N^ref_α) + m′ g((1+1/κ₁) a_α) + 2m′ g(δ₅/q),  (7.2)

with a_α := (1/m′) Σ_k ⟨⟨⟨δ_k, 𝐆_x δ_k⟩⟩⟩, the mean number of quanta in the errors of one c.

*Bound for a_α.* Let N̄_α := (1/W)∫dω w² N_H (mean number of quanta in a packet), N̄_𝒜 := Σ_{α∈𝒜} N̄_α, and c̄_α := (1/W)∫_{ω₁}^{ω₂}dω N̂|r̂|²y² (the same for c). Then

a_α ≤ 5(1+ε₃)(L/n_PP) { (ε′/2)² c̄_α + (τ_y² + ‖y‖₁²τ_r²) N̄_α + [ε₅² (q^{−1/2}+τ_y)² (m+k₁+⌈D₀/T⌉)/m′ + |𝒜|‖y‖₁²τ₁²] N̄_𝒜 }.  (7.3)

*Proof.* |δ¹+…+δ⁵|² ≤ 5Σ|δ^j|². The functions δ_k¹, δ_k², δ_k³ are fixed functions, shifted by t_{p,s}. So (6.1) applies to each of them, and it is enough to bound them at every frequency: |δ_k¹| ≤ (ε′/2)|r̂yφ|, |δ_k²| ≤ τ_y|φ|, |δ_k³| ≤ ‖y‖₁τ_r|φ|. δ_k⁴ and δ_k⁵ contain B, which may be different for every x, p and s. δ_k⁴ = Σ_{i∈𝓘₀} Θ_ik φ_i, where Θ is (1+ε′)^{−1/2}(B − B^lin) times the matrix with the elements y*_{j−k}, |j−k| ≤ k₁. The norm of the latter is at most q^{−1/2}+τ_y, so ‖Θ‖ ≤ ε₅(q^{−1/2}+τ_y). Hence Σ_k⟨δ_k⁴, 𝐆_xδ_k⁴⟩ ≤ ‖Θ‖² Σ_{i∈𝓘₀}⟨φ_i, 𝐆_xφ_i⟩, and (6.1) for the single packets φ_i gives the term with ε₅². In δ_k⁵ the coefficient of φ_{β,i} is at most Σ_l|y_l|θ_{k+l−i}, by (1.3). The sum of these numbers over β and i is at most |𝒜|‖y‖₁τ₁. So by the Schwarz inequality ⟨δ_k⁵, 𝐆_xδ_k⁵⟩ ≤ |𝒜|‖y‖₁τ₁ Σ_{β,i}Σ_l|y_l|θ_{k+l−i}⟨φ_{β,i}, 𝐆_xφ_{β,i}⟩. These coefficients do not depend on x, p and s, and (6.1) for every single φ_{β,i} gives the last term. ∎

The packets i > m′ hold on average at most (1+ε₃)(L/n_PP)N̄_α quanta, by (6.1). In the state Ψ° it may be more by δ₅. So S°(f_α(φ_i)) is on average at most (1+ε₃)(L/n_PP) g(N̄_α) + g(δ₅). In (3.2) the average of N̄_p is at most (1+ε₃)(L/n_PP)N̄_𝒜/|𝒜| + δ₅, and δ₅ g(2N̄_p/δ₅) is a concave function of the pair (δ₅, N̄_p). Insert this and (7.2) into (3.3) and (3.2), and multiply by the number of periods n_P. The result for the sum in (3.1), averaged over x and s, is

avg Σ_p S_x(F_p|R_p) ≤ Σ_{α∈𝒜} { (1+ε₃)(L/P) [ (1+κ₁) 𝒮(N^ref_α) + k₂ g(N̄_α) ] + n_P m′ g((1+1/κ₁)a_α) + (L/T) err₅ },

err₅ := 2g(δ₅/q) + (1+ε₃)[8δ₅ g(2 + 2N̄_𝒜/(|𝒜|δ₅)) + (4/m) g(δ₅)]  (err₅ := 0 for δ₅ = 0).  (7.4)

(Here n_Pm ≤ L/T, 2m′ + k₂ ≤ 2m, and g(λx) ≤ λg(x) for λ ≥ 1.) err₅ → 0 for δ₅ → 0 and fixed parameters.

## 8. From one period to the integral over the frequencies

**Lemma C.** Let n̄_α := (1/W)∫_{ω₁}^{ω₂}dω N̂(1+|r̂|²y²), let 𝖭_d := (1/W)∫_{ω₁}^{ω₂}dω 𝖭(ω)e^{−iωdT} be the Fourier coefficients of 𝖭, and H_b := 2Σ_{d>b}(d−b)‖𝖭_d‖² (sum of the squares of the matrix elements). For every ε > 0 and every whole number b ≥ 0

𝒮(N^ref) ≤ m′ s_∞ + 2m′ g(ε) + 2b n̄_α + H_b/ε,  s_∞ := (1/W)∫_{ω₁}^{ω₂}dω [ g(N̂(1+|r̂|²y²)) − g(N̂|r̂|²y²) ].  (8.1)

*Proof.* Let 𝖠 be the operator on the sequences (over all integers i, the sites) with values in ℂ² that has the matrix elements of (6.4) for all i, j. In frequency space it is the multiplication by 𝖭(ω). Let Π be the projection on the sites 1…m′. Then N^ref = Π𝖠Π. Let e_j be the eigenvectors of N^ref with the eigenvalues μ_j. For x, μ ≥ 0, with g′(μ) = ln(1+1/μ) and ln z ≤ z − 1,

0 ≤ g(μ) + g′(μ)(x−μ) − g(x) = x ln(x/μ) − (1+x) ln((1+x)/(1+μ)) ≤ (x−μ)²/μ.  (8.2)

Take the mean value of (8.2) with the spectral distribution of 𝖠 in the vector e_j. Its mean is ⟨e_j, 𝖠e_j⟩ = μ_j. So g(μ_j) ≤ ⟨e_j, g(𝖠)e_j⟩ + ‖(𝖠−μ_j)e_j‖²/μ_j, and (𝖠−μ_j)e_j = (1−Π)𝖠e_j. Use this for μ_j ≥ ε, and g(μ_j) ≤ g(ε) for the others (at most 2m′):

Tr g(N^ref) ≤ Tr Πg(𝖠)Π + 2m′g(ε) + Σ_{μ_j≥ε} ‖(1−Π)𝖠e_j‖²/μ_j.

The first term is m′(1/W)∫Tr g(𝖭)dω = m′(1/W)∫g(N̂(1+|r̂|²y²))dω. In the last term consider first the 2b sites with a distance ≤ b from the period. The vectors 𝖠^{1/2}e_j/√μ_j are orthonormal, since ⟨e_i, 𝖠e_j⟩ = μ_jδ_ij. So for every vector β, by Bessel's inequality, Σ_j|⟨β, 𝖠e_j⟩|²/μ_j ≤ ⟨β, 𝖠β⟩, and these sites contribute at most 2b n̄_α. The sites farther away contribute at most (1/ε) times the sum of the squares of all matrix elements of 𝖠 between them and the period. A distance d > b occurs at most d − b times on each side. This is H_b/ε. For the c alone the left part of (8.2) gives in the same way Tr g(N^ref_cc) ≥ m′(1/W)∫g(N̂|r̂|²y²)dω. ∎

*The integral.* Let 𝔹_α be the frequencies with |ω−ω₁| < 2η or |ω−ω₂| < 2η, and those between ω₁ and ω₂ with Γ_α < 2q. In the rest of the band ζ = 1, N̂ = Γn, and the integrand of s_∞ is g(n) − g((1−Γ)n). In general g(a+b) − g(b) ≤ g(a), so the integrand is at most g(N̂). At a distance < η from the edges N̂ is a mean of N_H(ω) and N_H(ω±W), so there g(N̂) ≤ g(N_H(ω)) + g(N_H(ω±W)), and otherwise N̂ = N_H. Hence

W s_∞ ≤ ∫dω [g(n) − g((1−Γ_α)n)] + ∫_{𝔹_α}dω g(N_H).  (8.3)

(8.1) and (8.3) in (7.4), with m′ ≤ m, n_PP ≤ L, P = mT and W = 2π/T, give

avg Σ_p S_x(F_p|R_p) ≤ (1+ε₃)(1+κ₁)(L/2π) { Σ_α∫dω [g(n) − g((1−Γ_α)n)] + Ξ₁ } + (L/T) Σ_{α∈𝒜} err_α,  Ξ₁ := Σ_{α∈𝒜}∫_{𝔹_α}dω g(N_H),

err_α := (1+ε₃)(1+κ₁)[2g(ε) + (2b n̄_α + H_b/ε)/m] + g((1+1/κ₁)a_α) + (1+ε₃)(k₂/m) g(N̄_α) + err₅.  (8.4)

ε, b and κ₁ may be chosen for every channel so that err_α is small. In front of the sum κ₁ is then the largest of its values.

## 9. The waves that are in no period

G_s contains all waves of the slot that are in no period: the frequencies and the channels outside the packets, the part of the waves at the two band edges that the packets do not contain, and all waves at the two ends of the slot.

*Division.* By Lemma A(i) with C = ∅, S_x(G_s) ≤ Tr g(𝐆_x restricted to G_s). 𝐆_x is zero on all functions that are orthogonal to the functions of the slot. So one may as well restrict it to *all* functions that are orthogonal to the packets of the periods (on a larger space the ordered eigenvalues are not smaller). These are the other packets of the lattice (projection Π_un) and the functions that are orthogonal to the whole lattice (projection Π_s^⊥ := 1 − Π_s; for channels that are not in 𝒜 Π_s^⊥ = 1).

By subadditivity

S_x(G_s) ≤ Tr g(Π_un 𝐆_x Π_un) + Tr g(Π_s^⊥ 𝐆_x Π_s^⊥).  (9.1)

*The packets at the ends.* Only packets at times between u_{ν−1} − λ and u_ν + λ matter, the others do not overlap with the slot. By (2.7) at most D_un := |𝒜|[(4λ+2P)/T + 1] of them are in no period. Together they hold on average not more than all packets of the slot, (1+ε₃)(L/T)N̄_𝒜 quanta. D oscillators with N quanta have at most the entropy D g(N/D) ≤ D[1 + ln(1+N/D)], and this is concave in N. So this part is on average at most

E_un := D_un [1 + ln(1 + (1+ε₃)L N̄_𝒜/(T D_un))].  (9.2)

(For this part nothing has to be assumed about how many quanta come out just at the ends of a slot.)

*The functions orthogonal to the lattice.* Let N_H⁺ := N_H + S₀^{−3} and h_α(ω) := ln(1 + 1/N_H⁺). (The small number S₀^{−3} is there because of the waves in which Hawking's state has practically no quanta. It makes h_α ≤ ln(1+S₀³) ≤ 3 ln S₀ + 1.) For positive matrices 𝖷 and 𝖧, Tr g(𝖷) ≤ Tr ln(1+𝖧) + Tr 𝖷 ln(1+𝖧^{−1}): this says that the relative entropy of the two Gaussian states is not negative. Take 𝖷 = Π_s^⊥𝐆_xΠ_s^⊥, and for 𝖧 the restriction of N_H⁺ to the space 𝒬 of all functions Π_s^⊥ψ, where ψ is a function of the slot (all channels together). The functions in 𝒬 are orthogonal to all packets of the lattice, their frequencies are at least ω_min := ½S₀^{−1/2}/r₀ (section 10), and in the time of the frame x they lie between u_{ν−1} − λ/4 and u_ν + λ/4, up to negligible errors. (ψ lies between the cuts. The times of the two frames differ by less than λ/16, section 10. Π_s spreads a function in time only by a few T, up to negligible tails.) 𝒬 has fewer than S₀^{5/2} dimensions (section 10). So Tr ln(1+𝖧) ≤ Tr 𝖧 ≤ Tr_𝒬 N_H + S₀^{−1/2}. And ln(1+1/𝖧) ≤ (restriction of h to 𝒬). This is Jensen's inequality for the operator convex function ln(1+1/z) = ∫₀¹dϱ/(z+ϱ) [HP, Theorem 2.1]. (Directly: ⟨ψ, (𝖧+ϱ)^{−1}ψ⟩ is the largest value of 2Re⟨ψ, χ⟩ − ⟨χ, (N_H⁺+ϱ)χ⟩ for χ in 𝒬. It can only become larger if χ may be any function, and then it is ⟨ψ, (N_H⁺+ϱ)^{−1}ψ⟩.) So

Tr g(Π_s^⊥𝐆_xΠ_s^⊥) ≤ Tr_𝒬 N_H + S₀^{−1/2} + Tr 𝐆_x Π_s^⊥ h Π_s^⊥.  (9.3)

For the second term use again the average over the offsets. By (2.5), for every function ψ, at every frequency

(Π_s^⊥ψ)(ω) = (1−w²(ω))ψ(ω) − w(ω)Σ_{k=±1} w(ω+kW)e^{−ikWs}ψ(ω+kW),

and at most one of the last two terms is different from zero. In ∫h|Π_s^⊥ψ|²dω the products of different terms vanish in the average over s. So the average over s of Π_s^⊥hΠ_s^⊥ is the multiplication by

h̃(ω) := (1−w²)² h(ω) + w² Σ_{k=±1} w²(ω+kW) h(ω+kW).  (9.4)

h̃ = h outside the band and in the channels that are not in 𝒜, h̃ = 0 for ω₁+η ≤ ω ≤ ω₂−η, and h̃ ≤ h(ω) + h(ω±W) at the edges. By (2.2) h̃ is nowhere larger than the largest value of h. With (1.1) and (3b), the second term of (9.3) is on average ∫dω h̃ Σ_xp_x𝐆_x(ω,ω) = (L/2π)∫dω h̃N_slot, summed over α at most (1+ε₃)(L/2π)Σ_α∫dω h̃_αN_H.

For the first term I need

**Lemma D.** Let Π_𝒱 be the projection on a space 𝒱 of one-particle functions (of all channels) with frequencies ≥ ω_min that lie, up to negligible errors, in a time interval I with λ ≤ |I| ≤ S₀r₀. Let N ≥ 0 be a bounded function with ∫N dω < ∞, and let N_{(α)} be the operator that multiplies the functions of the channel α by N(ω) and those of all other channels by zero. Then, up to a negligible error and for large S₀, Tr Π_𝒱N_{(α)} ≤ ((|I|+λ)/2π) ∫dω N(ω).

*Proof.* (N has to be bounded so that negligible errors in ψ stay negligible.) "ψ lies in I" means, as in Section 3.1, that the field function F_ψ(u) = (2π)^{−1/2}∫dω ω^{−1/2}ψ(ω)e^{−iωu} is zero outside I, in every channel. Let χ(u) be smooth, 1 on I, and 0 at a distance > λ/4 from I. F_ψ = χF_ψ says that ψ = C_χψ, where C_χ acts in every channel by (C_χψ)(ω) := (2π)^{−1/2}∫dω′ χ̌(ω−ω′)(ω/ω′)^{1/2}ψ(ω′), with the unitary Fourier transform χ̌ of χ. So Π_𝒱 = C_χΠ_𝒱C_χ*, and Π_𝒱 is at most the projection on all functions with frequencies ≥ ω_min. Therefore Tr Π_𝒱N_{(α)} = Tr Π_𝒱C_χ*N_{(α)}C_χ ≤ (1/2π)∫dω N(ω)∫_{ω_min}^∞dω′ |χ̌(ω−ω′)|² ω/ω′. Here ω/ω′ ≤ 1 + |ω−ω′|/ω_min and ∫|χ̌|² = ∫χ²du ≤ |I| + λ/2. For the second term: |χ̌(k)| is at most (|I|+λ/2)/(2π)^{1/2} and at most (2/π)^{1/2}/|k|, and it is negligible for |k| ≥ k_max := S₀^{0.01}/λ. So ∫dk|k||χ̌(k)|² ≤ 2/π + (4/π) ln(k_max(|I|+λ/2)/2), up to a negligible error. This is less than 2 ln S₀ for large S₀, and 2 ln S₀/ω_min = 4 √S₀ ln S₀ r₀ is then smaller than λ/2 = S₀^{11/20}r₀/2. ∎

Let 𝒱 be spanned by all functions in 𝒬 and all packets of the lattice between u_{ν−1}−λ and u_ν+λ. (In every channel of 𝒜 these are at least (L+2λ)/T − 1 packets. They are orthogonal to 𝒬.) All these functions lie between u_{ν−1}−2λ and u_ν+2λ. So the part of Tr_𝒬N_H that belongs to the channel α is at most ((L+5λ)/2π)∫N_H dω − [(L+2λ)/T − 1]N̄_α, where the last term is there only for α in 𝒜, and N̄_α/T = (1/2π)∫w²N_H dω. (If a combination Π_s^⊥ψ, with ψ normalised, has a negligible norm, it is left out of 𝒬. It holds only a negligible number of quanta.)

*Result.* With Ξ₂ := Σ_α∫dω [(1−w_α²) + h̃_α] N_H (w_α = 0 for α not in 𝒜) the average over x and s is

avg S_x(G_s) ≤ (1+ε₃)(L/2π) Ξ₂ + (5λ/2π)Σ_α∫dω N_H + N̄_𝒜 + E_un + S₀^{−1/2}.  (9.5)

(h_α grows with S₀ to the limit ln(1+1/N_H). In Ξ₂ the limit is meant. It is an upper bound that does not depend on S₀.)

## 10. The cuts, the label, and the frame of the hole

*Slots.* Let u be the time in (0.2), with S_BH(u) ≥ S₀/50 and u − u_P ≥ S₀^{3/5}r₀. (For smaller u − u_P see the end of this section.) Let n_s be the largest whole number that is not larger than (u−u_P)/(S₀^{3/5}r₀), L := (u−u_P)/n_s, and u_ν := u_P + νL for ν = 0, …, n_s. So S₀^{3/5}r₀ ≤ L < 2S₀^{3/5}r₀. By (3c) S_BH falls by at least (1−ε₃)σL/r_h in each of them. With S_BH = πr_h² and S_BH(u_P) = 0.5975 S₀ the whole time is at most (1−ε₃)^{−1}(2/3)(0.5975)^{3/2}S₀r₀/σ = 163.5 S₀r₀/(1−ε₃), up to a factor 1 + S₀^{−2/5}, because (3c) contains r_h at the beginning of each slot. So there are

n_s ≤ 170 S₀^{2/5} slots (for large S₀).  (10.1)

*The algebras.* N(u_P) and N(u) are the algebras of Section 3.1, with the limits S₀^{−1/2}/r₀ ≤ ω ≤ 2ω₃ and ℓ ≤ ℓ_max = S₀^{1/2+ε} (ε < 1/5). (With other limits, for example S₀^{−b}/r₀ with b > ½, their entropies change only by O(S₀^{1/4} ln S₀): by (3d) the additional waves hold at most S₀^{1/4} quanta, and their number is a power of S₀.) "For several cuts, the algebras of the intervals between them are constructed in the same way and joined. They commute exactly, because field strengths at different u commute." (Section 3.1) 𝓕_ν is the Fock space for the interval from u_{ν−1} to u_ν, constructed with the same limits, and N_ν := N(u_P) ⊗ B(𝓕_1) ⊗ … ⊗ B(𝓕_ν) is what was called N(u_ν) in sections 0 to 9. All these algebras together have fewer than S₀^{5/2} modes. The frequencies in the frames x are at least ω_min = ½S₀^{−1/2}/r₀, because the frames move slowly. A function that lies in the slot, at a distance of at least λ/8 from its ends, and has frequencies between ω₀ and ω₃ and ℓ ≤ ℓ_max, is a function of the slot up to a negligible error: "a packet of frequency ω fits if its distance from both edges exceeds τ and 1/ω by a factor O(ln S₀)" (Section 3.1; τ ~ 20 r_h).

*An algebra for a single cut around N_ν.* Several times below, the algebra of Section 3.1 for a single cut has to contain N_ν exactly. It is then built as follows. Let δ in Section 3.1 be smaller for N(u_P) and for the slots than for the single cut, by a high power of 1/S₀. (If the single cut is not centred at the origin, its limit for ℓ is taken a little larger.) Then the functions of N_ν lie in the space 𝓚 of the functions for the single cut, up to negligible errors. Take the functions in 𝓚 that are orthogonal to the projections of the functions of N_ν on 𝓚. They commute with N_ν up to negligible numbers, and a negligible change makes this exact. Together with N_ν they generate an algebra that differs only negligibly from the one of Section 3.1. Its entropies, too, differ only negligibly, because they are continuous [Wi].

*The label x.* It has to show where the hole is during the slot, much more accurately than to r₀, and it must not disturb the radiation in N_ν. The position and the momentum of everything that is left after the cut u_ν do not show this accurately enough. The cut is centred at the origin, but the hole may be up to ξ away from it. So some of the quanta that the hole has emitted in the last time 2ξ have not yet crossed the cut, and they belong to what is left. They change its momentum and its centre of energy.

How much energy they have, follows from A2 (section 1, (A2)): "energy, momentum and κ̂ of the radiation are distributed in Ψ as in ρ_H", also between two cuts that follow the hole. (The package uses only three statements that follow from this. Here its statement 3 is used for short times, too: the momentum of all quanta that have been emitted until a given time is a random walk with small steps, one for each quantum, and the energy of a quantum is the size of its step.) In a time t ≥ S₀^{1/10}r₀ the hole emits many quanta in many independent waves, if S₀ is large. So it loses less than twice the mean energy in this time, up to a probability that is smaller than every power of 1/S₀. (In Hawking's calculation this probability is at most e^{−t/(10⁴ r_h)}.) This is then true for all such times together, because it is enough to look at a number of them that is a power of S₀. Let t_r be the time that the hole still lives. In a short time t its mass falls on average by the fraction t/(3t_r).

If the hole is at the place X, seen from the centre of a cut at the time u_ν, the last radiation before the cut has gone out at the time u_ν + |X|. The quanta that are then still under way have been emitted within a time 2|X|. So they are less than 2|X| away from the hole, and, if 2|X| ≥ S₀^{1/10}r₀, they have together less than the energy 4|X|·M/(3t_r). Hence the centre of energy of what is left is less than 8|X|²/(3t_r) away from the hole, and its velocity differs by less than 4|X|/(3t_r) from that of the hole. (If one goes back with this velocity to the time u_ν, the distance is there less than 4|X|²/(3t_r).) For |X| = ξ at S_BH = S₀/50, where t_r = 1.0 S₀r₀, the first number is 8·10⁵ ln S₀ r₀. (With isotropic emission the mean shift of the place is zero at the time u_ν, because ∫dΩ/4π 𝐧(𝐧·X)² = 0. But the velocity differs on average by |X|/(9t_r), towards the centre of the cut, because ∫dΩ/4π 𝐧(𝐧·X) = X/3. So during a slot the line of the centre of energy leaves the hole by |X|L/(9t_r). For the rms value of |X| this is at least 0.06 S₀^{1/10}r₀ already at the Page time, much more than r₀ if S₀ is large.) So one cut is not enough, and x is read off in two steps. The algebras N(u_ν) and 𝓝 that are used for this begin before the hole forms, so early that nothing goes out near their beginning. (In Section 3.1 N(u) begins when the hole forms. A quantum that goes out just then may be left. It would shift the centre of energy by up to about 7·10³ r₀ at late times, because it is so far away.)
1. Let 𝐗₀ be the position (in the sense of Newton and Wigner), at the time u_ν, of what is left when all radiation before the cut u_ν has gone out (Section 3.2 of the package, "Labels"). It is noted roughly. Let h(z) ≥ 0 be a smooth function of three variables with ∫d³z h² = 1 that is zero for |z| > S₀^{1/10}r₀. Then ∫d³y₀ h(𝐗₀−y₀)² = 1.
2. For given y₀ let 𝓝 be the algebra of all radiation that arrives before the time t_ν := u_ν + |y₀| in the frame with the origin y₀, that is, with u + 𝐧·y₀ < u_ν + |y₀|, where 𝐧 is the direction. This is Section 3.1 for the shifted origin. It includes all radiation with u < u_ν. When it has gone out, the hole is left. For large S₀ it is then less than 2S₀^{1/10}r₀ away from y₀, up to a probability smaller than S₀^{−3}. (𝐗₀ is at most S₀^{1/10}r₀ away from y₀ and less than 8·10⁵ ln S₀ r₀ away from the hole, and between the two cuts the hole moves by less than 10⁴ ln S₀ r₀.) So besides the hole only the few quanta are left that it has emitted in the last time 4S₀^{1/10}r₀. (Long waves that straddle the second cut are left, too. But a quantum with the frequency ω is then at most about ln S₀/ω away from the hole and shifts 𝐗 only by about ln S₀/M, less than 50 ln S₀ r₀/S₀. Of the quanta with frequencies below the limit of Section 3.1 Hawking's state has on average only about 1.5/S₀.) Let 𝐗 and 𝐏 be position and momentum of what is left now, at the time t_ν (Sections 3.2 and 5 of the package). I take them as an exact canonical pair, [X_a, P_b] = iδ_ab and [X_a, X_b] = [P_a, P_b] = 0, and the components of 𝐗₀ as commuting, too. (The package defines such operators by mean values in the vacuum of the radiation that has gone out. For them this holds up to corrections of about 1/S₀, which do not matter here.) Let |y,𝐩⟩ be the coherent states of these three degrees of freedom, with the mean values y and 𝐩 and with the spread S₀^{−1/5}r₀ of every component of 𝐗.

The complete label is x = (y₀, y, 𝐩), and it is read off with the operators

K_x := (2π)^{−3/2} |y,𝐩⟩⟨y,𝐩| h(𝐗₀−y₀),  ∫d³y₀d³y d³𝐩 K_x*K_x = 1.

*They commute with N_ν.* N(u_ν) and 𝓝 are built around N_ν, as described above. So N_ν is exactly a part of both algebras. 𝐗₀ commutes with N(u_ν), and 𝐗 and 𝐏 commute with 𝓝.

*The label costs nothing.* Let p_x := ‖K_xΨ‖² and Ψ_x := K_xΨ/p_x^{1/2}. K_x commutes with N_ν. So the state of N_ν is the mixture of its states for given x, with the weights p_x, and for given x the whole is in a pure state. Let R(u_ν) be what is left when the modes of N_ν have gone out. As in (3.2), S(R(u_{ν−1})) − S(R(u_ν)) = −S(𝓕_ν|N_{ν−1}), in the state Ψ and in every state Ψ_x. The conditional entropy is a concave function of the state (this is equivalent to strong subadditivity [Wi]). Therefore

S(R(u_{ν−1})) − S(R(u_ν)) ≤ Σ_x p_x [S_x(R(u_{ν−1})) − S_x(R(u_ν))].  (10.2)

The label is used only in this slot. In the next slot one starts again from Ψ. So it does not matter that the labels of different slots do not commute.

*The frame x.* A quantum that leaves a body on the line y + 𝐯(t−t_ν), 𝐯 = 𝐩/M, at the time t_e in the direction 𝐧 arrives at u = t_e − 𝐧·(y + 𝐯(t_e−t_ν)). So the retarded time ũ of the frame x obeys |ũ − u| ≤ |y| + |𝐯|(L+2ξ) + O(𝐯²L) ≤ 2ξ in the slot, if |y| ≤ ξ and |𝐯| ≤ 15 √(ln S₀/S₀). For large S₀ this is smaller than λ/16. The frequencies in the two frames differ by a fraction of about |𝐯| at most. A packet of the frame x has a fixed ℓ and frequencies below ω₂+η. So it has in the original frame only ℓ smaller than about 2(ω₂+η)ξ, that is √S₀ times a power of ln S₀, up to negligible errors, and it lies within the limits of the algebras. Hence the packets of the frame x that are at least λ/2 away from the ends are functions of the slot, up to negligible errors.

*The hole in the frame x.* Between two quanta the momentum of the hole does not change. At a time t < t_ν it was 𝐏 + 𝐏_rad(t), where 𝐏_rad(t) is the momentum of the quanta emitted between t and t_ν. So at the time t the hole was at

𝐗 − (𝐏/M)(t_ν−t) − ∫_t^{t_ν}dt′ 𝐏_rad(t′)/M.

(By statement 3 of assumption A2 the displacement of the hole comes only from the momentum of the quanta it has emitted. Here this is used backwards from t_ν. Section 5 of the package goes back in the same way: the position at an earlier time "is obtained from the position at the cut by going back with the velocity P/M".) The first two terms are the line of the frame x, up to the spread of x in the coherent state. The spread of 𝐏 is ½S₀^{1/5}/r₀, and this gives at most 50 S₀^{−1/5}r₀. The third term commutes with 𝐗 and 𝐏. It is a random walk in the momentum. In the notation of the package (Section 5 and Appendix A) its variance along one axis is at most (d_P/3)(L+2ξ)³/M⁵, and its root is at most 8 S₀^{−1/10}r₀ for S_BH ≥ S₀/50 (0.10 S₀^{−1/10}r₀ at the Page time) if S₀ is large. (These are mean values over x. K_x commutes with N_ν, so on average over x the radiation of the slot has the same state as in Ψ, to which A2 refers. The quanta that go out between the two cuts are not in N_ν. Step 1 changes their momenta together by much less than S₀^{−1/10}/r₀, which does not matter.) There are also parts of the motion that are not random. The quanta of a hole that moves with the velocity 𝐯 carry on average 𝐯 times their energy away. The mass of the hole is not exactly M, but falls during the slot by up to the fraction 0.67 S₀^{−2/5}. And for given 𝐩 the recoil in the slot has a mean value along 𝐩, because 𝐩 contains it. For all labels that are kept these three effects together shift the place during the slot by less than 60 √(ln S₀) S₀^{−3/10}r₀. The quanta that are still under way at the second cut change 𝐗 by less than 11 S₀^{−4/5}r₀ (the bound above with 2S₀^{1/10}r₀ in the place of |X|). They change the velocity by less than 3 S₀^{−9/10}, and this shifts the place during the slot by less than 6 S₀^{−3/10}r₀. Step 1 changes the momentum by about S₀^{−1/10}/r₀, which is much less than the spread of 𝐏. So during the slot the hole is as near to the origin of the frame x as section 1 says.

*Why x is read off from what is left.* The packets have to be placed relative to the hole much more accurately than to r_h, because assumptions 3 and 5 are used relative to it. The earlier radiation shows the place of the hole, too. Every quantum leaves from the place where the hole is, so the centre of its wave shows this place. One quantum shows a component of this place only up to about 2.6 r_h. But the centres of the waves of different quanta commute with each other and with everything that is left, so many quanta can be used together. An estimate, which the proof does not use: the quanta that go out in a time of about 50 √S₀ r₀ show the place up to about 30 S₀^{−1/4}r₀. (In a longer time the random recoil of the hole matters more than the number of quanta.) The error of the velocity then shifts the place during a slot by less than 15 S₀^{−3/20}r₀, and the random part of the recoil of the quanta that have not yet crossed the cut shifts it by less than 300 (ln S₀)^{1/4} S₀^{−3/20}r₀. For large S₀ this is less than the recoil during the slot. (The recoil of the earlier radiation alone would not be enough. It gives the position only as −∫𝐏_rad/M dt. The difference between this and the position is x̂₀ + p̂₀∫dt/M with the initial position x̂₀ and the total momentum p̂₀, and because of the uncertainty relation its spread along each axis is at least 31 r₀ at the Page time or at the end, for every initial state.) So labels from the earlier radiation are possible, and the next paragraph describes them. I prefer to read off x from what is left, because this costs no entropy, and because A2 alone shows how accurate it is.

*The labels of the package.* The proof of Theorem 9 places the packets relative to the hole as the earlier radiation shows it at the beginning of a slot, and applies R7 during the whole slot. One may take assumptions 3 and 5 literally in this form, for the slots of this text. Then x is the place and the velocity of the hole, read off from all radiation before the cut u_{ν−1}, as just described. (The package reads off the mass and the place. It does not need the velocity, because its slots are shorter. Here the mass is known well enough from statement 2 of A2. This radiation does not contain the quanta that are still under way at the cut. So the reading has to include the recoil that they cause on average.) Let 𝓝′ be the algebra N(u_{ν−1}) of Section 3.1 for this single cut, built around N_{ν−1} as described above. It contains also the waves that straddled earlier cuts. x is read off with operators P_x in 𝓝′, Σ_xP_x*P_x = 1, that have at most K results, where K is a power of S₀. Two things change.
- The P_x belong to the earlier radiation and not to what is left. Let R′ be what is left when 𝓝′ and 𝓕_ν have gone out. It is a part of R(u_ν). So S(R(u_{ν−1})) − S(R(u_ν)) = S(𝓕_ν|R(u_ν)) ≤ S(𝓕_ν|R′) by strong subadditivity. The state of 𝓕_ν and R′ is the mixture of its states for given x, and the entropy of a mixture lies between the mean entropy and the mean entropy plus ln K. So in the place of (10.2)

  S(R(u_{ν−1})) − S(R(u_ν)) ≤ Σ_x p_x [S_x(𝓕_νR′) − S_x(R′)] + ln K.  (10.3)

  For given x the bracket is bounded as in sections 3 to 9, with 𝓝′ in the place of N(u_{ν−1}). This label, too, is used only in one slot, and for the next slot one starts again from Ψ. So all labels together cost at most n_s ln K = O(S₀^{2/5} ln S₀).
- The P_x commute with the packets of the slot, and up to negligible operators with the a_j, which come in at least λ/2 later than the cut u_{ν−1} (causality). So a_jΨ_x = 0. R7 is taken literally here, for given x, for a slot of this length and for packets that are placed relative to this line: the commutators are numbers on the smallest space that contains Ψ_x and that 𝓝′, the f_i, the a_j and their adjoints map into itself. (On the whole Hilbert space they cannot be numbers for all x at once, because a hole at another place reflects a wave differently.) This space is the ideal hole of (5), with Ψ° = Ψ_x, and δ₅ is negligible. (The package uses R7 in the same way: "From now on x is given, and the packets are defined relative to this position.") (If they are numbers only up to the recoil during the slot, δ₅ is not negligible, but it still goes to zero, about like S₀^{−1/10}, as estimated in section 1. This is enough for (0.2).)

Everything else stays as it is. So (0.2) follows also from assumptions 1, 2 and R7 (the form of assumptions 3 and 5 in Theorem 9), applied in this way, together with A2, which bounds the set 𝒳 (below).

*Labels that are left out.* Let 𝒳 be the set of the x with |y₀| > ξ, |y| > ξ or |𝐯| > 15 √(ln S₀/S₀). The hole begins at rest at the origin (its initial position and velocity need not be sharp: it is enough that they have no larger values than √S₀ r₀ and 1/√S₀, up to a probability that is much smaller than S₀^{−3}), and its later displacement is a random walk with an rms value of at most 185.2 √S₀ r₀ along one axis. The rms value of the velocity is at most 5.2/√S₀ along one axis. Both limits, ξ and 15 √(ln S₀/S₀), are more than √(8 ln S₀) times as large, and a random walk goes beyond such a limit only with a probability of about S₀^{−4}. The label x belongs to what is left, that is, to the hole together with the quanta that are still under way at the two cuts. These quanta, the size of the cells h and the spread of the coherent states change y₀ by less than S₀^{1/10}r₀ + 8·10⁵ ln S₀ r₀, y by less than r₀ and 𝐯 by less than S₀^{−3/4}, again up to a probability of at most S₀^{−4}. For large S₀ this is much less than the rms values. So, as in the proof of Theorem 2, the set 𝒳 has at most the probability S₀^{−3}. For x in 𝒳 the bracket in (10.2) is at most S_x(𝓕_ν) (Araki–Lieb). With D < S₀^{5/2} modes, fewer than S₀ quanta on average, and the total weight S₀^{−3} this contributes at most S₀^{−1/2}[1 + ln(1+S₀^{3/2})] < S₀^{−9/20} for each slot. In all averages over x in sections 1 to 9 the set 𝒳 is left out. (All bounds increase with the second moments, so this does no harm.)

*Proof of the Proposition.* For given x (3.1) holds for every offset s, and its left side does not depend on s. Average it over s and over x, insert (8.4) and (9.5), and use (10.2). This is (0.1) with

E_end := (5λ/2π)Σ_α∫dω N_H + N̄_𝒜 + E_un + 2S₀^{−9/20}.  ∎  (10.4)

*The waves that straddle a cut.* N(u) is built around N_{n_s}, as described above: N(u) = N_{n_s} ⊗ B(Q), where the Fock space Q belongs to the functions in 𝓚 that are orthogonal to those of N_{n_s}. (If one wants the same δ for N(u_P) and for N(u), S(N(u_P)) changes at most by the entropy of a few waves at the two ends of N(u_P), which is bounded in the same way as S(Q).) The whole is in a pure state. So by the Araki–Lieb inequality

S(R(u_P)) − S(R(u)) = S(N(u_P)) − S(N(u)) ≤ Σ_ν [S(R(u_{ν−1})) − S(R(u_ν))] + S(Q).  (10.5)

(In the sum R(u_ν) is, as everywhere in this text, what is left when N_ν has gone out, also for ν = n_s. This is not R(u), although u_{n_s} = u, because the waves of Q are still left.)

Let ψ be a normalised function of Q. Let w_∗(ω) be smooth, 0 ≤ w_∗ ≤ 1, with w_∗ = 1 for 2ω₀ ≤ ω ≤ ω₃/2 and w_∗ = 0 for ω ≤ ω₀ and ω ≥ ω₃. Let ϱ := ½√S₀ r₀, and let χ(u) be a smooth function, 0 ≤ χ ≤ 1, that is 0 at a distance ≤ ϱ/2 from every cut and from the beginning of N(u), and 1 at a distance ≥ ϱ. As in the proof of Lemma D, C_χ is the multiplication of the field function F_ψ(u) by χ. Since ω₀ϱ = ½S₀^{1/4} is large, C_χw_∗ψ and w_∗C_χ*C_χw_∗ψ are sums of functions that fit between two neighbouring cuts, or before u_P. So up to negligible errors they are functions of N_{n_s}, and ψ is orthogonal to them. Hence ‖C_χw_∗ψ‖² = ⟨w_∗C_χ*C_χw_∗ψ, ψ⟩ is negligible, and ψ = (1−w_∗)ψ + C_{1−χ}w_∗ψ up to a negligible error. Take the sum over an orthonormal basis of Q. With |u+v|² ≤ 2|u|² + 2|v|², all modes of Q together hold on average at most N_Q ≤ 2N_ω + 2N_cut quanta, up to a negligible number. Here N_ω ≤ S₀^{1/4} is the number of quanta with ω < 2ω₀ or ω > ω₃/2, and N_cut := Tr 𝐆_ΨC_{1−χ}w_∗²C_{1−χ}* counts the quanta that go out at a distance less than ϱ from one of the cuts u_0, …, u_{n_s} or from the beginning of N(u) (𝐆_Ψ are the second moments of N(u) in the state Ψ). These are n_s + 2 intervals of the length √S₀ r₀. By (3d) N_cut ≤ 2(n_s+2)√S₀, where the factor 2 is a margin for the smooth edges of the function 1−χ. Altogether N_Q ≤ 2S₀^{1/4} + 4(n_s+2)√S₀ ≤ 700 S₀^{9/10} for large S₀, and with fewer than S₀^{5/2} modes

S(Q) ≤ N_Q[1 + ln(1+S₀^{5/2}/N_Q)] ≤ 1200 S₀^{9/10} ln S₀.  (10.6)

(D oscillators with N quanta have at most the entropy D g(N/D) ≤ N[1 + ln(1+D/N)].)

*Short times.* If u − u_P < S₀^{3/5}r₀, no slots are needed. As above N(u) = N(u_P) ⊗ B(Q), and by (3d) the modes of Q hold fewer than 10 S₀^{3/5} quanta (those that go out between u_P − ϱ and u, those near the beginning, and those with very small or large frequencies). So S(R(u_P)) − S(R(u)) ≤ S(Q) ≤ 1200 S₀^{9/10} ln S₀ holds, too.

## 11. The sum over all slots, the order of the limits, and the constant

By the definition of κ, (L/2π)Σ_α∫dω [g(n) − g((1−Γ_α)n)] = (1+κ)σL/r_h, and by (3c) σL/r_h ≤ (1−ε₃)^{−1}[S_BH(u_{ν−1}) − S_BH(u_ν)]. So by (10.5) the sum of (0.1) over all slots until the time u is

S(R(u_P)) − S(R(u)) ≤ ((1+ε₃)/(1−ε₃)) [(1+κ)(1+κ₁) + κ_par + κ_per] [S_BH(u_P) − S_BH(u)] + E_tot,  (11.1)

κ_par := ((1+κ₁)Ξ₁ + Ξ₂) r_h/(2πσ),  κ_per := (r_h/σT) Σ_{α∈𝒜} err_α,  E_tot := S(Q) + (sum of E_end over all slots).

κ₁ is here, too, the largest of the values chosen for the channels. κ_par depends only on the parameters 𝒜, ω₁, ω₂, η, q (and κ₁), and κ_per also on P, k₁, ε₅ and δ₅, but not on the slot, because everything is measured in units of r_h.

*First S₀ → ∞ with fixed parameters.*
- E_tot = o(S₀): since 4λ+2P+T ≤ 6λ for large S₀, E_un ≤ 6|𝒜|(λ/T) ln S₀, with λ/r_h ≤ S₀^{11/20}(ln S₀)^{1/2}. (5λ/2π)Σ_α∫dω N_H and N̄_𝒜 are smaller. So with (10.1) and (10.6), for large S₀,

  E_tot ≤ 1100 |𝒜|(r_h/T) S₀^{19/20}(ln S₀)^{3/2} + 1200 S₀^{9/10} ln S₀ + 1.  (11.2)

- κ_per → 0: m = ⌊r_h ln S₀/(4T)⌋ → ∞. Take k₁ = ⌊√m⌋, k₂ = 2k₁, b = ⌊√m⌋, ε = 1/m. r̂, y and 𝖭 are smooth and periodic. So τ_y, τ_r, τ₁ and H_b are smaller than every power of 1/m, and ε′ → 0 because ε₅ → 0 and q is fixed. Hence a_α → 0 by (7.3). With κ₁ = a_α^{1/2} the term g((1+1/κ₁)a_α) = g(a_α + a_α^{1/2}) → 0, and κ₁ → 0. The other terms of err_α, 2g(1/m), 2bn̄_α/m, H_b, (k₂/m)g(N̄_α) and err₅, go to zero, too (err₅ because δ₅ → 0 and q is fixed).
- ε₃ → 0.

So for fixed parameters the entropy of the hole falls at most by (1 + κ + κ_par)[S_BH(u_P) − S_BH(u)] + o(S₀), now with κ₁ = 0 in κ_par.

*Then the parameters.* κ_par can be made as small as one likes: g(N) ≤ N[1 + ln(1+1/N)], and Σ_α∫dω N_H(1+h_α) is finite. So one can choose first 𝒜 and [ω₁, ω₂] so large that the contribution of everything outside to Ξ₂ is small. Then let η → 0 and q → 0. The sets 𝔹_α and the edges, on which h̃ is bounded, shrink to sets of measure zero, because Γ_α > 0 for every ω > 0. ∎

This proves (0.2) as long as S_BH(u) ≥ S₀/50. *Later times.* For S_BH(u) < S₀/50 (0.2) is trivial, because the left side is not negative and the right side is: S(R(u_P)) = S(N(u_P)) ≤ S_rad(u_P) + o(S₀) = 0.5975 S₀ + o(S₀), "because independent thermal modes have the largest entropy for given mean numbers of quanta" (assumption 3; step 2 of the short proof), and (1+κ)[S_BH(u_P) − S_BH(u)] ≥ 1.0425 · (0.5975 − 0.02) S₀ = 0.602 S₀. **The constant is unchanged, κ = 0.04255.**

*Other pairs of times.* That the first time is the Page time was used only in the last paragraph. For any two times u′ < u after the Page time with S_BH(u) ≥ δS₀, where δ > 0 is fixed, the same proof gives

S(R(u)) ≥ S(R(u′)) − (1+κ)[S_BH(u′) − S_BH(u)] − o(S₀).  (11.3)

(S₀/50 is the case δ = 1/50. Another δ changes only numbers such as the 8, 50 and 26 in section 1.) The package uses this in Step 5 ("A check on step 3") and in §7.4.4 ("An upper bound without warm surroundings"), where it goes from a time u after the Page time to the end of the evaporation. For this let the second time be the one with S_BH = δS₀. If no remnant is left, the entropy of the hole is then at most that of the radiation that still comes out, 1.4847 δS₀ + o(S₀). So S(R(u)) ≤ 1.0425 S_BH(u) + 0.45 δS₀ + o(S₀) for every δ > 0, and this is the bound of the package.

*Accuracy of assumption 5.* The numbers B_ij may differ from those of the linear wave equation by ε₅, and the radiation may differ from that of an ideal hole by δ₅. ε₅ enters only in the combination ε₅/q (and smaller ones), δ₅ only in err₅, which depends on δ₅/q. q is fixed before S₀ → ∞. So for (0.2) it is enough that both are o(1), together with causality (1.3) for the packets that went out long before. For ε₅ this is what R7 says ("up to errors that are o(1) as a matrix"). (ε₅ alone would not be enough for them: a slot has about S₀^{3/5} packets, and small commutators with very many of them could add up. (1.3) excludes this.) The errors need not be small compared with Γ at all frequencies: where Γ < 2q the packets c are not used, and this costs only κ_par, which goes to zero with q. For a hole of given size ε₅ and δ₅ have to be small compared with the smallest Γ at which one wants to use the packets c. If one stops at a fixed limit, the result is weaker: 1 + κ becomes 1.0427, 1.0438 and 1.0495 without the c at Γ < 10⁻⁶, 10⁻⁵ and 10⁻⁴ (recomputed here; the same numbers as in the package). Here the limit is 2q, and in (8.3) the first integrand is left out where Γ < 2q. The proof of (8.3) allows this, because the integrand of s_∞ is there at most g(N̂). This, too, uses (5) for packets a_j that contain all frequencies of the band. If one wants to assume (5) only for waves with Γ above the limit, the a_j have to be replaced by packets without the other frequencies. I have not worked this out. For this variant the three numbers are numerical values and not proved bounds.

*All errors.*

| Source | where | bound | in the sum over all slots |
|---|---|---|---|
| ends of the slot in the average over the positions | (6.2) → (6.1) | none needed, 𝒮 increases with N | 0 |
| waves at the ends of a slot, in no period | (9.2), (9.5), (10.4) | E_un ≤ 6\|𝒜\|(λ/T) ln S₀; (5λ/2π)Σ_α∫dω N_H + N̄_𝒜 is smaller | 1100 \|𝒜\|(r_h/T) S₀^{19/20}(ln S₀)^{3/2} |
| waves that straddle a cut between two slots | (10.5), (10.6) | few quanta, (3d) | 1200 S₀^{9/10} ln S₀ |
| cuts that are not at a fixed time in the frame x | (3a), (3b), section 1 | few quanta, (3d), and the weight h̃ is at most 3 ln S₀ + 1 | in ε₃ |
| finite width of the packets in time | sections 1, 2, 10 | smaller than every power of 1/S₀ | negligible |
| assumption 3 | (6.1), (9.5), (3c) | factor (1+ε₃)/(1−ε₃) | O(ε₃S₀) |
| accuracy of assumption 5: the numbers B_ij | (4.5), (7.3) | ε₅/q, (ε₅²/q)N̄_𝒜 in a_α | κ_per·S₀ |
| accuracy of assumption 5: commutators that are not exactly numbers (recoil during a slot, spin, gravitational force) | (3.2), (7.2), (7.4) | err₅ | κ_per·S₀ |
| cut-off tails of r̂ and y | (4.4), (7.3) | τ_y, τ_r | κ_per·S₀ |
| commutators with packets that went out more than D₀ before | (1.3), (7.3) | τ₁ | κ_per·S₀ |
| last k₂ packets of a period | (7.4) | (k₂/m) g(N̄_α) | κ_per·S₀ |
| finite length of a period | (8.1) | 2g(ε) + (2bn̄_α + H_b/ε)/m | κ_per·S₀ |
| band edges, other frequencies and channels, Γ < 2q | (8.4), (9.5) | Ξ₁, Ξ₂ | κ_par·S₀ |
| label x: position and momentum of the hole after the slot, read off from what is left | (10.2) | no cost (concavity) | 0 |
| (label x as in the package, read off from the earlier radiation) | (10.3) | ln K for each slot | O(S₀^{2/5} ln S₀) |
| labels that are left out | section 10 | S₀^{−9/20} | less than 1 |
| motion of the hole relative to the frame x | sections 1, 10 | 8 S₀^{−1/10}r₀ (rms) | in ε₃, ε₅ and δ₅ |
| mass of the hole: difference from M, and fall of M during the slot | section 1 | the fractions 26 ln S₀/√S₀ and S₀^{−2/5} of M | in ε₃, ε₅ and δ₅ |

*Which assumption is used where.*

| Assumption | form | where | what it fixes |
|---|---|---|---|
| 1, free fields | (1) | sections 3, 4 | the hole splits exactly into F_p ⊗ R_p, and the packets are exact oscillators |
| 1, causality | (1.3) | (4.6), (7.3) | commutators with the packets that went out long before are small |
| 2, unitarity | pure state, incoming waves empty | (3.1), (3.2), (4.6) | the hole and the radiation have the same entropy; the second moments with c follow from those of f |
| 3, numbers of quanta | (3a) | Lemma B, (6.1) | the diagonal of the second moments, the only part that is left when the average over the offsets is extended to all times, (6.3) |
| 3, the same for the waves in no packet | (3b) | (9.5) | their entropy |
| 3, number of quanta in all, in an interval of the length √S₀r₀, and in very long and very short waves | (3d) | section 10; (3b) at the ends of a slot | the entropy of the waves that straddle a cut |
| 3, energy | (3c) | (10.1), (11.1) | the fall of S_BH in a slot, and the number of slots |
| 5, reflection | (5), (1.2) | (3.2), section 4, (7.2), (7.3) | the c exist and belong to the hole; which combination of the f they are |
| A2, statements 2 and 3 | (A2): mass and recoil of the hole, which begins at rest at the origin; statement 3 also for short times | sections 1, 10 | the mass of the hole, up to a small fraction; that the hole stays near the origin of the frame x, where the packets are placed; how little is still under way when the label is read off |

## 12. Numbers

For photons and gravitons, with the greybody factors and the reflection amplitudes computed by an own solver (`checks/barrier.py`, `checks/check_constants.py`; units of r_h), and with the step ϑ(x) = 1/(1 + e^{1/x−1/(1−x)}) for 0 < x < 1:

κ = 0.04255, σ = 1.884·10⁻³. κ_par (with κ₁ = 0) for four choices of the parameters:

| ℓ (photons; gravitons) | ω₁, ω₂ | η | q | T | κ_par |
|---|---|---|---|---|---|
| 1–2; 2–3 | 0.1, 2.0 | 0.05 | 10⁻⁴ | 3.31 | 0.059 |
| 1–2; 2–3 | 0.06, 2.3 | 0.04 | 10⁻⁶ | 2.80 | 0.016 |
| 1–3; 2–4 | 0.04, 2.6 | 0.03 | 10⁻⁸ | 2.45 | 0.0047 |
| 1–3; 2–4 | 0.02, 2.8 | 0.015 | 10⁻¹⁰ | 2.26 | 0.0004 |

κ_per from the explicit bounds, with ε₅ = δ₅ = τ₁ = 0 (P in units of r_h, so ln S₀ = 4P/r_h). In the lines "best" k₁, b, ε and κ₁ are chosen for every P from a grid so that the bound is small (upper bounds, not exact minima); the other lines are for the simple choices of section 11 (k₁ = b = ⌊√m⌋, ε = 1/m, κ₁ = a_α^{1/2}). The cost of κ₁ is included.

| q | choice | P = 10⁵ | 10⁶ | 10⁷ | 10⁸ | 10⁹ |
|---|---|---|---|---|---|---|
| 10⁻⁴ (first line above) | best | 0.14 | 0.019 | 0.0024 | 0.0003 | 0.00004 |
| | section 11 | 720 | 13 | 0.096 | 0.010 | 0.0017 |
| 10⁻⁶ (second line) | best | 0.51 | 0.066 | 0.0083 | 0.0010 | 0.00013 |
| | section 11 | 3·10⁴ | 1400 | 8.8 | 0.016 | 0.0031 |
| 10⁻⁸ (third line) | best | 2.9 | 0.28 | 0.036 | 0.0045 | 0.0006 |
| | section 11 | 8·10⁵ | 6·10⁴ | 2600 | 5.0 | 0.0074 |

With the best choice κ_per falls a little more slowly than 1/P. In these examples (P = 10⁶) ε₅ may be about 10⁻⁵ q and δ₅ about 1.5·10⁻⁹ q to 4·10⁻⁹ q if each of them is to add not more than about 0.001. (For gravitons of even parity r′ has, compared with odd parity, the additional phase (c+6iω)/(c−6iω) with c = (ℓ−1)ℓ(ℓ+1)(ℓ+2). It is included and changes none of the digits.)

**These bounds are made for the limit S₀ → ∞ and not for real holes.** P is at most ¼ r_h ln S₀, and for a solar mass this is 44 r_h. There the explicit bounds say nothing. (The bound (11.2), too, is below 0.01 S₀ only for very large S₀: in the second line of the first table for ln S₀ above about 470.) The values of the package for holes of finite size (κ = 0.0432 for a period of 163 r_h, and so on) are numerical values of S(F|C) in the stationary state for one packet basis, without these error terms. They stay numerical, and nothing here proves them.

## 13. Remarks

- *Single packets.* The original text uses S(f_jX_j) − S(X_j) for single packets with their neighbours. The average over the offsets (then 0 ≤ s < T) works there in the same way. I use whole periods, because then no packet needs neighbours on both sides.
- *The constant cannot become smaller by this argument.* In an exactly solvable hole with the real barrier (one channel; n is multiplied by ω²/(ω²+0.15²), so that few quanta have long waves) and stationary emission the fall of the entropy is 0.993 of the bound (L/2π)∫dω[g(n) − g((1−Γ)n)] (`checks/check_toy.py 0 0`). With an emission that is modulated with the period T it is 0.504 of it (`checks/check_toy.py 0 0.6`). (This is the statement of the package that the bound is reached by thermal, uncorrelated waves b.)
- *Known.* That a random shift with a uniform distribution makes the second moments of a periodically modulated process stationary is textbook knowledge of signal theory (an example is eq. (1) of [KGE] and the text after it). It can be used here because the fall of the entropy of the hole does not depend on this shift, as the deep review noted.
- *Commutators that are not numbers.* The package has a remark on commutators that are operators close to numbers (paragraph in brackets in the proof of Theorem 9): it would be enough that a unitary swap of the c's with auxiliary oscillators changes the state of the radiation only by o(1) in the trace norm, because the conditional entropy S(f_j|f_1…f_{j−1}) is continuous. The form (5) of assumption 5 takes the place of this remark, and (3.2) and err₅ work it out, with the same continuity.
- *What is used but not shown here.* Assumptions 1, 2, 3 and 5, and statements 2 and 3 of assumption A2; Theorem 1 of the package (tensor product), from its Sections 3.2 and 5 that the position and the momentum of what is left are observables that commute with the radiation; that these two have the usual commutator, up to negligible corrections (this is implied there, but not said); strong subadditivity and the monotonicity of the relative entropy [Ru, eq. (3) and Theorem 6]; the continuity of the conditional entropy [Wi, Meta-Lemma 17].

*References* (opened for this text)
- [HP] Hansen, Pedersen, *Jensen's Operator Inequality*, arXiv:math/0204049
- [KGE] Kipnis, Goldsmith, Eldar, *The Distortion Rate Function of Cyclostationary Gaussian Processes*, arXiv:1505.05586
- [Ru] Ruskai, *Inequalities for Quantum Entropy: A Review with Conditions for Equality*, arXiv:quant-ph/0205064 (proofs for finite matrices)
- [WGC] Wolf, Giedke, Cirac, *Extremality of Gaussian quantum states*, arXiv:quant-ph/0509154
- [Wi] Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775

Used without checking a source: that strong subadditivity and the monotonicity of the relative entropy hold also for finitely many oscillators with a finite mean number of quanta (infinite matrices), and the Stone–von Neumann theorem (as in the package).

## 14. Symbols

The scales in time, from short to long, and the limits for the frequency:

| symbol | size | meaning |
|---|---|---|
| T, 1/W, 1/η | fixed multiples of r_h; r₀/√(ln S₀) ≤ r_h ≤ r₀ | distance of the packets, inverse width of the band and of the roll-off |
| P, D₀ | P ≤ D₀ = ¼ r_h ln S₀ | period of the packets; time after which (1.3) is used |
| ϱ | ½√S₀ r₀ | distance from a cut within which a wave may straddle it |
| ξ | 524 √(ln S₀) √S₀ r₀ | largest distance of the hole from its original place |
| λ | S₀^{11/20}r₀ | distance of the packets from the ends of a slot |
| L | between S₀^{3/5}r₀ and 2S₀^{3/5}r₀ | length of a slot |
| u − u_P | at most 164 S₀r₀ | time after the Page time, at most 170 S₀^{2/5} slots |
| ω₀, ω₃ | S₀^{−1/4}/r₀, ln²S₀/(4πr₀) | waves outside these limits hold almost no quanta |
| ω_min | ½S₀^{−1/2}/r₀ | smallest frequency of the functions of a slot in the frames x |

The other symbols, in the order of their first use:

| symbol | meaning | where |
|---|---|---|
| ν, u_ν; N(u_ν), R(u_ν) | number of the slot, its end; radiation in the slots until then together with N(u_P), and what is left | 0, 1, 10 |
| x = (y₀, y, 𝐩), p_x, Ψ_x, ⟨…⟩_x, S_x; t_ν | label (rough position, position and momentum of the hole after the slot), its probability, state, mean values and entropies for given x; time at which x is read off | 1, 10 |
| α; f_α(ψ), a_α(ψ); ψ_t | channel; outgoing and incoming wave with the function ψ; ψ shifted in time by t | 1 |
| 𝐆_x(ω′, ω) | second moments of the radiation of the slot | 1 |
| N_H = Γn, N_slot(ω) | mean number of quanta per mode: Hawking's, and the one in the slot | (1.1) |
| ε₃; ε₅, δ₅ | errors in assumption 3; errors in assumption 5 (numbers B_ij; state) | 1 |
| Ψ°, ρ°, ⟨…⟩°, S°, 𝓡° | ideal hole: state, mean values, entropies, Hilbert space | (5) in 1 |
| B_ij, B^lin_ij, θ_d, τ₁ | commutators [f_i, a_j*], those of the linear wave equation, bound for late a_j, sum of these bounds | (1.2), (1.3) |
| 𝓘, 𝓘₀, J | outgoing packets until the end of the period; those of them that are near; incoming packets of the period | 1, 4 |
| 𝒜, ω₁, ω₂, η, q, W, T | parameters: channels, band, roll-off, cut in Γ, width of the band, distance of the packets in time | 2 |
| w, φ, φ_t; r̂, N̂, r̂_d | window, packet; folded functions and their Fourier coefficients | (2.1), (2.4) |
| s, m, P, n_P, t_{p,s} | offset, packets in a period, its length, number of periods, beginning of the period p | (2.6) |
| k₁, k₂, m′, k₀ | ranges of the packets c, m′ = m − k₂ | 2, (4.4) |
| Π_s, Π_un, Π_s^⊥ | projections: on all packets with the offset s, on those in no period, on the functions orthogonal to all packets | (2.5), 9 |
| F_p, R_p, G_s, 𝓔_p, C_{pα} | packets of a period, what is left after them, waves of the slot in no period, radiation before the period, packets c | 3 |
| d_j, e_k, c_k, v_k; y(ω), ζ, ε′ | steps from a_j to the c_k; auxiliary oscillators; cut in Γ; normalisation error | 4 |
| τ_y, τ_r, ‖y‖₁; δ_k | tails and size of the cut-off; error of c_k as a combination of the f | (4.4), (4.6) |
| 𝒮(N) | Tr g(N) − Tr g(N_CC), the largest S(F\|C) for the second moments N | 5 |
| ⟨⟨…⟩⟩, N^ref, 𝖭(ω) | average over x, periods and offsets; stationary second moments; their value at one frequency | 6 |
| Z_μ, Z̃_μ; N°, N_{x,p,s}, 𝖬; N^Z, N^δ | functions that belong to the f_i and the c_k, without and with the errors δ_k; second moments of the f_i and c_k in the state Ψ°, the same with 𝐆_x, scalar products of the functions Z̃_μ; the two parts of N_{x,p,s}, without errors and of the errors alone | 6, 7 |
| κ₁, a_α, N̄_α, N̄_𝒜, c̄_α, n̄_α | split of the errors, quanta in the errors of a c, mean numbers of quanta in a packet | 7, 8 |
| ε, b, H_b, s_∞, 𝔹_α | parameters and quantities of Lemma C; frequencies without c | 8 |
| N_H⁺, h_α, h̃_α; 𝒬; 𝒱, Π_𝒱, N_{(α)} | N_H + S₀^{−3}, ln(1 + 1/N_H⁺), its average; space of the functions of the slot without the packets; space of functions in Lemma D, the projection on it, N as an operator in the channel α alone | 9 |
| err_α, err₅, Ξ₁, Ξ₂, E_un, E_end, E_tot, κ_par, κ_per | error terms | (7.4), (8.4), (9.2), (9.5), (10.4), (11.1) |
| n_s; 𝓕_ν, N_ν; 𝓚, Q, N_Q, N_ω, N_cut; w_∗ | number of slots; Fock space of a slot, algebra of the radiation in the slots; functions of the algebra for a single cut, waves of N(u) in no slot, the number of quanta in them and its two parts; cut-off at ω₀ and ω₃ | 10 |
| K_x, 𝐗₀, h, 𝓝, 𝐗, 𝐏; ũ, 𝐧; 𝒳 | operators with which x is read off; position of what is left after the cut u_ν, cells for it, radiation before the cut centred at y₀, position and momentum of what is left then; retarded time of the frame x, direction; labels that are left out | 10 |
| P_x, K; 𝓝′, R′ | the same for labels that are read off from the earlier radiation: operators, number of their results; all radiation before the slot, what is left when it and the slot have gone out | 10 |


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

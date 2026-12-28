# PC-8734 · Role of random couplings in replica-wormhole calculations of Hawking entropy

# Part I. Statements, status, scope, related work and checks

This document belongs to a Physics Commons submission on PC-8734.
- **Part I** was written for this submission.
- **Part II** gives verbatim excerpts of the run's write-up `solution/solution.md`, namely the sections on which the claimed results depend. It keeps the run's own numbering. Omitted line ranges are marked, references to omitted material are tagged " [not included]", and the one editorial edit (a section pointer) is listed at its head.

In Part I, "§", "Theorem", "Lemma", "Proposition", "Remark", "Step" and equation numbers refer to Part II, which uses the run's numbering.

**Claim type: partial result.** The problem asks whether, in a fixed-coupling holographic theory with more than two bulk dimensions and propagating matter, the replica-wormhole saddles give the leading small-G_N values of the actual Rényi moments Tr ρ_R^n and of the entropy of the radiation of one evaporating black hole. This submission gives such a derivation only in a special setting, and only at leading order in β/L:
- **the state**: one specified microstate, the one-sided BTZ boundary-state black hole e^{−βH/4}|a⟩⟩ on a circle of length L, opened once and soon after its preparation (waiting time t_w ≪ L);
- **the draining**: the hole is joined transparently to a bath of the same CFT, so it drains at the speed of light into a bath with the same central charge, not by slow evaporation into a few fields;
- **the limit**: the error is a fraction of order (β + t_w)/L of S_0 ~ 1/G_N. So the result holds at leading order in β/L, not at fixed L/β as G_N → 0;
- **the scope**: the derivation holds in **every** unitary two-dimensional CFT with a conformal boundary condition, free ones included. Holographic CFTs such as the D1–D5 CFT are special cases. So agreement with the replica value, and self-averaging over couplings, follow from universal two-dimensional CFT kinematics. They are not evidence about holographic dynamics;
- **the level of rigour**: it is a derivation from stated rules (R1)–(R3) for a CFT with a cutoff, at the level of rigour of theoretical physics, not a mathematical theorem.

## I.1 The result

**Result.** Take any unitary 2D CFT with a conformal boundary condition a. Holographic ones are included, such as the D1–D5 CFT, so the bulk can have three dimensions and propagating matter (for the D1–D5 CFT a condition a as in (H2) below is inferred from supergravity, §2.1). Prepare the one-sided BTZ microstate ψ_a ∝ e^{−βH/4}|a⟩⟩ on a circle of length L, wait a time t_w, and then join the circle transparently, once, to a vacuum bath of the same CFT on a line. Assume the standard CFT rules (R1)–(R3) of §2.1. No averaging over couplings and no dominance of a conformal block or a saddle is assumed. Then, before and after the Page time, every Rényi entropy S_n(R), n = 1, 2, 3, …, equals the replica-saddle value ½(1+1/n)·min{S_rad, S_BH} up to O(c(1+t_w/β)) and a known logarithm λ(t). This is leading order in β/L, not at fixed L/β as G_N → 0. Because the result is universal, self-averaging over couplings is automatic. Fine-tuned pure states with the same mean stress tensor, apart from four pulses, depart from this value at leading order (Proposition 1).

**Hypotheses** (as stated in §2.1 and in the theorems):
- (H1) a unitary two-dimensional CFT with a discrete spectrum, central charge c and fixed couplings;
- (H2) a conformal boundary condition a for which the CFT on an interval with a at both ends has one ground state;
- (H3) the rules (R1)–(R3) of §2.1 for a CFT with a short-distance cutoff ε. They are standard rules of the physics literature, used here as assumptions. The last sentence of (R3) says that replacing one event by a slit changes each S_m only by an additive constant of order c(1+1/m). It is tested numerically (§2.1: free fermions, and the critical three-state Potts chain with matrix-product states), not proved. Theorem 2 uses it only for n ≥ 2. For n = 1, Appendix D.5 replaces it by data processing, if the pulses of the opening have an energy density of at most order c/ε².

**Set-up.** The hole is the CFT on a circle of length L in the state ψ_a ∝ e^{−(β/4)H}|a⟩⟩ (2.8). Its energy is E = πcL/6β², and S_0 = 2sL with s = πc/6β. In a holographic CFT it is a BTZ black hole with one exterior, and space ends on a brane behind the horizon. The bath is the same CFT on an infinite line, in its vacuum. After the time t_w the circle and the line are cut at one point each and joined crosswise (§2.1). At the time t after the opening, R is the line and B the rest of the circle. Then S_rad = 2st, S_BH = S_0 − 2st, and the Page time is t = L/2.

**Main statement: Theorem 2 (§2.3).** For n = 1, 2, 3, … and β ≤ t ≤ L − β,

  ½(1+1/n)·[min{2st, S_0 − 2st − κ_n st_w} + λ(t)] − O(c) ≤ S_n(R_t) ≤ ½(1+1/n)·[min{2st, S_0 − 2st} + λ(t)] + O(c),   (2.9)

with λ(t) = (c/3) log(βt/ε²), κ_1 = 4 and κ_n = 14 for n ≥ 2.
- *Status: derived at the level of theoretical physics from (R1)–(R3), with Lemma 1 (§2.3). The deep review re-derived every step of the proof map in I.3 and found no error. No human has checked it.*
- *Constants.* The constants in O(c) may depend on the CFT, on a and on n. They do not depend on L, β, t, t_w or ε.
- *Uniformity in c.* They are of order c, uniformly in a family of CFTs with c → ∞, only under three further conditions (Remark (vi) of §2.3): the boundary entropy is log g_a = O(c); the strip with a on both sides has few light states (log Z = O(c) for an annulus with sides of the same order); and the constants of the twist fields are of order c, which follows from the other two for a cutoff given by small discs with the condition a. For symmetric orbifolds X^N/S_N, the run shows these conditions for the boundary conditions built from a large irreducible representation of S_N (`check_orbifold.py` checks the statements for N ≤ 10). They fail for other boundary conditions of the same orbifold. At points of a moduli space with a classical gravity dual, only the classical brane actions support them, with no check in the CFT.
- *Reading.* If t_w ≪ L, both bounds give the replica value (2.2), ½(1+1/n)·min{S_rad, S_BH}, up to the common term ½(1+1/n)λ(t) and a fraction of S_0 of order (β + t_w)/L (§2.3, after the theorem). For n = 1 at the Page time, S(R) − λ is at least the fraction 1 − 4t_w/L of S_0/2, up to O(c).
- *n ≥ 2.* For n ≥ 2 the "replica-wormhole value" (2.2) is not computed from bulk saddles of this pure state. It is the value of the mixed hole e^{−βH}/Z, which §5.3 derives in the CFT (Theorem 8(a), up to O(c) for one opening, with the term ½(1+1/m)λ added). §2.1 takes it over for the pure state and says that the bulk solutions for n ≥ 2, which contain the brane behind the horizon, have not been constructed. Theorem 8 itself is not claimed here: Part II contains only its statement and the proof of (a).

**Companion results** (all derived from the same rules; status as for Theorem 2):
- **Theorem 1 (§2.2).** This holds in every CFT and for every pure initial state.
  - (a) S(ρ_X) ≤ S_geo(X) for X = B, R, so S(R_t) ≤ min{S_geo(R_t), S_geo(B_t)}. Here S_geo is the geodesic value (2.3) computed from the mean stress tensor. The proof uses the quantum energy inequality of Fewster and Hollands.
  - (b) S_geo(R_t) − S(R_t) never decreases and S_geo(B_t) − S(R_t) never increases, up to O(Kc log(L/ε)) after K openings. For a uniform energy density, S_geo(R_t) = S_rad and S_geo(B_t) = S_BH to the same accuracy. Hence (2.5): such a hole follows the whole Page curve if and only if its radiation has Hawking's entropy at the Page time.
  - (c) For the first opening, (2.4) holds: S_n(R_t) = S_n(ρ_G) + ½(1+1/n)(c/3) log(2t/ε), where G is a region of the *closed* hole at the time t/2. For n ≥ 2 this rests on (R3); for n → 1 it also follows from data processing alone (Appendix D.5).
- **(2.5a) (§2.2).** For one opening by a literal slit, at every L/β, every c and all 0 < t < L, up to terms that vanish with ε:
  - S(R_t) lies between min{S_geo(R_t), S_geo(B_t)} − Δ and min{S_geo(R_t), S_geo(B_t)};
  - the geodesic lengths are given in closed form;
  - Δ is the shortfall at t = L/2.

  For the hole (2.8), Δ ≤ 4st_w + O(c) (§2.3, "A hole of a fixed size"). Together with Theorem 3, this is the only statement here that holds at fixed L/β. It is one-sided apart from the band Δ.
- **Self-averaging (§2.3, "What an average over couplings would change").** Take any family of CFTs with the same c and any probability measure on it. In the limit L/β → ∞ with t/L and ε/β fixed and t_w/L → 0, (2.9) applies to every member, and Theorem 1(a) bounds S_n(R_t)/S_0 on the whole family. So by dominated convergence the average of S_n(R_t)/S_0 tends to the same replica value. The same is not shown for the logarithm of the average of Tr ρ_R^n, which needs a common bound on the constants.
- **Proposition 1 (§2.5).** In every CFT with a conformal boundary condition, consider the holes (A), in which walls at x = ±w divide the circle (the time reverse of a natural state). They have the same uniform energy density as (2.8), except in four pulses. Their radiation has S_n(R_t) = ½(1+1/n)·2s·r(t) + O(c log(L/ε)) with r(t) = min{t, |t − 2w|, L − t}, for n = 1 at all times and for n ≥ 2 for t ≤ 2w. The holes (B), made of energy eigenstates on the two intervals, obey S(R_t) ≤ 2s·r(t) + O(c log(L/ε)). At the Page time r = |L/2 − 2w|. So in every holographic CFT with a conformal boundary condition there are explicit fine-tuned pure states whose radiation has the entropy ½S_0·|1 − 4w/L| at the Page time, where the replica value is ½S_0. These states depart from the two-saddle value. Whether they answer the problem's second alternative depends on whether the "replica-wormhole prediction" for these states is the two-saddle value (2.2). We do not claim that it is.
- **Theorem 3 (§2.4).** A hole made of two hot intervals is joined at time 0, by literal slits, to two half-line baths. For it, (2.17) gives S_n(R_t) exactly in form, at every L/β, up to one constant C_n for each n and terms that vanish with ε. It uses only (R1) and (R3). This hole is never isolated: the state of hole and bath is a conformal image of the vacuum. The technique is standard (see I.5).

**Also in Part II, not claimed separately.** Remark (i) of §2.3 uses the bounds (2.14) and (2.15) of Step 5 to show the following: for an old hole of this kind (t_w proportional to L, away from multiples of L/2), the moments with n ≥ 2 differ from (2.2) at leading order in every CFT. It is a consequence of the proof of Theorem 2. The deep review lists it among the possibly new points, but we do not add it to the claim.

## I.2 Status labels

| Statement | Where | Status |
|---|---|---|
| Theorem 2 | §2.3 | derived at physics level from (R1)–(R3); Lemma 1 and Steps 1–6 re-derived by the deep review, no error found |
| Lemma 1 (cut and fold) | §2.3 | derived from (R1) and reflection positivity; re-derived by the deep review; the lattice check computes the smallest constant exactly |
| Theorem 1(a), (b), (c) | §2.2, App. D.5 | derived at physics level; (a) rests on the QEI of Fewster–Hollands (math-ph/0412028, Thm 4.1), (c) on (R3) for n ≥ 2 and on data processing for n = 1 |
| (2.5a) | §2.2 | derived for a literal slit, exact up to terms that vanish with ε; tested for free fermions and on small interacting rings (I.6) |
| self-averaging | §2.3 | a consequence of Theorem 2 and Theorem 1(a), by dominated convergence |
| Proposition 1 | §2.5 | derived at physics level; tested for free fermions (I.6) |
| Theorem 3 | §2.4 | exact formula up to one constant per n, from (R1) and (R3); standard technique |
| replica value (2.2) for n ≥ 2 | §2.1, §5.3 | taken over from the mixed hole (Theorem 8(a)); bulk saddles of the pure state not constructed |
| last sentence of (R3) | §2.1 | assumed; tested numerically, not proved; needed only for n ≥ 2 |

## I.3 Proof map of Theorem 2

The map follows the deep review. Theorem 1 is in §2.2 and Appendix D.5; the other steps are in §2.3.

| Step | Content | Status |
|---|---|---|
| (R1)–(R3) | rules for a CFT with a cutoff: tensor factors and finite entropies of regions; twist fields and conical points; the cutoff dependence; dominance of the lowest state in annulus and torus partition functions up to O(c); causality of the opening; replacement of one event by a slit up to O(c(1+1/m)) | assumed; standard except the last sentence of (R3) |
| Theorem 1(a) | D(ρ_X‖τ_X) ≥ 0, where τ_X is the state with the same mean stress tensor obtained from the vacuum by a conformal map; positivity of the solution u by the QEI | derived given (R1) |
| Theorem 1(c) | the map (2.7) removes the bath: S_n(R_t) = S_n of a region of the closed hole at time t/2, plus a known logarithm (2.4) | derived given (R3); for n = 1 also by data processing (App. D.5) |
| Lemma 1 | ρ_I ≤ C·π for the state π of the cut and folded strip, with log C = (c/4) log(β/ε) + O(c): reflection positivity of the rectangle over Q, ‖X‖ ≤ Z(2y)^{1/2}, the folds as conical points of angle π | derived given (R1) and unitarity |
| Step 1 | causality: the region A at the time t_w + t/2 depends only on the points with \|x\| ≤ t_w + t, so the cut can be placed opposite to the link and ρ_A ≤ C·π_A for t ≤ t_1 = L/2 − t_w − β/2 | derived; it uses the whole light cone, not only light rays |
| Step 2, (2.12) | the folded strip is a disc; entropies of π_A as a function φ_n of a cross ratio, with −(c/12)(1+1/n) log(1−χ) + O(c) uniformly in χ | derived given (R1) |
| Step 3 | ρ ≤ Cπ implies domination of eigenvalues, so S_n(ρ) ≥ S_n(π) − (n/(n−1)) log C for n ≥ 2 | elementary |
| Step 4 | n = 1: D ≤ D_2 for the sandwiched Rényi divergence (arXiv:1306.3142, Thm 7). After t_1, D(ρ_G‖τ_G) is monotone as the domain of dependence of G shrinks, which gives the loss 4st_w | derived |
| Step 5 | upper bound for n ≥ 2: Hölder's inequality and positivity of the terms in a torus sum, (2.14), (2.15) | derived given (R1) |
| Step 6 | lower bound for n ≥ 2 after t_1: weighted Hölder inequality (2.15a), a second cut and fold, and a count of circles (2.15b), giving κ_n = 14 | derived given (R1), (R3) |

**Computer-assisted steps.** None of these steps rests on a computation. All numerics are consistency tests (I.6).

## I.4 What is not claimed

- **Not at fixed L/β.** Nothing here gives S_n(R) at leading order as G_N → 0 at a fixed shape L/β. The exceptions are the one-sided inequality (2.5a) with its band Δ, and Theorem 3 for a hole that is never isolated.
- **Not other holes or other draining.** Old holes (t_w comparable with L) are not covered: for them (2.9) leaves a gap κ_n st_w, and Remark (i) shows departures for n ≥ 2. The same holds for many openings, for collapse states and other microstates, and for slow evaporation into a bath that takes only a few fields (a bath with a smaller central charge). None of these is claimed.
- **Not about scrambling or holographic dynamics.** The statements hold for free CFTs too. They do not show that the hole scrambles what fell in, and they do not test what distinguishes a holographic CFT.
- **No bulk saddles for n ≥ 2.** The replica value for n ≥ 2 is taken over from the mixed hole (§2.1, §5.3).
- **Not mathematically rigorous.** The rules (R1)–(R3) are assumptions. The last sentence of (R3) is only tested numerically. The idealisation of "no return" in §1 is not proved either.
- **Uniformity in c at classical-gravity points** is not shown in the CFT (Remark (vi)).
- **Not the coupling-dependent parts** of individual radiation amplitudes, which the problem excludes.
- **Not in this submission.** The run's write-up contains much more than Part II, all of it the run's own work, which the deep review did not audit and which is not shipped: Theorems 4–7, A.1, A.2, B.1 and C.1, Theorem 8 (its statement is in Part II, but it is not claimed), Propositions 2–7, D.1 and D.2, Lemmas 2–4, A.1 and A.2, Corollaries 1 and 2, the Addition to Theorem 2 (2.15c)–(2.15e), and Remarks (iii) (any emission history) and (vii) (several openings) of §2.3. It also contains §2.6 and §§3, 4, 5.1, 5.2, 5.4–5.7, 6 and 7 (among them the results in more than three bulk dimensions, which are conditional on semiclassical inputs (I1)–(I3)), and Appendices A–C, D.1–D.4, E and F. Two paragraphs of §2.3 on an average over the moduli space of free bosons and on six XXZ rings with different anisotropies are also omitted. The deep review found the sentence on the XXZ rings over-read for rings of this size. Part II shows each omitted range. Only §5.3 is excerpted (its set-up, the statement of Theorem 8 and the proof of (a)), because it supplies the n ≥ 2 comparison values.

## I.5 Prior and related work

The run's own discussion of earlier work is its §8, which is not included. The table below replaces it. "Opened" says who opened the source. "The run" means that it is in the run's `sources/` folder and cited in its write-up. "Abstract" means that this packaging opened only the arXiv abstract record.

| Work | What it has | Overlap with this submission | Opened |
|---|---|---|---|
| Calabrese, Cardy, *Evolution of entanglement entropy in one-dimensional systems*, J. Stat. Mech. (2005) P04010, arXiv:cond-mat/0503393 | entanglement entropy after a quench from a pure state that is not an eigenstate, by path-integral methods: linear growth up to t = ℓ/2v, then saturation proportional to ℓ, explained by causality | This is the content of Theorem 2 before the Page time, for an interval on an infinite line. Cardy–Tonni (below, §4.1) name this paper as the first treatment of the global quench from ψ ∝ e^{−(β/4)H}\|b⟩. The pre-Page part of Theorem 2 is not new. What is added is the transfer to a finite ring opened to a bath (Theorem 1(c)) with error control | abstract (this packaging); the state through 1608.01283, §4.1 |
| Cardy, Tonni, arXiv:1608.01283 | entanglement Hamiltonians in 2D CFT (§§1–2, 3.1); §4.1 the global quench, from the state e^{−(β/4)H}\|b⟩ | the form (2.6) of −log τ_X used in Theorem 1(a); the state (2.8) as a quench state | the run; sections checked by this packaging |
| Cardy, *Thermalization and revivals after a quantum quench in CFT*, arXiv:1403.3040 | the quench of a system of finite length L, β ≪ L: for ℓ/2 < t < (L−ℓ)/2 the state of an interval of length ℓ is exponentially close to thermal; revivals at multiples of L/2 in rational CFTs | the closed-hole interval states to which Theorem 1(c) reduces the problem, before the Page time. The run's omitted §2.6 uses its revivals to explain why free fermions reach the loss 4st_w of old holes. The run's Remark (ii) cites it for the exponential approach to a thermal state on an infinite line. That is where the paper derives it (its estimate "assumes L ≫ t, ℓ"); the window of its abstract for a finite system rests on its revival argument | the run; abstract checked by this packaging |
| Hartman, Maldacena, arXiv:1303.1080, §2.2 | the state (2.8) as a black hole formed from a pure state, dual to a sudden quench | the state and its bulk picture | the run; checked by the deep review |
| Cooper, Rozali, Swingle, Van Raamsdonk, Waddell, Wakeham, *Black hole microstate cosmology*, arXiv:1810.10601 | CFT states made by Euclidean evolution from a conformal boundary state, read as black-hole microstates whose behind-the-horizon region ends on an end-of-the-world brane; entanglement entropies of large subsystems can probe this region | exactly the state (2.8) on a circle, with the brane behind the horizon used in §2.3 (one exterior, the brane-tension discussion of Δ, and Remark (vi)). The run did not cite it | abstract (this packaging) |
| Rozali, Sully, Van Raamsdonk, Waddell, Wakeham, arXiv:1910.12836 | BCFT models of evaporating black holes: single-sided BCFT black holes (§4.1); a dynamical case in which the energy of a black hole radiates into systems that start close to their vacuum (§4.2); BCFT microstates of 1810.10601 (§5.1); for higher dimensions, the construction of a BCFT microstate coupled to a bulk CFT bath (§5.2) | the set-up "boundary-state microstate coupled to a bath" of Theorem 2 is proposed there (§5.2, for d > 2), and §4.2 treats a draining black hole. The run's novelty table (§8, not included) summarised this paper as a thermofield double in equilibrium with its radiation, which is incomplete | the run; §§4.1, 4.2, 5.1, 5.2 checked by this packaging |
| Sully, Van Raamsdonk, Wakeham, arXiv:2004.13088, §4 | the two-point function (2.11) at large c, if the vacuum block dominates in one channel; in §4.6, with this assumption, the entropies of an interval in the state \|b, τ₀⟩ (decompactified to a line) and of the radiation of a two-sided BCFT black hole coupled to a bath | Step 2 obtains the needed form without this assumption (Remark (ii)), and Theorem 2 treats the one-sided state on a circle | the run |
| Saad, Shenker, Stanford, Yao, *Wormholes without averaging*, arXiv:2103.16754 | in SYK with fixed couplings, the wormhole saddles persist and depend only weakly on the couplings, while new "half-wormhole" saddles, which are strongly coupling-dependent, restore factorization | the finding that wormhole contributions survive with fixed couplings; this submission reaches an analogous conclusion for one radiation entropy in 2D CFT, by a different route. The deep review names this paper as the source of the problem's last sentence, on coupling-dependent parts. This submission says nothing about half-wormholes | abstract (this packaging) |
| Penington, Shenker, Stanford, Yang, arXiv:1911.11977, §7; Liu, Vardhan, arXiv:2008.01089; Chandra, Hartman, arXiv:2206.03414; Blommaert, Iliesiu, Kruthoff, arXiv:2111.07863 | arguments that no average over couplings is needed for self-averaging quantities such as the Page curve: from the variance (1911.11977), from an equilibrium approximation for a fixed Hamiltonian (2008.01089), from coarse graining of pure states without ensemble averaging, with pure black holes with an end-of-the-world brane behind the horizon among the examples and a Page curve (2206.03414), and from 2D gravity models that factorize (2111.07863, a source of the problem) | the qualitative conclusion "averaging is allowed but not needed" is not new. What is added is a derivation for one specified state of a fixed theory with error bounds | the run |
| Almheiri, Hartman, Maldacena, Shaghoulian, Tajdini, arXiv:2006.06872; Snowmass white paper arXiv:2201.03096 | the problem as posed and restated | none of them treats a fixed theory with more than two bulk dimensions in this way | the run |
| Calabrese, Cardy, arXiv:0708.3750; Shimaji, Takayanagi, Wei, arXiv:1812.01176; Akal, Kusuki, Shiba, Takayanagi, Wei, arXiv:2106.11179 | entropies after half-lines or intervals are joined, from the conformal map of a slit; holographic local quenches; Page curves of moving mirrors | Theorem 3 is a single conformal map plus a BCFT correlator, in the line of these works, and its technique is not new. The slit rule (R3) is credited to 0708.3750, §2 | the run |
| Wall, arXiv:1105.3520; Ecker, Grumiller, van der Schee, Sheikh-Jabbari, Stanzer, arXiv:1901.04499; Mezei, Virrueta, arXiv:1909.00919, eq. (7); Kibe, Mukhopadhyay, Roy, arXiv:2109.09914; Fewster, Hollands, arXiv:math-ph/0412028 | the two-dimensional quantum null energy condition; its saturation in all states dual to vacuum solutions of AdS₃ gravity (1901.04499); the QNEC as a bound on entanglement entropy in quenches, saturated in boundary-state quenches (1909.00919); QNEC bounds on the growth of entanglement in two-dimensional holographic quenches driven by a bath, with a non-saturation of the QNEC that is monotonic in time after the quench (2109.09914); the quantum energy inequality (Theorem 4.1) | Theorem 1(a) is the integrated form of the 2D QNEC (Remark (ii) of §2.2), and its proof uses the QEI. Bounds on entanglement after quenches from the QNEC, and QNEC shortfalls that are monotonic in time, are not new. The new parts are the integrated bound for both parts of a hole that drains into a bath, the monotonicity (b) of both shortfalls, and (c) | the run; QEI checked by the deep review |
| Casini, arXiv:1004.4599; arXiv:2104.04419, Corollary 3.4 | reflection positivity for inequalities between Rényi entropies; removing the coupling between two halves of a Gibbs state of a spin chain at a cost independent of the length (Araki's method) | Lemma 1 is a bound of this kind for pure states of a CFT, with space as time | the run |
| arXiv:1306.3142, Theorem 7 | monotonicity of sandwiched Rényi divergences in α | used in Step 4 | the run; checked by the deep review |

**New, as far as the run's searches and the deep review's own arXiv queries found:**
1. Lemma 1, an operator inequality from cutting and folding the strip;
2. a two-sided bound for all integer moments on a finite ring after a bath opening, with a cutoff-independent O(c) error and no assumption that a block dominates (Theorem 2);
3. Theorem 1, the integrated-QNEC upper bound for both parts of a draining hole with monotone shortfalls, and (2.5a) (QNEC bounds on entanglement after quenches as such are known, see the table);
4. the explicit departing states of Proposition 1;
5. the old-hole statement of Remark (i) (not claimed separately, I.1).

**Not new:** the content of Theorem 2 before the Page time (CC2005, on an infinite line), the technique of Theorem 3, the set-up of a boundary-state microstate draining into a bath (1910.12836), and the conclusion that no average is needed for self-averaging quantities.

**Newer work.** The problem page says its literature search ended on 2026-12-14. This packaging ran three arXiv queries for papers after that date (via export.arxiv.org) and found no paper that derives these results. The closest hits were arXiv:2612.26000, an N-averaging study in SYK posted after that date (the run downloaded it and read its abstract; it has no radiation entropy), and arXiv:2612.04492, on entanglement asymmetry from replica wormholes (submitted on 2026-12-02, so before that date). This packaging read both as abstracts only.

**Physics Commons.** On 2026-12-28 this packaging searched (read-only) for "PC-8734 in:title", "PC-008734" and "8734", and for "replica wormhole", "random couplings", "self-averaging", "Page curve", "BTZ", "boundary state", "Hawking radiation", "averaging", "factorization", "island", "black hole information", "Renyi", "quench", "Calabrese" and "evaporating". There is no earlier submission on PC-8734. The only hit containing "8734" is #8734, which is about PC-5044. Two of our own submissions from the same batch of runs, opened on 2026-12-28 at 07:21Z and 07:23Z, are on other problems and are not used here: #11438 (PC-8730, replica-wormhole saddles in the PSSY model) and #11439 (PC-8732, radiation entropy within an island bound). Two nearby submissions are unrelated in substance:
- #7629 (PC-8732): finite-radius Hawking radiation with a clock-dressed algebra and island thresholds;
- #9380 (PC-40): stability of four-dimensional two-boundary wormholes.

## I.6 Numerical tests

None of these tests is a step of a proof. `verify/run.sh` reruns, with the run's programs (unchanged apart from spaces around the operator `@` on 18 lines; see the head of Part II), the tests of the statements in I.1, and compares every number with the run's stored results (output in `check_output.txt`). The main lines are listed below. "Nothing fitted" means that no constant was adjusted to the curve.
- **Theorem 2 end to end** (`check_theorem2_slit.py`). Free fermions (c = 1): a hole of 320 sites in the state (2.8) with β = 20 and 40 is opened by a literal slit to a ring of 800 sites. The lattice constant K_n comes from the closed ring, so nothing is fitted. For t_w = 0, S_n minus the replica value lies between −0.20 and +0.03 for n = 1, 2, 3. For t_w = β/2 and L/2 ≤ t ≤ L − β (after the Page time, in the range of Theorem 2) it lies between −1.01 and −0.72, −0.76 and −0.53, and −0.67 and −0.43 for n = 1, 2, 3. The loss that Remark (i) gives for free fermions (κ_n = 4), ½(1+1/n)·4st_w, is 1.05, 0.79 and 0.70; for n ≥ 2, (2.9) allows the larger loss with κ_n = 14. The largest S_1 is only 11.2, so this tests constants and the shape, not a large S_0.
- **Lemma 1** (`check_fold.py inequality`). For y = β the smallest possible log C lies between 0.577 (β = 8) and 0.919 (β = 64), below the value of the proof (0.657 to 1.228), independently of L. For y = β/2, the length used in Step 1, it lies between 0.742 (β = 16) and 0.951 (β = 64), below 0.912 to 1.268. When β is doubled from 32 to 64, the value of the proof grows by 0.1751, against (c/4) log 2 = 0.1733. For L = 24 a 700-digit computation gives the same smallest C. For interacting XXZ rings (`check_fold_xxz.py`, Δ = ½ and 1, 30 cases with up to 12 sites), the bound of the proof exceeds the smallest log C by 0.021 to 0.222.
- **Steps 3–6** (`check_fold.py bounds/late/old`, `check_step6.py`). Free fermions, L = 800, β = 20, t_w = 10 (S_0/2 = 20.9). For n = 2, 3 the lower bounds of Step 3 lie below S_n(A) by at most 1.90 and 1.43, the upper bounds of Step 5 above it by at most 0.65 and 0.61. The lower bound of Step 6 also holds, but at this size it lies up to 11.6 and 11.9 below. A test of the t_w-dependence of a quantity in Steps 5 and 6 (`check_fold.py old`) gives growth rates of 0.01732 and 0.02775 per unit time, against the predicted 0.01745 and 0.02793.
- **Interacting rings** (`check_rings.py`). These are exact time evolutions of critical XXZ (Δ = ½, 20 sites; 24 in full mode) and three-state Potts rings (12 sites; 14 in full mode). Theorem 1(c) reduces the problem to the closed ring. The bounds of (2.9) hold. The rings are small (L/β ≤ 3.7 and S_0/2 ≤ 1.9 here), so they test inequalities and constants, not the leading order.
- **Theorem 1(c), (2.4)** (`check_segment.py`). Free fermions (L = 400, β = 20), energy eigenstates and the state (2.8) after three waiting times. For each n, S_n(R_t) − S_n(segment) is the predicted logarithm plus one constant per geometry. The largest deviations from it are 0.08–0.09 for an open chain joined at its end. For a ring cut and joined crosswise they are 0.18, 0.38 and 0.46 for n = 1, 2, 3. For free fermions (2.4) is an identity in the continuum, so these numbers measure lattice corrections.
- **Conformal maps** (`check_maps.py`, `check_pulse.py`, `check_cross_ratio.py`). The maps (2.7), the folded strip, the three slits of Theorem 3 and the rectangle of Proposition 1 are checked with computer algebra and 40–60 digit numbers. On the lattice, (2.11) agrees with the closed form within 0.0018 up to φ_1 = 2.62.
- **(2.5a)** (`check_upper.py`). For free fermions in the state (2.8), with L/β from 0.33 to 19 and four waiting times, S(A) exceeds the smaller geodesic length by at most 0.0059 (lattice effects). The shortfall at the Page time for t_w = 0 and L/β > 3 is 0.229 to 0.236, against Δ = (1/3) log 2 = 0.231. On the interacting rings (`check_upper.py rings`), all XXZ curves lie below the bound. In the 12-site Potts ring, small blocks exceed it by up to 0.137 near t = L/2. The run attributes this to the lattice (its Appendix F.7, not included). `check_upper.py potts 8 10 12` refines the Potts ring at fixed L/β = 2.588. There the excess of a block of about L/4 falls from 0.084 (8 sites) to 0.047 (12 sites), and that of one site from 0.179 to 0.145, while that of two sites rises from 0.084 to 0.093. This supports, but does not prove, that the excess vanishes in the continuum.
- **Theorem 1(a), (b) for energy eigenstates** (`check_single_states.py`). For random eigenstates of free fermions, S(R) stays below the geodesic value up to lattice corrections (at most +0.36), and the shortfalls are monotone up to steps of at most 0.6 in the wrong direction. The sentence of Remark (iii) of §2.2, "at the Page time S(R) is only 52 to 66 % of the geodesic value", holds for the 400-site states (52–66 %). For the 200-site states the ratios are 41–59 %.
- **Proposition 1** (`check_explicit_states.py`). For the hole (A) with w = L/4 (L = 400, β = 20), S_n at the Page time is 4.02, 3.02 and 2.67. With w = L/8 it is 9.65, 7.25 and 6.44. With one constant for each n on each side of t = 2w, the largest deviations from (2.21) are at most 0.12.
- **Theorem 3** (`check_slits.py two`, `check_joined.py`). With literal slits and nothing fitted (L/β = 10), the largest deviations from (2.17) are 0.016, 0.066 and 0.131 for n = 1, 2, 3. With smooth joints and one constant per n they are at most 0.07.
- **Rule (R3), last sentence** (`check_slits.py rule`; `check_rule_potts.py` in full mode). For free fermions, (S_m − S_m of the slit)/(1+1/m) stays between 0.072 and 0.171 for m from 1/4 to 3. Full mode reruns the run's test with matrix-product states for two 72-site critical Potts chains joined by slits of 1, 2 and 4 sites or smoothly. For m ≥ 1/2, smooth minus slit lies between 0.034 and 0.106 times (1+1/m), and the slit agrees with its formula within 0.041 (in our full-mode run every compared file agreed with the stored results; the whole full-mode run took 53 minutes with 6 jobs).
- **§5.3 (mixed hole)** (`check_mixed_strip.py`). Free fermions: the n ≥ 2 comparison values of Theorem 8(a) hold within 0.64 (L = 200) and 0.15 (L = 400).
- **Remark (vi)** (`check_orbifold.py`). The statements on boundary conditions of symmetric orbifolds of T⁴ and Ising hold for N ≤ 10.

## I.7 How this was checked

**Summary.** The proofs were checked only by AI agents: the run's own subagents (the same model as the run), a deep review and an audit by Claude Opus 5.5. No human has read them.

**The run.** Claude Opus 5.6 in Claude Code 2.1.358, at effort max, worked alone in a container from 2026-12-26T20:54:06Z to 2026-12-27T20:49:25Z (23.9 h of a 24 h budget). It wrote and ran the programs of `verify/code/`.
- It launched 22 fresh-context subagents of the same model, among them reviewers of the proofs. The run's own files call some of these checks "independent audits", "a referee" or "an independent reader". They were not independent of the run: they were the same model, and the run wrote their briefs.
- Its log (`log.md`) records the errors that they found and their repairs. The repairs include the step in Theorem 2 that had assumed that all fields move on light rays.

**The deep review** (Claude Opus 5.5 in Claude Code, fresh context).
- It re-derived every step of the proof map in I.3: Lemma 1 line by line, the conical points of the folds, the circle count of Steps 5 and 6, and the coefficient of κ_n.
- It checked the QEI, the monotonicity of sandwiched Rényi divergences and other inputs in the local copies of the sources.
- It wrote its own free-fermion program for Theorem 1(c). Before the Page time the predicted and observed growth agreed (0.4745 against 0.471). After it there was a drift of order 0.1, which the review attributes to the lattice.
- It reran all of the run's programs from a clean copy (17.6 min, 212 result files). On the critical path they agree with the stored results to 2e-9 relative.
- It found no error on the critical path.
- The problems it found are framing problems, handled in this package. The headline under-signalled universality, and the limit is β/L. Three works it had to cite were missing (I.5). Some references were mis-summarised or off (Rozali et al., a section pointer to Cardy–Tonni). The run calls its same-model checks "independent", its novelty claims are too strong, and its write-up is far larger than the claim.
- It did not audit Theorems 4–8 or the other material listed in I.4.

**This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it.
- They built `proof.md` by script. A second script checks that Part II is the run's text with exactly the one listed edit, and that the omitted ranges are the ones marked.
- They reran `verify/run.sh` from empty copies on 6 cores. One run used a pinned Python 3.12.16 environment and one a fresh virtual environment built from `verify/requirements.txt`; both ended as expected, in 95 s and 94 s (`check_output.txt`, and I.6).
- They opened the three works that the review asked for (abstract records), and checked the cited sections of 1608.01283, 1910.12836 and 1403.3040 in the run's local copies.
- They built `trace/` from the redacted session record.

**The audit.** A separate agent (Claude Opus 5.5, fresh context, with no part in the run, the deep review or the packaging) audited this package before submission. It re-derived Lemma 1, Steps 1–6 of the proof of Theorem 2, Theorem 1 (a) and (c) and (2.5a), and compared them with its own free-fermion test; it reran `verify/run.sh full` from an empty copy (41 of 41 files agree, 34 min), checked Part II against the run's file with its own script and rebuilt `trace/` byte for byte. It found no error on the critical path; its corrections (prior work, wording and counts) are in this version.

## I.8 Map of Part II

| Part II | Content | Needed for |
|---|---|---|
| summary heading, §1 Setting | one theory, hole and radiation, no return, conventions (leading order in β/L) | definitions |
| §2.1 | set-up, the rules (R1)–(R3), the leading-order values (2.1), the replica value (2.2), geodesics (2.3) | all statements |
| §2.2 | Theorem 1, (2.5), (2.5a), proofs, Remarks (i)–(iii) | Theorem 1(a), (c) on the critical path; (2.5a) |
| §2.3 (most of it) | the state (2.8), Theorem 2, its reading, a hole of a fixed size, self-averaging, Lemma 1, the proof of Theorem 2 (Steps 1–6), Remarks (i), (ii), (iv)–(vi) | main result |
| §2.4 | Theorem 3 and its proof | companion |
| §2.5 | Proposition 1 and its proof | companion |
| §5.3 (beginning) | set-up, statement of Theorem 8, proof of (a) | n ≥ 2 comparison value of (2.2) |
| Appendix D.5 | Theorem 1(c) by data processing, the first opening, openings that are not slits, constants in Theorem 1(b), later openings | Theorem 1(c) for n = 1; Theorem 2 for n = 1 without the last sentence of (R3) |

## I.9 Sources

These are cited in Part I or Part II and were opened by the run (in its `sources/`), by the deep review or by this packaging (I.5 says which):
- arXiv:cond-mat/0503393, 0708.3750, 1004.4599, 1105.3520, 1105.5165, 1111.6912, 1303.1080, 1306.3142, 1403.3040, 1603.05272, 1608.01283, 1810.10601, 1812.01176, 1901.04499, 1909.00919, 1910.12836, 1911.11977, 2004.13088, 2006.06872, 2008.01089, 2103.16754, 2104.04419, 2106.11179, 2109.09914, 2110.05491, 2110.05509, 2111.07863, 2201.03096, 2206.03414, hep-th/0405152, hep-th/9711200, hep-th/9712251, math-ph/0412028 (https://arxiv.org/abs/<id>);
- read as abstracts in the search for newer work: arXiv:2612.26000, 2612.04492;
- Physics Commons #7629, #9380, #11438, #11439 (and #8734, unrelated).

---

# Part II. The run's write-up: verbatim excerpts on the critical path

*This part consists of excerpts of the run's file `solution/solution.md` (361,853 bytes, 2,103 lines, sha256 f48a85d594b6ea37dc81945dab432a15cfa40522f0806e02183dae81231429ca). These are the sections on which the results of Part I depend. They keep the run's own section, theorem, lemma, remark and equation numbers.*
- *Each omitted range of lines is replaced by one line "[Not included: lines a–b of the run's solution.md, …]".*
- *References inside the copied text to material that is not included carry the tag " [not included]".*
- *The copied text differs from the run's file in one editorial edit, which replaces a passage that occurs exactly once in the original. In the proof of Theorem 1(a) (§2.2), the pointer "(arXiv:1608.01283, Section 3.4)" becomes "(arXiv:1608.01283, Sections 1–2 and 3.1; its Section 4.1 treats the state (2.8))". Section 3.4 of that paper is about an interval at the end of a semi-infinite line. The general statement is in its Sections 1–2 and 3.1, and its Section 4.1 is the global quench from the state (2.8).*

*A script checks that this part equals the run's text with exactly this edit and these tags, and that the omitted ranges are the ones marked.*

*Names and paths.*
- *The run's write-up has its own "Part I. Explicit black holes", "Part II. General theory" and "Part III. Tests, earlier work, status". These names belong to the run's text and do not refer to the parts of this document.*
- *The programs named in the text, such as `check_fold.py`, are in `verify/code/`, as in the run's `solution/code/`. On 18 lines of 9 programs, spaces were put around the matrix-product operator `@`, because an automatic e-mail filter flags matrix products written without spaces; the Python syntax trees are unchanged. `verify/run.sh` reruns the programs listed in Part I, §I.6.*
- *The two figures that the copied text shows are in `figures/`, byte-identical to the run's files.*
- *Part I, §I.8, lists what the excerpts contain. Part I, §I.4, lists the omitted results, which are not claimed.*
- *The status words of the run's text ("proved", "we have not found") are the run's own. Part I gives the status of each claimed statement.*

# Replica wormholes without random couplings: the radiation entropy of one black hole in one theory

*[Not included: lines 2–54 of the run's solution.md, the run's summary, its table of results and its reading guide (Part I of this document replaces them), and the heading "# Part I. Explicit black holes" of the run's write-up.]*

## 1. Setting

*One theory.* The black-hole system has one fixed Hamiltonian, for example that of a holographic CFT. It is coupled to a bath by a fixed coupling, and the bath starts in its vacuum. No parameter of the theory is averaged over in this document, except in Proposition 3 [not included], which is about averages. (The Addition to Theorem 6 [not included] compares many values of one coupling, or many draws of all couplings. It is a statement about most single values or draws.)

*Hole and radiation.* At time t let B be what is left of the black-hole system and R everything that it has emitted. A pure initial state ψ evolves into Vψ ∈ B⊗R, where V = V_t is a fixed isometry. Let ρ_B and ρ_R be the reduced states of Vψ. They have the same nonzero spectrum, so S(R) = S(ρ_R) = S(ρ_B) and Tr ρ_R^n = Tr ρ_B^n. These are the *actual* entropy and moments.

*No return.* What has been emitted does not come back, and the bath modes that reach the hole are fresh, in a fixed pure state. So from t_1 to t_2 the hole evolves by a fixed isometry B → B⊗ΔR, and the radiation grows, R_{t_2} = R_{t_1}ΔR. Discarding ΔR gives a quantum channel on B, called 𝒯_{t_2←t_1} or simply 𝒯. For a quantum field this is the usual description by wave packets, each of which meets the hole once. It is an idealisation, because in the vacuum neighbouring packets are not exactly independent. We expect that this changes entropies by terms that do not matter at leading order, but we have not proved it.

*Mixed hole.* If the initial state is a density matrix ω, the final state is σ = VωV†, with parts σ_B = Tr_R σ and σ_R = Tr_B σ. This is an auxiliary quantity of the same theory. We write H_n = Tr σ_R^n and W_n = Tr σ_B^n. Section 5.1 [not included] explains why H_n is the "Hawking" term and W_n the "wormhole" term of the replica calculation.

*Counting states.* Let H_B be the Hamiltonian of B and N(E) the number of its states with energy at most E. We *define* S_BH(E) := log N(E). In AdS/CFT, B is the CFT itself at all times and N(E) counts CFT states. That log N(E) equals horizon area/4G_N at leading order is standard, and it is input (I1) [not included] below. (In Section 2 and in Theorem 8, for three bulk dimensions, S_BH is the entropy (2.1) of the horizon. After an opening it is smaller than log N(E), because a part of the energy is then in boundary gravitons, and these do not relax.)

*Conventions.* log is the natural logarithm. D(ρ‖τ) = Tr ρ(log ρ − log τ) is the relative entropy, also for positive operators τ that are not normalised. S_n(ρ) = (1−n)^{−1} log Tr ρ^n. B is finite-dimensional (impose an energy cutoff if necessary) with log dim B = O(S_0). "Leading order" means up to o(S_0) in S_0 ~ 1/G_N. In Section 2 and in Theorem 8 it means: up to a fraction of S_0 that vanishes for β/L → 0, uniformly in G_N if the constants in the rules of Section 2.1 are of order c. So at fixed β/L it is a fixed fraction of S_0. In statements at leading order we assume that a single packet changes each of the entropies in question by only o(S_0).

## 2. Explicit black holes in three bulk dimensions

This section contains the main result. It can be read without the later sections.

### 2.1 Set-up

*Hole and bath.* Let the system be a two-dimensional CFT, unitary, with a discrete spectrum, central charge c and fixed couplings. If it is holographic, the bulk has three dimensions and contains propagating matter. An example is the CFT of the D1–D5 system at fixed charges and fixed generic moduli, dual to type IIB string theory on AdS₃×S³×T⁴ (arXiv:hep-th/9711200, Section 4). There the sphere S³ is as large as the AdS₃ (eq. (4.3) of that paper), so the bulk is a six-dimensional gravity theory with propagating gravitons, and the hole is a BTZ hole times S³. (When we say "three bulk dimensions", we count the non-compact ones.) For some results we need a conformal boundary condition a of the CFT. We always take one for which the CFT on an interval with a at both ends has only one ground state. (The world-sheet of such an interval is a *strip*, with the condition a on its two edges.) In this example the existence of such conditions is inferred from supergravity: there are solutions that are read as duals of this CFT on a half-space (arXiv:1111.6912, Sections 4 and 5). They have curvature singularities, which are interpreted as branes.
The hole is this CFT on a circle of length L. The bath is the same CFT on an infinite line, in its vacuum. To open the hole, cut the circle and the line at one point each, both called x = 0, and join them crosswise. From then on everything that arrives at this link passes it: what comes from the hole goes into the bath, and vacuum enters the hole. So the hole drains at the speed of light, with an energy flux of order c ~ 1/G_N. This is not the slow evaporation of a hole that radiates only a few fields. The link is opened once or several times on a fixed timetable, and it may stay closed for long periods in between. D(t) is the total time for which it has been open up to the time t. At the time t the hole B is the circle, or the piece between the two ends of the open link, and the radiation R is the line.

*Rules.* We use the standard rules for a CFT with a short-distance cutoff ε. They are assumptions of all theorems about CFTs in this document.

- (R1) *Regions and world-sheets.*
  - Every region has a tensor factor of its own, and its entropies are finite. This also holds for the two halves of a strip when the direction along the strip is used as the time.
  - The twist fields that give the moments Tr ρ^n of a region transform like primary fields. A conical point of any angle 2πm, m > 0, acts in a partition function like a twist field of index m, also if m is not an integer. On an interval where the vacuum has been changed by a conformal map, (2.6), and on one half of a strip in its ground state, S_m = ½(1+1/m)·S_1 for every real m > 0.
  - The cutoff enters only through these fields: each conical point, and each end of a region, contributes a factor ε^d with the dimension d = (c/12)(m − 1/m). So a quantity in which these powers cancel does not depend on ε, as long as ε is smaller than a fixed small fraction of all other lengths.
  - A power of a state (2.6) only changes the shape of the world-sheet, because the logarithm of this state is an integral of the stress tensor. Negative powers are allowed, as long as all circles keep a positive length.
  - The partition function of an annulus is that of the lowest state that runs around it if its length is more than twice its width, and of the lowest state that runs across it otherwise. The partition function of a torus is that of the vacuum that runs along the longer of its two periods. (It is enough that this holds for one annulus with sides of the same order and for the square torus. The logarithm of the partition function is a convex function of the length and, at fixed length, of the width, so the others follow.)
  - All this holds up to additive constants, of order c(1+1/m) in the entropies and of order c in the logarithm of a partition function (c(m+1/m) for each conical point). The boundary entropy log g_a of a boundary condition a is one of these constants. (For one given CFT the words "of order c" say only that the constants do not depend on the lengths. For a family of CFTs with c → ∞ they are an assumption about the condition a and about the cutoff, see Remark (vi) in Section 2.3.)
- (R2) *Causality.* Opening or closing the link, or joining two intervals, is a unitary that lasts for a time of order ε. It acts only inside the light cone of this event. So a region outside this light cone is in the same state as without the event.
- (R3) *Slits.* In a path integral such an event can be represented by a slit: the two pieces of the world-sheet are connected through |τ| < ε, where τ is Euclidean time (arXiv:0708.3750, Section 2). It emits pulses with an energy of order c/ε. If *one* event that obeys (R2) is replaced by a slit, while each of the others obeys (R2) or is already a slit, the entropies S_m change for every real m > 0 only by additive constants of order c(1+1/m).

(The cutoff in (R1) and the duration of an event in (R2) and (R3) are two independent lengths. We call both of them ε.)

A literal slit has weak tails outside the light cone, because evolution in Euclidean time is not strictly local. So one cannot take both (R2) and (R3) literally for the same event. Theorem 3 and Proposition D.2 [not included] are about literal slits and do not use (R2). In the other theorems the events obey (R2), and (R3) is used for one event at a time, with its additive constant. Such constants of order c are not tracked, except in Theorem 3. (We tested the last sentence of (R3) for free fermions, with m between 1/4 and 3, and for an interacting CFT, the critical three-state Potts chain, with m between 1/2 and 3. See Appendix F.7 [not included]. For the entropy, n = 1, Theorem 2 and the first sentence of Theorem 1(c) do not need this sentence, if the energy density of the pulses is at most of order c/ε², see Appendix D.5.)

*Leading-order values.* The hole starts with the energy E = πcL/6β², β ≪ L. In a holographic CFT this is a BTZ black hole of temperature 1/β. Let s = πc/6β be the thermal entropy of the right-movers per length; the left-movers have the same. The entropy of the hole is S_0 = 2sL (Cardy's formula, equal to the horizon area over 4G_N, arXiv:hep-th/9712251).
The stress tensor moves at the speed of light, so each opening takes a segment out of the right-movers and one out of the left-movers. We assume that different openings remove different segments. Then the hole is empty when D = L. We call the energy density *uniform* if the mean stress tensor of the right-movers and that of the left-movers are both constant along the hole, with the same value. (It is not enough that their sum is constant at one time, because the two run through each other.) If the energy density is uniform at the beginning, the radiation is a thermal flux with the entropy S_rad(t) = 2sD(t), and the hole that is left has a horizon with the entropy

  S_BH(t) = S_0 − 2sD(t) + O(Kc log(L/ε)) after K openings.   (2.1)

Indeed, the length of the horizon depends on the stress tensor only through the monodromy of Hill's equation ψ'' = (12π/c)⟨T⟩ψ around the circle (arXiv:1603.05272, eqs. (2.35), (3.14) and Section 4.3): it is given by the logarithm of the factor by which the solutions grow, for each chirality. On a thermal piece of length ℓ this factor is e^{πℓ/β}. On an empty piece the growth is only linear, and the pulses from switching the link add logarithms (Section 2.2). The Page time is the time at which D = L/2. (For one opening this is t = L/2 = 3βS_0/2πc, half the time that light needs to run around the hole. If the bath took only a few of the fields, the Page time would be longer by a factor of order c.)
(In equilibrium a hole with the same energy would have the larger entropy S_0(1−D/L)^{1/2}. The difference is energy in boundary gravitons, which do not relax in two dimensions.)

*What the replica calculation gives.* Two saddles compete in Tr ρ_R^n. In the first the replicas of the hole are not joined: the part that is still in the hole has a separate thermal circle in each replica, and the radiation has one of length nβ. In the second it is the other way round. In the bulk the circle of length nβ that belongs to the hole is contractible, and this joins the replicas: it is a replica wormhole. The two saddles give

  S_n(R_t) = ½(1+1/n)·min{ S_rad(t), S_BH(t) },  n = 1, 2, 3, …   (2.2)

at leading order for L ≫ β (Section 5.3; n = 1 is the von Neumann entropy). This is the *replica-wormhole value*. The question is whether it is the actual value for a given hole. (For n ≥ 2 the saddles depend on how the hole is prepared. (2.2) belongs to holes that are prepared by a Euclidean evolution of fixed length and opened soon afterwards. If the energy is sharp instead, the value for n ≥ 2 is (5.6). Section 5.3 derives (2.2) for a mixed hole. For the pure states of Sections 2.3 and 2.4 we take over these values. This is what one expects: if these holes are opened soon, then before the Page time the right- and left-movers of the radiation come from different places, and after it those of the hole, and each of these places contributes a circle of length nβ as in the mixed hole. We have not constructed the bulk solutions for n ≥ 2, which also contain the brane behind the horizon.)

*Geodesics.* Let X be B or R. Each chirality of X lives on an interval of a line with a coordinate z along which it moves: z = x for right-movers and z = −x for left-movers. For R this interval runs from the link upwards, through z = ∞, and from −∞ back to the link. Let T(z) be the mean stress tensor of this chirality. Let u be the solution of u'' = (12π/c)T u with u = 0 and u' = 1 at the lower end of X, and put

  S_geo(X) := Σ (c/6) log[ u(upper end of X)/ε ],   (2.3)

with one term for each chirality. (ε includes the constant of the cutoff. In R the state beyond the radiation is the vacuum, so there u is a linear function u_0 + u_1z. It changes its sign when it is continued through infinity, and so it reaches the upper end with the value −u_0.) In a holographic CFT S_geo(X) is the length over 4G_N of a geodesic in the vacuum geometry with this stress tensor (arXiv:1901.04499, eqs. (2.6)–(2.11)). It connects the two ends of X. For X = R and X = B these are the two geodesics that compete in the replica calculation as n → 1.

### 2.2 Every pure state

> **Theorem 1.** In every CFT:
> (a) Every state obeys S(ρ_X) ≤ S_geo(X) for X = B, R. So every pure initial state obeys S(R_t) ≤ min{S_geo(R_t), S_geo(B_t)}.
> (b) For a pure initial state S_geo(R_t) − S(R_t) never decreases and S_geo(B_t) − S(R_t) never increases, up to terms of order Kc log(L/ε). If the energy density is uniform at the beginning (for each chirality, see Section 2.1), then S_geo(R_t) = S_rad(t) and S_geo(B_t) = S_BH(t) up to terms of the same order.
> (c) Let a hole in any pure state be opened for the first time at t = 0, and let it stay open up to the time t. Then for n = 2, 3, … and in the limit n → 1
>
>  S_n(R_t) = S_n(ρ_G) + ½(1+1/n)·(c/3) log(2t/ε),   (2.4)
>
> where G is the region t/2 < x < L − t/2 at the time t/2 in the hole that stays **closed**, and ε is the width of the energy pulse from the opening. For a literal slit this is exact up to terms that vanish with ε, for other events up to a constant of order c. (No part of the state may have an energy density near the link that is comparable with c/ε².) If the link is opened again later, and this opening has lasted for the time d, then S(R) = S(ρ_G) + O(c log(L/ε)), where G is the region d/2 < x < L − d/2 at the middle of these d units of time, in the hole that is closed since the last opening began.

((a) and (c) are meant for times later than a few ε after an opening. As long as the first opening lasts, the terms of order c log(L/ε) in the first sentence of (b) are only of order c, see Appendix D.5.)

Take a pure state with a uniform energy density, and let S(R) = ½S_0 − Δ at the Page time. Then by (a) and (b), at all times and up to o(S_0),

  min{S_rad, S_BH} − Δ ≤ S(R_t) ≤ min{S_rad, S_BH}.   (2.5)

**So a given black hole with a uniform energy density follows the whole Page curve if and only if its radiation has Hawking's entropy at the Page time.** And at every time the replica saddles give an upper bound for every single state.

*Without error terms.* If the hole is opened once, by a slit, (2.5) has an exact form. Let β belong to the energy of the hole, E = πcL/6β² > 0. Then for every L/β, every c and all times 0 < t < L, up to terms that vanish with ε,

  min{S_geo(R_t), S_geo(B_t)} − Δ ≤ S(R_t) ≤ min{S_geo(R_t), S_geo(B_t)},   (2.5a)
  S_geo(R_t) = (c/3) log[(2t/ε)·(β/πε) sinh(πt/β)],  S_geo(B_t) = (c/3) log[(2t/ε)·(β/πε) sinh(π(L−t)/β)],

where Δ ≥ 0 is the distance of S(R_t) from the upper bound at the time t = L/2. **So for a hole of any fixed size, at finite G_N and for G_N → 0, S(R) is never larger than the smaller one of the two geodesic lengths, and the distance between the two is largest at the Page time.**

By (c) the Page curve of a hole that is opened once is a property of the *closed* hole, for every n. At the Page time S(R) is the entropy between two halves of the closed hole at the time L/4. For an energy eigenstate the Page curve is the curve of its block entropies, as a function of the size of the block. Whether one hole follows the Page curve is then a standard question about the thermalisation of a closed system. Neither a bath nor a wormhole appears in it: the change of saddle at the Page time is the exchange of the two geodesics that belong to a segment and to its complement. (If the link is opened several times, G belongs to the hole that the earlier openings have left, not to the original one.)

*Proof.* (a) A conformal map f turns the vacuum into a state with ⟨T⟩ = −(c/24π){f,z}, where {f,z} is the Schwarzian derivative. If f is the ratio of two solutions of Hill's equation, ⟨T⟩ equals the given T(z) on X. Take such a map for each chirality. Only the restriction τ_X of the resulting state to X is used. In the vacuum −log of the reduced state of an interval is an integral of the stress tensor (arXiv:1608.01283, Sections 1–2 and 3.1; its Section 4.1 treats the state (2.8)). So

  −log τ_X = Σ 2π∫_X w(z)T(z)dz + const,  w = u·v/u(upper end),  S(τ_X) = S_geo(X),   (2.6)

where v solves the same equation as u with v = 0 and v' = −1 at the upper end. The mean of −log τ_X is the same in ρ_X as in τ_X, because the mean stress tensors agree. So D_X := D(ρ_X‖τ_X) = S_geo(X) − S(ρ_X), and this is not negative.
This needs u > 0 inside X. Suppose that u had a zero z_1 there. The function g that equals u up to z_1 and vanishes beyond it has ∫[g'² + (12π/c)T g²]dz = 0, and smoothing its kink at z_1 makes this integral negative. But it is never negative, for any state: this is the quantum energy inequality of Fewster and Hollands (arXiv:math-ph/0412028, Theorem 4.1). (For X = R first move a point outside X to infinity by a fractional linear map. This does not change the vacuum, and it multiplies u by a positive function.)

(b) *Values.* On a thermal piece of length ℓ ≫ β the solution u grows by e^{πℓ/β} up to a factor of order one, on an empty piece of length g by at most 1+πg/β. The energy pulse from an opening or closing has a width of order ε and at most the energy O(c/ε). In the standard cutoff it is positive, so it multiplies u by a factor between 1 and O(L/ε). For each chirality the thermal pieces in R have the total length D, those in B L−D. With s = πc/6β this gives the two values.
*Monotonicity.* τ_X depends only on T inside X, because the vacuum is invariant under fractional linear maps. So D_X can only decrease if X is replaced by a region that contains fewer observables (data processing). Let t_1 < t_2 be two times in the same opening and δ = ½(t_2−t_1). Let P be the hole together with the bath up to the distance δ from the link, at the time t_1+δ. By causality P contains the observables of B at t_1 and at t_2, and the complement P^c is contained in R at both times. The total state is pure, so S(ρ_P) = S(ρ_{P^c}). Hence

  D_{R(t_2)} ≥ D_{P^c} = D_P + S_geo(P^c) − S_geo(P) ≥ D_{B(t_1)} + S_geo(P^c) − S_geo(P)
    = D_{R(t_1)} + [S_geo(P^c) − S_geo(R(t_1))] − [S_geo(P) − S_geo(B(t_1))].

In the same way D_{B(t_2)} ≤ D_{B(t_1)} + [S_geo(P) − S_geo(B(t_1))] − [S_geo(P^c) − S_geo(R(t_1))]. P and B(t_1), and also P^c and R(t_1), differ only by pieces without energy and by the position of the pulse. So both brackets are O(c log(L/ε)). While the link is closed, S(R) is constant and the two values S_geo change by O(c log(L/ε)).

(c) Tr ρ_R^n = Tr ρ_B^n is a path integral on n copies of space-time, with a twist field at each of the two ends of the link at the time t. The opening attaches the plane of the bath to the world-sheet of the hole. By (R3) the two are connected crosswise through the slit |τ| < ε at x = 0. So near the link they are the two sheets of the root (z²+ε²)^{1/2}, z = x+iτ. The conformal map

  F(z) = ½[ z + (z²+ε²)^{1/2} ]   (2.7)

removes the bath. It maps both sheets together to one plane: the hole, where the root is close to z, to |F| > ε/2, and the bath, where it is close to −z, to |F| < ε/2, with its point at infinity at F = 0. In the hole F(z) = z + O(ε²/z), so nothing changes there. Far from the slit in the bath F(z) = −ε²/4z. The twist field at the end of the hole from which the right-movers leave is at z = −t for them, and at z = t, in the bath, for the left-movers. The map takes it to −t and to a point that is closer to 0 than ε. This is the point x = −t/2 of the closed hole at the time t/2, one end of G. The factor F'(t) = ε²/4t² gives half of the logarithm in (2.4). The other twist field gives the other half.
For n → 1 the same result, up to a constant of order c, follows from (a) and data processing alone, without twist fields and without replacing the opening by a slit. This proof, and later openings, are in Appendix D.5.

*(2.5a).* Let A be the complement of G in the closed hole at the time t/2, that is, the interval |x| < t/2. By (c) S(R_t) is S(ρ_A) = S(ρ_G) plus the logarithm (c/3) log(2t/ε). S_geo(R_t) and S_geo(B_t) are S_geo(A) and S_geo(G) plus the same logarithm (Appendix D.5; for a slit this is exact). When t grows, the domain of dependence of A grows and that of G shrinks. So S_geo(A) − S(ρ_A) never decreases and S_geo(G) − S(ρ_G) never increases. At t = L/2 both are equal to Δ, because the energy density is uniform and A and G have the same length. Together with (a) this is (2.5a). ∎

*Remarks.* (i) *Holes on an interval.* Let the hole live on an interval of length L with reflecting ends, with a conformal boundary condition, and let the bath be a half-line with the same condition at its end. To open the hole, join the two ends at x = 0. Then both chiralities lie on one line, and B is an interval of length 2L on it. Theorem 1 holds with the same proof. There is only one term in (2.3), S_rad = sD, the hole is empty when D = 2L, G is the part of the interval at a distance larger than t/2 from the link, and the logarithm in (2.4) is halved. (In (c) the map is F(z) = ½[z − (z²+ε²)^{1/2}], which takes the two half-planes to one.)
(ii) Inequality (a) is the integrated form of the quantum null energy condition in two dimensions, 2π⟨T⟩ ≥ S'' + (6/c)S'² (arXiv:1105.3520; 1909.00919, eq. (7)), which says that e^{6S/c} satisfies Hill's equation as an inequality. We have not found it applied to a hole that drains, or combined with monotonicity, and we have not found (c).
(iii) Some states saturate (a) at all times, up to a constant (Appendix D.4 [not included]), others do not. For random energy eigenstates of free fermions S(R_t) stays below the geodesic value up to lattice corrections, both shortfalls are monotone, and at the Page time S(R) is only 52 to 66 % of the geodesic value (`check_single_states.py`).

### 2.3 The standard hole with one exterior

From now on the hole is opened once, for the time t. So S_rad = 2st and S_BH = S_0 − 2st, and the Page time is t = L/2. (Remark (vii) [not included] treats several openings for n = 1.)

*The state.* Let |a⟩⟩ be the boundary state of the condition a on the circle, and

  ψ_a ∝ e^{−(β/4)H} |a⟩⟩.   (2.8)

This state has a uniform energy density, with the temperature 1/β. In the bulk it is a BTZ black hole with only one exterior region; behind the horizon space ends on a brane. In arXiv:1303.1080, Section 2.2 ("Black holes formed from pure states"), it serves as a simple case of black-hole formation, dual to a sudden quench of the CFT.

> **Theorem 2.** Prepare this hole at time 0, leave it alone for a time t_w ≥ 0, and then open it once. In every CFT with a conformal boundary condition, for n = 1, 2, 3, … and at all times β ≤ t ≤ L − β after the opening,
>
>  ½(1+1/n)·[min{2st, S_0 − 2st − κ_n st_w} + λ(t)] − O(c) ≤ S_n(R_t) ≤ ½(1+1/n)·[min{2st, S_0 − 2st} + λ(t)] + O(c),   (2.9)
>
> where λ(t) = (c/3) log(βt/ε²), κ_1 = 4, and κ_n = 14 for n ≥ 2. The constants in the terms O(c) may depend on n, but not on c, L, β, t, t_w or ε.

The term λ(t) is the entanglement over short distances at the two ends of the link. (One factor ε is the cutoff, the other one is the width of the energy pulse from the opening.) It is the same for both saddles: 2st + λ(t) and S_0 − 2st + λ(t) are the lengths S_geo(R_t) and S_geo(B_t) of (2.3), up to O(c). (With these lengths the theorem also holds for t < β and for t > L − β.)

(That the constants do not depend on c rests on (R1). For a family of CFTs with c → ∞ this is an assumption about the boundary condition a, see Remark (vi). We checked it for symmetric orbifolds. For a CFT with a classical bulk only classical actions support it.)

**So if this black hole is opened soon after it has formed (t_w ≪ L), both the actual Rényi moments Tr ρ_R^n and the actual entropy of its radiation have the replica-wormhole values (2.2) at leading order, before and after the Page time.** "Leading order" means leading order in β/L: log Tr ρ_R^n = −(n−1)S_n(R_t) is given by (2.2) and the known term with λ(t), up to a fraction of S_0 ~ 1/G_N of the order (β+t_w)/L. This fraction is small for a large hole. It does not grow when G_N → 0, and it does not depend on the cutoff. But at fixed L/β it does not vanish for G_N → 0 either. (For holes of a moderate age (2.9) still says something. For n = 1, at the Page time S(R) − λ is at least the fraction 1 − 4t_w/L of S_0/2, up to O(c). If the hole is opened at once, t_w = 0, only the error O(c) is left. In a statement about every CFT this error cannot be avoided: N decoupled copies of one CFT have N times the error of one copy.)
This is one specified pure state in one theory with fixed couplings. Nothing is averaged, nothing is assumed about gravity, and it is not assumed that one saddle or one conformal block dominates. The theorem holds for every CFT, also for free ones. So it shows that the replica-wormhole values are right for this state, not that the hole scrambles what fell in.

*A hole of a fixed size.* For the entropy we know more at fixed L/β. Let the opening be a slit. By (2.5a) S(R_t) never exceeds the value of the two saddles, with their complete geodesic lengths, for every L/β, every c and every t_w. (The β in (2.5a) belongs to the energy of ψ_a. It is at least the β of the preparation, see the next paragraph, and S_geo decreases if β grows.) S(R_t) can be smaller, but at most by the shortfall Δ at the Page time, and by (2.9) Δ ≤ 4st_w + O(c). So if the hole is opened at once, then also at fixed L/β and for G_N → 0 S(R_t) lies at all times in a band below the value of the saddles. The width Δ of this band is of order c and does not grow with L, if the constants in (R1) are of order c. No formula that contains only c, L, β and the times can do without such a band, because Δ depends on the theory. For free fermions and L ≫ β it is Δ = (1/3) log 2 = 0.23, while S_0/2 = 0.52·L/β (c = 1; `check_upper.py`, Appendix F.7 [not included]). In gravity with a brane of tension T (Remark (vi)) the Ryu–Takayanagi formula gives Δ = 0 for T ≥ 0. But for T < 0 and t_w = 0 two geodesics that run from the ends of the link through the horizon to the brane are together shorter than the geodesic between these ends, for t ≫ β by −2 log g_a = (c/3) artanh|T|. So in gravity, too, Δ can be a constant of order 1/G_N.

*What an average over couplings would change.* At this order nothing. Take any family of CFTs with the same central charge, for example all points of a moduli space, each with a conformal boundary condition, and any probability measure on this family. Let L/β → ∞ at fixed t/L and ε/β, with t_w/L → 0. By (2.9) S_n(R_t)/S_0 then goes to the replica-wormhole value for every single member. It is also bounded on the whole family. Indeed, log Z(ℓ) grows at most at the rate πc/12β of its ground-state term, so no member has more than the energy πcL/6β². And S_n(R_t) ≤ S(R_t) ≤ min{S_geo(R_t), S_geo(B_t)} by Theorem 1(a). So the average of S_n(R_t)/S_0 goes to the same value (dominated convergence), although the constants in O(c) may differ from member to member. (For the logarithm of the average of Tr ρ_R^n one needs a common bound on them. One expects it in the neighbourhood of a point in a moduli space, if the boundary condition can be deformed together with the bulk. Without it a few members with small entropies could dominate this average.) In this sense the Page curve of this hole is self-averaging: an average over couplings is allowed, but it is not needed.

*[Not included: lines 196–202 of the run's solution.md, two paragraphs of Section 2.3 and a figure with its caption: an average over the moduli space of free bosons for an old hole, and six critical XXZ rings with different couplings (`check_couplings.py`). They are not part of this submission.]*

*The idea.* Use the position x as the time. Then the norm of ψ_a is a strip of width β/2 that is closed to a ring of length L. If it were not closed, the world-sheet would be a disc, and conformal symmetry would give all moments. So we cut the ring open and fold the two ends. For the density matrix of every region on which the place of the cut has no influence, this costs only a factor e^{O(c log(β/ε))}. (The powers of β/ε do no harm: we know how the moments depend on the cutoff, so we can use this bound with a cutoff that is a fixed fraction of β.) Until shortly before the Page time there is such a place: the point of the circle opposite to the link. Afterwards every point of the circle has an influence. For the entropy it is then enough that relative entropies are monotone in time. For the moments we first remove a piece of length about t_w from each end of the region G of Theorem 1(c), so that the cut can be made at the link.

> **Lemma 1 (cut and fold).** Let β/2 ≤ y ≤ L − β, let Q be an interval of length y on the circle, and let I be the rest of the circle. Take the strip of length L − y over I that prepares (2.8), and glue the upper half τ > 0 of each of its two ends to the lower half τ < 0 of the same end. Let π be the state on I that this path integral defines. Then the reduced state ρ_I of (2.8) obeys the operator inequality
>
>  ρ_I ≤ C·π,  log C = (c/4) log(β/ε) + O(c).   (2.10)

![Cut and fold](figures/sketch_theorem2.png)

*Sketch of Lemma 1. Left: the path integral for the norm of ψ_a, a strip of width β/2 with the condition a on its edges (orange). Its left and right ends are identified. The dark rectangle over Q is cut out. In Step 1 of the proof of Theorem 2 it lies opposite to the link. The black bar marks the part of the circle that has an influence on the region A. Middle: two copies of this rectangle fit together to an annulus of length 2y. Right: the rest of the strip after its two ends have been folded. This surface is a disc, with two conical points (dots).*

*Proof of Lemma 1.* Let Z(ℓ) be the partition function of an annulus of length ℓ, that is, of the strip |τ| < β/4 with the condition a on both edges, closed after the length ℓ. It is Tr e^{−ℓH_s} with H_s = (2π/β)(L_0 − c/24), so Z(ℓ) = e^{πcℓ/12β + O(c)} for ℓ ≥ β by (R1). The norm of ψ_a is Z(L).
Cut the rectangle over Q out of this annulus. Each of the two cuts has an upper and a lower half, which are mirror images of each other. The path integral over the rectangle is an operator X from the states on the two lower halves to the states on the two upper halves. The rectangle itself consists of two mirror images, τ > 0 and τ < 0. So X = K†K, where K is the path integral over one of them, and X ≥ 0. (This uses that the CFT is unitary.) The surface for Tr X² consists of two copies of the rectangle. The lower halves of the cuts of each copy are glued to the upper halves of the same cuts of the other. This is a smooth gluing if the second copy is rotated by π, and it gives an annulus of length 2y. So Tr X² = Z(2y), and X ≤ Z(2y)^{1/2}·1.
Let O ≥ 0 be an observable on I. Then ⟨O⟩ = Tr(X V†OV)/Z(L) in the state ψ_a, where V is the path integral over the upper half of the rest of the annulus. This is at most Z(2y)^{1/2}·Tr(V†OV)/Z(L). Here Tr V†OV is again a path integral. In it the upper half of each cut is glued to the lower half of the same cut. So it is Z_f·⟨O⟩_π, where Z_f is the partition function of the folded strip. Therefore ρ_I ≤ C·π with C = Z(2y)^{1/2} Z_f/Z(L).
It remains to find Z_f. Let σ be the reduced state of the half τ > 0 of the strip in its ground state. A fold is the overlap of the state on the strip with the unnormalized maximally entangled state of its two halves. For the ground state this overlap is Tr σ^{1/2} = exp[½S_{1/2}(σ)], and S_{1/2}(σ) = (c/4) log(β/ε) + O(c) by (R1). There are two folds, and the strip is not shorter than β. So Z_f = e^{πc(L−y)/12β}·e^{(c/4) log(β/ε) + O(c)}. In C the exponentials cancel. ∎

*Proof of Theorem 2.* *The temperature.* Let Z(ℓ) be the function from the proof of Lemma 1, so that the norm of ψ_a is Z(L). By scaling, the energy of ψ_a is E = (2L/β)·d log Z(L)/dL. The function log Z(ℓ) is convex. So its slope at L lies between those of the chords from L/2 to L and from L to 2L, and by (R1) E = πcL/6β² + O(c/β). So the energy density is that of the temperature 1/β, up to a relative error of order β/L. This changes the values S_geo below only by O(c), uniformly in c.
*Step 1: a region of the closed hole.* Let x = 0 be the place of the link. Let A be the interval |x| < t/2 in the hole that stays closed, at the time T = t_w + t/2 after the preparation (T without an argument is always a time), and let G be its complement. By Theorem 1(c), S_n(R_t) = S_n(ρ_A) + ½(1+1/n)·(c/3) log(t/ε) + O(c), and S_n(ρ_A) = S_n(ρ_G).
*The cutoff.* By (R1) S_n(ρ_A) depends on ε only through the term −(c/6)(1+1/n) log ε from the two ends of A. So it is enough to find S_n(ρ_A) for one value of the cutoff. **From now on, until the end of the proof, the cutoff is a fixed small fraction of β.** Then log C = O(c) in Lemma 1. For this cutoff we show that

  ½(1+1/n)·min{2st, S_0 − 2st − κ_n st_w} − O(c) ≤ S_n(ρ_A) ≤ ½(1+1/n)·min{2st, S_0 − 2st} + O(c).   (2.9a)

A smaller cutoff adds (c/6)(1+1/n) log(β/ε) to S_n(ρ_A). Together with the logarithm from Theorem 1(c) this is ½(1+1/n)·λ(t), and (2.9) follows. (If t < β or t > L − β, take a fixed small fraction of the shorter one of the lengths of A and G as the cutoff. Then 0 ≤ S_n(ρ_A) ≤ S(ρ_A) = O(c) by Theorem 1(a), and nothing else is needed.)
*The region of influence.* By causality the observables of A at the time T act at time 0 only on |x| ≤ T + t/2 = t_w + t. (We need this whole interval. The stress tensor moves on light rays, but the other fields of an interacting CFT spread inside the light cone.) Let Q be the interval of length β/2 whose centre is the point opposite to the link, x = L/2, and let

  t_1 := L/2 − t_w − β/2.

As long as t ≤ t_1, the observables of A act at time 0 only in the region I of Lemma 1. So ρ_A ≤ C·π_A for t ≤ t_1.

*Step 2: entropies on a disc.* The folded strip is a disc. It is smooth except for two conical points of total angle π, at the ends of Q and τ = 0.
In general, let a state be given by a path integral over a disc with the condition a on its edge. Let w map the disc to the half-plane Re w > 0. Take a region with two ends that is determined by the state on the slice τ = 0 (it lies in the domain of dependence of this slice). Let w_1, w_2 > 0 be the coordinates of the right-movers at these ends and w̄_1, w̄_2 > 0 those of the left-movers. The n-th moment is a two-point function of twist fields. Conformal symmetry fixes it up to its dependence on one cross-ratio χ:

  S_n = (c/6)(1+1/n) log(Q_B/ε) − φ_n(χ) + const,  χ/(1−χ) = (Q_B/Q_R)²,   (2.11)
  Q_B² = |(w_2−w_1)(w̄_2−w̄_1)|/J,  Q_R² = (w_1+w̄_1)(w_2+w̄_2)/J,  J = (w_1'w_2'w̄_1'w̄_2')^{1/2}.

The function φ_n depends on the CFT, on a and on n. It vanishes for χ → 0, where the ends are far from the edge. But up to O(c) it is the same for all CFTs, and (2.11) becomes simple:

  φ_n(χ) = −(c/12)(1+1/n) log(1−χ) + O(c), so S_n = (c/6)(1+1/n) log(min{Q_B, Q_R}/ε) + O(c).   (2.12)

To see this, use an example in which χ takes every value. In the state (2.8) on an infinite line w = e^{2πx/β}, and an interval of length ℓ at the time T has

  Q_B = (β/π) sinh(πℓ/β),  Q_R = (β/π) cosh(2πT/β).   (2.13)

Take T = 0. Then χ = tanh²(πℓ/β). φ_n does not depend on the cutoff, so we may compute it with a cutoff that is a fixed small fraction of ℓ or of β, whichever is smaller. With this cutoff 0 ≤ S_n(ρ_ℓ) ≤ S(ρ_ℓ) = O(c). For ℓ ≤ β this follows from S(ρ_ℓ) ≤ S(τ_ℓ), where τ_ℓ is the thermal state (2.6) of the interval. For ℓ > β it follows from S(ρ_ℓ) ≤ 2S(half-line), because the complement of the interval consists of two half-lines. So φ_n(χ) = (c/6)(1+1/n) log(Q_B/ε) + O(c), with this cutoff. This is (2.12).

Now apply (2.12) to π_A for t ≤ t_1. At a distance d from the folds the stress tensor of π is that of the temperature 1/β, up to a relative correction 3/sinh²(2πd/β): near a fold w = cosh(2πz/β), where z is the distance from it. The right-movers of A were at −t_w − t < x < −t_w at time 0, and its left-movers at t_w < x < t_w + t. All of them have distances d ≥ β/4. So Q_B and Q_R are the same as on an infinite strip, up to factors of order one: Q_B ≈ (β/π) sinh(πt/β) and, because the two movers at the same end of A have the distance 2T = t + 2t_w, Q_R ≈ (β/π) cosh(π(t+2t_w)/β). Q_B is the smaller one, up to such a factor. With s = πc/6β this gives

  S_n(π_A) = ½(1+1/n)·2st + O(c) for t ≤ t_1.

*Step 3: the lower bound for n ≥ 2 and t ≤ t_1.* By (2.10) the k-th largest eigenvalue of ρ_A is at most C times that of π_A. So Tr ρ_A^n ≤ C^n Tr π_A^n and S_n(ρ_A) ≥ S_n(π_A) − (n/(n−1)) log C = ½(1+1/n)·2st − O(c).

*Step 4: the lower bound for n = 1.* Take first t ≤ t_1. Then χ stays away from 1 for π_A, by Step 2. Let τ_A be the state (2.6) for the stress tensor of π. For the sandwiched Rényi divergence D_2(ρ‖τ) = log Tr(τ^{−1/4}ρτ^{−1/4})² we have D(ρ_A‖τ_A) ≤ D_2(ρ_A‖τ_A) (arXiv:1306.3142, Theorem 7), and by (2.10) D_2(ρ_A‖τ_A) ≤ 2 log C + D_2(π_A‖τ_A). The last term does not depend on the cutoff, because the total angle around an end of A is 2·2π − 2π = 2π in this path integral. So it is a function of χ alone. The surface consists of two discs, each without a neighbourhood of A, which are glued together. This is an annulus, and by (R1) the term is O(c) as long as χ is not close to 1. In S(ρ_A) = −Tr ρ_A log τ_A − D(ρ_A‖τ_A) the first term is 2st + O(c), because the stress tensors of ρ and π differ only near the folds. So S(ρ_A) ≥ 2st − O(c) for t ≤ t_1.
For later times consider G and D(ρ_G‖τ_G) = S_geo(G) − S(ρ_G), where τ_G is the state (2.6) for the stress tensor of ρ. This stress tensor is uniform with the temperature 1/β, so S_geo(G) = 2s(L − t) + O(c). When t grows, the domain of dependence of G shrinks, so this relative entropy never increases. At t = t_1 it is at most S_0 − 4st_1 + O(c) = 4st_w + 2sβ + O(c), because S(ρ_G) = S(ρ_A), and sβ = πc/6. So S(ρ_G) ≥ S_0 − 2st − 4st_w − O(c) for t ≥ t_1. (If t_1 < β, the right-hand side is at most O(c), and nothing has to be proved.)

*Step 5: the upper bound.* Let Y be A or G, let ℓ be its length, and let τ_Y be the thermal state (2.6) of temperature 1/β on Y. For n = 1, S(ρ_Y) ≤ S_geo(Y) = 2sℓ + O(c) by Theorem 1(a). For n ≥ 2, Hölder's inequality Tr ρ_Yτ_Y^{n−1} ≤ (Tr ρ_Y^n)^{1/n}(Tr τ_Y^n)^{1−1/n} gives

  S_n(ρ_Y) ≤ −(n/(n−1)) log F − (n−1)S_n(τ_Y),  F = Tr ρ_Yτ_Y^{n−1}.   (2.14)

F is a partition function, too. −log τ_Y is an integral of the stress tensor, one integral for each chirality. Reflect the left-movers at the edges of the strip. Then there is only one chirality, on a torus with the periods L in x and β in τ. The right-movers at time 0 are at τ = 0, and the left-movers at τ = β/2. The operator τ_Y^{n−1} inserts n−1 further circles of length β at each x from which a right-mover of Y comes, at τ = 0, and at each x from which a left-mover of Y comes, at τ = β/2. The Hilbert space of the strip is a sum of representations h of the Virasoro algebra. So F = Σ_h N_hF_h/Z(L), where F_h is the trace over h for a torus with four conical points. This torus is symmetric under the reflection τ → −τ, which leaves two circles fixed (the images of τ = 0 and τ = β/2). So it is a conformal image of a flat rectangular torus. Therefore F_h = e^{cα}·Tr_h q^{L_0−c/24}, with a real α and 0 < q < 1 that depend only on the geometry. **All these terms are positive.** So F is at least the contribution of the ground state, e^{cα}q^{−c/24}/Z(L).
The logarithm of this is c times a function of the geometry, minus log Z(L). Where the circle has the length b, the ground state has the energy −πc/12b. Let o be the length of those x from which both a right-mover and a left-mover of Y come. The circle has the length nβ on a part 2(ℓ−o) of the strip, (2n−1)β on a part o, and β on the rest. The conical points add O(c). With the normalization of τ_Y this gives

  log F ≥ −(n−1)S_n(τ_Y) + [(n−1)²/(n(2n−1))]·s·o − O(c).   (2.15)

(Pieces that are shorter than β change this only by O(c), because the contribution of the ground state is a continuous function of their lengths.) So S_n(ρ_Y) ≤ S_n(τ_Y) + O(c) = ½(1+1/n)·2sℓ + O(c), for both choices of Y.

*Step 6: the lower bound for n ≥ 2 and t > t_1.* Now the observables of A, and also those of G, act on the whole circle at time 0. So we first make G smaller. Let P be the part of G within the distance t_w + β/2 from its two ends, and let G' be the rest. We may assume that t < L − 7t_w − 2β, because otherwise the lower bound in (2.9a) is at most O(c), and nothing has to be proved. Then G' is longer than 5t_w, and those movers of P that do not come from the neighbourhood of the link were, at time 0, at least β away from it on both sides. Let Q be the interval |x| < δ around the link, with δ = β/4, or δ = 3β/8 if t_w differs from β/4 by less than β/16. (With this choice no piece in this step is shorter than β/16.) The observables of G' at the time T act at time 0 only on |x| ≥ β/2, that is, in I.
Let n' = n/(n−1), and write ‖·‖_n for (Tr |·|^n)^{1/n}. For every positive operator ω on P

  ‖ρ_A‖_n ≤ (Tr ω^{n'})^{1/n'}·‖ρ'‖_n,  where ρ' is the operator on G' with Tr ρ'O = ⟨ψ|ω^{−1}O|ψ⟩.   (2.15a)

Indeed, for O ≥ 0 on A we have Tr ρ_AO = Tr[ω^{−1/2}ρ_{AP}ω^{−1/2}·(O⊗ω)], and by Hölder's inequality this is at most ‖ω^{−1/2}ρ_{AP}ω^{−1/2}‖_n·‖O‖_{n'}·(Tr ω^{n'})^{1/n'}. The first factor is ‖ρ'‖_n, because the two operators are the reduced operators of one vector, ω^{−1/2}ψ, on AP and on G'.
Now choose ω. Divide P at the points whose right-mover or left-mover was at x = ±δ at time 0. Let ω be the product of τ^η over these pieces, where τ is the thermal state (2.6) of the piece, with the temperature 1/β, and η = (n−1)/2n < ½. **−log τ is an integral of the stress tensor, and the stress tensor does move on light rays.** So ω^{−1} acts at time 0 only at the places where the movers of P were, and no piece has movers on both sides of an end of Q. So ω^{−1} = E_Q·E_I with positive operators E_Q on Q and E_I on I. The proof of Lemma 1 works with K†E_QK in the place of X, and with E_I^{1/2}OE_I^{1/2} in the place of O. It gives

  ρ' ≤ C'·π',  where Tr π'O = ⟨E_IO⟩_π and C' = [Tr (K†E_QK)²]^{1/2}·Z_f/Z(L).

These are partition functions like F in Step 5. In that picture with one chirality on a torus, ω^{−1} shortens the circle of length β at x by ηβ for each mover of P that comes from there, and there are conical points at the ends of the pieces. Because η < ½, all circles keep a positive length, also where both movers belong to P, and all conical points keep a positive angle. So Tr (K†E_QK)² is the partition function of an annulus with conical points, and log C' = O(c).
It remains to find Tr (π')^n. We neglect lengths of order β, which change its logarithm only by O(c). Then G' has the length ℓ' = L − t − 2t_w. Its right-movers come from 0 < x < ℓ' and its left-movers from L − ℓ' < x < L, and ℓ' ≤ L/2 because t > t_1. So no right-mover and left-mover of G' come from the same x.
In the picture with one chirality the folded strip is a sphere. With the insertion of E_I it is still a sphere, and it is still symmetric under τ → −τ. So (2.11) and (2.12) hold for π', too, with other real coordinates w of the movers. (The ends of G' are also ends of pieces of P. There w' is taken at the distance ε, which is a fixed fraction of β.) These coordinates grow exponentially along the strip, and at the same x they are equal for both kinds of movers up to a factor of order one. By (2.11) Q_B²/Q_R² ≤ w_2/w̄_1, if the end 1 of G' is the one whose right-mover comes from the link. Here w_2 belongs to a right-mover from x = ℓ', and w̄_1 to a left-mover from x = L − ℓ' ≥ ℓ'. So Q_B is again the smaller one, up to a factor of order one. This means that to leading order the ground state runs along the whole strip, as in Step 5, and we only have to count the lengths of the circles in Tr (π')^n. The movers of G' come from places of the total length 2ℓ'.

- On a part 2t_w of these places, near the link, the other mover belongs to P. There one circle of length n(1−η)β runs through all replicas.
- On the rest of these places there is one circle of length nβ.
- The other half of the movers of P comes from places of the length 2t_w where nothing belongs to G'. There are n circles of length (1−η)β.
- All other places have n circles of length β, as in the norm.

The ground state on a circle of length b contributes πc/12b = (s/2)·(β/b) per length, and the normalization of the τ contributes nη·(s/2) per length of the movers of P, whose total length is 4t_w. With η/(1−η) = (n−1)/(n+1) this gives (one finds the same from (2.12), because log w grows at the rate 2π/b, where b is β or (1−η)β)

  log Tr (π')^n = −(n−1)·½(1+1/n)·2sℓ' + (n−1)·[1 + (n²+1)/(n(n+1))]·st_w + O(c).

By (R1) log Tr ω^{n'} = log Tr τ_P^{1/2} = ½S_{1/2}(τ_P) = 3st_w + O(c). Now insert this in (2.15a), S_n(ρ_A) ≥ −log Tr ω^{n'} − n' log C' − (n−1)^{−1} log Tr (π')^n:

  S_n(ρ_A) ≥ ½(1+1/n)·2s(L − t − 2t_w) − [4 + (n²+1)/(n(n+1))]·st_w − O(c) for t > t_1.   (2.15b)

The bracket is less than 5, and 5 < ½(1+1/n)·10. This is (2.9a) with κ_n = 14. (Without this estimate (2.15b) gives κ_n = 4 + 8n/(n+1) + 2(n²+1)/(n+1)², that is 10.4, 11.3, … for n = 2, 3, …, and 14 for n → ∞.) ∎

*[Not included: lines 295–326 of the run's solution.md, the Addition to Theorem 2 (eqs. (2.15c)–(2.15e)), its proof and the paragraph after it. Not part of this submission.]*

*Remarks.* (i) *The loss κ_nst_w.* The two bounds in (2.9) differ by this amount after the Page time, up to the factor ½(1+1/n). In a theory in which all fields move on light rays, like free fermions, one can make the cut at the link at all times (for t_w ≥ β/2), and then Steps 1 to 3 give κ_n = 4 for every n. For free fermions this lower bound is the actual value (Section 2.6 [not included]). In a holographic CFT the Ryu–Takayanagi formula gives the upper bound for n = 1. For n ≥ 2 some loss remains in every CFT. For Y = G and L/2 ≤ t ≤ L − 2t_w we have o = 2t_w, so by (2.14) and (2.15)

  S_n(R_t) ≤ ½(1+1/n)·[S_0 − 2st + λ(t)] − [2(n−1)/(2n−1)]·st_w + O(c) for n ≥ 2, L/2 ≤ t ≤ L − 2t_w.

**So for an old hole of this kind, with t_w proportional to L, the moments at the Page time differ from (2.2) at leading order in every CFT, also in a holographic one.** (For t_w < L/2 the same is true at all times L/2 − t_w < t < L − t_w. The exceptions are waiting times close to a multiple of L/2. After the time L/2 the stress tensor returns to its initial form. At t = L/2 the overlap o is twice the distance of t_w from the nearest such multiple.) The reason lies in the stress tensor. In the state (2.8) the energies of the right- and left-movers that start at the same place are equal, and in two dimensions they never relax. If both are still in the hole, its energy fluctuates more than in a thermal state, and the higher moments are sensitive to such fluctuations. (This does not mean that gravity fails. The saddles behind (2.2) belong to holes that are opened soon after their preparation, and for an old hole others must take over.)
(ii) *Known results.* That the state of an interval approaches a thermal state exponentially fast for 2T > ℓ on an infinite line was found in arXiv:1403.3040 from the leading operators. arXiv:2004.13088, Section 4, computes the two-point function (2.11) at large c under the assumption that the vacuum block dominates in one channel. Here no such assumption is needed. Reflection positivity has been used before to derive inequalities between Rényi entropies (arXiv:1004.4599). For Gibbs states of spin chains it is known that the coupling between two halves can be removed at the price of an operator whose norm does not depend on the length (Araki's method; arXiv:2104.04419, Corollary 3.4). Lemma 1 is a bound of this kind for pure states of a CFT, with the space direction as the time. We have not found Lemma 1, or a bound on the moments that is uniform in c.

*[Not included: line 333 of the run's solution.md, Remark (iii) of Section 2.3 (any emission history). Not part of this submission.]*

(iv) *The eternal hole.* The same proof works for the thermofield double of two circles, each opened to a bath of its own at the same time. No boundary condition is needed then. The path integral runs over a torus with the periods L and β, and Q is cut out of both circles. Lemma 1 holds with the same proof. The folded surface is a sphere with four conical points, and log C = (c/2) log(β/ε) + O(c). A consists of two intervals, one on each circle, and S_n(π_A) differs from the sum of the two thermal values by a function of the same χ. In Step 6 the place of the other mover is taken by the same mover of the other circle. The result is (2.9) with 4st, 2S_0 − 4st, 2κ_nst_w and 2λ(t) in the place of 2st, S_0 − 2st, κ_nst_w and λ(t), for the radiation in both baths. (Free fermions agree with this for n = 1, 2, 3, with κ_n = 4, see the table in Section 2.6 [not included].)
(v) *Real n.* The proof for n ≥ 2 works without change for every real n > 1. The constants in the error terms then grow like 1/(n−1) for n → 1, and this is why n = 1 needs Step 4.
(vi) *Uniformity in c.* For one CFT the constants in (R1) are fixed numbers. For a family of CFTs with c → ∞ it is an assumption that they are of order c. It has three parts.

 - The boundary entropy: log g_a = O(c).
 - The strip with a on both sides does not have too many light states: log Z = O(c) for an annulus with sides of the same order. (This is a bound. It is not assumed that one state dominates.)
 - The constants of the twist fields are of order c. This depends on the cutoff. It follows from the other two parts if the cutoff is a small disc that is removed around each end of a region, with the condition a on its edge (arXiv:1608.01283, Sections 1 and 2). Then each end contributes log g_a to S_n, for every n, up to O(c). (With another condition on this edge it can fail.)

One expects all this if a has a dual in classical gravity, because then log g_a and log Z are actions of classical solutions, of order 1/G_N. In the simplest model, three-dimensional gravity with a brane of tension T, where |T| < 1 in units of the inverse AdS radius, both are known: log g_a = (c/6) artanh T, and for a strip of width w whose Euclidean time has the period ℓ

  log Z = max{ πcℓ/(24w), πcw/(6ℓ) + 2 log g_a }

(arXiv:1105.5165, eqs. (29), (32) and (33); the two terms are the ground states of the two channels). So both are of order c, as far as the classical action can tell. In the supergravity solutions for the D1–D5 system the boundary entropy, measured from that of a reference solution, is indeed of order c (arXiv:1111.6912, eqs. (4.14) and (4.16)).

Here is an example in which the conditions can be checked. Let X be a CFT with a boundary condition u and one ground state on the strip with u on both sides. Take the symmetric orbifold X^N/S_N, with c = Nc_X. (If X is the sigma model on T⁴, this theory is dual to strings on AdS₃×S³×T⁴ with the smallest NS flux, arXiv:2110.05509, Section 1.) The condition u for all N copies and an irreducible representation ρ of S_N together define a boundary condition a of the orbifold, with log g_a = N log g_u + log(dim ρ) − ½ log N! (arXiv:2110.05491, Sections 3 and 4.1.1). The states on its strip are the S_N singlets in H^{⊗N}⊗ρ⊗ρ*, where H is the space of the strip of X. So a level W of H^{⊗N} contributes the multiplicity of ρ in ρ⊗W. This is at most dim W, and it is 1 for the ground state. Hence log Z ≤ N log Z_u = O(c) for every ρ. The squares of the dimensions of all ρ add up to N!. So there is a ρ with (dim ρ)² ≥ N!/p(N), where p(N) = e^{O(√N)} is the number of partitions of N, and for this ρ log g_a = N log g_u + O(√N). So the first two conditions hold, and with the cutoff above also the third. They do not hold for every a: for the trivial representation log g_a contains the term −½ log N!, which is larger than O(c). If X has infinitely many boundary states, as the sigma model on T⁴ has, a typical boundary state of the orbifold is made of N different ones, u_1, …, u_N. For it log g_a = Σ log g_{u_i} + ½ log N! is larger than O(c), too (same source, Section 4.2.1). So there our a is a special choice. (`check_orbifold.py` confirms these statements for N ≤ 10.) For the points of the moduli space where the bulk is described by classical gravity we have only the classical actions above, and no check in the CFT.

*[Not included: lines 349–357 of the run's solution.md, Remark (vii) of Section 2.3 (several openings, eq. (2.15f)). Not part of this submission.]*

### 2.4 An exact formula

The errors in (2.9) are of order c. If a hot region is made from two pieces and opened at the same moment, the result is exact, for every L/β.

*The pieces.* Take two intervals of length L/2 with the boundary condition a at all four ends, each in the state e^{−(β/4)H}|a⟩⟩, where |a⟩⟩ is now the boundary state on the interval. They contain no black hole: each of the two states is a conformal image of the vacuum (Appendix D.4 [not included]). Let k = 2π/β, and let y(z) be the conformal map of the rectangle 0 < Re z < L/2, |Im z| < β/4 to the right half-plane that maps the middles of its two walls to 0 and ∞ and has y'(0) = 1. Put

  g(x) := y(x)/y'(x)^{1/2} = sinh(kx)/(k cosh^{1/2}(kx)).   (2.16)

This is the solution of Hill's equation that starts at an end of the interval. It grows like e^{πx/β}. (The second form holds up to exponentially small terms, except within a distance of order β from the other end x = L/2, where g(L/2) = y(L/4).)

> **Theorem 3.** Let the bath be two half-lines with the condition a at their ends, each in its vacuum. At time 0 join the four pieces to one line, in the order bath, interval, interval, bath. The hole B is the region of the two intervals. Then for every CFT with a conformal boundary condition a, for n = 1, 2, 3, …, for 0 < t < L, t ≠ L/2, and up to terms that vanish with ε,
>
>  S_n(R_t) = (c/6)(1+1/n) log[ t · g(min{t, L−t}) ] + C_n + 2 log g_a · θ(L/2 − t).   (2.17)
>
> C_n depends on the CFT, on n and on the cutoffs, but not on t, L or β. log g_a is the boundary entropy of the condition a, and the step function θ is 1 before the Page time L/2 and 0 after it.

For L ≫ β the main term is the replica-wormhole value ½(1+1/n)·min{2st, S_0−2st} again, because log g(x) = πx/β up to O(log(β/ε)).
*What it adds.* (2.17) gives the dependence of all moments on the time at every L/β and at finite G_N, up to one constant for each n. So it gives the exact coefficient of 1/G_N in every difference S_n(R_t) − S_n(R_t') at fixed L/β, if the slits are made narrow first and then G_N → 0. (If L/2 lies between the two times, the difference contains 2 log g_a. This can be of order 1/G_N, too.) The proof uses only the rules (R1) and (R3).
The price is that this hole is never isolated. The state of hole and bath together is a conformal image of the vacuum, as in Proposition D.2 [not included], and its bulk is a piece of AdS₃ in other coordinates. Only the region B by itself is like a BTZ hole. It has the stress tensor of a hole, with the horizon entropy (2.1): this is the hole that one would get by closing B to a ring at the time t.

![Geometry of Theorem 3](figures/sketch_theorem3.png)

*Sketch. Left: the four pieces, and the line that they form after time 0. Right: the path integral for the norm of this state. The baths are half-planes, and the intervals are rectangles of height β/2. Narrow slits (grey) connect them. The surface has one edge (orange) with the condition a: it is a disc. Crosses: the twist fields for Tr ρ_B^n, shown at time 0.*

*Proof.* *One disc.* By (R3) the norm of the state is a path integral over two half-planes (the baths) and two rectangles, which are connected in a chain through three slits. This surface is a disc, and its whole edge has the condition a. Tr ρ_R^n = Tr ρ_B^n is a two-point function of twist fields on it, one at each of the two links, at the time t. So (2.11) holds.
We need the constant in (2.11) also for χ → 1. Then the two twist fields are much closer to the edge than to each other, and the two-point function is the product of two one-point functions. Each of these has an additional factor g_a^{1−n}, because n copies of the disc that are glued at one twist field have one edge instead of n. So then S_n(R_t) = (c/6)(1+1/n) log Q_R + 2 log g_a + const, with the same constant as in S_n(R_t) = (c/6)(1+1/n) log Q_B + const for χ → 0.
*Hill's equation.* w is a ratio of two solutions of Hill's equation. So (w_2−w_1)/(w_1'w_2')^{1/2} is the value at the second link of the solution u that starts at the first one with u = 0, u' = 1. In particular S_geo(B) = (c/3) log(Q_B/ε) is the quantity (2.3). In the same way (w_1+w̄_1)/(w_1'w̄_1')^{1/2} belongs to the solution that starts with the right-movers at one link and runs through the far end of this half-line to the left-movers at the same link.
A joint adds for each chirality the pulse (12π/c)T = ¾ε²/(z²+ε²)². This is the stress tensor of the map z + (z²+ε²)^{1/2}, which takes two half-planes that are connected through a slit to one. A solution that reaches the pulse with the value u_0 and the slope u_0' leaves it as

  (2u_0/ε)z − ½εu_0'.   (2.18)

A solution that vanishes at the distance x from an end of an interval has at this end the value g(x) times its first slope. If it enters an interval through an end with the value 0 and the slope u', its value at the distance x is u'g(x). In the vacuum of the bath one has x instead of g(x).
At the time t, B contains for each chirality a piece of length t of the bath, the pulse of one link and what is left of the hole. The radiation that has passed one link consists of the emitted piece and the pulse, followed by the vacuum of this half-line. So up to terms that vanish with ε

  t < L/2: Q_R = 2t·g(t)/ε, Q_B = (2/ε)²·t·g(L/2)·g(L/2−t);
  t > L/2: Q_B = 2t·g(L−t)/ε, Q_R = (2/ε)²·t·g(L/2)·g(t−L/2).   (2.19)

The larger one contains also the pulse of the joint p in the middle. So for ε → 0 we have χ → 1 before and χ → 0 after the time L/2, and the smaller one is 2t·g(min{t, L−t})/ε. This is (2.17). (For a given ε the corrections to (2.17) are of order c at most, even at t = L/2. This follows from (2.12).) ∎

*Remarks.* (i) *The two saddles.* In a holographic CFT (c/3) log(Q_B/ε) is the length over 4G_N of the geodesic between the two links, and (c/3) log(Q_R/ε) + 2 log g_a that of two geodesics that run from the links to the brane on which space ends. The first is the replica wormhole for n → 1, the second is Hawking's saddle. (2.17) says that for n = 1 the smaller one is the exact answer, up to a constant that does not depend on the time. For n = 2, 3, … the logarithm in (2.17) has the additional factor ½(1+1/n), and 2 log g_a has not.
(ii) *One interval.* The joint p plays no role. For one interval of length L instead of two, (2.11) holds with Q_B = 2t·g(L−t)/ε and Q_R = 2t·g(t)/ε, where g now belongs to the length L. Then Q_B/Q_R = e^{π(L−2t)/β}. So the change from one value to the other takes a time of order β, and during this time φ_n is needed, which depends on the CFT. For free fermions φ_n = −(1/12)(1+1/n) log(1−χ), and the two saddles add up: S_n(R_t) = −(1/12)(1+1/n) log(Q_B^{−2} + Q_R^{−2}) + const. This holds for two intervals, too. There the sum is the one in (2.17) even while the pulse from p passes the link. So for free fermions (2.17) is also true at t = L/2.
(iii) *An interacting CFT.* (2.17) depends on the CFT only through c, log g_a and the constants C_n. We tested this also for a CFT that is not free, the critical three-state Potts chain (Section 2.6 [not included]).

(iv) *Joined first, opened later.* One can also join the ends of the two intervals pairwise, at two points p and q, to a circle of length L, leave it alone for a time t_w ≥ β/2, and then open it at q to a bath that is an infinite line. The circle is an isolated BTZ hole. A solution of Hill's equation is multiplied by [(2/ε)g(L/2)]² once around it. This is e^{πL/β} times a power of β/ε, so by the argument after (2.1) the horizon has the entropy S_0 + O(c log(L/ε)). **Here a black hole forms from a pure state without a horizon, in a specified process, and then drains. It obeys (2.9), too, but with the error O(c log(L/ε)), where ε is the width of the pulses from the joints.** Indeed, by (R2) the joint at p has no influence on A as long as t < L/2 − t_w. For these times one can leave p open. Then the path integral runs over two rectangles that are connected through one slit. This is a disc, no cut is needed, and (2.12) gives the lower bound for every n. For later times use Theorem 1(b) for n = 1, and for n ≥ 2 Step 6 of the proof of Theorem 2 with one change. The joint at q then lies inside Q, so it enters only the constant C', and there we represent it by a slit (first sentence of (R3)). But its pulses have energies of order c/ε, they are in P, and ω^{−1} amplifies high energies: it takes a length of order ηβ out of the circle that runs through the slit, and this circle has only the length 4ε. So divide P also at the distance ε on both sides of each pulse. On these short pieces ω^{−1} takes out less than πε, and then C' is again the partition function of a surface with circles of positive length and conical points of positive angle. The new points change log C', log Tr ω^{n'} and log Tr (π')^n only by O(c log(β/ε)). The folded strip contains the slit p and is a disc. (Without the change C' is infinite. Both statements were checked for free fermions, `check_step6.py`.) For the upper bound for n ≥ 2 replace both joints by slits, one after the other. Then the world-sheet is an annulus again, and Step 5 can be repeated. By (2.18) the slits change all these quantities only by powers of L/ε.

### 2.5 Black holes that depart

By Theorem 1(c) the radiation has less entropy than the replica-wormhole value if, at the time t/2, the region G of the closed hole is less entangled with the rest than in a thermal state. Such holes exist in every CFT that has a conformal boundary condition a, with the same energy density as all others.

*The states.* Let 0 < w < L/2. Divide the circle by two walls at x = ±(w+η) into two intervals with the condition a at all four ends. Here ε ≪ η ≪ β. This small shift only keeps the pulses from the walls away from the link when it is opened, and we write 2w and L − 2w for the lengths of the intervals. Take a product of two pure states, one on each interval. Let ψ be the state of the undivided hole at time 0 that evolves into this product if the link stays closed and the walls are put in at the time w. We use two kinds of such states.

(A) Both intervals are in the state e^{−(β/4)H}|a⟩⟩ of Section 2.4. Then ψ is the *time reverse* of a natural state: make a hole of two intervals as in Remark (iv) of Section 2.4, now of the lengths 2w and L − 2w, leave it alone for the time w, run it backwards, and open it in the middle of the first interval. (Every CFT has an antiunitary symmetry, CPT, that reverses time.)

(B) Both intervals are in energy eigenstates, with the energy density of temperature 1/β.

> **Proposition 1.** In every CFT with a conformal boundary condition, let
>
>  r(t) := min{ t, |t − 2w|, L − t }.   (2.20)
>
> (a) These holes have the uniform energy density of temperature 1/β, except in four pulses with the energy O(c/ε) and, for (A), within a distance of order β from them. (ε is now also the time in which the walls are put in.)
> (b) The hole (A) has for n = 1 at all times 0 < t < L, and for n = 2, 3, … at all times t ≤ 2w,
>
>  S_n(R_t) = ½(1+1/n)·2s·r(t) + O(c log(L/ε)).   (2.21)
>
> (c) The hole (B) has S(R_t) ≤ 2s·r(t) + O(c log(L/ε)) at all times 0 < t < L. For every w there are e^{S_0−o(S_0)} orthogonal states of this kind.

At the Page time r = |L/2 − 2w|. So **in every holographic CFT with a conformal boundary condition there are explicit pure states of a black hole whose radiation has the entropy ½S_0·|1 − 4w/L| at the Page time, where the replica-wormhole value is ½S_0.** With w between L/4 and L/2 every value from zero to the replica-wormhole value occurs, for all Rényi entropies at once. (For n ≥ 2 and t > 2w we use only S_n ≤ S_1. In the tests of Section 2.6 [not included] (2.21) holds there, too.)
The mean stress tensor does not distinguish these states. Apart from the pulses it is the same as for every other state here, and so are S_rad, S_BH and both geodesics of Theorem 1.
Correlation functions can distinguish them. In (A) a right-mover at x and a left-mover at x − 2(t−w) were at the same point at the time w, so they are strongly correlated. But not even all correlation functions of the stress tensor are always enough. Let the walls be at x = ±L/4. Join the same two intervals at these points, and let this natural hole grow to the age L/2 − w ≈ L/4. **Then it has exactly the same correlation functions of T and T̄ as the hole (A).** Indeed the two states differ by an evolution over the time L/2, if we put in the walls with the inverse of the unitary that joins the intervals. This evolution is a translation by L/2, which leaves both states unchanged, times a full turn of the left-movers, which commutes with T and T̄.
(It is not obvious that such states exist. If one starts from a product state of hole and radiation at the Page time and evolves it back, one does not in general find an empty bath at time 0.)

*Proof.* (a) The stress tensor of an interval only moves around the circle formed by its two chiralities. In an eigenstate its mean does not depend on time, so it is uniform. In (A) the path integral for an interval runs over a rectangle with the condition a on its whole edge. At the distance x from the nearest end the stress tensor of each chirality is therefore (12π/c)T = (π/β)²[1 − 3 sech²(kx)] at the time w. So it is uniform except within a distance of order β from the walls. Backwards in time the walls are removed at the time w, which emits two pulses at each wall. For ε ≫ β²/L their energy is small compared with E.

(b) Because of the shift η the pulses are not at the link when it is opened, and Theorem 1(c) can be used. "Up to logarithms" means up to O(c log(L/ε)).
*Times t < 2w.* By Theorem 1(c), S_n(R_t) = S_n(ρ_A) up to logarithms, where A is the interval |x| < t/2 at the time t/2 in the closed hole. A signal from the walls, followed back in time, does not reach A. So by (R2) ρ_A is the same as if there were only the interval around the link, which has the length W = 2w + 2η. The path integral runs over one rectangle, which is a disc, and (2.12) holds. At the time w the right-movers of A are at distances between d_1 = η and d_2 = η + t from one wall, and its left-movers at the same distances from the other one. So (c/3) log(Q_B/ε) = S_geo(A) = 2st up to logarithms. The map y of the rectangle has y(z)·y(W−z) = C² with C = y(W/2). This gives

  χ = C²[y(d_2) − y(d_1)]² / ( [C² + y(d_1)²]·[C² + y(d_2)²] ).   (2.22)

For t ≤ w this is at most ½, so S_n(ρ_A) = ½(1+1/n)·2st up to logarithms. For t > w one finds −log(1−χ) = (4π/β)(t − w) + O(log(β/ε)), and (2.12) gives S_n(ρ_A) = ½(1+1/n)·2s(2w − t). (On the interval the right-mover and the left-mover at the same end of A have the distance 2w − t at the time w. This is the second channel of (2.12).)
*Times t > 2w, n = 1.* Now use the region G of Theorem 1(c), |x − L/2| < (L−t)/2 at the time t/2, and let G' be G without a piece of length 2η at each end. ρ_{G'} depends only on the other interval. As before, S(ρ_{G'}) = 2s·min{L−t, t−2w} up to logarithms. The two pieces have entropies of order c log(L/ε), so S(ρ_G) is the same up to logarithms.

(c) Take t = 2w, so that G is the region w < x < L − w at the time w. By (R2) the walls act only within the distance ε. So outside this distance the state is, just before the time w, the same as if the walls were there already. Then G consists of the second interval, which is in a pure state, and of two segments of length η at the ends of the first one. The entropies of these segments and of the pieces next to the walls are O(c log(L/ε)). So S(ρ_G) = O(c log(L/ε)), and Theorem 1(c) gives S(R_t) = O(c log(L/ε)) at t = 2w. For the other times use Theorem 1(b). At t = 2w, up to logarithms, 2st − S(R) = 4sw and S_0 − 2st − S(R) = S_0 − 4sw. The first never decreases, so S(R_t) ≤ 2s(t − 2w) later. The second never increases, so S(R_t) ≤ 2s(2w − t) earlier. The other two bounds in (2.20) are those of Theorem 1(a).
Different pairs of eigenstates give orthogonal states because the evolution is unitary. By Cardy's formula the two intervals have e^{S_0−o(S_0)} pairs with this energy density. ∎

*What it looks like.* These holes behave like two holes of the lengths 2w and L − 2w that evaporate one after the other. For (A) the radiation runs through the two Page curves in turn: the quanta emitted between w and 2w purify those emitted before w. If the two intervals at w = L/4 are not in a product state but in their thermofield double, the radiation has the replica-wormhole entropy at all times.

*In the bulk.* For the hole (A) we can say what the full gravitational calculation gives. Let the condition a have a bulk dual in which space ends on a brane. For A at the time t/2 < w the Ryu–Takayanagi formula then has two candidates: the geodesic between the ends of A gives 2st, and two geodesics that run from the ends of A through the horizon to the brane give 2s(2w − t) (arXiv:1303.1080, Sections 2.2, 3.6 and 3.7). This is the past horizon, because the walls are in the future. For t > 2w the same holds for G and the other interval, now with the future horizon: the two candidates are 2s(L − t) and 2s(t − 2w). In both cases the smaller one is (2.21) for n = 1. So with all surfaces included, gravity gives the actual entropy of this hole. What fails is the pair of saddles that is known from the exterior metric. No argument that uses only this metric, or only correlation functions of the stress tensor, can prove the Page curve of a given hole.

*Are these states natural?* No. They are fine-tuned: their two parts would lose all entanglement at one time in the future if the hole stayed closed. Compare the hole (A) with the natural state of which it is the time reverse, opened at the same place. Their mean stress tensors differ only in the position of the pulses, and for w = L/4 all correlation functions of the stress tensor agree, if the age is adjusted by 2η. But in the natural state the surfaces through the horizon keep growing, and the Ryu–Takayanagi formula gives min{2st, S_0 − 2st}. So in a holographic CFT one expects the replica-wormhole value for the natural hole, while (2.21) is proved for its time reverse. The difference is in the other fields, that is, in the matter and not in the boundary gravitons.

*Random phases, not random microstates.* For each w the states (B) nearly fill the energy window. Their average is a mixed hole whose radiation has the entropy ½S_0 at the Page time, but for w = L/4 every single one of them has S(R) = o(S_0). So an average over a basis of microstates says nothing about its members. The members of the families in Section 5.3, for most of which the replica values are right, are superpositions with generic phases, and then the two parts are entangled. If randomness has a role in the replica-wormhole calculation, it is here: in the phases of the state, not in the couplings.

*[Not included: lines 449–829 of the run's solution.md, Section 2.6 (checks and limits: numerical tests with free fermions, interacting rings and the Potts chain, and remarks on old holes, several openings, states without a horizon and free theories; Part I §I.6 reports the tests that `verify/run.sh` reruns), and the run's "Part II. General theory": Sections 3 and 4, the introduction of Section 5, and Sections 5.1 and 5.2.]*

### 5.3 Three bulk dimensions: most states

*Set-up.* We use the hole on a circle of length L from Section 2.1, with a link that is opened K times. By Theorem 1 the state of a single hole decides whether its radiation follows the Page curve. For most states of any family that fills the hole, Section 4 [not included] gives the answer, because conformal symmetry fixes what it needs to know about the mixed hole. In this section o(S_0) refers to β/L → 0, that is, to holes whose horizon is much longer than the AdS radius. It includes terms of order Kc·log(L/ε) from the ends of the removed segments. (If t is larger than L, read t/ε for L/ε.)
(In a CFT only chiral fields move on light rays. The other fields of an interacting CFT spread inside the light cone. So the proofs use only the stress tensor, causality and relative entropy, and for one opening Lemma 1 and the positivity of the norm.)

> **Theorem 8.** In every CFT, as long as D ≤ L:
> (a) The mixed hole that starts in the thermal state ω_0 = e^{−βH}/Z has for m = 1, 2, 3, … and β ≤ D ≤ L − β
>
>  S_m(σ⁰_R) = ½(1+1/m)·S_rad + o(S_0),  S_m(σ⁰_B) = ½(1+1/m)·S_BH + o(S_0).   (5.3)
>
> (b) Take an ensemble of Lemma 2 [not included] whose average ω has a uniform energy density, the mean energy E and the entropy S(ω) = S_0 − o(S_0), where log g = o(S_0) and g Tr ω² → 0. For all but a fraction o(1) of its members, at any fixed time,
>
>  **S(R_t) = min{ S_rad(t), S_BH(t) } + o(S_0).**   (5.4)
>
> (c) Let n ≥ 2 be an integer and μ = min{D, L−D}/L. For all but a fraction o(1) of the members
>
>  S_n(R_t) = ½(1+1/n)·μS_0 + o(S_0) for the states Σ_i e^{iθ_i} e^{−βE_i/2}|i⟩ with random phases,   (5.5)
>  S_n(R_t) = [n − (n² − (n²−1)μ)^{1/2}]/(n−1) · S_0 + o(S_0) for an n-design on an energy window.   (5.6)
>
> For one opening the error in (5.3) is only O(c), with a constant that does not depend on c if those in (R1) do not, if ½(1+1/m)·λ(D) is added on the right-hand sides, with λ from (2.9), and S_BH stands for S_0 − 2sD. If the link is opened more than once, (5.3) for m ≥ 2 and part (c) assume that the vacuum dominates on the replica surfaces (see the proof of (a)).

*Proof.* (a) *One opening.* The map (2.7) removes the bath also if the hole starts in a mixed state. So S_m(σ⁰_R) and S_m(σ⁰_B) are equal, up to O(c) and the logarithm in (2.4), to S_m(ω_Y), where ω_Y is the restriction of ω_0 to an interval Y of the closed hole, of the length ℓ = D for R and ℓ = L−D for B. Let β ≤ ℓ ≤ L−β. As in the proof of Theorem 2 it is enough to find S_m(ω_Y) for a cutoff that is a fixed small fraction of β, and to add (c/6)(1+1/m) log(β/ε) afterwards.
*Upper bound.* For m = 1 it is Theorem 1(a). (The energy density of ω_0 is that of the temperature 1/β up to a relative error of order β/L. This follows as in the proof of Theorem 2, because log Z is a convex function of L.) For m ≥ 2, Tr ω_Y^m is a path integral on m tori that are glued along Y. Use x as the time. Outside Y there are m circles of length β, on Y there is one circle of length mβ. So

  Tr ω_Y^m = Z^{−m} Σ_{a,b} |V_ab|² e^{−(L−ℓ)E_a − ℓE'_b},

where E_a and E'_b are the energies on these circles and V_ab is the matrix element of a twist field. **All terms are positive.** The two ground states alone show that log Tr ω_Y^m is at least (πcℓ/6β)(1/m − m) − O(c). This is S_m(ω_Y) ≤ ½(1+1/m)·2sℓ + O(c). (The surface has genus m. No assumption is needed about which states dominate on it.)
*Lower bound.* ω_0 is the reduced state of one circle in the thermofield double, so we can use Lemma 1 in the form of Remark (iv) in Section 2.3. Make the cut in the middle of the complement of Y, over the length β/2, and trace out the second circle. This gives ω_Y ≤ C·π_Y with log C = O(c). The folded surface is a sphere. So π_Y is a conformal image of the vacuum on an interval, that is, a state of the form (2.6). Its stress tensor is that of the temperature 1/β up to terms that fall off exponentially with the distance from the folds, which is at least β/4. So S_m(π_Y) = ½(1+1/m)·2sℓ + O(c). For m ≥ 2 we get S_m(ω_Y) ≥ S_m(π_Y) − (m/(m−1)) log C. For m = 1 we use D(ω_Y‖π_Y) ≤ log C, and that the mean of −log π_Y, an integral of the stress tensor, is the same in ω_Y and in π_Y up to O(c). This proves (5.3) for one opening. (No boundary condition is needed here. For c → ∞, (R1) contains the assumption that the constants of the twist fields and log Z for the square torus are of order c.)
*m = 1, several openings.* By Theorem 1(a) and (b) S(σ⁰_R) ≤ S_rad and S(σ⁰_B) ≤ S_BH up to o(S_0), and by subadditivity the sum of the two entropies is at least S(ω_0) = S_0 − o(S_0).
*m ≥ 2, several openings.* Tr(σ⁰_X)^m is a path integral on m copies of space-time that are glued along X. Follow the stress tensor of each chirality around the circle. On the segments that end up in X its thermal circle has the length b = mβ, on the others b = β. If the vacuum runs along a segment of length ℓ ≫ b, one chirality contributes log Z = πcℓ/12b. What happens at the ends of the segments changes log Z by O(Kc log(L/ε)). So log Tr(σ⁰_X)^m = (πcℓ_X/12β)(1/m − m), where ℓ_R = 2D and ℓ_B = 2(L−D) are the lengths for both chiralities together. This is (5.3). (It is the standard calculation of arXiv:hep-th/0405152.)
(If D or L − D is smaller than β, the smaller part has only the entropy O(Kc log(L/ε)) by Theorem 1(a). This is enough for (b) and (c).)
Does the vacuum run along the segments? The replica contour meets the openings in nested order. So the vacuum dominates if time-ordered thermal correlations between different openings die out. This is what one expects in every CFT, but we have not proved it.

*[Not included: lines 862–1429 of the run's solution.md, the rest of Section 5.3 (the proofs of Theorem 8(b) and (c), which families satisfy (b), large central charge, what this says about gravity, a figure, limits, a numerical check, what was known), Sections 5.4–5.7 and 6, the run's "Part III. Tests, earlier work, status" (Sections 7–9), and Appendices A–C and D.1–D.4 with the heading of Appendix D.]*

### D.5 Theorem 1(c) by data processing, and later openings

We use the notation of Section 2.2. Let the link be open since t = 0, after any earlier history, and let the total state be pure. Let G end at a small distance η from the light rays that start at the opening.

*Upper bound.* The signal from the opening has not reached G, and by causality B at the time t contains the observables of G. So D_G ≤ D_B, or S(ρ_B) ≤ S(ρ_G) + S_geo(B) − S_geo(G).
*Lower bound.* Let Q be the complement of G at the time t/2: the rest of the circle together with the bath. By causality it contains the observables of R at the time t. So S(ρ_R) ≥ S(ρ_Q) + S_geo(R) − S_geo(Q). The opening acts on Q by a unitary, so S(ρ_Q) is the same as if the link had stayed closed, and then it equals S(ρ_G) because the total state is pure.
*The first opening.* Take η equal to a few times ε, and use the rule (2.18) for the pulses. For each chirality B consists of the same piece of the closed hole as G, a pulse, and a piece of length t of the vacuum. So its u is larger than that of G by the factor 2t/ε. R consists of the emitted piece, a pulse, and the vacuum beyond it, through infinity. This gives the same factor 2t/ε relative to the emitted piece. In Q the solution passes two pulses, one in the bath and one in the hole, with the vacuum between them, and comes out unchanged. So S_geo(Q) is the value for the complement A of G in the closed hole, and S_geo(B) − S_geo(G) = S_geo(R) − S_geo(A) = (c/3) log(2t/ε) + O(c), for every T(z) whose energy density near the link is much smaller than c/ε². As S(ρ_B) = S(ρ_R), the two bounds give (2.4) for n → 1, up to a constant of order c.
*Openings that are not slits.* (2.18) is the rule for a slit. Let the opening be any event that obeys (R2), takes a time of order ε and emits pulses with an energy density of at most the order c/ε². Then a pulse multiplies the pair (u, εu') by a matrix with determinant 1 and entries of order one. The upper bounds on u that we used stay the same up to factors of order one. In S_geo(R) we also need that the entry m that turns u into εu' is not small. Let the solution arrive at the first pulse of Q with the value u_0 and a slope much smaller than u_0/ε. It leaves the pulse as a straight line with the slope mu_0/ε, runs through infinity, changes its sign there, and arrives at the second pulse, which has the same position as the first one up to O(ε). By the proof of Theorem 1(a) it is positive on this whole way. So the zero of the line lies within a distance O(ε) of the pulse, and the value of the line there is at most of order mu_0. But value and slope times ε cannot both be small compared with u_0, because the determinant is 1. So m is at least of order one (more precisely, at least 1/3K_1, if the pulses lie within |z| ≤ ε and K_1 is the largest of the matrix elements; `check_pulse.py` tests this with random pulses). This is all that the two bounds need: S_geo(B) and S_geo(Q) from above, and S_geo(R) from below. **Therefore the last sentence of (R3) is not needed for the entropy in Theorem 2, nor in Theorem 1(c) as long as the first opening lasts. It is enough that the energy density of the pulses is at most of order c/ε².** (The next paragraph also needs S_geo(B) from below. This follows in the same way for the other pulse, if one runs through Q in the opposite direction, from a point whose distance from the pulse is much larger than ε.)
*Constants in Theorem 1(b).* As long as the first opening lasts, the terms of order c log(L/ε) in the first sentence of Theorem 1(b) are only of order c. Indeed S(R_t), S_geo(B_t) and S_geo(R_t) differ from S(ρ_G) = S(ρ_A), S_geo(G) and S_geo(A) by the same logarithm, up to O(c). When t grows, the domain of dependence of G shrinks and that of A grows. So S_geo(G) − S(ρ_G) never increases, and S_geo(A) − S(ρ_A) never decreases.
*Later openings*, after the time d. The upper bound is unchanged. In the lower bound the radiation from the earlier openings now lies between the two pulses. Look at the bath at the moment of the last opening. The solution that starts from zero at the link, passes the earlier radiation and comes back to the link from the other side is positive on this way. So its next zero is at a distance z_0 ≥ 0 behind the link. For each chirality this gives S_geo(R) − S_geo(Q) = (c/6) log[(z_0+d)/(2z_0η/ε + ε/2)], and with η = ε this is at least −O(c). So S(ρ_G) − O(c) ≤ S(ρ_R) ≤ S(ρ_G) + (c/3) log(2d/ε) + O(c). ∎

*[Not included: lines 1440–2103 of the run's solution.md, Appendices E and F (lattice models and data tables), the end of the run's write-up.]*

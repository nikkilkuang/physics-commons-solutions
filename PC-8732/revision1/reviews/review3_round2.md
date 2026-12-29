# Review 3, round 2: the stationarity step (`revision/step4_stationarity.md`)

Reviewed version: md5sum `bba194aca6eda93c59dbe0a7c258fe7a` of /workspace/revision/step4_stationarity.md (436 lines), together with /workspace/revision/changes.md.
Reviewer: fresh context. Read: review_brief.md; prior/package/proof.md (all); step4_stationarity.md (all); changes.md (all); the places of prior/package/README.md and issue.md that changes.md refers to; the author's scripts (`packets.py` was needed for the step function ϑ, which the text does not give). Not read: log.md, plan.md, status.json, anything else in reviews/, the scratch folders of other reviewers.
Own code: /workspace/scratch/review3/ (`rw.py` own Regge–Wheeler solver, `kappa.py`, `kpar.py`, `kper.py`, `lemmas.py`, `eps5.py`, `recoil.py`, `quotes.py`). The author's scripts were run only in a copy in this folder.

**Verdict in one sentence.** I could not break the stationarity step: the Proposition (0.1) follows from assumptions 1, 2, 3 and 5 in the form of section 1, with the stated error terms; but the Consequence (0.2) is not yet proved for a hole that can move, because the recoil turns the commutators [f_i, a_j*] into operators, while the proof needs exact numbers (O1, GAP, repair visible), and because the accuracy of the position label is not shown (O2, smaller GAP, repair visible).

---

## Objections

### O1. The motion of the hole inside a slot makes [f_i, a_j*] an operator. The text books it as an error of numbers. — GAP (touches the Consequence (0.2), not the Proposition)

*Place.* Section 1, second paragraph: "During a slot the hole moves by about S₀^{−1/4}r₀ … This changes N_H and r′ … only by an amount of the order S₀^{−1/4} …, which I count to the errors ε₃ and ε₅ below." Section 1, (5) with (1.2): "for given x … [f_i, a_j*] = B_ij are numbers with ‖B − B^lin‖ ≤ ε₅", and "the commutation relations are exact on 𝒦_x". Used in (4.1): "[d_j, f_i*] = 0 … they are operators of R_p", and so in (3.2).

*What fails.* For N_H the booking is right, because only mean values are used. For r′ it is not. The displacement of the hole relative to the label x is not a number for given x. It is the position operator X̂ of the hole, with a spread. A hole at the place X̂ reflects with S = e^{−iωn·(X̂−x)} s e^{iωn·(X̂−x)}, where s is diagonal in ℓ. So

[f_{ℓ+1}, a_ℓ*] = iω (s_{ℓ+1} − s_ℓ) ⟨ℓ+1|n|ℓ⟩·(X̂ − x) + O((X̂−x)²),

which is an operator with a spread that is not zero. With my own reflection amplitudes the factor in front of (X̂−x)_z is 0.31/r_h and 0.34/r_h for photons, ℓ = 1→2, m = 0, at ωr_h = 0.6 and 0.8 (`recoil.py`). ε₅ in (1.2) measures the distance between two matrices of numbers. This effect is not of that kind.

*It cannot be removed by better labels.* The positions of a hole of mass M at two times t, t+τ of the same slot obey [X̂(t), X̂(t+τ)] = iτ/M. So for every label ΔX(t)·ΔX(t+τ) ≥ τ/2M. For τ ~ L this means a spread of at least about 1.8 S₀^{−3/8} r₀ at one of the two times. So (5) with exact numbers on 𝒦_x contradicts a finite mass and statement 3 of A2. The hypotheses of the Consequence then hold for no hole that recoils: as an implication (0.2) is not wrong, but it is empty. (The text sees the dependence on the position itself, in "*Where (5) holds*": in a state with the hole somewhere else the wave "meets no hole". The same dependence is there inside the spread of X̂, only smaller.)

*Two more reasons of the same kind.*
- 𝒦_x is invariant under *all* Weyl operators of the f and the a. So it contains states with arbitrarily strong waves (S₀ quanta and more), in which the hole has another mass or has been kicked to another place. There (5) is wrong at order one. The package says "also when other *weak* waves come in". "Precisely: …" in section 1 is stronger than the sentence that it explains.
- The other corrections that the package itself names are operators, too: the gravitational interaction (~S₀^{−1/2}, the exponential formula of [KVV] in §7.4.4) and the spin of the hole (~S₀^{−1/2}; section 1 does not mention the spin).

*Why it matters.* If [d_j, f_i*] is not zero, the c_k are not a part of R_p, and S(F_p|R_p) ≤ S(F_p|C) in (3.2) has no proof. Section 13 says itself that "the argument uses that the commutators in (5) are numbers" and that the case of operators "is not worked out here". The package covered that case with an explicit extra assumption (the swap of the c's with auxiliary oscillators, bracket in the proof of Theorem 9). The new text drops this from the proof, although its own section 1 needs it. So changes.md, items 4, 5, 7 and 9 (and README l. 24, issue.md l. 98: "errors that are o(1) as a matrix are enough") claim more than is proved: this is shown only for errors that are numbers, while the known ones (recoil, spin, gravitational interaction) are operators.

*Repair that I see.* It should not change κ.
(a) The main part is harmless. Let Z be the position (mass, spin) of what is left after the period p. It is an observable of R_p and commutes with N(u_{ν−1}) and F_1, …, F_p. Where the commutators are functions B_ij(Z), one can condition on Z as on x, without any cost, because S(F_p|R_p) ≤ S(F_p|C Z) = Σ_z p_z S_z(F_p|C). (The functions r̂yφ_k have to be cut to the packets in 𝓘 first, because later packets do not commute with Z. This gives one more term like δ_k³.)
(b) For the rest (recoil of the single quanta of the period, gravitational interaction) one needs the swap argument: S(F_p|R_p) = −S(F_p | radiation before F_p), and this changes by o(m) for each period if the swap changes the state of the radiation by a sufficiently small amount in trace norm. There are ~S₀/ln S₀ periods with m ~ ln S₀ packets each, so an error o(m) per period is enough.
*What would settle it:* a form of assumption 5 that allows operators close to numbers (a statement about the state, not about all of 𝒦_x), one more error term in (3.2)/(7.4), and corrected sentences in changes.md. If the author does not want this, the Consequence has to say that it holds for the idealisation of a hole that does not move during a slot.

### O2. That the label x gives the position of the hole to an accuracy ≪ r_h is not shown, and the reason given is not correct. — GAP (small)

*Place.* Section 10, "The label", and the bracket after "The rest": "The labels must give the position much more accurately than to r_h … What N_X(u_{ν−1}) does not contain is only what is just crossing the cut ν−1 … The recoil of these quanta changes the position in the next slot, relative to the label, at most by about S₀^{−1/4}r₀". Also section 1, "read off from the earlier radiation".

*What fails.* This assumes that the position of the hole is fixed by the recoil of the quanta that have gone out. It is the sum of this recoil and of the free motion of the centre of mass of the initial hole, which is not a number. Statement 3 of A2 speaks only about the first part (it defines the displacement as −∫P/M dt with the momentum P of the emitted quanta). For the second part [X̂(t₁), X̂(t₂)] = i∫dt/M. With dM/dt = −a/M², a = 3.7475·10⁻⁵, between u_P and the time with S_BH = 0.3 S₀ this is 992 r₀². So ΔX(t₁)ΔX(t₂) ≥ 496 r₀²: whatever the initial state is, at one of the two times the hole is spread by at least 22 r₀ around a label that is computed from the recoil. (rms, for each axis. For an initial state without correlation of position and momentum it is at least 36 r₀ at the Page time.) With such a label assumptions 3 and 5 relative to x are wrong at order one. (Statement 1 of A2 does not help: the state ρ_H there puts the hole at the place given by the momenta of the earlier quanta, so it contains the same idealisation.)

*Repairs that I see.* (i) The radiation contains better information: its *image*. The quanta come from a region of size ~r_h around the true position, so the mean impact parameter of the last ~S₀^{1/4} (or more) quanta gives the position to an accuracy ≪ r_h. This is an observable of N_X(u_{ν−1}), it costs the same ln K, and the error stays a negative power of S₀. But that the fluctuations of this mean are small is a statement about correlations of the radiation. It is not in assumptions 1–3, 5 or in statements 2, 3 of A2. (ii) Place the packets of a slot relative to the position *operator* of the remaining hole, with the dressing W = e^{−iX·P_F} of Lemma 2(ii) and Theorem 2 of the package. This costs O(ln S₀) for each slot, and then the position is not needed as a label at all. (What remains is the motion during the slot, O1.)
*What would settle it:* (ii), or (i) with a proof of the accuracy or with one more sentence in the assumptions ("the earlier radiation determines the position of the hole up to o(r_h), up to a probability smaller than every power of 1/S₀"). The package asserts the same without a reason (last paragraph of Step 4), so the flaw is inherited.

### O3. Theorem 2 is used, and its proof needs statement 1 of A2. — MINOR

*Place.* Section 0 (Consequence), section 10 ("The end", "Packets that belong to no slot"), section 13 ("What is used but not shown here"); changes.md items 2, 3, 4, 7, 15, 20.
*What fails.* "Assume also statements 2 and 3 of assumption A2" is not the complete list. The bounds O(√(S₀ ln S₀)) for S(R(u⁺)) − S(R(u)) and for Q₀, Q_{n_s+1} are taken from Theorem 2(a) and its proof. There the entropy of the radiation of a time O(ξ) is bounded by ⟨κ̂⟩, "by A2", and this is statement 1. (Theorem 9 assumes all of A2, so it is not affected. Claim (B) of Part I and II.1 are.)
*Repair.* Easy: divide the time O(ξ) into slots with labels, as in section 10. For given labels the entropy of this radiation is O(ξ/r_h) by assumption 3 and the inequality used in (9.3), and the ~S₀^{1/4}√(ln S₀) labels cost ln K each. Two or three sentences are enough, and then the list is right.

### O4. The exceptional labels are listed only for the position. — MINOR

*Place.* Section 10, "Sequences X in which …"; section 1, "For given x the mass differs from M by O(√ln S₀) Planck masses" and "ε₅ also for all x".
*What fails.* For labels x with an unusual mass, ε₅ is not small. They have to be put on the list of sequences for which nothing more is taken from the hole (small weight by statement 2 of A2). Also, that the position has changed by more than r₀ during the slot ν is seen only from x_{ν+1}, after (5) has been used for the slot ν. This part of the state belongs to 𝒦_x (see O1).
*Repair.* One sentence for the mass; the second point goes with O1.

### O5. Two half-sentences about assumption 1 use more than is stated. — MINOR

*Place.* Section 1, (1), the bracket after (1.0), and "*Negligible errors*".
*What fails.* (i) "By (5) a commutator is at most 1+ε₅ times the product of the norms": (5) says this only for the packets φ_i of the lattice. The pieces of a packet that has been cut in time contain frequencies outside the band and are not in their span. (ii) "Negligible commutators are removed by adding negligible multiples of the modes": this works only if the commutators of the a_j with the modes of N(u_{ν−1}) are numbers. R7 says so ("however early"); (1) and (5) of the text do not (they speak about packets of the slot and channels in 𝒜).
*Repair.* Take (1.0) itself as the assumption, or state the bound for all one-particle functions; and say in (1) that these commutators are numbers.

### O6. changes.md is not complete. — MINOR

- **issue.md l. 26, the paragraph "Result", still says "(κ numerical; the stationarity step of the lower bound is open)".** This line is not in the list. After the changes the issue would contradict itself.
- issue.md l. 95 ("The results hold under six physical assumptions … (the statement on spheres at rest needs in addition A2 …)"), the title in l. 1 ("under six assumptions"), and README l. 22 ("The statement on spheres at rest needs in addition A2") are not changed, although the lower bound now needs A2 as well. README l. 10 gives the assumptions of the bound without A2.
- proof.md l. 159, end of assumption 5: "Apart from 2, 3 and 6 nothing else is assumed about the old hole." With A2 this is no longer true.
- Item 12: "the whole chain of inequalities in an exactly solvable hole". The model tests one slot (sections 3 to 9). The labels, the frames and the sum over the slots (sections 10 and 11) are not in it.

### O7. "All error terms have explicit bounds." — WORDING

*Place.* changes.md, items 8 and 10. The terms O(√(S₀ ln S₀)) of section 10, K ("a power of S₀"), the constant C in Lemma D and the "negligible" terms are o(S₀), but no constants are given. "All error terms are bounded, those of sections 7 to 9 explicitly" would be right. In section 0, S₀(δ) depends also on the numbers θ_d of (1.0) and on the constants in A2, not only on the rates in assumptions 3 and 5. (Also: X stands for a vector in section 4, a matrix in section 9, the position and the sequence of labels in section 10; s is the offset and an integration variable. This makes sections 9 and 10 harder to read than necessary. The tables of section 12 depend on the step function ϑ, which is given only in checks/packets.py.)

---

## What I tried to break, and what held

- **Section 2.** (2.2)–(2.5) and (2.7) re-derived. The last packet of the last period lies at u_ν − λ at the latest. k₂ ≤ m/4 needs m ≥ 64, as stated.
- **Section 3.** (3.1), (3.2) re-derived, with the chain rule for the last k₂ packets and for the channels. All entropies are finite, since S_x(R_p) is the entropy of finitely many modes with a finite number of quanta. The c's of different channels need not commute with each other, only with what has gone out; this is so. The c's do not commute with G_s, and need not, since G_s stays in R_p.
- **Section 4 (for commutators that are numbers).** (4.1)–(4.6) re-derived with all index ranges, signs and complex conjugates. C ≤ 1+ε′: the missing rows really have |i−j| > k₀; additional rows (early packets, other channels) only help; a negative C does no harm. The five δ_k add up to the exact difference.
- **Lemma A.** Re-derived; 20000 random cases for concavity, monotonicity, scaling and (iii), no violation. A(i) needs no assumption about ⟨f⟩ or ⟨ff⟩.
- **Lemma B, the stationarity step itself.** Re-derived. The direction of the inequality, the factor L/(n_PP) and the positivity of Z*Z are right. A 𝐆_x that depends on x is allowed. The packets before the first period are covered. I found no way in which the average over the offsets could fail: the left side of (3.1) does not depend on s, and 𝒮 is concave and increasing.
- **Section 7.** All five terms of (7.3) re-derived, with B depending on x, p and s. The Schwarz step for δ_k⁵ is right, and (1.0) is really needed there (ε₅ alone would not do, as the text says).
- **Lemma C and section 8.** Re-derived ((8.2) in both directions, the Bessel step, the count d−b). Test with the real symbol of the photon ℓ = 1, q = 10⁻⁴: 𝒮(N^ref)/(m′s_∞) = 1.0150, 1.0076, 1.0038, 1.0019 for m′ = 50, 100, 200, 400, always below (8.1). (8.3) at the band edges is right.
- **Section 9.** (9.1)–(9.5) re-derived. The mixed terms vanish in the average over s ∈ [0, P) because WP = 2πm. The Jensen step has the right direction. Lemma D: the constants are right, and |I| = L+4λ gives the 5λ.
- **Section 10.** I tried to break the chain of labels with the fact that the projections for x_ν need not commute with those for x_{ν−1}. It holds: they act only on N_X, so the state of the rest is the mixture of its states for given X, and the state of the whole stays pure for given X. The order in which the Q_ν are taken away, the number (n_s+1) of ln K, the last step with N(u⁺) and the concavity are right. Lemma E and the count (first term 172 S₀^{15/16}, D_𝓛) re-derived. The weight ½[(1+e)²/(1−e)²−1] of the negative frequencies re-derived.
- **Section 11.** (11.1), the order of the limits, κ₁ = a_α^{1/2} and the times after u′ are right. ε₅ need not be small compared with Γ (for errors that are numbers).
- **Numbers (section 12), own solver.** κ = 0.042545, photons 0.04411, gravitons 0.02879; σ = 1.8837·10⁻³; 5.922 and 0.2519 for each quantum; 163.5 and 354 S₀r₀; 0.169 S₀ quanta; 1.0427, 1.0438, 1.0495 for the cuts 10⁻⁶, 10⁻⁵, 10⁻⁴; κ_par = 0.0594, 0.0162, 0.0047, 0.0004; κ_per: all values of both lines for the three parameter sets agree with the table (one of them, 2.9, is 2.7 with a finer search); ε₅ ≈ 10⁻⁵q adds about 0.001 (0.0005, 0.0008, 0.0012 for the three sets at P = 10⁸). The ratios 0.993 and 0.504 come out again when the author's model is run from an empty cache.
- **changes.md.** All "Old" quotations are word for word in the package, those of README.md and issue.md at the lines given (what is missing: O6).

---

## Verdict on the claim

The gap that the deep review found is closed. The average over all offsets does what the text says: the fall of the entropy does not depend on the offset, the bound is concave and increasing in the second moments, and only the diagonal terms remain, which assumption 3 bounds. The Proposition (0.1) follows from assumptions 1, 2, 3 and 5 in the form of section 1. I found no wrong constant, exponent or direction of an inequality in sections 2 to 9 or in the counting of section 10, and κ = 0.04255 is unchanged. The Consequence (0.2) is not proved in the form stated. The hypotheses "the commutators are exactly numbers for given x" and "the hole recoils as in statement 3 of A2" exclude each other, and the text puts the resulting operators into an error term that is defined only for numbers (O1). That the label gives the position of the hole to an accuracy ≪ r_h is asserted for a reason that does not hold (O2). I expect that both can be repaired without a change of κ, O1 by conditioning on the position as an observable of the remaining hole together with the swap and continuity argument that the package mentions, O2 by packets that are placed relative to the position operator, by a better definition of the label, or by one more explicit assumption. Until then "proved" in changes.md (items 4 and 7) should be limited to the stationarity step and the Proposition, or to a hole whose position is a fixed number during each slot.

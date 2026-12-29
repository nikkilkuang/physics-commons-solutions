FINAL

# Review 12, round 8: `revision/step4_stationarity.md`

"Text" is `/workspace/revision/step4_stationarity.md`, "package" is `/workspace/prior/package/proof.md`, "l." is a line of the file named. I read the text, `changes.md`, the package (Part I; II.1; II.2 §§2–5, 7.4.4, 11, App. A), its `README.md` and `issue.md`, the allowed part of `/workspace/README.md`, and the author's scripts. I re-derived all numbered formulas by hand. The numbers come from my own code (`/workspace/scratch/review12`, own Regge–Wheeler solver `gb.py`).

**Count: FATAL 0, GAP 0, MINOR 1, WORDING 5.** None of the six touches the proof of (0.1) or (0.2).

## Objections

### 1. MINOR. `changes.md`, item 11 (package §I.5, l. 96, (ii))

*Statement that fails.* After the change the package says: "(ii) derives, under assumptions 1–6 and without quantum extremal surfaces, the island value of its entropy up to 0.0244 S₀ for every given hole, rather than assuming an island formula;".

*Why.* The lower bound after the Page time is proved in the text only with statements 2 and 3 of A2 in addition (Proposition; l. 28; section 10). `changes.md` says so itself in items 2, 3, 4, 7 and 15. Item 11 takes away the reservation "with one step of the lower bound open" and does not put the additional assumption in its place. So the new sentence claims more than is proved, and it contradicts the new §I.1 (B). The parallel sentence in `issue.md` (l. 18) does get "(and, after the Page time, statements 2 and 3 of A2)".

*What settles it.* The same words in item 11.

### 2. WORDING. The form of A2 that is used is not in section 1 (Proposition in section 0; section 10, "The label x", l. 353; package §2, l. 303–306)

*Statement that fails.* "let assumptions 1, 2, 3 and 5 and statements 2 and 3 of assumption A2 (mass and recoil of the hole) hold in the form of section 1".

*Why.* Section 1 names only two consequences of A2 (8 S₀^{−1/10}r₀ and ln S₀ Planck masses). Section 10 uses more: in every time t ≥ S₀^{1/10}r₀ the hole loses less than twice the mean energy, up to a probability smaller than every power of 1/S₀, and the momentum P(t) is a random walk with independent steps, one for each quantum, also in such short times. This is needed. Statement 3 in the package speaks of the displacement as a random walk of ~S₀ small steps and does not say what holds in short times. With statement 2 alone (mass up to O(√ln S₀) Planck masses) the quanta under way at the second cut could carry a momentum of about √(ln S₀) Planck masses. The velocity in x would then be wrong by about √(ln S₀/S₀), and the line of the label by about S₀^{1/10}√(ln S₀) r₀ in one slot. The first sentence of A2 ("energy, momentum and κ̂ …", also between two cuts) contains the short-time form, and the text says in section 10 and in the table of section 11 that it uses it. So the proof is right, and the hypothesis of Theorem 9 covers it. But the new status labels ("statements 2 and 3 of A2") point to the list in §2 of the package. That list begins "Used are only the following statements" and does not have it. Only the list of II.1 gets the words "(the recoil also in short times)" (item 15).

*What settles it.* One sentence with this form of A2 in section 1, and the same words after statement 3 in l. 306 of the package (a new item in `changes.md`).

### 3. WORDING. `changes.md` is not complete (text l. 7; `/workspace/README.md`, table "Files"; `changes.md`, item 14)

*Statements that fail.* "All places of `proof.md` that have to be changed are listed in `changes.md`." "every place in `prior/package/proof.md` (and in its README and issue text) that has to change". "Five places have to say so."

*Why.* These places are not in the list and are false after the changes:
- package l. 124, the first sentence of Part II: "This part copies text written by the run (Claude Opus 5.6), byte for byte, except for the editorial edits listed below." II.3 then stands in this part and is not text of that run. This is a sixth place for item 14.
- package l. 117 (§I.7): "The other works cited in Part II are listed, verbatim, in its reference list; each was opened by the run". II.3 cites four works that are not in that list and were opened later: math/0204049, 1505.05586, quant-ph/0205064, quant-ph/0509154. `issue.md` l. 59 has the same sentence, and "Sources used" there does not get the four either.
- l. 96 and l. 303–306 (numbers 1 and 2 above).

Incomplete, but not false: item 4 of the proof map in the package's `README.md` (l. 35) does not name II.3; l. 3–5 of the text do not name the last paragraph of Step 4, which item 19 replaces.

*What settles it.* Add these places.

### 4. WORDING. "an integral over all translations in time" (text section 0, l. 14; `changes.md`, item 17, l. 105; `/workspace/README.md`, "What repairs it")

*Statements that fail.* "The sum over the lattice positions and the average over the offsets are together an integral over *all* translations in time, and this leaves only the terms with ω = ω′." And in the new Step 4 of the package: "In this average ⟨f(ω)*f(ω′)⟩ is zero for ω ≠ ω′".

*Why.* The average runs over the translations inside one slot, t₀ ≤ t ≤ t₀ + n_PP, see (6.2). It leaves terms with |ω−ω′| up to about 2π/(n_PP). Example: the emission is one short burst in the middle of the slot. Then the averaged moment for ω − ω′ = π/(n_PP) is still 2/π = 64 % of the diagonal one. Only the integral over all times, (6.3), leaves the diagonal alone, and going from (6.2) to (6.3) is an inequality (the second moments can only increase, and the bound increases with them). Section 6 does this correctly, and item 24 of `changes.md` says it correctly ("makes N stationary, up to terms that only make it smaller"). In item 17 the monotonicity is mentioned, but not what it is needed for.

*What settles it.* Half a sentence, for example: "… an integral over all translations within the slot. If it is extended to all times, the second moments can only increase, and then only the terms with ω = ω′ are left."

### 5. WORDING. Section 1, (2) (l. 54)

*Statement that fails.* "nothing falls in: a_α(ψ)Ψ = 0 for all incoming waves."

*Why.* It is not true for the waves that form the hole, if it forms from photons or gravitons, and it is stronger than the package ("Nothing falls in after the hole has formed", §2, l. 295). The proof uses it only for the a_j, which come in after the Page time.

*What settles it.* "for all waves that come in after the hole has formed".

### 6. WORDING. Section 1, (3) (l. 60)

*Statement that fails.* "R7 places them relative to the hole as the earlier radiation shows it".

*Why.* R7 (package l. 595) says nothing about where the packets are placed. The paragraph "Labels" in the proof of Theorem 9 does (l. 624). The text has this right in "Comparison with R7".

*What settles it.* "The proof of Theorem 9 places them …".

### Looked at and not counted

- (10.1): (3c) has r_h at the beginning of each slot, so the sum over the slots is an upper Riemann sum, larger than 163.5 S₀r₀ by a relative O(S₀^{−2/5}). ε₃ and the 170 cover this.
- "at most ln S₀ Planck masses": the rms value is 12.8 Planck masses at S₀/50, so this holds only for very large S₀. A2 says O(√ln S₀), so it is right as an asymptotic statement.
- "II.3 bounds every error term by S₀, the parameters …" (item 8) should read "in terms of S₀, …".
- The table of κ_per has 2.9 where my grid gives 2.8. The text says that these are upper bounds from a grid.

## Steps that I tried to break and that held

*Assumptions and packets (sections 1, 2)*
- (1.1), (2.1)–(2.7): re-derived, with the counts at the two ends of a slot.
- (5) for the labels of the package: from R7 and causality on the smallest space that contains Ψ_x and that 𝓝′, the f_i and the a_j map into itself; this space is 𝓗₀ ⊗ 𝓡°, because 𝓝′ is a type-I factor. For the preferred labels (3a), (3b), (5) are assumed, and the text says so in sections 0 and 1.
- Remark to (5) (an ideal hole exists for any second moments): 1 − B^linB^lin* has an inverse for finitely many packets; checked by hand.
- (3b) and (3d) at the ends of a slot: 8ξ/(√S₀r₀) = 4192 √(ln S₀) intervals, weight ≤ 3 ln S₀ + 1. In all S₀^{−1/10}(ln S₀)^{3/2} relative to the S₀^{3/5} quanta of a slot.
- "about 2·10⁻⁴ quanta with ω > 2/r_h in each slot": own calculation with the function spaces of Section 3.1 gives 1.4·10⁻⁴ to 1.7·10⁻⁴ for δ = 10⁻⁴ to 10⁻¹⁰, and for δ = 10⁻¹⁰ still 1.1·10⁻⁴, 7·10⁻⁵ and 4·10⁻⁵ above 4, 8 and 16 (`ends.py`).

*One slot (sections 3 to 5)*
- (3.1): telescoping, independence of s, finite entropies.
- (3.2): I opened [Wi] and inserted ε = δ₅, ε′ = 2δ₅ into Meta-Lemma 17. All constants are right, also for δ₅ > ½; the bound is jointly concave in (δ₅, N̄_p).
- (3.3), (4.1)–(4.6): commutators, row ranges of 𝓘₀ and k₀, direction of the 2ε₅ term, the five δ_k. Own test with two channels and random contractions B near a Toeplitz matrix: [c, f*] = 0 and [c, c*] = 1 up to 4·10⁻¹⁵, both sides of (4.6) equal up to 2·10⁻¹⁶, (4.5) never violated (`csec4.py`).
- Lemma A (i)–(iii): index order of ln τ, anomalous moments, Schur complement, determinants.

*Average and errors (sections 6 to 9)*
- Lemma B: direction of the inequality at the ends of the slot, positivity of the integrand, state-dependent c for every s (the average is taken after the bound). (6.4): rank one, eigenvalue n, cc-element (1−Γ)n.
- The examples: one lattice gives 0.9717 to 1.0266 times the stationary value, with the mean 0.9996; the stationary toy hole reaches 0.9934 and the modulated one 0.5043 of the bound (`toy13.py`, own solver and code). These are the numbers of sections 6 and 13.
- (7.1)–(7.4): every term; for δ⁴ and δ⁵, where B depends on x, p and s, only norms and fixed coefficients are used, so (6.1) applies. Tr 𝖬 ≤ 2m′/q.
- Lemma C: (8.2), Bessel, counting of the pairs in H_b. (8.3) with the folding at the band edges. (8.4).
- (9.1)–(9.5): the ends of the slot, Jensen with N_H + S₀^{−3}, the cross terms in the average over s, Lemma D with all its constants (it needs ln S₀ above about 160), cuts that are not at a fixed time in the frame x (Lemma D holds for any space of functions, also if it mixes the channels).

*Slots and labels (section 10)*
- (10.2): ∫K_x*K_x = 1 in the order y, 𝐩, then y₀; K_x commutes with N_ν; concavity goes in the right direction. (10.3): direction of both inequalities, cost ln K for each slot.
- Reading x in two steps: 8|X|²/(3t_r), 7.3·10⁵ (≤ 8·10⁵), the angular integrals −1/3, 10.7 (≤ 11), 2.7 (≤ 3), 5.9 (≤ 6), Chernoff rate 1.08·10⁻⁴/r_h (text 10⁻⁴).
- Hole in the frame x: recoil 6.97–6.99 (≤ 8) and 0.10 at the Page time, 44.4 (≤ 50), parts that are not random about 50 (≤ 60).
- Accuracy of labels from the earlier radiation: own derivation with the quantum Fisher information gives 2.58 r_h for one quantum (`onequantum.py`); place 8 to 28 S₀^{−1/4}r₀ (text 30), velocity in a slot 13.5 S₀^{−3/20}r₀ (text 15), recoil after the cut 277 (text 300), and the 31 r₀ for the recoil alone, all recomputed by hand.
- Labels that are left out: S₀^{−3}, S₀^{−9/20}, also if the initial position and velocity are not sharp.
- (10.5), (10.6): C_χ* is not local, but w_∗ removes the low frequencies, so its tails have the length 1/ω₀ ≪ ϱ; 680 S₀^{9/10} quanta (text 700), entropy 1120 S₀^{9/10} ln S₀ (text 1200); first and last cut, times shortly after u_P.

*Limits and constant (section 11, 12)*
- (11.1), (11.2), order of the limits (S₀ → ∞ first, then η, q → 0 at fixed 𝒜, ω₁, ω₂), κ₁ = a_α^{1/2}, uniformity in u; later times 0.602 > 0.5975; (11.3) with 0.4422 δ (≤ 0.45 δ).
- Own values: κ = 0.042545, σ = 1.8837·10⁻³, 5.922 and 0.2519 for each quantum, β = 1.48469, photons 0.04411, gravitons 0.02879; without the c below 10⁻⁶, 10⁻⁵, 10⁻⁴: 1.0427, 1.0438, 1.0495; κ_par = 0.0594, 0.0161, 0.0047, 0.0004; the whole table of κ_per; ε₅ = 0.7–2.2·10⁻⁵ q for 0.001.

*Sources and files*
- arXiv:1507.07775 (Meta-Lemma 17; concavity of the conditional entropy), math/0204049 (Theorem 2.1), 1505.05586 (eq. (1) and the text after it), quant-ph/0205064 (eq. (3), Theorem 6; finite matrices, as the text says), quant-ph/0509154: opened (TeX source). Each says what it is cited for.
- Every "Old" quotation in `changes.md` is in the package word for word, once; every line number given for `README.md` and `issue.md` is right (`quotes.py`, `lines.py`).
- The author's ten checks, run from a copy in my scratch folder with recomputed tables and at most 5 worker processes: all pass, all ten outputs identical to the stored ones.

## Verdict

I could not refute the claim. The Proposition (0.1) follows from assumptions 1, 2, 3 and 5 in the form of section 1 and from A2 (statements 2 and 3, the latter also for short times, as section 10 says). For labels as in the package this form is R7 and causality, with R7 applied during a whole slot; for the preferred labels (3a), (3b) and (5) are assumptions in this form, and the text says so. The Consequence (0.2) follows from the same assumptions. The step that was missing, from one lattice to stationary second moments, is closed by Lemma B: the left side of (3.1) does not depend on the offset, the bound is concave and monotone, and the integral over the translations leaves only what assumption 3 fixes. All errors are bounded, and together they are o(S₀), for S₀ → ∞ at fixed parameters and then the parameters. κ = 0.04255 is unchanged. The result is conditional on these assumptions and asymptotic, as the text says.

Nothing in the proof has to be repaired before the claim may be recorded as proved; before the changes go into the package, item 11 of `changes.md` has to name A2 (number 1), and the five points of wording should be corrected.

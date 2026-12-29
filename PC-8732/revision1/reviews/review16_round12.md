FINAL
Referee model: Claude Opus 5.6 (us.anthropic.claude-opus-5-6)

# Review 16, round 12: the stationarity step (II.3) and the lower bound of Theorem 9

**Read:** the request; `proof.md` (Part I, II.1, II.2, II.3, references); README; issue; the list of changes (in part); the check scripts (in part) and all their outputs. Not read before writing this: log, plan, status, other reviews, other scratch folders. Files read: `proof.md` md5 c857ce53…, `README.md` 64ad9cde…, `issue.md` 18ac348b…; II.3 there is identical to `revision/step4_stationarity.md`.

**Own work:** every formula of II.3 re-derived by hand; own Regge–Wheeler solver and own formulas for the numbers; an own exactly solvable hole (Pöschl–Teller barrier, modulated and correlated emission) for sections 3 to 9; own test of section 9 with Lemma D; the author's scripts re-run in a copy. All in `/workspace/scratch/review16`.

**Not checked:** the physical assumptions themselves (they are hypotheses); Steps 1–3, 5, 6 and Theorems 1–3 were read and used, not re-derived; my numerical tests are for small systems and one channel. For section 10 they cover only the label inequalities, the geometry of the cut and the backward line; the rest of it I checked by hand, with own numbers. I am the same model as the author of II.3, so this is not a check by a different model or by a human.

## Objections

FATAL: none. GAP: none. MINOR: none. WORDING: none.

## (a) Attempts to break the argument, step by step (all held)

- **(3.1), telescoping.** Derived. The left side is S_x of N_{ν−1} minus S_x of N_ν and contains no packet, so it cannot depend on the offset, nor on the frame x. Own test: 20 offsets, four emissions, equal to the direct value to 1e-6 or better.
- **(3.2), ideal hole and continuity.** Derived with the constants of arXiv:1507.07775, Meta-Lemma 17 (opened; quoted correctly): ε = δ₅, ε′ = 2δ₅ give δ = δ₅/(1+2δ₅), 2ε′+4δ ≤ 8δ₅, and the two entropy terms ≤ 4g(δ₅). The dimension of the earlier radiation does not enter. Trivial for δ₅ > ½, as stated. δ₅ ≤ 1 can be reached for every x by the Gaussian construction in (5), so bad labels cost only their probability. All bounds are concave in (δ₅, N̄_p), so the mean of δ₅ is enough.
- **(3.3), strong subadditivity.** Derived. First subadditivity of S(·|R°_p) over the channels and the last k₂ packets, then R°_p is reduced separately in each term. So the C_{pα} of different channels need not commute with each other. Vacuum oscillators change nothing. Own test: no violation.
- **Section 4, the packets c.** [d_j, f_i^(*)] = 0 for all i in 𝓘 and [d_j, d_j′*] = 1 − B*B hold for any B. Tried to break C ≤ 1+ε′ through the missing rows (all have |i−j| > k₀), through ε₅ (‖Bγ‖² falls by at most 2ε₅‖γ‖²) and through ‖γ‖: held. The five errors δ¹…δ⁵ add up exactly to the difference in (4.6). Only packets of 𝓘 occur, so (5b) is applied only where it is assumed. Own test, also with a disturbed B: (4.5) holds, commutators 5e-15.
- **Lemma A.** (i) from monotonicity of the relative entropy; (ii) from the Schur complement as a minimum of functions that are linear and increasing in N; (iii) from the determinant inequality. All derived; no hidden condition except finite second moments.
- **Lemma B, the stationarity step.** (6.2): t_{p,s} covers [t₀, t₀+n_PP) exactly once. The extension to all t needs only 𝐆_x ≥ 0, and (6.3) keeps only ω = ω′. Looked for a use of off-diagonal terms or of a two-sided bound: there is none, because 𝒮 increases with N. Own test: (L/n_PP)N^ref − ⟨⟨N⟩⟩ ≥ 0 as a matrix. With one offset only, Σ_p S(F′|C) was between 0.277 and 0.443 for the same N_slot, while its value in the averaged state is 0.365. So one lattice can exceed the stationary value, and the averaging is really needed. The mean over the offsets was 0.360, below 0.365 as claimed. Independent argument: without any packets, Tr g(G) − Tr g(r*Gr) is concave in the second moments G of the waves b and invariant under translations in time, so the average over translations bounds it by its value for the diagonal part of G. This is the same bound.
- **(7.1)–(7.4).** Derived: Tr 𝖬 ≤ 2m′/q; the parts δ¹–δ³ are fixed shifted functions, so (6.1) applies; δ⁴ through ‖Θ‖; δ⁵ through (1.3) and the Schwarz inequality with coefficients that do not depend on x, p, s. The sum over the periods and err₅ agree. Own test of (7.2) and (7.3) with ε₅ = 0, 0.001, 0.01: held, far from tight, as section 12 says.
- **Lemma C, (8.3), (8.4).** Derived: both sides of (8.2), Bessel for the 2b near sites, at most d−b pairs at the distance d on each side, the edge partners in 𝔹_α counted once. Own test: held (m = 24 and 40).
- **Section 9, Lemma D.** Derived: the number D_un, the enlargement of the space for G_s, the relative entropy of two Gaussian states, operator Jensen (arXiv:math/0204049, Theorem 2.1, opened), the average (9.4), the logarithmic term in Lemma D (at most about 0.6 ln S₀, so below 2 ln S₀; the resulting 4√S₀ ln S₀ r₀ is below λ/2 for ln S₀ above about 141, and "for large S₀" is said), the subtraction of the packets in Tr_𝒬N_H. Own test: (9.4) equal to six digits, the others held.
- **Section 10.** K_x is complete and commutes with N_ν, because N_ν is built into both algebras. (10.2) is the concavity of S(𝓕_ν|N_{ν−1}). (10.3): S(FR′) ≤ mean + H(p), S(R′) ≥ mean, R′ ⊂ R(u_ν). (10.5) is Araki–Lieb. (10.6) derived with n_s+2 intervals. Tried to break the geometry of the off-centre cut, the second cut, the backward line of the hole, the random walk, the labels left out (also with the largest allowed initial drift: probability still about S₀^{−3.27} at ln S₀ = 50) and the estimate of the reading from the earlier radiation: all numbers reproduced. Own test: (10.2), (10.3), (10.5) and the bound for the labels left out on 1500 random pure states; the cut that is not centred at the hole by direct sampling (no mean shift of the place at the time of the cut, velocity |X|/(9t_r) towards the centre, as the text says); the backward line in a random walk.
- **Section 11.** The order of limits is right: q, η, 𝒜, band fixed, then S₀ → ∞ (m → ∞, ε₅, δ₅, ε₃ → 0), then the parameters. κ_per → 0 uses only ε₅/q and δ₅/q. κ_par → 0 because Σ∫N_H(1+h) is finite and Γ > 0 for ω > 0. S_BH < S₀/50: 0.602 > 0.5975, trivial. (11.3) needs no property of the Page time beyond the assumptions that hold after it.
- **Tried a counterexample to (0.1)/(0.2)** in the solvable hole: stationary, modulated with the period T, and correlated wave trains. The fall was 0.991, 0.976, 0.955 and 0.890 of the main term, never above it.

**Numbers (own code):** κ = 0.042545, σ = 1.8837e-3, 5.922 and 0.2519 per quantum, β = 1.48469, S_BH(u_P) = 0.59754 S₀, 0.02439 S₀; 1.0427/1.0438/1.0495 without c below 1e-6/1e-5/1e-4; the four κ_par and the κ_per table of section 12 (in one place my value for "best" is smaller, 2.3 for 2.9; the text calls these upper bounds). The ten scripts in `revision/checks` pass in my copy, with outputs identical to the stored ones.

## (b) The three points of the request

1. **Packet basis: stated exactly.** (2.1)–(2.6): window with roll-off, T = 2π/W, one packet for every T and channel with all frequencies of the band, exact orthonormality for every offset (2.3), what the basis misses at the edges (2.5), periods, offset range, distance from the cuts. The parameters and their order are fixed in sections 2 and 11.
2. **Why the averaged second moments are fixed: shown.** Assumption 3 fixes exactly the diagonal 𝐆(ω,ω), (6.3); positivity and monotonicity remove the ends; assumption 5 with assumption 2 (empty incoming waves) turns the moments of f into those with c, (4.6); causality (assumption 1) handles the packets that went out long before, (1.3). The table "Which assumption is used where" says the same.
3. **Boundary and error terms: explicit, and together o(S₀).** (7.4), (8.4), (9.5), (10.4), (10.6), (11.2). The part that is not a power of S₀ (κ_per, ε₃) goes to zero without a rate, because assumptions 3 and 5 give none; the text says so.

I found nothing that a reader has to guess. A reader has to accept, and is told so in sections 0, 1 and 13: for labels read off after the slot, (3a), (3b) and (5) are assumptions in this form and do not follow from R7 word by word. For labels read off from the earlier radiation R7 as it stands is enough, at the cost O(S₀^{2/5} ln S₀); I checked this second way, too.

## (c) Bound, constant, labels

Part I (§I.1 (B), §I.3 row 6, §I.4 items 1, 2, 6), Step 4, Theorem 9, README and issue state the same bound with the same κ, for S₀ → ∞ and under the stated assumptions, and all name A2 as an additional input of the lower bound. Part I, README and issue say that κ is numerical and that only AI agents have checked the proofs. The variant with assumption 5 only for Γ ≥ 1e-5 and the numbers for finite holes are labelled numerical everywhere. I found no hypothesis outside the list: the quantitative causality (1.3), the short-time form of statement 3, (3d), and the hole that begins at rest at the origin are all named as assumptions.

## (d) False or contradictory sentences

None found.

Points that I considered and do not raise, with the answer from the text:
- Section 10, "< S₀^{−9/20} for each slot", and "less than 1" in the table of section 11 hold only for ln S₀ above about 100 and 103, while section 1 asks for ln S₀ ≥ 50. The Proposition is stated for S₀ above a limit, so nothing is wrong.
- Head of Part II, "there are 31 such tags": this describes the edits of the first version; one of these tags went away with a replaced sentence.
- The fields for working time, cost and settings in the issue describe only the first run. `changes.md` says that whoever submits has to add the second run. This has to be done before posting; it does not concern the proof.

## Second look

Skipped, as the brief says for the case without objections. I did not wait for an answer of the author and read none.

## Verdict

I tried to break every step of II.3 and did not succeed. The Proposition (0.1) and the Consequence (0.2) with κ = 0.04255 (a numerical value) follow from assumptions 1, 2, 3 and 5 in the form of II.3, section 1, and statements 2 and 3 of A2. All boundary and error terms are bounded explicitly, and in the order of limits of section 11 they are together o(S₀). The request of the maintainers is met in all its parts: the packet basis is stated exactly, it is shown why the averaged second moments are fixed and by which assumption, the boundary and error terms are bounded, and bound, constant and status labels say what is proved and under which conditions. "Proved" means here: derived from stated physical assumptions about the hole, for S₀ → ∞, and checked only by AI agents, of which I am one, of the same model as the author. It says nothing about real holes of finite size, and the text says so.

Nothing is left that has to be repaired before the label "proved" (from the stated assumptions, for S₀ → ∞) may stand.

FINAL

# Review 15 (round 11): the stationarity step of Step 4 / Theorem 9, fresh referee

Text under review: `revision/step4_stationarity.md` (578 lines), with `revision/changes.md`, the test copy `scratch/r7/applied10/` (final_proof.md, final_README.md, final_issue.md) and `README.md`. "l." are line numbers of the named file. "The text" is step4_stationarity.md.

What I read: all files of the reading list, in the order of the brief. What I did not open before the objections below were written: log.md, plan.md, status.json, other reviews, other folders in scratch/, and the paragraph "Verdict" of README.md.

What I did: every formula from (1.1) to (11.3) derived again by hand. Own programs (in `scratch/review15/num/`) for the greybody factors, all constants, the tables of section 12, section 4 with random reflection laws, Lemma A, Lemma C, the main inequality, and the centre of energy of what is left after a cut. Copies of the author's scripts run again in my own folder, with new tables. The five cited sources opened (arXiv sources).

## Result in short

0 FATAL, 0 GAP, 1 MINOR, 5 WORDING. I found no false step, no missing term and no wrong constant in the chain (0.1) to (11.2).

## Objections

### 1. MINOR. The mean shifts of the centre of energy belong to another time than X_0

- *Place.* The text, section 10, "The label x", l. 363, sentence in brackets, together with step 1 (l. 364).
- *Statement that fails.* "(With isotropic emission the mean values of the two shifts are |X|²/(9t_r) and |X|/(9t_r) … The first is about 6 r₀ already at the Page time.) So x is read off in two steps." In step 1 the position 𝐗₀ is the one "at the time u_ν".
- *Why.* The first number is the shift at the time u_ν + |X|, when the last quanta that belong to N(u_ν) have gone out. For the position at the time u_ν, extrapolated as in the definition of 𝐗₀, the mean shift is zero. With the power F, steady isotropic emission, and the units F|X|²/M: the quanta that are under way at the time t* give ½∫dc c∫_c^{t*}dt_e (t*−t_e), and the quanta that belong to N(u_ν) but have not yet gone out give ½∫dc c∫_{t*}^{c}dt_e (t_e−t*) (their momentum is already missing in "what is left"). At t* = u_ν this is −1/16 + 1/16 = 0, at t* = u_ν + |X| it is −1/3 + 0. (My `shift2.py` exactly, `shift.py` by Monte Carlo: 0.0003 and −0.3330; the shift of the velocity is −0.3332 in units F|X|/M at both times, as the text says.) The author's `check_label.py` compares at the time 1.05 |X| after the cut, so it does not see this.
- *Effect.* None on the claim. The upper bound 8|X|²/(3t_r) is true at both times (at u_ν even with 4 in the place of 8). One cut is still not enough, because of the shift of the velocity alone: |X|/(9t_r) moves the line by a distance of the order S₀^{1/10} r₀ during a slot.
- *What would settle it.* Say at which time the first number holds (u_ν + |X|), and that the shift of the velocity, which is there at every time, is the reason for the two steps.

### 2. WORDING. "λ is defined below"

- *Place.* The text, section 1, (5), end of the first paragraph, l. 71.
- *Statement that fails.* "λ is defined below, the other letters in section 2."
- *Why.* λ := S₀^{11/20}r₀ is defined above, in "The frame of the hole" (l. 37), and nowhere below.
- *What would settle it.* "λ is defined above".

### 3. WORDING. κ₁ (and ε, b) in the Proposition and in (8.4)

- *Place.* The text, Proposition (0.1), l. 19 to 21; (8.4) and the sentence after it, l. 299 to 303.
- *Statement that fails.* The Proposition holds "for every choice of the parameters in section 2". But κ₁ in (0.1), and ε and b in err_α, are not among the parameters of section 2 and are not introduced in the Proposition. And (8.4) has the factor (1+κ₁) in front of the sum over the channels, while the next sentence says "ε, b and κ₁ may be chosen for every channel".
- *Why.* With a κ₁ for every channel the formulas (0.1) and (8.4) have no meaning until it is said which κ₁ stands before the sum. The text says this only for (11.1) (l. 427: "κ₁ is here the largest of the values chosen for the channels").
- *Effect.* None. With the largest value (0.1) and (8.4) are true.
- *What would settle it.* In the Proposition: "and for every κ₁ > 0, ε > 0 and whole b ≥ 0 (they may be different for every channel; before the sums κ₁ is the largest value)". Or the same in one sentence after (8.4).

### 4. WORDING. Symbols with two meanings in section 7

- *Place.* The text, section 4, (4.2), l. 170, and section 7, l. 247 to 257; list of symbols, section 14.
- *Statement that fails.* ζ(ω) is the cut-off function of (4.2), and it is used with this meaning again in section 8 (l. 293, "ζ = 1"). In between, in section 7, ζ_i, ζ_{m′+k} and ζ_μ are the one-particle functions of the f and c. In the same paragraph N° (second moments in the state Ψ°) and N⁰ (second moments for the functions without the errors δ_k) are two different matrices whose symbols can hardly be told apart. The list in section 14 ("The other symbols, in the order of their first use") has ζ only with the first meaning, and none of ζ_μ, N°, N⁰, N^δ, 𝖬.
- *Why it matters.* Lines 249 to 257 are N° ≤ N_{x,p,s} + δ₅𝖬 and N_{x,p,s} ≤ (1+κ₁)N⁰ + …; who reads the two symbols as the same one sees a circle.
- *Effect.* None. Both are defined where they are used, and the formulas are right.
- *What would settle it.* Another letter for the functions and for one of the two matrices, and one row in the list.

### 5. WORDING. A label in the scripts that the text does not have

- *Place.* `revision/checks/check_identities.py`, l. 29, and `output/check_identities.txt`, l. 17.
- *Statement that fails.* "Lemma E: (w/w' + w'/w)/2 = 1 + (w-w')^2/(2 w w')". The script says "Equation numbers are those of the text", README.md (l. 50) says that it checks "the identities of the text".
- *Why.* The text has the Lemmas A to D. The identity does not occur in it. (The proof of Lemma D uses ω/ω′ ≤ 1 + |ω−ω′|/ω_min instead.)
- *What would settle it.* Delete the line, and write the output again.

### 6. WORDING. "every inequality on random cases"

- *Place.* `revision/changes.md`, item 12, new bullet "The stationarity step", l. 80 (it goes into `proof.md` §I.6; in the test copy final_proof.md it is l. 107). The same words stand at the head of `check_inequalities.py`.
- *Statement that fails.* "Its scripts … check the identities with computer algebra, every inequality on random cases, and the chain of inequalities for one slot (sections 3 to 9) in an exactly solvable hole".
- *Why.* This is a statement about how the proof was checked, and it says more than is true. Lemma B with (6.1), (3.3) and (7.1) are tested only in the solvable holes (check_toy, check_toy2), not on random cases (check_lattice tests the identity (6.3) with a random matrix). (10.6) and (11.2) are only evaluated with numbers. README.md l. 51 is exact: "every general inequality", with a list (Lemmas A, C, D; (2.7), (3.2), (4.5), (7.3), (8.1) to (8.3), (9.2), (9.3)).
- *Effect.* None on the claim. The sentences after it say correctly what is not tested.
- *What would settle it.* "the general inequalities (Lemmas A, C and D and those listed in README.md) on random cases".

## (a) Attempts to break the argument that failed (one line each)

Assumptions and definitions
- (1.1), average over all translates: derived again; the factor 2π/L and the counting of translates that stick out are right.
- Is (5) empty or contradictory? No: in a solvable hole (f = tb + r′a, b purified by the earlier radiation) (1.2), (1.3), (3a) and (5) hold together with a falling entropy. The remark that one can always reach δ₅ ≤ 1 is right (N_b = (1−BB*)^{−1/2} N (1−BB*)^{−1/2} is positive, and B_lin has the bound (1.3)).
- Is (5) stronger than R7 without saying so? It is an assumption in a new form for the preferred labels, and the text says so in three places (l. 29, 61, 89). For the labels of the package I compared it with the wording of R7 (l. 595 of the first version): commutators as numbers, o(1) as a matrix, f_j "however early", period shorter than r_h ln S₀ (here P + k₁T ≤ (9/32) r_h ln S₀), Hawking's numbers as slot averages. It follows from R7 and causality, if R7 is used during a whole slot, as the text says.
- (1.3) for ~S₀^{3/5} earlier packets: only τ₁ → 0 is used, and the coefficient bound in (7.3) does not depend on x, p, s. Held.
- Parts of the emission near the tilted ends of a slot, (3a) and (3b): counted again from (3d), 8·524 = 4192 < 5000; the power S₀^{−1/10}(ln S₀)^{3/2} is right in both cases.

Packets, one slot
- (2.2) to (2.7): recomputed, with the sign of the index in (2.4) and the direction of time in (1.3) (B_lin with i − j = −d is the acausal side). Right.
- (3.1), (3.2), (3.3): purity and strong subadditivity used in the right direction. The constants of (3.2) follow from Meta-Lemma 17 of arXiv:1507.07775 with ε = δ₅, ε′ = 2δ₅; the case δ₅ > ½ is covered. All entropies are finite (finitely many modes, finite mean numbers).
- Section 4: C ≤ 1 + ε′ also if ideal commutators make 1 − B*B negative in some direction; row ranges of 𝓘₀ against k₀; the split (4.6). Random reflection laws with errors and additional channels (own program): the bound (4.5) never violated, [c, f] = [c, f*] = 0 and [c, c*] = 1 up to 10⁻¹⁵, norm of Θ as stated.
- Do the c commute with everything that has gone out? Yes, by (4.1), for all packets of the slot, and with N(u_{ν−1}), because they are operators on 𝓡°.
- The hole-dependent matrix B in δ⁴ and δ⁵ is not treated as fixed: the norm of Θ and the numbers θ are taken out first, and only then (6.1) is used for single packets. Right.
- Lemma A: proof checked; 400 random cases, no violation. Main inequality 𝒮(N) ≤ 𝒮(diagonal of N) in a periodic toy: 400 random cases, no violation.
- Lemma B: positivity, extension of the integral to all times, direction of the inequality. This is the heart of the repair, and I found nothing wrong with it. Nothing about elements with ω ≠ ω′ is used.
- (7.1) to (7.4): recomputed, with the concavity in the pair (δ₅, N̄_p), the factors L/(n_PP), n_Pm ≤ L/T, and Tr 𝖬 ≤ 2m′/q. Right.
- Lemma C: proof checked (Bessel step, number d − b of pairs at the distance d); own test with 60 random symbols with a cut in Γ, best ε and b: the bound is never violated (smallest ratio 1.28).
- (8.3), (8.4): the overlap of the band edges, g(a+b) − g(b) ≤ g(a), powers of m, T, W. Right.
- Section 9: (9.1), D_un, the average (9.4), Jensen on the space 𝒬 (arXiv:math/0204049, Theorem 2.1), Lemma D with its logarithm (at most 0.59 ln S₀), the subtraction of the packets of the lattice from Tr_𝒬N_H. Right.

Slots, labels, limits
- (10.2): K_x commutes with N_ν (two different cuts, both algebras built around N_ν), ∫K_x*K_x = 1, concavity of the conditional entropy. The label is used in one slot only, so labels of different slots need not commute. Held.
- (10.3): R′ is a part of R(u_ν), and the mixture costs at most ln K. Held.
- Motion of the hole: all numbers of l. 363 to 399 recomputed (6.97 and 0.0998 S₀^{−1/10}, 44.4 S₀^{−1/5}, 7.3·10⁵ ln S₀, 10.7 S₀^{−4/5}, 2.67 S₀^{−9/10}, velocity 5.18/√S₀, ξ = √8·185.2, 31 r₀). Within the limits of the text. The rate in "e^{−t/(10⁴r_h)}" is 1.08·10⁻⁴/r_h (own Chernoff bound).
- (10.5), (10.6): the sum telescopes with N_ν and not with N(u_ν); the waves that straddle a cut are counted once, at the end; first slot, last slot, beginning of N(u), short times u − u_P < S₀^{3/5}r₀. Held.
- (11.1), (11.2) and the order of the limits (S₀ → ∞ at fixed 𝒜, band, η, q, then the band and 𝒜, then η, q → 0): nothing is interchanged. ε₅/q and δ₅/q are used only at fixed q. Held.
- Later times (0.602 > 0.5975) and (11.3) with 0.45 δS₀ (0.442). Right.

Numbers (own solver, own quadrature)
- κ = 0.042545 (photons 0.0441, gravitons 0.0288), σ = 1.8837·10⁻³, 5.922 and 0.2519 per quantum, 0.1689 S₀ quanta, 163.5 S₀r₀; without the c for Γ < 10⁻⁶, 10⁻⁵, 10⁻⁴: 1.0427, 1.0438, 1.0495. The table of κ_par: 0.0594, 0.0161, 0.0047, 0.0004. The lines "section 11" of the table of κ_per agree; for the lines "best" I find smaller values (0.0096, 0.052, 0.26 at P = 10⁶, where the table has 0.019, 0.066, 0.28). This does not contradict the table, which gives "upper bounds, not exact minima".
- Copies of the author's ten runs, new tables, at most 6 processes: all end with "ALL CHECKS PASSED".

Sources: arXiv:1507.07775 (Meta-Lemma 17), quant-ph/0205064 (eq. (3), Theorem 6; finite matrices, as the text says), math/0204049 (Theorem 2.1), quant-ph/0509154, 1505.05586 (eq. (1) and the text after it) say what they are cited for.

## (b) Are the four requests answered?

1. *Packet basis.* Yes: section 2, with slots in section 1.
2. *Why the averaged second moments are fixed, and by which assumption.* Yes: Lemma B, with (1.1) and (3a). It is said exactly what assumption 3 fixes (the elements with ω = ω′) and what need not be fixed.
3. *Boundary and error terms.* Yes: sections 7 to 10, collected in section 11, each with an explicit bound.
4. *Bound, constant, status labels.* Yes: section 11 and changes.md. The label "proved … from assumptions 1–3 and 5 (in the form of II.3, section 1) and statements 2 and 3 of A2" is what is proved, not more.

Places where a reader has to guess: only the meaning of κ₁, ε, b in the Proposition (objection 3). Every cited equation number exists, and I found no other forward reference that leads nowhere (except "below" in objection 2).

## (c) Sentences in changes.md, the test copy and the README

- All 60 passages that changes.md quotes as "Old" stand word for word in the first version, and all "New" passages are carried out in the test copy. The difference between the first version and the test copy has no block that changes.md and the head of Part II do not name. II.3 in the copy is identical to the text under review.
- No sentence is left that calls the stationarity step open, a gap, or "argued", except as history.
- By whom it was checked is said at the head of the changed proof.md, in §I.1 (B), in row 6 of the proof map, in §I.6, in the README and in the issue text (own scripts, fresh-context subagents of the model that wrote it, not seen by the deep review and the audit, no human). These places agree with each other. One sentence about the scripts says too much (objection 6), and one label in a script has no counterpart (objection 5).
- That for the preferred labels (3a), (3b) and (5) are assumptions in a form that is not the wording of R7 is said in the text, in changes.md (l. 5 to 9, 242) and in README.md. I see no place that hides it.
- `verify/` of the package does not read the changed texts, so the changes do not break it.
- The paragraph "Verdict" of README.md (read after the objections were written): its statements about the earlier rounds are true. I compared them with the first lines and the results of the 14 reports (gaps in rounds 1, 2, 4 and 5; none in rounds 6 to 10), with the difference between the versions of rounds 10 and 11 (one row in the table of errors, and wording), and with the sentence that is quoted from `review14_round10.md`. After this round the numbers in it (ten rounds, fourteen reports, "the last reviewer", "after round 10") have to be brought up to date. This is not an objection.

## Second look

Checked: `scratch/answers11.md`, the corrected `revision/step4_stationarity.md`, `revision/changes.md`, `revision/checks/` with the new outputs, the new copy `scratch/r7/applied11/`, and README.md. I compared all of them with the versions that I had read (`reviews/round11_reviewed_version.md`, `round11_reviewed_changes.md`, my copies of the scripts). Only the places named in the answers have changed (and, to fit them, the sentence on κ₁ after (11.1)). No equation, constant or error term is different, apart from the names of symbols. The new text stands word for word in the new copy of proof.md.

1. *(MINOR, shifts of the centre of energy.)* Settled, and the correction is right. I derived the three new statements myself. (i) At the time u_ν the centre of energy of what is left differs from the hole by Σ(e/M)𝐧(u_ν−t_e) over the quanta that are under way, plus Σ(e/M)𝐧(t_e−u_ν) over those that belong to N(u_ν) and go out only after u_ν. All of them go out less than |X| before or after u_ν, and together they have less than the energy 4|X|M/(3t_r). So the bound 4|X|²/(3t_r) is right. (ii) For isotropic steady emission the sum is (F/2M)∫dΩ/4π 𝐧(𝐧·X)² = 0. (iii) The velocity differs on average by −(F/M)X/3, that is |X|/(9t_r) towards the centre of the cut. New number: |X|L/(9t_r) = 0.0660 S₀^{1/10}r₀ at the Page time, with my own value 56.04 √S₀r₀ for the rms displacement along one axis; the text has "at least 0.06". The later uses of the bounds (8·10⁵ ln S₀ r₀ in step 1 and for 𝒳, 11 S₀^{−4/5}r₀ and 3 S₀^{−9/10} at the second cut) stay right, because they are upper bounds at both times. The new `check_label.py`, run in my folder, gives the stored output: mean zero at the cut, −F D²/(3M) later, −F D/(3M) for the velocity.
2. *("λ is defined below".)* Settled.
3. *(κ₁, ε, b.)* Settled. (0.1) with the largest κ₁ before the sums and the κ₁ of the channel in err_α follows from (8.4). (7.1) holds for every κ₁ > 0 and (8.1) for every ε > 0 and whole b ≥ 0, so the new quantifier is right. It agrees with the sentence after (11.1).
4. *(Symbols in section 7.)* Settled. ζ has only the meaning of (4.2) now, N⁰ is gone, and the formulas of section 7 are otherwise the same. The new row in the list of symbols is right. One leftover, without effect: the label "section 7: |zeta_(m'+k)|^2 <= …" in `check_inequalities.py` (l. 45, and l. 35 and 38 of its output) still has the old name of the function that the text now calls Z̃_{m′+k}.
5. *("Lemma E".)* Settled. The line is gone from the script and from its output.
6. *("every inequality on random cases".)* Settled. The new list in changes.md is the one in README.md, and it is what the script tests. (The new words in README.md and `check_toy.py`, "sections 3, 4, 6, 8 and 9", say less than is true: (7.1), (7.2) and (7.3) are tested there, too.)

The new outputs: ten of ten end with "ALL CHECKS PASSED". I ran check_label, check_identities, check_constants and check_inequalities again in my folder (at most 6 processes); all four outputs are identical to the stored ones. The corrections contradict nothing in the text, in changes.md or in the README. The paragraph "Verdict" of README.md still speaks of ten rounds; the author says that he will bring it up to date after this report.

## Verdict

I tried to break every step from (1.1) to (11.3), and I did not succeed. The average over the offsets together with the sum over the periods is an integral over all translations. The positivity of the second moments and the monotony of 𝒮 allow to extend it to all times, and then only the elements with ω = ω′ are left, which assumption 3 fixes. The errors of the finite period, of the reflection law, of the waves in no period, of the ends of the slots, of the labels and of the waves that straddle a cut are bounded explicitly, and in the stated order of the limits they are o(S₀). κ = 0.04255 does not change (my own value: 0.042545). So Proposition (0.1) and Consequence (0.2) follow from assumptions 1, 2, 3 and 5 and statements 2 and 3 of A2 in the form of section 1. This form is R7 with causality, used during a whole slot, for the labels of the package. For the labels that are read off after the slot it is an assumption of its own, and the text says so. The result is asymptotic and depends on these physical assumptions, which I did not and could not test. My objections were one wrong detail without effect and five points of wording; all are settled.

Nothing is left that is not addressed and has to be repaired before the claim "stationarity step: proved, constant unchanged" may stand.

# Review 1 (logic and assumptions) of `revision/step4_stationarity.md`

Referee: fresh context, asked to refute. Read: the text, `proof.md` (I.1, I.4, II.1, II.2 §§2, 3.1, 3.2, 4, 7.4.4), the request, the review note, all check scripts. Own scripts: `/workspace/scratch/review_logic/` and its folder `checks_copy/`. `revision/changes.md` appeared during the review; I read it and took it into account in 3, 5 and 9, but did not referee it line by line.

**Verdict: holds after minor repairs.** The central step (section 6, average over all offsets) is right and closes the gap that the deep review named, and the constant 1.04255 follows. But three statements are wrong as written, not just unclear: the exact commutation beyond D₀ (1), the place where the labels are read off (2), and assumption (5) as an operator identity (3). Each has a short repair that leaves κ unchanged. Until they are made, the status "proved here from the assumptions" is not justified.

## Objections

### FATAL
None found.

### MAJOR (wrong or missing as written; all repairable)

**1. The packets c do not commute with everything that has gone out. The exact zero beyond D₀ is false already for the linear wave equation.**
- *Where:* §1 (1) "Waves that come in later than D₀ := ¼ r_h ln S₀ after a packet has gone out commute with it"; §1 "So all tensor products and commutation relations below are exact"; §4 "By (1) they commute … with all packets that went out more than D₀ before a_{1−k₁}", "Then [d_j, f_i*] = 0 … and also for all packets that went out before. So the d_j … are operators of R_p", "whatever the true B is", "So exactly (4.6)".
- *Problem:* the packets have bounded frequency support, so they have tails in time. In the linear theory [f_i, a_j*] = r̂_{i−j} for *all* i−j, also for i−j < −D₀/T. This is not zero (the text itself uses it as τ_r), and it is not "negligible" in the sense of §1. *Proof:* if |r̂_{−d}| = O(e^{−cd}) for some c > 0, then r̂ would be the boundary value of a function analytic in a strip above the real axis. In the interior of the band this function is r′, hence at the edges w²r′(ω) + (1−w²)r′(ω±W) = r′(ω), so r′ would have the period W, which is false. Since S₀^{−b} = e^{−4bD₀/r_h}, r̂ at the distance D₀ is not O(S₀^{−b}) for any b > 0. So "Negligible commutators are removed by adding negligible multiples of the modes" does not apply here.
- *It is stronger than the package and in conflict with its assumption 5:* assumption 1 says "commute" only for "much later", without a number. Assumption 5 gives the linear amplitude, not zero, "for all pairs in which f goes out less than r_h ln S₀ later than a comes in, *or earlier*"; R7 takes all f_j "however early" and says only "practically zero".
- *Evidence* (real barrier, photon ℓ = 1, ε₅ = 0, set 𝓘 exactly as in (4.1); `text_I2.py`, `tail_D0.py`): the largest |[e_k, f_i*]| with packets of earlier periods is

  | parameters (§12) | ln S₀ = 1000 (1/S₀ = 10⁻⁴³⁴) | ln S₀ = 2000 (1/S₀ = 10⁻⁸⁶⁹) |
  |---|---|---|
  | first line | 8·10⁻⁵ | 2·10⁻⁷ |
  | second line | 3·10⁻⁴ | 5·10⁻⁶ |

  Written as S₀^{−b}: b = 0.009 and 0.008 in the first line, 0.008 and 0.006 in the second; b goes to 0.
- *The author's own check fails with the 𝓘 of the text.* `check_toy.py` does not use (4.1): for p > 1 it puts *all* packets that have gone out into the sum (line `rf = …`, comment "on a periodic axis nothing commutes exactly"). With the 𝓘 of the text its first test fails (1.2·10⁻⁶ against the tolerance 10⁻¹⁰, `check_toy_textI.py`). The periodic axis is not the reason: on the infinite axis the number is the same, 1.1665·10⁻⁶ (`toy_infinite_axis.py`).
- *Consequence:* C_{pα} is not a part of R_p ⊗ (auxiliary oscillators), so (3.2) is not justified, and (4.6) lacks a term. The linear theory itself violates the hypotheses of the Proposition.
- *R7 alone does not repair it.* If the far rows are included and only ‖B−B^lin‖ ≤ ε₅ is known, the last term of (7.3) becomes ε₅²q^{−1}(|𝓘|/m′)N̄ with |𝓘|/m′ ~ S₀^{1/4}/ln S₀ → ∞. This is not only a weak estimate. Example: a small fraction f of the quanta of the slot sits in m′ modes of an early period (allowed by (3a), because only averages over the slot and x are fixed), the rest is stationary, and B−B^lin of each later period maps the a_j to these modes with the norm ε₅. Then every c of every later period holds ~ε₅²f S₀^{1/4}/ln S₀ quanta of uncorrelated noise, and for ε₅ that decreases slowly S(F′|C) tends to S(F′), the bound without the c's (1.4847 instead of 1.0425). (`far_noise.py`: with one quantum of noise per c the c's are useless; `adversarial_avg.py`: the factor |𝓘|/m′ is attained.)
- *Repair:*
  - (a) Replace (1) for these pairs by (1′): |[f_{β,i}, a_j*]| ≤ ρ_{j−i} for j−i > D₀/T, with τ_c := Σ_{d>D₀/T}ρ_d → 0. This is in the package (assumption 5 with relative errors o(1) gives ρ_d = (1+o(1))|r̂_{−d}|).
  - (b) Let the sum in (4.1) run over all packets of the lattice in the slot up to i = m. Then the d_j commute exactly with F_1…F_p, and C only becomes smaller, so (4.5) stays.
  - (c) Add to (4.6) δ_k⁵ = (1+ε′)^{−1/2}Σ_l y_l*Σ_{far}B_{(β,i),k+l}φ_{β,i}. By Cauchy–Schwarz and (6.1) for single packets it adds |𝒜|Y₁²τ_c²N̄_𝒜 inside the braces of (7.3), and the 4 becomes 5. a_α → 0 and κ_per → 0 as before.
  - (d) The exact statement for N(u_{ν−1}) may stay: at distances ≥ λ/2 the tails are really negligible.

**2. The label x_ν is not in N_X(u_{ν−1}). Reading it does change "the hole".**
- *Where:* §4 "the projection on x is in N(u_{ν−1})"; §10 "let N_X(u_ν) be generated by N(u_P) and the slots 1…ν, and R_X(u_ν) the rest", "Reading x does not change the hole, whose state is the mixture of its states for given x".
- *Problem:* the quanta in [u_P, u_P+2ξ], the packets cut at the slot ends and the waves below ω_min are counted to R_X, not to N_X. But the position of the hole depends on every quantum that has gone out. With the package's numbers one average quantum emitted at the Page time moves the hole by 5.0 r₀ per S₀r₀ of later time, and 163.5 S₀r₀ follow. In [u_P, u_P+2ξ] alone 0.13√(S₀ ln S₀) quanta go out. A position read from N_X is therefore wrong by more than r₀ after ~0.2 S₀^{1/2} of the ~160 S₀^{3/4} slots, and at the end by more than 600 S₀^{1/4}r₀ (`label_numbers.py`). Partial waves relative to such a position are useless for (3a) and (5). If x is read from *all* radiation that has gone out, it is accurate, but then its projections act on 𝓛 ⊂ R_X(u_{ν−1}), and the quoted sentences are false. (This is new in the revision: in the package every slot starts from the full N(u).)
- *Repair:* read x_ν = (y, z), y from N_X(u_{ν−1}) and z from the modes of 𝓛 before the slot. For y the mixture argument holds. For z use the pinching: S(ρ) ≤ S(Σ_zP_zρP_z) = Σ_zp_zS(ρ_z) + H(p). So S_X(R_X(u_{ν−1})) ≤ Σp S_{X,x}(R_X(u_{ν−1})) + 2 ln K. All projections commute with F_ν and with the a_j of the slot and lie in N(u⁺), so purity, (2) and the last bullet stay. The label cost doubles and is still O(S₀^{3/4} ln S₀). Correct the sentence in §4.

**3. Assumption (5), for packets defined relative to a label, cannot be an operator identity, but §4 uses it as one.** (Inherited from the package; the new text relies on it more.)
- *Where:* §1 (5) "[f_i, a_j*] = B_ij are numbers", with "for given x … the partial waves are taken relative to this position"; §4 "they are operators of R_p", "hold exactly, whatever the true B is".
- *Problem:* f_i^{(x)} and a_j^{(x)} commute with the type-I factor in which P_x lies. So [f_i^{(x)}, a_j^{(x)}*]P_x = B_ijP_x implies [f_i^{(x)}, a_j^{(x)}*] = B_ij on the *whole* Hilbert space, also in a branch x′ in which the hole is far away (typically ~10²√S₀ r₀). There the wave a^{(x)} meets no hole, and the commutator is the flat amplitude of modulus 1, not r′ with |r′|² = 1−Γ. So (5) cannot hold as an identity for two distant labels of positive probability, and read literally the hypotheses contradict each other. It can only hold on the vectors that belong to the state for given x. Then [d_j, f_i*] = 0 does not hold on R(u_{ν−1}), and d_j is not in the commutant R_p.
- *Also:* the header replaces the paragraph in brackets of Theorem 9, the only place that treated commutators that are "not numbers but operators close to them" (the package expects corrections of the order S₀^{−1/2}). The text says nothing about them. `changes.md` (item 15) keeps the remark and says openly that it is not worked out.
- *Repair (one sentence in (5)):* let 𝒦_x ⊂ R_X(u_{ν−1}) be the closed subspace generated from the support of the state for given x by the packets f_i, a_j of the slot; (5) is assumed on 𝒦_x ("in every state with this old hole, also when other weak waves come in", II.1). 𝒦_x is invariant, so 𝒦_x = F_ν ⊗ 𝒦′_x, all commutation relations are exact on it, and no entropy changes. State this in the text, and refer there to the remark on commutators that are only close to numbers.

### MINOR

**4. "For (0.2) it is enough that the errors in R7 are o(1) as a matrix, as R7 says"** (§11; also §1 (5)). True only for the rows within D₀; for earlier rows one needs zero or a summable bound (objection 1). Say so. For the rows within D₀ the claim is right, and it corrects I.4 item 2.

**5. Assumptions that are used but not listed** (Consequence in §0, §10, §13 "What is used").
- A2, statement 3 (recoil is a random walk): ξ, "in the time L the hole moves only by about S₀^{−1/4}r₀", the weight of sequences with jumps. It does not follow from assumptions 1, 2, 3, 5: mean numbers of quanta do not exclude correlated recoil (radiation of each history preferring one random axis has the same mean numbers and gives the hole a velocity of up to order 0.1). Theorem 9 assumes A2, but Step 4 and claim (B) of Part I say "assumptions 1–6". Name it, also in `changes.md`, which says "proved, from assumptions 1–3 and 5" (items 2, 5) and "The stationarity step needs no new assumption". (A2 gives "any fixed power", not "negligible" probabilities; that is enough.)
- The last paragraph of §11 (S_BH(u) < S₀/ln S₀) uses Step 3 (assumption 6) or A3, while the table "What is used where" says that 6 is used only in step 3. Not needed: after S_BH = S₀/ln S₀ the entropy of the hole falls at most by the entropy of the radiation still to come, 1.485 S₀/ln S₀ = o(S₀).

**6. Quantifiers.** ε₃ must be uniform in the slots, and ε₅ uniform in ν, x, p and s (one ε′ is used for all). The text does not say so. (A set of x of small probability may be excepted: use no c there.) The Proposition says "for every choice of the parameters"; it needs "and S₀ large enough" (Lemma D, λ/2 > k₁T, m ≥ 64).

**7. One row too many in 𝓘.** The first packet of 𝓘, i = 1−k₁−⌈D₀/T⌉, goes out ⌈D₀/T⌉T ≥ D₀ before a_{1−k₁}. So (5) ("not earlier than D₀ before the first a_j") does not cover it, unless D₀/T is a whole number. Use ⌊D₀/T⌋ in 𝓘 and k₀; everything else then fits.

**8. Ω depends on the slot.** The count for cut packets in §10 takes one Ω for the whole time in Lemma D, but Ω = T_H ln^{3/2}S₀ grows with the slots. The modes between Ω_ν and the largest Ω, ~S₀·polylog of them, are then missing in the count. They are almost empty, so this is only bookkeeping. Define Ω := ln²S₀/(4πr₀) for all slots; the bound r₀Ω ≤ ln²S₀/4π is already the one used.

**9. "Everything else in Step 4 and in the proof of Theorem 9 stays" (header) is not quite possible.** `changes.md` already treats the slot length (item 14), the paragraph *A device* (item 16) and Part I. Still open:
- "*c belongs to the later hole*" stays with c = (1 − B*B)^{−1/2}(a − B*f) and *all* f_j. This is not the c of (4.3). (Its set of f_j is the right one, see objection 1; it is the 𝓘 of (4.1) that has to change.) Say that II.3 uses another c.
- "This is not only asymptotic …" in *Comparison* stays, but §12 says "nothing here proves them". Add "numerical".
- Items 3 and 7 of `changes.md` repeat "o(1) as a matrix [is] enough"; see 4.

**10. The docstring of `check_toy.py` ("every inequality of step4_stationarity.md is evaluated") is not true for (4.1)**, see objection 1. After the repair, text and script agree.

**11. Small points.** "There are at most S₀² modes" is false for N(u_{ν−1}) (ℓ ≤ S₀^{1/2+ε}, so ≥ S₀^{2+2ε}); any power is enough. §10, second bullet: the right side of the inequality is missing. x₁ is needed 2ξ after u_P, when the hole has drifted by ~200√(ln S₀) r₀, so it must be extrapolated with the velocity.

## Answers to the eight questions
1. *Target.* (0.2) with S(R(u_P)) = S_BH(u_P) − Δ(u_P) is the lower bound of Theorem 9. By the definition of κ the main term is (1+κ)σL/r_h, so the constant follows.
2. *Assumptions.* (2), (3a), (3c), the pure state for given labels and the matrix norm in (5) are in the package. ((3a) is needed at the resolution 1/P, finer than packets "a few r_h long"; "at every frequency" covers it.) (3b) is assumption 3 for all waves. Stronger than the package: the exact zero beyond D₀ (1). Not stated: the subspace in (5) (3), uniformity (6), recoil (5).
3. *Section 3.* Right.
4. *Section 4.* Right for the rows in 𝓘 and for N(u_{ν−1}), wrong for the packets before 𝓘. The packets before the first period cause no problem. (4.6) is complete except for δ⁵.
5. *Section 6.* Legitimate. State, p_x and 𝐆_x do not depend on p and s. The average is used in six places: N⁰, δ¹ to δ³, single packets in δ⁴, packets i > m′, unused packets (9.2), h̃ (9.4). In each a fixed function or operator is translated. The true B enters only through ‖Θ‖, before the average. Tested with labels and with errors chosen for each (x,p,s) in the worst direction: no violation.
6. *Sections 9, 10.* Nothing is counted in the wrong direction; not counted: see 8. Labels: see 2.
7. *Section 11.* The order of the limits is right (parameters first, then S₀ → ∞), and the bounds are uniform in u. For "o(1) as a matrix" see 4.
8. *Overclaims.* "exact" (1, 3), "enough … as R7 says" (4), "everything else stays" (9), the list of what is used (5). The statements on finite holes in §12 are honest.

## Steps that I re-derived and found right
- (2.2) to (2.5), (2.7); B^lin_ij = r̂_{i−j}; all packets of all periods lie in the slot for every s.
- (3.1): telescoping, independence of s, S(G_s|R) ≤ S(G_s). (3.2): strong subadditivity, auxiliary vacuum oscillators, splitting into channels (the C_{pα} of different α need not commute).
- (4.1) to (4.5): commutators, C = [e_k, e_k′*], C ≤ 1+ε′, exact CCR of c; (4.6) and δ¹ to δ⁴, given exact commutation.
- Lemma A, also for states with ⟨zz⟩ ≠ 0 and for zero eigenvalues.
- Lemma B, (6.3), (6.4) with eigenvalue n and cc-element (1−Γ)n; (7.1) to (7.4), with every factor L/(n_PP).
- Lemma C including H_b; (8.3), (8.4).
- (9.1) to (9.5), h̃, Lemma D, (10.1), (10.2), the count D_𝓛 (I get ~900 S₀^{15/16}ln⁴S₀ ≤ 2000 S₀^{15/16}ln⁴S₀, with one Ω), (11.1), the limits.
- κ = 0.042545, σ = 1.8837·10⁻³ with an own Regge–Wheeler integration (`kappa_own.py`). `check_identities`, `check_inequalities`, `check_constants`, `check_lattice` and `check_toy` (0 0.6 and 0 0) give exactly the stored output.

## Not checked
κ_par and κ_per beyond re-running the script; `check_toy.py 0.02 0.6`; the proofs of Theorems 1 and 2 and Steps 1 to 3; whether the assumptions hold in nature; the effect of commutators that are only close to numbers (I only note that their treatment was dropped); the literature.

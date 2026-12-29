FINAL
# Review 8 (round 5): sections 1, 9, 10 and 11 of `revision/step4_stationarity.md`

Read: the places of `proof.md` named in the brief, `step4_stationarity.md`, `changes.md` items 15, 17, 19, 19a, 24, 27, 28. Sections 3 to 8 were taken as given. All numbers below are from my own scripts in `/workspace/scratch/review8/` (own solver for the greybody factors).

**Result in short.** The chain of inequalities is right in direction and order, and all quoted numbers are right. But three statements about the hole and the cuts are false as written (A, B, C). They have one origin: the cuts are at a fixed retarded time u, while the hole is about 100 √S₀ r₀ away from the origin. Such a cut does not separate the quanta by their time of emission. For each of the three I see a short repair. None changes the constant.

## Objections

### A. GAP. The momentum of what is left is not the momentum of the hole, so the hole does not stay near the origin of the frame x
*Place.* Section 1, "The frame of the hole"; section 10, "The hole in the frame x"; the row "motion of the hole" in the table of section 11; `changes.md` items 15, 19, 24.

*Statement that fails.* "Between two quanta the momentum of the hole does not change, and it is the momentum of what is left later, plus that of the quanta that are still emitted." With it fall: "Until the time u_ν the hole moves on the line y + (𝐩/M)(t − u_ν)", and "at most 7 S₀^{−1/10}r₀".

*Why.* The hole is at 𝐗. A quantum emitted at t in the direction 𝐧 passes the cut if t − 𝐧·𝐗 < u_ν. So quanta emitted *after* u_ν with 𝐧·𝐗 > 0 can already be in N(u_ν), and quanta emitted *before* u_ν with 𝐧·𝐗 < 0 can still belong to what is left. With the energy flux F of an isotropic emission the mean is

𝐏(what is left) = 𝐏(hole at u_ν) − F𝐗/3.

This is not a fluctuation. It has the same sign during the whole slot. So the hole leaves the line of the text by F|y|L/(3M). Per axis, rms, for L = 2S₀^{3/5}r₀:

| S_BH | text | true |
|---|---|---|
| 0.5975 S₀ | 0.10 S₀^{−1/10} r₀ | 0.076 S₀^{+1/10} r₀ |
| 0.1 S₀ | 0.93 S₀^{−1/10} r₀ | 3.4 S₀^{+1/10} r₀ |
| S₀/50 | 7 S₀^{−1/10} r₀ | 41 S₀^{+1/10} r₀ |

The text needs ln S₀ > 250 for 2ξ < λ/16. There the true value is above 5·10⁹ r₀. So in Hawking's own calculation (3a), (3b), (3d) and (5) are false in the frames x as they are defined.

*Check.* Monte Carlo of the recoil with real spectrum and flux. `tilt.py` follows every quantum from the beginning (S₀ = 10⁷, 10⁸). `tilt2.py` follows the slot and the time around the cut up to S₀ = 10¹⁶. At S_BH = 0.5975 S₀, for L = 1.5 S₀^{3/5}r₀, the coefficient of S₀^{1/10}r₀ is 0.05 to 0.08 in the runs, and 0.057 from the formula.

*Repair (I see two).*
1. Let the frame x have the velocity 𝐯_x = (𝐩 + F𝐲/3)/M. It may be any function of x, so K_x, (10.3) and the rest stay. What remains is 1 to 130 S₀^{−3/20}r₀ (confirmed in `tilt2.py`) and the 7 S₀^{−1/10}r₀ of the text. This needs that the energy and momentum that go out within about |y| of a cut are as in Hawking's calculation. That is A2 in its general form ("between two cuts (at fixed u, or following the hole …)"), not only its statements 2 and 3. It does matter: a modulation of the emission by ±50 % on this time scale, which section 1 allows ("in any way"), shifts y itself by 3.6 r₀ at the Page time (`mod.py`).
2. Or read off the position and momentum of the hole at the time u_ν + 4ξ, i.e. of what is left after a cut that follows the hole (Section 4 of the package). For |𝐗| ≤ ξ they commute with N(u_ν), and then statement 3 should be enough. I have not worked this out.

*What settles it.* One of these repairs, written out, and the assumption on A2 adapted in section 1 and in item 15.

### B. GAP. With the splitting that belongs to N_ν the label shows the wrong place
*Place.* Section 10, "The label x costs nothing": "The definition is the same for the splitting that belongs to N_ν. Then they commute exactly with N_ν."

*Why it fails.* For this splitting "what is left" contains the waves in the gaps at *all earlier* cuts (the text itself takes them from the hole only at the end). These quanta are up to ~10² S₀r₀ away. One quantum with ω ~ 0.5/r₀ at this distance moves the centre of mass by several 100 r₀. With gaps of ±20 r_h there are about 0.013 quanta per cut and up to ~10² S₀^{2/5} cuts. The centre of mass is then away from the hole by 270 S₀^{1/5} r₀ (S_BH = 0.3 S₀) to 1300 S₀^{1/5} r₀ (0.05 S₀), rms per axis (`straddle.py`, S₀ = 10⁶ to 10⁸, agrees with the formula). The momentum is not a problem.

*Repair.* Define 𝐗 and 𝐏 with the single cut, 𝓗 = F(u_ν) ⊗ 𝓗_rest(u_ν). N_ν is a part of N(u_ν) up to negligible errors, by the argument that the text gives for ν = n_s. Also, N must begin well before the hole forms, for example S₀^{3/10}r₀ earlier. Otherwise the first quanta (probability about 1 %, not vanishing for S₀ → ∞) are in the gap at the beginning and shift the label by about 700 r₀, and δ₅ → 0 fails.

### C. GAP. (3d) is false for the radiation of a slot, and then E_few is not o(S₀)
*Place.* (3d); section 9, "The waves that are split off"; (11.2); the third row of the error table.

*Statement that fails.* At most S₀^{1/4} quanta, in all slots together, have ℓ > ln⁴S₀ in the frames x ("smaller than every power of 1/S₀" in Hawking's calculation).

*Why.* In (9.1) 𝐆_x is zero outside the functions of the slot, and the slot ends at a fixed u. In the frame x the end depends on the direction. A quantum that goes out within |y| of a cut is divided between two slots by direction. A step in angle has the weight sin θ₀/(2πℓ_c) above ℓ_c (checked in `ltail.py`). So N_few ≈ (2 to 7) S₀^{9/10}/ln⁴S₀. Because of the factor 1 + 1/κ′ = 1 + S₀^{1/4}, ΣE_few grows like S₀^{1.15}/ln³S₀. This is above S₀ from ln S₀ ≈ 70 on, and at least e²² S₀ at ln S₀ = 250 (`last.py`). So (11.2) is not proved.

The remark that (3b) "is (3a), if it holds for all waves" fails for the same reason. (3b) itself survives: by my estimate the extra part is of the relative order S₀^{−1/10}ln²S₀ (the growth like ln² was checked with the low-frequency formula for Γ_ℓ).

*Repair.* First split off the quanta within 4ξ of the cuts. On average over Δ these are at most 2.1·10⁴ √(ln S₀) S₀^{9/10}, and at u_P and u they are bounded by (3d). Take κ′ = S₀^{−1/20}. The cost is below 10⁵ S₀^{19/20}(ln S₀)^{3/2} = o(S₀). In the interior of the slot (3b) and (3d) are then really assumption 3. Δ has to satisfy two averages at once, which costs a factor 2 in (10.5).

### D. WORDING (status of the claim). (5) for these labels does not follow from R7
Section 0 and the head of `changes.md` say that assumption 5 is used in a "weaker" form. The proof that (5) follows from R7 is for labels read off from the *earlier* radiation. Section 10 shows that such labels cannot be used (31 r₀). For the labels that are used, K_x does not commute with the a_j, and R7 says nothing about this. The estimate S₀^{−1/5} for the disturbance is right (I redid it with the overlap of coherent states), but the text does not use it as a proof. So (5) for the states Ψ_x is a natural assumption of its own, neither weaker nor stronger than R7. The record should say "from the assumptions in the form of section 1".

### E. MINOR
- Section 10, "The frame x": |𝐯| < S₀^{−2/5} does not follow from |𝐯|L ≤ ξ, which allows |𝐯| up to 524 √(ln S₀) S₀^{−1/10}. Define 𝒳 with |𝐯| > S₀^{−2/5}; its probability is still negligible.
- Section 9: 𝒬 is not a direct sum over the channels of the frame x. "Its part of 𝒬" has to be the projection of 𝒬 on the channel. The trace over the larger space is still an upper bound.
- The exact commutator [X_a, P_b] = iδ_ab is not needed. K = g(𝐏−𝐩) f(𝐗−𝐲) also gives ∫K*K = 1.

## Steps that I tried to break and that held
- **(10.3).** Written out: S(R_{ν−1}) − S(R_ν) = −S(𝓕_ν|N_{ν−1}), and concavity gives the direction of the text. Also tested with 200 random pure states and random measurements on the rest.
- **Ψ_x and statement 3 of A2.** Quantities of N(u_ν) have, averaged over x, the same distribution as in Ψ. So the use for Ψ_x is allowed. The error in A is the mean value, not this step.
- **(9.1), (9.3), (9.4).** Rederived; 300 random matrices for (9.1); a lattice model with emission modulated with the period T for (9.3) and (9.4) (3.484 ≤ 3.550).
- **(9.2), Lemma D, (9.5).** Rederived with these scales, including 4λ+2P, 5λ and N̄_𝒜; Lemma D also numerically.
- **(10.4), (10.5) and the average over Δ.** Rederived; the bound 2N_ω + 2N_cut also in a model.
- **Edges.** n_s exists for u − u_P ≥ 4S₀^{3/5}r₀; slot lengths, short times, times after S₀/50, 𝒳 and (11.3) are right.
- **(11.1) and the order of the limits.** Right. κ_par recomputed for the four lines of the table: 0.059, 0.016, 0.0047, 0.0004.
- **(3c)** is not stronger than assumption 3 with energy conservation.
- **Numbers.** Confirmed: κ = 0.04255, σ = 1.884·10⁻³, 185.2, 524, 163.5, 170, 7 and 0.10 (as the size of the random walk alone), 45, 26, S₀^{−2/5}, 24, 0.17, 0.0023, 50 and 100 S₀^{7/10}, S₀^{5/2} modes, 0.602, 1.4847, 0.45, 31 r₀. "3 S₀^{1/2} ln S₀" and "1100 |𝒜| …" follow from the text's premises; the first falls with C.

## Texts in `changes.md`
Item 15 needs the wider statement of A2 (or repair A2). Items 19 and 24 have to say which velocity the frame has, and that the label belongs to the single cut. Items 17, 19a, 27 and 28 are right once A to C are repaired.

## Verdict
I could not refute (0.2), and I found nothing that points to another constant. But the text does not yet prove it. As written, the frames x are not centred on the hole (A, B), so the assumptions of section 1 do not hold in them even for Hawking's radiation, and one error term is not o(S₀) (C). With the repairs above I expect (0.2) to follow with κ = 0.04255 and an error of the order S₀^{19/20}(ln S₀)^{3/2} from the cuts, in addition to the o(S₀) from ε₃, ε₅ and δ₅. The repaired text has not been checked, because it does not exist yet.

**A, B and C have to be repaired in the text, and D in the statement of the status, before the claim may be recorded as proved.**

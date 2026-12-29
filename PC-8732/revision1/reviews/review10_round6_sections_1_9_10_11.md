FINAL

# Review 10 (round 6): sections 1, 9, 10 and 11 of `revision/step4_stationarity.md`

Task: refute the way in which the bound for one slot is put together to (0.2).
Read: the brief; `prior/package/proof.md` (l. 100-470 and 590-765); `revision/step4_stationarity.md` (whole text); `revision/changes.md`, items 15, 17, 19, 19a, 24, 27, 28. Nothing from the forbidden list. Sections 3 to 8 are taken as given; I only checked that sections 9 to 11 use them in situations for which they are stated.
Own scripts: `/workspace/scratch/review10` (own Regge-Wheeler solver, own function spaces of Section 3.1, random states, a toy hole that recoils). I did not open the scripts of the author.

**Result in short: no FATAL objection, no GAP. Four MINOR points and six WORDING points. (0.2) stands, from the assumptions in the form of section 1.**

## 1. The chain, written out by myself

Notation: N_ν = N(u_P) ⊗ B(𝓕_1) ⊗ … ⊗ B(𝓕_ν). R(u_ν) is the commutant of N_ν (it contains the waves that straddle earlier cuts). R(u_P), R(u) in (0.2) are the commutants of the single-cut algebras N(u_P), N(u).

| step | statement | tool, direction | cost |
|---|---|---|---|
| 1 | S(R(u_P)) − S(R(u)) = S(N(u_P)) − S(N(u)) | whole state pure | 0 |
| 2 | N(u) = N_{n_s} ⊗ B(Q), S(N(u)) ≥ S(N_{n_s}) − S(Q) | Araki-Lieb, right direction | S(Q) ≤ 1200 S₀^{9/10} ln S₀ |
| 3 | S(N(u_P)) − S(N_{n_s}) = Σ_ν [S(N_{ν−1}) − S(N_ν)] = Σ_ν [−S(𝓕_ν\|N_{ν−1})] in Ψ | telescoping; every term is for Ψ, no label | 0 |
| 4 | −S(𝓕_ν\|N_{ν−1})_Ψ ≤ Σ_x p_x [−S_x(𝓕_ν\|N_{ν−1})] | the state on N_ν is Σ p_x ρ_x, because K_x acts on the commutant of N_ν and ∫K_x*K_x = 1; the conditional entropy is concave, right direction | 0 |
| 4' | labels from the earlier radiation: S(𝓕_ν\|R(u_ν)) ≤ S(𝓕_ν\|R′) ≤ Σ_x p_x [S_x(𝓕_νR′) − S_x(R′)] + ln K | strong subadditivity (R′ ⊂ R(u_ν)), then mixture on 𝓕_ν and R′ | n_s ln K |
| 5 | labels in 𝒳: bracket ≤ S_x(𝓕_ν) | subadditivity | < S₀^{−9/20} per slot |
| 6 | for x outside 𝒳: bracket = Σ_p S_x(F_p\|R_p) + S_x(G_s\|R(u_ν)) ≤ (8.4) + (9.5), averaged over s and x | Ψ_x is pure; the left side does not depend on s; all bounds are concave in the second moments, and they increase with them, so leaving out 𝒳 is allowed | E_end, κ_par, κ_per, ε₃ |
| 7 | sum over ν, (3c), definition of κ | (L/2π)Σ∫[g(n) − g((1−Γ)n)] = (1+κ)σL/r_h | (11.1) |
| 8 | S₀ → ∞ with fixed parameters, then the parameters | order is right | o(S₀) |

Which algebra where: step 1 of the label uses the single-cut algebra N(u_ν) (enlarged by the functions of N_ν), step 2 uses 𝓝 for the given y₀ (enlarged in the same way). Both contain N_ν exactly, so K_x commutes with N_ν and with all packets of every frame x, which lie in N_ν. K_x does not commute with the a_j. This is the content of (5), and the text says so.

## 2. Objections

**O1. MINOR. Section 1, (3), "So N_slot is the mean number of quanta of which R7 speaks" and "if this holds in short slots, it holds in long ones, too"; (3b), "as the package assumes".**
This is not true for the labels that are used here. R7 (second part) counts the packets relative to the place that the *earlier* radiation shows (proof of Theorem 9, "Labels"). (1.1) counts them relative to the line that is read off *after* the slot. The two places differ by x̂₀ + p̂₀∫dt/M, and at some time in the range that is used the spread of this is 31 r₀ or more (section 10). So if Hawking's numbers hold relative to one of them, they do not hold relative to the other. The remark about short and long slots covers only the length of the slots, not the change of the label. (3a) and (3b) therefore have the same status as (5): they are what assumption 3 means for a hole whose place is known well enough. The wording of II.1 ("The hole emits on average …") supports this, the wording of R7 does not. The text says this for (5) ("Comparison with R7"), but not for (3a) and (3b), and section 0 and the head of `changes.md` name only (5).
Effect on (0.2): none, because (3a) and (3b) are declared as the form in which assumption 3 is used, and the route with the labels of the package exists as well.
What settles it: one sentence in section 1 (3). For example: Σ_x p_x⟨f_x(ψ)*f_x(ψ)⟩_x is the mean value in Ψ of ∫dx K_x*K_x f_x(ψ)*f_x(ψ), i.e. the number of quanta in a packet that is placed relative to the hole; that this is Hawking's number is assumption 3 for a hole that moves. Also name (3a) and (3b) next to (5) in section 0 and in the head of `changes.md`.

**O2. MINOR. Section 10, "The labels of the package", and section 1, "Comparison with R7": "(5) follows from R7 and from the causality … as they are worded, with a negligible δ₅", "as the package words them".**
The logic of this route is right (10.3), if assumptions 3 and 5 are taken literally relative to the label x. But two things are not said.
(a) *Quanta under way.* The place and the velocity that "all radiation before the cut u_{ν−1}" shows are those of everything that is left, not those of the hole. This is the same effect that forces the two-step reading in the main version, and here no second cut is possible, because 𝓝′ must commute with 𝓕_ν. By the text's own formula the velocity is off by |X|/(9t_r). For a typical |X| this is 0.066/√S₀ at the Page time and 35/√S₀ at S₀/50. At the far end of the slot the line is then wrong by about 0.07 to 0.13 S₀^{1/10} r₀ at the Page time and 35 to 70 S₀^{1/10} r₀ at S₀/50. The place is off by 6.4 r₀ and 1.1·10⁴ r₀. So for S₀ → ∞ the "31 r₀" is not the largest error of a naive reading. If the expected recoil of the quanta under way is included in the reading, only its fluctuation is left, about S₀^{−3/20} r₀ at the Page time.
(b) *Age of the label.* In the package a label is used only for a time r_h ln^k S₀ (II.1), or for example S₀^{1/4} r_h (II.2). Here it is up to 2S₀^{3/5} r₀ old. If one insists on the wording of the package, the commutators are numbers only relative to a label that is fixed anew inside the slot. Relative to x they then depend on the recoil in between. δ₅ is then not negligible but of the order S₀^{−1/10} (estimate as in section 1), and the additional error is o(S₀), not O(S₀^{2/5} ln S₀).
Effect on (0.2): none. The main version does not use this route, and for (0.2) δ₅ → 0 is enough.
What settles it: two half-sentences: that the reading has to include the expected recoil of the quanta still under way, and that R7 is taken here for slots of this length and with the velocity as part of the label.

**O3. MINOR. Section 10, "The label x": "Hence the centre of energy is less than 4|X|²/(3t_r) away from the hole", "the hole is then less than 2S₀^{1/10}r₀ away from y₀", "change 𝐗 by less than 6 S₀^{−4/5}r₀".**
(3d) bounds only the *mean* energy that is under way (the text says "on average" one sentence earlier). The following sentences use the mean value as a bound for every case.
Repair, which I checked: by Markov's inequality the first shift is larger than S₀^{2/5} r₀ only with a probability ≤ 4·10⁵ ln S₀ · S₀^{−2/5}. If it is smaller, the second cut still leaves on average a shift ≤ 1.4 S₀^{−1/5} r₀, because this shift is quadratic in the distance. So the two-step reading is very robust. The few bad labels go into the mean value of δ₅ and into ε₃. (Statement 2 of A2 gives more: at every time the mass is known up to O(√ln S₀) Planck masses, with exceptions of any power.)
What settles it: "on average", and one sentence on the exceptions.

**O4. MINOR. Section 10, "The hole in the frame x": the list of the displacements is not complete.**
Two terms are missing. Both vanish faster than the 8 S₀^{−1/10} r₀ that the text finds. And one order of magnitude in section 1 holds only for Hawking's radiation.
- The frame uses 𝐩/M with M at the *beginning* of the slot, and 𝐏_rad has a mean part ωv, so it is not only "a random walk". The hole loses the fraction 0.67 S₀^{−2/5} of its mass. This shifts the place by at most 20 √(ln S₀) S₀^{−3/10} r₀ at |𝐯| = 15 √(ln S₀/S₀).
- For *given* x the recoil in the slot has a mean value different from zero, because the momentum 𝐩 contains it. I computed the regression for a Gaussian random walk: at most 20 √(ln S₀) S₀^{−3/10} r₀ at the edge of the allowed labels. (On average over x it is zero, as the text says. So the hole is near the origin of the frame x for every single x outside 𝒳, not only on average.)
- Section 1, "mixes the channels … only for a fraction of the order S₀^{−1/5} of the quanta" holds for Hawking's radiation. Nothing excludes correlations between the channels ℓ and ℓ±1. With them the mixing is linear in |ŷ|/r₀, i.e. of the order S₀^{−1/10}.
What settles it: name the terms. No change of any result.

**O5. WORDING. Section 10, step 2: "So besides it only the few quanta are left that it has emitted in the last time 4S₀^{1/10}r₀" (and those below the limit of Section 3.1).**
Also left are long waves *above* the limit that straddle the second cut: those with ω between S₀^{−1/2}/r₀ and about ln S₀ S₀^{−1/10}/r₀, emitted up to about ln S₀/ω earlier. A quantum of this kind shifts 𝐗 only by about ω·(ln S₀/ω)/M = ln S₀/M, that is about 44 ln S₀ r₀/S₀ at S₀/50. No effect.

**O6. WORDING. Section 10, "The package takes only the place".** The label of Theorem 9 is "the mass and the position". The text does not need the mass in the label, because statement 2 of A2 fixes it well enough. This should be said there.

**O7. WORDING. Section 10 and section 13: "with [X_a, P_b] = iδ_ab (Sections 3.2 and 5 of the package)".** These sections contain only [X, M_rest] = iP/M and the words "Newton and Wigner". The usual commutator is implied, not stated. The operators on 𝓗_rest are defined by mean values in the vacuum of the radiation, so it holds up to small errors (a quantum on the cut changes it by about ω/M ~ 1/S₀). The coherent states need an exact canonical pair. One sentence is enough: take a canonical pair on 𝓗_rest that differs negligibly from these operators.

**O8. WORDING. Section 1, "the earlier radiation shows the place of the hole only up to a spread of at least 31 r₀".** Section 10 proves this for "the Page time *or* the end", not for every time. (It also holds with S₀/50 in the place of the end: 31.04 r₀.)

**O9. WORDING. Section 10, "The algebras".** N(u) is fixed there with ω ≥ S₀^{−1/2}/r₀ and ω ≤ 2ω₃. The package leaves b in ω_min = S₀^{−b}T_H open. One line should say that another choice changes S(N(u)) and S(N(u_P)) only by o(1), or O(ln S₀): the additional waves hold about 1.5/S₀ quanta or fewer at the lower limit, much less than one at the upper limit, and their number is a power of S₀.

**O10. WORDING. Section 10, "Labels that are left out" (and item 15 of `changes.md`): "a spread that is small compared with √S₀ r₀ and with 1/√S₀ does not matter".** For the probability S₀^{−3} the *tails* of the initial wave packet must be this small, not only its spread. (For the bound itself any probability of 𝒳 that vanishes faster than 1/ln S₀ would do, if the number of quanta does not depend on the place of the hole.)

The items 15, 17, 19, 19a, 24, 27 and 28 of `changes.md` agree with section 10 and (11.3). Apart from O1 and O10 I have nothing on them. (Item 17: in "The first period of a slot, which is about S₀^{3/5}r₀ long", it is the slot that has this length.)

## 3. Steps that I tried to break and that held

*Entropy and labels*
- (10.2): 8000 random pure states, projective and general K_x with ΣK*K = 1. The right side was never smaller than the left side. The completeness relation holds for every y₀, because |y,𝐩⟩⟨y,𝐩| is a projection for every y₀ and ∫h² = 1.
- (10.3): 8000 random states with P_x on 𝓝′ (N_{ν−1} and "straddling waves"). It holds. Without ln K it fails (by up to 0.57), so the term is needed and has the right form. With 𝓝′ in the place of N_{ν−1}, sections 3 to 9 need only a pure Ψ_x, an algebra that commutes with 𝓕_ν, (5) and (3a): all given. The P_x commute with 𝓕_ν and R′, and a_jΨ_x = 0 up to negligible terms.
- (10.5): direction right (random states). First slot, last slot, u − u_P < S₀^{3/5}r₀ (down to u = u_P), and different δ for N(u_P), the slots and N(u): all consistent.

*Where the hole is*
- As operators, the place of emission of a quantum in the frame x is (its place at the hole) − (noise of y) + (noise of 𝐩)(t_ν−t)/M − ∫𝐏_rad/M, where only *later* quanta enter 𝐏_rad. The own recoil of a quantum drops out, and so does the initial state of the hole.
- Toy hole (one early quantum with a broad momentum, one probe quantum, coherent-state label): for given x the joint state of both is that of a body at rest at the origin of the frame x up to 1−F = 0.013, 0.003, 0.0005 for a spread of the label of 0.1, 0.05, 0.02 r₀. This agrees with ⟨k²⟩ times the squared displacement, for initial spreads of the hole from 0.25 to 25 r₀. With a label from the early quantum alone 1−F is 0.63 to 0.94. So (5) with δ₅ → 0 is plausible for the label after the slot, and the text is right that it cannot be true for the other label of a real hole.
- What is under way at a cut: Monte Carlo gives −0.333 for both integrals and a largest distance of 2|X|.
- A2, statement 3, is used only on average over x for radiation in N_ν. There Ψ_x and Ψ agree on average, because K_x commutes with N_ν.
- "The positions that the recoil shows at different times do not commute": I first thought this contradicts A2 ("momenta … which commute"). It is right: the commutator is (i/3) ln(M₀/M(t₁)) ∫_{t₁}^{t₂}dt/M, up to sign, because the momentum that has crossed a sharp cut does not commute with the later one.

*Waves in no slot and in no period*
- (9.1) to (9.5): tested in one channel with function spaces as in Section 3.1 (spectral subspace, τ = 20 r_h, slot 700 r_h, real greybody factors), for stationary emission, emission modulated with T and with P, random bursts, and bursts at the ends. (9.1) and (9.3) hold for every s, (9.4) and (9.5) on average. The stationary case also shows the end effect of section 1 (ε₃ = 0.25 for this short slot).
- Reference state N_H + S₀^{−3}: h ≤ 3 ln S₀ + 1; S₀^{−3} times fewer than S₀^{5/2} dimensions gives S₀^{−1/2}; Jensen's inequality is used in the right direction.
- Lemma D: 12 cases (three ω_min, four functions N; |I| = 400 r_h). 2π Tr PN/∫N stays below |I| + λ/2 + (∫|k||χ̌|²dk)/ω_min, the bound in the proof before the scales are inserted, and each step of the proof holds. P need not be a product over the channels, because C_χ is diagonal in α. With |I| ≤ S₀r₀ the logarithm is (4/π)·0.46 ln S₀ + O(1) < 2 ln S₀, and 4√S₀ ln S₀ r₀ < λ/2 holds for ln S₀ ≥ 141.
- (9.5), counting: at least (L+2λ)/T − 1 packets, |I| + λ = L + 5λ, D_un ≤ |𝒜|[(4λ+2P)/T + 1]: right.
- (10.6): I built K, the slots and Q numerically (dimensions 543 = 3·156 + 75). The functions of the slots lie in K up to 4·10⁻⁵, different slots overlap by 2·10⁻¹⁴, and N_Q ≤ 2N_ω + 2N_cut in all cases. ‖C_χw_∗ψ‖ for ψ in Q falls from 0.13 to 8·10⁻⁵ when ω₀ϱ grows from 5 to 51. In the text ω₀ϱ = ½S₀^{1/4}.
- Ends of a slot in the frame x: a mixed term between a quantum near an end and one far inside vanishes, because h̃ and |ψ|² are smooth in ω and so nearly local in time. So the count of quanta within 4ξ of an end is enough, and the correction S₀^{−1/10}(ln S₀)^{3/2} is right for (3a), smeared, and for (3b).

*Assumptions.* (3c) is assumption 3 with the conservation of energy. (3d) follows from assumption 3 in slots of the length r_h ln^k S₀, for the numbers of quanta with large margins (0.0023 against 1 for the quanta in √S₀ r₀). If assumption 3 held only on average over slots of S₀^{1/4} r_h (§7.4.4), the energy in S₀^{1/10} r₀ would not follow, but the energy of a whole such slot is enough, too: the shift of 𝐗 at the second cut is then ≤ 0.2 S₀^{−13/20} r₀. (3b) is not stronger than (3a) for all waves. For the kind of label see O1.

*Limits.* All conditions "for large S₀" can hold together: 2ξ < λ/16 from ln S₀ = 250, 4·10⁵ ln S₀ < S₀^{1/10}/10 from 206, fewer than S₀^{5/2} modes from 108 (ε = 0.19), 8 instead of 6.97 from 110, S₀^{−9/20} from 101. Only "at most ln S₀ Planck masses" needs a much larger S₀ (about 1300 by my estimate), which is allowed. The parameters are fixed before S₀ → ∞, and the constant in the end effect depends on them: the order is right. The bounds are uniform in u.

*Later times and (11.3).* Right: 1.0425·(0.5975 − 0.02) = 0.602 > 0.5975, and 1.4847 − 1.0425 = 0.442 < 0.45.

## 4. Numbers (own calculation; κ and the fluxes with my own solver)

| text | mine | | text | mine |
|---|---|---|---|---|
| κ = 0.04255 | 0.042545 | | σ = 1.884·10⁻³ | 1.8837·10⁻³ |
| S_BH(u_P) = 0.5975 S₀; 1.4847 | 0.59754; 1.48469 | | 0.602 S₀; 0.45 | 0.6021; 0.442 |
| 185.2; ξ: 524 | 185.19; 523.8 | | velocity 5.2; 15 | 5.18; 14.65 needed |
| 163.5 S₀r₀; 170 | 163.47 | | t_r = 1.0 S₀r₀ at S₀/50 | 1.001 |
| 8 and 0.10 (S₀^{−1/10}r₀) | 6.97 and 0.0998 | | 50 (S₀^{−1/5}r₀) | 44.4 |
| 4·10⁵ ln S₀ r₀ | 3.66·10⁵ | | 6 r₀ (isotropic, Page time) | 6.4 |
| 7·10³ r₀ | 7.4·10³ | | 10⁴ ln S₀ r₀ | 7860 |
| 6 S₀^{−4/5}; 1.4 S₀^{−9/10}; 3 S₀^{−3/10} | 5.33; 1.33; 2.66 | | 26 ln S₀/√S₀; S₀^{−2/5} | 25.1; 0.67 |
| 24 quanta; 1.5/S₀ | 23.9; 1.49 | | 0.17 S₀; 0.0023 √S₀ | 0.1689; 0.00225 |
| 5000 √(ln S₀)√S₀ | 4192 + 2/√ln S₀ | | 31 r₀ | 31.6 (31.04 with S₀/50) |
| 700 S₀^{9/10}; 1200 S₀^{9/10} ln S₀ | 680 + small; ≤ 1120 | | 1100 \|𝒜\|… | 1020 + small |
| 2·10⁻⁴ quanta with ω > 2/r_h | 1.4 to 1.5·10⁻⁴ (N ∝ 1/ω) | | fewer than S₀^{5/2} modes | 36 ln²S₀ S₀^{2+2ε} |
| 4\|X\|²/(3t_r), \|X\|²/(9t_r) | same | | 3 ln S₀ + 1; ln S₀ ≈ 470 | same; 470 |

No number is wrong.

## 5. Verdict

I went through the chain from S(R(u_P)) to S(R(u)) step by step and could not break it. Every entropy inequality is used in the right direction. The label after the slot costs nothing, because it acts on the commutant of N_ν. The label shows the hole as accurately as the text says, also for the states Ψ_x. Every wave of N(u) is counted: in a period, in G_s, or in Q. The remaining errors are o(S₀) with the limits taken in the right order. So (0.2), with κ = 0.04255, holds if the assumptions hold in the form of section 1. What is assumed there beyond the wording of the package is (5), (3a) and (3b) relative to the label that is read off after the slot. The text says this for (5), and it should say it for (3a) and (3b), too (O1). The second route, with the labels of the package, is logically right as well, if assumptions 3 and 5 are taken literally relative to that label. For a real hole this cannot be exactly true, as the text itself says.

**Nothing in sections 1, 9, 10 and 11 has to be repaired before (0.2) may be recorded as proved from the assumptions in the form of section 1; the record should name (3a), (3b) and (5) for the label after the slot as the form of assumptions 3 and 5, and O1 to O10 are corrections of the text that do not change the claim.**

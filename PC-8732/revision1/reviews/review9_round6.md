FINAL

# Review 9, round 6: attempt to refute `revision/step4_stationarity.md`

**Read:** the brief; `prior/package/proof.md`, complete (765 lines, more than the named parts); `revision/step4_stationarity.md` and `revision/changes.md`, both complete; `README.md`; the scripts and outputs in `revision/checks`. Not read: log, plan, status, other reviews, other scratch folders.

**Result:** no FATAL objection, no GAP. Two MINOR objections (both about sentences that summarise the result), and some WORDING.

"The text" is `step4_stationarity.md`. "Own code" means scripts in `scratch/review9`, with an own solver for the barrier.

## 1. Objections

### 1. MINOR. "As in the package": the label and the slots are not those of the package, and "negligible δ₅" holds only for the literal reading of R7

- **Place.** README, "Assumptions"; `changes.md`, first paragraph and "What does not change"; in the text section 0 ("Status"), section 1 ("Comparison with R7") and section 10 ("The labels of the package").
- **Statement.** "If the packets are placed relative to the hole as the earlier radiation shows it, as in the package, (5) follows from R7 and causality as they are worded." "For packets that are placed as in the package (5) follows from the two as they are worded." In the text: "with a negligible δ₅".
- **Why it fails as written.**
  - The package places the packets relative to the *place* of the hole, in slots of the length r_h ln^k S₀ or, for example, S₀^{1/4}r_h. The slots of the text are S₀^{3/5}r₀ long or longer. With the place alone the hole moves in such a slot by 0.6 to 1.2 S₀^{1/10}r₀ at the Page time and by 5 to 10 S₀^{1/10}r₀ at S_BH = S₀/50 (rms, one axis, own numbers). Then (1.2) fails. Section 10 uses place *and velocity*, and says so in brackets. The README and `changes.md` do not.
  - Also with place and velocity the hole leaves the line by its recoil in the slot, by up to 0.10 S₀^{−1/10}r₀ (rms, one axis) at the Page time and 7.0 S₀^{−1/10}r₀ at S₀/50. Section 1 says itself: "No label can turn it into a number for a whole slot". So δ₅ is negligible (smaller than every power of 1/S₀) only if R7 is taken literally for the whole slot. If the commutators are numbers only up to this recoil, the estimate of section 1 applies here, too: δ₅ ~ S₀^{−1/10} up to logarithms.
- **What holds.** R7 names no length of a slot for its statement on the commutators, and it says "are numbers". Read literally, for packets placed relative to the line, it gives (5) with Ψ° = Ψ_x. I checked this step and (10.3), and they are right. (0.2) needs only δ₅ → 0.
- **Effect on the claim.** None on (0.1) and (0.2). The side claim "follows from R7 as worded" is correct in the literal reading.
- **What settles it.** Write "place and velocity" in the README and in `changes.md`. Add one sentence in section 10: "R7 is taken here literally for a slot of the length S₀^{3/5}r₀ and for packets relative to this line; if its commutators are numbers only up to the recoil in the slot, δ₅ is not negligible but still goes to zero, as estimated in section 1."

### 2. MINOR. Three kinds of summary sentences say more about assumption 5 than the text proves

- **(a) The second moments are missing.**
  - *Place.* `changes.md`, first paragraph and items 5, 15, 21, 24; README, "Assumptions".
  - *Statement* (in these or similar words). "It is enough that the radiation has, up to an error o(1), the state that it would have for commutators that are exactly numbers."
  - *Why.* (5) has two parts. (5b), the closeness of the second moments, does not follow from (5a): a state that holds 1/δ₅² quanta with the probability δ₅ is δ₅-close in trace distance, but its second moment is 1/δ₅. The proof uses (5b) in N° ≤ N_{x,p,s} + δ₅𝖬 (section 7) and for N̄_p in (3.2).
- **(b) Small operators.**
  - *Place.* `changes.md`, item 9 and the entries for l. 24 of the package's README.md and l. 98 of issue.md.
  - *Statement.* Errors that are o(1) are enough, "also small operators in the place of numbers".
  - *Why.* The text does not show that commutators of the form "number + small operator" imply (5). It *assumes* (5), and calls the size of δ₅ "an estimate, which the proof does not use". The package was more careful here (the bracket at the end of "The largest value": "one would have to assume …").
- **(c) "As R7 says".**
  - *Place.* The text, section 11, "Accuracy of assumption 5".
  - *Statement.* "it is enough that both are o(1), as R7 says".
  - *Why.* R7 says this of ε₅ only. It says nothing about δ₅.
- **Effect on the claim.** None. The Proposition, the Consequence and section 1 state the condition correctly.
- **What settles it.** (a) "the state, and the second moments,". (b) "also commutators that are not exactly numbers, if the radiation has up to o(1) the state and the second moments that belong to numbers". (c) Refer "as R7 says" to ε₅ alone.

### 3. WORDING. Section 10, "The labels of the package"

"The P_x commute … up to negligible numbers with the a_j". [P_x, a_j] is an operator, so this should be "negligible operators". The conclusion a_jΨ_x = 0 up to a negligible error is right: the tails are smaller than every power of 1/S₀ at the distance λ/2, and P_x depends on at most a power of S₀ many modes.

### 4. WORDING. `changes.md`, items 19 and 24

"place and velocity from the earlier radiation … as in the first version". The first version reads off "the mass and the position", not the velocity. Write "as the first version did with the place".

### 5. WORDING. Symbols with two meanings

- In section 9, P is the projection in Lemma D and in the paragraph after it, and the period in D_un and E_un of the same section.
- R(u_ν) for ν = n_s is not R(u), although u_{n_s} = u. This is explained in sections 1 and 10, but (10.5) has both in one line. A different letter for "what is left when N_ν has gone out" would remove the trap.

### 6. WORDING, optional

- **Limits of N(u).** Section 10 fixes the lower limit S₀^{−1/2}/r₀. A1 allows every fixed b in S₀^{−b}T_H. One sentence would do: another b changes S(N(u)) only by the entropy of the fewer than S₀^{1/4} quanta of (3d), which is o(S₀).
- **"The function spaces … are enlarged by the functions of N_ν"** (section 10). The two sets of functions are almost linearly dependent, and a small normalised difference need not be close to a function of positive frequency. The choice made before (10.5) (a smaller δ for N_ν, and projections) avoids this and can be used here, too. No effect.
- **`changes.md`, item 4** keeps "falls per packet at most by S(fX) − S(X)", while the new proof works with whole periods. This is equivalent by the chain rule.

## 2. Attacks that failed (the step held)

**Sections 1 to 4**
- (2.2) to (2.7), folding, Π_s: re-derived, including the count of periods.
- (3.1): telescopes for every s, also with the waves that straddle a cut left in R.
- (3.2): compared with Meta-Lemma 17 in the source; constants 8δ₅, 2N̄_p/δ₅, 4g(δ₅) and the trivial case δ₅ > ½ are right.
- (3.3): strong subadditivity in the right direction; the c of all indices 1…m′ commute with everything up to the end of the period.
- (4.1) to (4.6): commutators, rows that are not near, all five errors re-derived. Own test with the real barrier (photons, ℓ = 1) and random errors ε₅ = 0, 10⁻³, 3·10⁻²: largest eigenvalue of C 1.012, 1.012, 1.083 against the bounds 1.178, 1.382, 7.28; a_α 7.5·10⁻⁴, 2.7·10⁻³, 0.047 against 5.9·10⁻³, 0.023, 5.9.
- B depends on x, s and p: handled correctly, because only ‖B − B^lin‖ and θ_d enter the averages.

**Sections 5 to 8**
- Lemma A: all three parts re-derived.
- Lemma B: the integral over s and p is over all translations, 𝐆_x is positive, the inequality has the right direction, the matrix inequality needs only the diagonal.
- Core of the argument, attacked directly in the solvable limit: Tr g(N) − Tr g(rNr*) for given diagonal of N never exceeded the stationary value in 20 000 random cases and 25 numerical maximisations.
- (7.1) to (7.4): re-derived, including the joint concavity in (δ₅, N̄_p).
- Lemma C: re-derived; own test with 60 random symbols, a third of them with jumps, and 225 pairs (b, ε) each; smallest relative slack 0.16.
- (8.3), (8.4): band edges, double counting and signs are right.

**Section 9**
- (9.1) to (9.5) and Lemma D re-derived, including the reference state N_H + S₀^{−3}, the space 𝒬, tilted cuts, and the logarithmic term.
- Own test of (9.3) with (9.4), without the end terms, for two channels and seven kinds of emission (stationary, modulated with T, T/2 and 3T, a burst, random with rank 1, 4, 40): the left side is 0.02 to 0.88 of the right side. Lemma D with the lattice packets: at most 0.82 of the bound.

**Section 10**
- (10.1), and (10.2): K_x commutes with N_ν, and concavity acts in the right direction.
- (10.3): R′ ⊂ R(u_ν), cost ln K for each slot.
- Labels left out, (10.4), (10.5) (Araki–Lieb direction), (10.6), first and last cut, short times: re-derived.
- What is under way at a cut (4·10⁵ ln S₀ r₀, 6 r₀, 6 S₀^{−4/5}r₀, 1.4 S₀^{−9/10}, 7·10³ r₀): recomputed, agrees.
- I tried to replace the first label by commuting, coarse-grained positions from the recoil. This fails, as the text says: the positions at the Page time and at S₀/50 have a commutator of about 165 i r₀².
- Exceptional labels (more energy under way than on average) add only vanishing averages to ε₃ and δ₅, and (3.2) is trivial for δ₅ > ½.

**Section 11**
- (11.1), (11.2), the order of the limits (S₀ → ∞, then 𝒜 and the band, then η and q), later times (0.602 > 0.5975) and (11.3) (0.442 δS₀ ≤ 0.45 δS₀): hold.
- (3a) to (3d) against assumption 3: not stronger. The quanta at the ends of a slot are counted correctly in ε₃. The number "2·10⁻⁴ quanta with ω > 2/r_h" is 1.5 to 1.7·10⁻⁴ in an own model, independent of the length of the slot.

**Numbers (own code)**

| quantity | own value | text |
|---|---|---|
| κ; photons alone; gravitons alone | 0.042545; 0.04411; 0.02879 | 0.04255; 0.0441; 0.0288 |
| σ | 1.88371·10⁻³ | 1.884·10⁻³ |
| 1 + κ without c at Γ < 10⁻⁶, 10⁻⁵, 10⁻⁴ | 1.04275, 1.04381, 1.04951 | 1.0427, 1.0438, 1.0495 |
| κ_par, four rows | 0.0594, 0.0161, 0.00469, 0.00038 | 0.059, 0.016, 0.0047, 0.0004 |
| κ_per, q = 10⁻⁴, section 11 | 717, 13, 0.096, 0.0105, 0.0018 | 720, 13, 0.096, 0.010, 0.0017 |
| κ_per, q = 10⁻⁶, section 11 | 3.1·10⁴, 1430, 8.8, 0.018, 0.0045 (†) | 3·10⁴, 1400, 8.8, 0.016, 0.0031 |
| κ_per, q = 10⁻⁸, section 11 | 8.4·10⁵, 6.0·10⁴, 2590, 5.1, 0.055 (†) | 8·10⁵, 6·10⁴, 2600, 5.0, 0.0074 |
| κ_per, q = 10⁻⁸, best | 3.1, 0.28, 0.037, 0.0055, 0.0008 | 2.9, 0.28, 0.036, 0.0045, 0.0006 |
| rms recoil at the end; ξ; velocity | 185.19; 523.8; 5.18 | 185.2; 524; 5.2 |
| time after the Page time; quanta in all | 163.47 S₀r₀; 0.1689 S₀ | 163.5; 0.17 |

The columns of the κ_per rows are P = 10⁵ to 10⁹. In the rows "section 11" the cost of κ₁ is counted for each channel, as (8.4) allows; in the row "best" the largest κ₁ is charged to all channels, as in (11.1).

(†) The last entry is limited by the noise of my interpolation (about 10⁻¹⁰ in the Fourier tails). With a_α and H_b set to zero I get 0.0017, 0.0031 and 0.0073 at P = 10⁹ for the three values of q, which are the values of the text. The rows "best" for q = 10⁻⁴ and 10⁻⁶ agree, too, up to my coarser grid.

**Scripts of the author.** All nine runs repeated in a private copy (at most 6 processes): the outputs are identical to the stored ones, apart from one line with the running time in each of the two runs of `check_toy.py` with ℓ = 1.

**Sources.** Opened on arXiv, and they say what they are cited for: [Wi] 1507.07775 (Meta-Lemma 17), [HP] math/0204049 (Theorem 2.1), [Ru] quant-ph/0205064 (eq. (3), Theorem 6; finite matrices, as the text says), [KGE] 1505.05586 (eq. (1) and the text after it), [WGC] quant-ph/0509154.

**`changes.md`.** All 43 "Old" quotes occur exactly once in the files of the package. I found no other place in the package that still mentions the gap.

## 3. What I did not check

- Whether the assumptions hold for a real hole. In particular ε₃ → 0 and δ₅ → 0 relative to the label are assumptions; the estimates of their size in section 1 were checked only for the orders of magnitude.
- Strong subadditivity and monotonicity of the relative entropy for infinite matrices: the text itself says that no source was checked for this. They are standard.
- The proof of Meta-Lemma 17 (only its statement was compared), and the paper of Eisert and Wolf that is quoted through [WGC].

## 4. Verdict

I could not refute the claim. The Proposition (0.1) and the Consequence (0.2) follow from assumptions 1, 2, 3 and 5 in the form of section 1 and from statements 2 and 3 of A2. The averaging over all offsets does what is claimed: only the diagonal second moments remain, and assumption 3 fixes them. (3a) to (3d) are not stronger than assumption 3. For the label that is read off from what is left, (5) is an assumption of its own, and the text says so. For the label from the earlier radiation it follows from R7 and causality, if R7 is read literally for the long slots and for a line given by place and velocity (objection 1). κ = 0.04255 is unchanged. All error terms are bounded and are together o(S₀) in the stated order of limits. The result is conditional and asymptotic, as the text says, and proves nothing about holes of real size.

Nothing is left in the proof that has to be repaired before the claim may be recorded as proved, in the conditional form of section 1; objections 1 and 2 should be corrected in the README and in `changes.md` before these sentences are copied into the package.

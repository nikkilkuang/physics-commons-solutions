# FINAL - Review 11, round 7: referee report on `revision/step4_stationarity.md`

**Result.** No FATAL, no GAP. Two MINOR (M1, M2) and two WORDING (W1, W2) objections. The claim stands. In the version of 09:37:56 all four are settled, and one new WORDING point is left (W3, section 4).

**Basis.** I worked from the files named in the brief: `prior/package/proof.md` (the listed parts), `revision/step4_stationarity.md` (complete, sections 1 to 11 twice), `revision/changes.md` (complete), `README.md`, and the scripts in `revision/checks`. I did not read `log.md`, `plan.md`, `status.json`, anything else in `reviews/`, or other scratch folders. My own scripts are in `scratch/review11`. Sources that I opened (TeX from arXiv): 1507.07775, math/0204049, quant-ph/0205064, 1505.05586, quant-ph/0509154. The report is on the version of 08:35:12 (`step4_stationarity.md` with 565 lines and 92183 bytes); all line numbers in sections 1 and 2 refer to it. The files were changed at 09:37:56, after I had finished the first version of this report. Section 4 is on these changes.

## 1. Objections

### M1 (MINOR). "The earlier radiation does not show the place of the hole accurately enough" is wrong

*Places and statements.*
- Section 1, "Comparison with R7" (l. 88): "But the earlier radiation does not show the place of the hole accurately enough: at the Page time or at the end its spread is at least 31 r₀ (section 10)."
- Section 10, end of "The labels of the package" (l. 385): "for a real hole the place that the earlier radiation shows is not accurate enough: assumptions 3 and 5 cannot be exactly true relative to it."
- `changes.md`, new text of items 19 and 24 (l. 121, 139): "But the earlier radiation shows the place only up to the quantum spread of the initial hole." This sentence is meant to go into the package.

*Why it fails.* The 31 r₀ are right for a reading by the **recoil**, −∫𝐏_rad dt/M. Section 10 ("Why x is not read off from the earlier radiation") shows only this. But every quantum also leaves **from the place of the hole**: its wave is a wave with a small ℓ that is centred there, that is exp(−iω𝐧·X̂(t_j)) times the wave of a hole at the origin (the operator U of A2). The centres of these waves are observables of the radiation. They lie in 𝓝′. For different quanta they commute with each other, and they commute with all that is left, although the X̂(t_j) at different times do not commute.

*Calculation.*
- One quantum of frequency ω, spin s and angular momentum ℓ, with unknown time of emission and with all m and both helicities equally likely, has the quantum Fisher information (4ω²/3)[1 − s²/(ℓ(ℓ+1))] about one component of the place, as long as the waves with ℓ ± 1 are nearly empty (`place3.py` uses the general formula). A measurement on this quantum alone reaches it. With Hawking's numbers of quanta (own greybody factors, `place3.py`) one quantum shows one component with an rms error of 2.6 r_h.
- Together with the random walk of the velocity this gives the place with an error of 18 to 28 S₀^{−1/4}r₀ at the Page time and 8 to 12 S₀^{−1/4}r₀ at S_BH = S₀/50. (The smaller number is the limit, for the larger one every quantum is used for one axis only.) This accuracy is reached after about 50 √S₀ r₀.
- Direct simulation with the exact quantum distribution of the outcomes (`place4.py`, S₀ = 10¹², photons with ℓ = 1, 10⁶ quanta, three runs): rms error 0.021, 0.026 and 0.027 r_h. The formula gives 0.024 r_h.
- Explicit covariance matrix of the hole and 1500 quanta (`place2.py`): if the centres are given, the later place has the spread 0.108 r₀ for initial spreads of 0.5, 5 and 200 r₀. The reading by recoil has the errors 0.54, 5 and 200 r₀. The largest commutator is 3·10⁻¹⁷.
- During a slot the error of the velocity adds at most 14 S₀^{−3/20}r₀, and the recoil of the quanta that have not yet crossed the cut at most 280 (ln S₀)^{1/4}S₀^{−3/20}r₀. All this goes to zero faster than the recoil during the slot, 8 S₀^{−1/10}r₀, which the text accepts.

The text also contradicts itself here. A few sentences earlier it says that the hole "leaves the line that the earlier radiation shows (place and velocity) only by about S₀^{−1/10}r₀". For the reading by recoil this is false (at least 31 r₀), for the reading by the centres it is true.

*Effect on the claim.* None. (10.3) holds for every P_x in 𝓝′, and (0.1) and (0.2) do not use the sentence. The error works against the text: with P_x that read the centres, the label of the package is accurate enough for a real hole and commutes with the a_j up to negligible operators, and (3a), (3b) and (5) are then R7 and causality with δ₅ → 0. (0.2) would then need no assumption about labels that are read off after the slot.

*What settles it.* Write "the recoil of the earlier radiation" in these places and drop the conclusion. Or, better, add the reading by the centres of the waves and use it in (10.3). (The sentences "this is more accurate than what the earlier radiation shows" in `changes.md`, l. 7, and "(This place is less accurate.)" in the README stay true for place and velocity together, but only as S₀^{−1/5} against S₀^{−3/20}. This does not matter, because the recoil in the slot is larger than both.)

### M2 (MINOR). The probability of 𝒳 is argued for the hole, but 𝒳 is defined by what is left

*Place and statement.* Section 10, "Labels that are left out" (l. 387): "The hole begins at rest at the origin …, and its later displacement is a random walk … So, as in the proof of Theorem 2, the set 𝒳 has at most the probability S₀^{−3}."

*What fails.* 𝒳 is defined by y₀, y and 𝐯. They are read off from what is left, that is the hole *and* the quanta under way. For y₀ the text itself says that the two places differ on average by up to 4·10⁵ ln S₀ r₀, and for the exceptions it has only Markov's inequality. That gives P(|𝐗₀ − hole| > ξ/10) ≤ about 10⁴ (ln S₀/S₀)^{1/2}. This is far from S₀^{−3}, and a probability of the order S₀^{−1/2} would not be enough for the bound S₀^{−9/20} per slot.

*Repair (I see it; two sentences, from A2 alone).* If the hole is within ξ of the origin, all quanta that are under way at the cut u_ν cross the cut u_ν + 2ξ. So their energy is at most the difference of the masses that are left after these two cuts. By statement 2 of A2 this is O((ln S₀)^{1/2}) Planck masses, with exceptions below any fixed power of 1/S₀. These quanta are less than 2ξ away from the hole, so |𝐗₀ − hole| = O(ln S₀) r₀, much less than ξ, up to a probability below S₀^{−4}. (𝐯 needs nothing: the momentum of what is left is minus that of the radiation, to which statement 3 refers.) With this the exceptional labels of step 2 (now 4·10⁵ ln S₀ S₀^{−1/5}) also have a probability below S₀^{−4}. They can be put into 𝒳, and nothing has to be counted to δ₅ and ε₃ for them.

*Why MINOR and not GAP.* The bound is true under A2 as the package uses it. In the proof of Theorem 2, which the text cites, X is the position on 𝓗_rest, that is of what is left. Only the words of the text do not cover the quantity for which they are used.

### W1 (WORDING). "R7 is taken literally here …: the commutators are numbers. Then the hole itself is the ideal hole"

*Place.* Section 10, "The labels of the package", second item (l. 383).

*What fails.* As an identity between operators this cannot hold for two labels x and x′ whose places are far apart. A wave with a small ℓ around x′ is, seen from x, a wave with large ℓ, which passes unchanged. So R7 for x gives |[f, a*]| → 1 for it, and R7 for x′ demands |[f, a*]|² = 1 − Γ. Section 1 says itself that the commutators depend on the position and that this is an operator.

*What settles it.* One sentence: R7 is meant here for the states with the given x; on them f_i and a_j act like those of an ideal hole, that is (5) with a negligible δ₅. The package uses R7 in the same way ("From now on x is given").

### W2 (WORDING). (3d): "(Both follow if assumption 3 holds in the short slots of the package.)"

*What fails.* (3d) contains the clause "also if this time is chosen according to the rough position of the hole (y₀ in section 10)". This does not follow from mean numbers in short slots. It needs them for given y₀, not only on average over y₀. The clause is needed in step 2: if the emission were correlated with y₀, the quanta under way could shift the velocity of the label by up to 2ξ/(3t_r), about 700 (ln S₀)^{1/2}S₀^{1/10}r₀ during a slot. It is assumed openly in (3d), so the proof has no hole.

*What settles it.* Say in the bracket that the clause is an additional assumption. Or remove the clause: read x off at the time u_ν + |y₀| + τ′ with a random delay τ′, uniform between 0 and √S₀ r₀. On average over τ′ the energy under way is then at most the fraction 4S₀^{−3/10} of the energy that goes out in a fixed interval shorter than about 2ξ, whatever the correlation with y₀ is. This shifts the place during a slot by at most about 3·10³ (ln S₀)^{1/2}S₀^{−1/5}r₀, which goes to zero.

## 2. Steps that I tried to break and that held

*Section 1.*
- (1.1) and (3) as mean values over translates; the numbers in (3c) and (3d): recomputed with own greybody factors (σ = 1.8837·10⁻³, 0.169 S₀ quanta, 0.00225 √S₀, 24 soft quanta). Held.
- "The probability of these cases goes to zero, and they are counted to δ₅" (section 10): I tried to break it, because (5b) bounds numbers of quanta and not probabilities. Held: for every Ψ_x there is an ideal hole with B = B^lin and a Gaussian Ψ° with exactly the second moments of Ψ_x (f = Ba + (1−BB*)^{1/2}b, a in the vacuum; 1 − BB* is invertible, checked in `ideal.py`). So (5b) can be exact and δ₅ ≤ 1 for every x, and exceptional labels cost at most their probability. (One sentence with this reason would help the reader.)
- "(3a) is needed only for … packets ψ that are at most about 2P long": tried with δ_k³, which contains packets at all distances. Held, because the bound |δ_k³| ≤ ‖y‖₁τ_r|φ| at every frequency comes before (3a).

*Section 2.* (2.2) to (2.5) and (2.7) recomputed by hand. Held.

*Section 3.* (3.1): order of the systems, independence of s; (3.2): constants recomputed from Meta-Lemma 17 with ε = δ₅, ε′ = 2δ₅; (3.3): direction, also with the added vacuum oscillators. Held.

*Section 4.* Commutators of d_j, e_k, c_k for arbitrary B; (4.5); (4.6) with the five errors and their index ranges: by hand and with own code with random errors in B (largest eigenvalue of C: 1.0044 ≤ 1.137, 1.0043 ≤ 1.157, 1.54 ≤ 50.6). Held.

*Section 5.* Lemma A (i) to (iii) by hand (Schur complement, homogeneity, 𝒮(0) = 0, also for weights with a sum below 1). Held.

*Section 6.* Lemma B: t_{p,s} covers the interval once; positivity for every t makes the extension to all times an upper bound; (3a) as a matrix inequality; the direction is right because 𝒮 increases with N. The single inequality behind it, for the entropies at one frequency against a non-stationary state, was tested in 4000 random cases (`core.py`): never violated. Held.

*Section 7.* (7.1) to (7.4) with all constants, and the dependence of B on x, p, s in δ_k⁴ and δ_k⁵; numbers: a_α = 3.8·10⁻⁶ ≤ 2.7·10⁻⁵ and 4.9·10⁻⁶ ≤ 3.4·10⁻⁵. Held.

*Section 8.* (8.2), Bessel's inequality, the count of the pairs in H_b, the lower bound for the c alone, (8.3) with the folding at the edges, (8.4); numbers: 𝒮(N^ref) = 0.40579 between m′s_∞ = 0.40498 and the bound 0.729. Held.

*Section 9.* (9.1) to (9.5) and Lemma D by hand: the weight ω/ω′, the logarithm, the tilted cuts, the reference N_H + S₀^{−3}, the count of the packets at the ends, the interval L + 5λ. Held.

*Section 10.*
- (10.1); (10.2): the direction of the concavity, ∫K_x*K_x = 1, K_x commutes with N_ν, the state for given x is pure. Held.
- (10.3): R′ is a part of R(u_ν), 𝓝′ commutes with 𝓕_ν, the direction of both inequalities, ln K once per slot. Held.
- Frame x, line of the hole, quanta under way (the two factors −⅓), and all sizes: recomputed (`sec10.py`): recoil 6.97 (text: 8) and 0.100 (0.10); 44.4 and the sum 47.1 (50); 5.33 (6); 1.33 (1.4); 2.66 (3); 51 (60); 185.2; 523.8 (524); 5.18 (5.2); 14.65 (15); 0.666 (0.67); 25.1 (26); 3.66·10⁵ (4·10⁵); 7860 (10⁴); 31.0 (31, for the recoil). Held.
- (10.5), (10.6), the first and the last cut, short times: by hand; 163.5 (170), 680 (700), 1120 (1200). Held.

*Section 11.* (11.1), (11.2) (below 0.01 S₀ for ln S₀ above 470), the order of the limits, uniformity in u and in the slots, later times (0.602 > 0.5975), (11.3) and 0.45 δS₀. No interchange of limits is hidden. Held.

*Section 12.* κ = 0.04255 and σ; the four values of κ_par (0.05937, 0.01614, 0.00469, 0.00038); 1.0427, 1.0438 and 1.0495; all 30 values of κ_per ("best" and "section 11", three lines). All agree, with own code and own greybody factors. (Third line, "section 11", P = 10⁵: 9.8·10⁵ with one κ₁ for all channels as in (11.1), 8.4·10⁵ with one for every channel as in the text. The first version of this report said that some "best" values of mine were lower than those of the text. That was an error in my script, not in the text.)

*Sources.* [Wi] Meta-Lemma 17, [HP] Theorem 2.1, [Ru] eq. (3) and Theorem 6, [KGE] eq. (1) and the text after it, and [WGC] say what they are cited for.

*Author's scripts.* All ten outputs reproduced from a copy with 2 processes, with the stored tables: identical apart from times, all "ALL CHECKS PASSED". I did not run `run.sh clean`; the barrier was checked with my own solver instead.

*`changes.md` and README.* All 43 "Old" quotes are word for word in `proof.md`, each exactly once. The places of the package that mention the gap are covered. Apart from the sentence in M1, both files claim no more than the text proves, and both say that (3a), (3b) and (5) are assumed for the labels that are read off after the slot.

## 3. Verdict

The claim holds. From assumptions 1, 2, 3 and 5 and statements 2 and 3 of A2, in the form of section 1, the text proves (0.1) for one slot and (0.2) with the unchanged constant κ = 0.04255. All error terms are bounded, and together they are o(S₀) if first S₀ → ∞ and then the parameters go to their limits; (11.3) holds, too. The repair is the right one: the fall of the entropy in a slot does not depend on the offset, the lattice sum and the average over the offsets are together an integral over all translations, only the diagonal of the second moments remains, and concavity and monotonicity of 𝒮 give the direction that is needed. For labels as in the package the form of the assumptions is R7 with causality, applied during a whole slot, if R7 is read for the given x (W1). For the labels that the text prefers, (3a), (3b) and (5) are assumed in this form, and the text, `changes.md` and the README say so. The result is conditional on these physical assumptions and asymptotic; it says nothing about holes of finite size, and it does not claim to.

Nothing is left that has to be repaired before the claim may be recorded as proved; M1 should be corrected before the text goes into the package, because items 19 and 24 of `changes.md` would put a false sentence there, and M2 deserves its two sentences. (Both are done in the version of 09:37:56, see section 4.)

## 4. Addendum: the changes of 09:37:56

`step4_stationarity.md` and `changes.md` were changed at 09:37:56 and the README at 09:39:00. I compared the first two word for word with the version that I had reviewed (rebuilt from what I had read; it has the same number of bytes). Changed are l. 60, 64, 84, 88, 351 to 357, 377, 379, 381, 387, 389, 391 and two rows of the table of assumptions (l. 474, 477), and in `changes.md` l. 7, 88, 121 and 139. (These are line numbers of the new version, as in the rest of this section.) Everything else, also sections 2 to 9 and 11 up to these two rows, is unchanged. I checked the changed passages as a referee. I did not review the whole text a second time.

*The four objections are settled there.*
- M1: the text now says that the centres of the waves show the place, with the numbers from above, marked as an estimate that the proof does not use. The false sentence is gone from both files.
- M2: 𝒳 is now argued for what is left. The energy under way comes from A2 for short times instead of a mean value and Markov's inequality.
- W1: R7 is stated on the smallest space that contains Ψ_x and that 𝓝′, the f_i, the a_j and their adjoints map into itself. 𝓝′ is the algebra of all operators on a Fock space 𝓗₀, and the f_i and a_j commute with it. So this space is a product 𝓗₀ ⊗ 𝓡°, as (5) needs.
- W2: the clause is gone from (3d). A bound that holds for all time intervals together replaces it, so it also holds for a time that depends on y₀.

*What I tried to break in the new passages, and what held.*
- "less than twice the mean energy …, at most e^{−t/(10⁴ r_h)}": own Chernoff bound with thermal statistics and own greybody factors: e^{−t/(9250 r_h)}. Held.
- "for all such times together": a grid of a power of S₀ intervals is enough, because every interval lies in a slightly longer one of the grid, and the exponent stays positive for a factor slightly below 2. Held.
- 8|X|²/(3t_r) and 4|X|/(3t_r); 7.3·10⁵ ln S₀ r₀ (text: 8·10⁵); 10.7 (11), 2.7 (3), 5.9 (6). Held.
- The shifts of y₀, y and 𝐯 in "Labels that are left out", and P(|X| > ξ) ≈ S₀^{−4}: recomputed; they hold for large S₀ (ln S₀ above about 190 in step 2, above about 130 for 𝐯). Held.
- δ₅ ≤ 1 for a single x (l. 84): this is the construction that I checked in `ideal.py`. Held.
- The quotation from A2 in l. 353 is word for word in `proof.md`, and A2 names there also cuts that follow the hole. So the use for short times is inside A2, which Theorem 9 assumes, although it is more than the three statements that the package lists as used. The text says so.

The two scripts that were changed with the text (`check_constants.py`, `check_inequalities.py`) give the stored output when I run them from a copy, and their new numbers are equal to mine (1.08·10⁻⁴/r_h, 2.58 r_h, 8 to 28 S₀^{−1/4}r₀, 276).

*One new objection, W3 (WORDING).* The Proposition (l. 18) says that statements 2 and 3 of A2 hold "in the form of section 1". The use of A2 for the energy in short times stands only in section 10 (l. 353) and in the table (l. 477), not in section 1. One clause in section 1 settles it.

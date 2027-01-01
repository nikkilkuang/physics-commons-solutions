> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 2 ([label removed]): referee report on solution.md, Sections 1-5

Written 2026-12-31, 14:12-14:42 UTC, by a fresh-context referee (subagent, no part in the work).

**Reviewed.** `solution/solution.md` (307 lines, md5 094370c0…, file time 13:38), Secs. 1-5 only, and the six scripts it cites for them
(md5: check_kerr_ads_ring_potential f48a5b47, check_thin_ring 23926a88, check_thin_bounds 08b0924e, check_folds 526db4fb, scan_thin_saturn cbc8f3f6, gg_entropy 4286016e).
Review 1 was read only after my own opinion was formed. Own scripts: `reviews/review2_scripts/` (t1…t14; own Kerr-AdS5 module, own S*_K, own ring-in-Kerr-AdS5 code; `gg_entropy.py` is not imported).
"l. n" = line n of solution.md.

## 0. Verdict in short

**No fatal error.** Every inequality and every number of Secs. 3-5 that I recomputed came out as stated. What must change are (i) the claim about *actual* thin Saturns at ε ≤ 0.1,
(ii) evidence that is quoted from a section that does not exist yet, (iii) one definition and one citation in Sec. 2, (iv) a missing hypothesis in 4.2, (v) one numerical step inside a [P] proof.

| Statement | Verdict |
|---|---|
| Lemma 1, Lemma 2 | Correct, *conditional on (G1)-(G4) and on the first law for several components*. The definition of "regular" is wrong for Saturns and for J₂=0 families (F3). |
| Turning-point paragraph | Correctly labelled [A], but one sentence misstates Gao-Wald; a better argument exists (F4). |
| Prop. 3 | Correct (confirmed without using the phases). One step of the [P] proof is numerical; a two-line proof replaces it (F6). |
| (3.1)-(3.3), Lemma 4 | Correct. (3.4) correct up to a sign condition; its use in 4.2 omits a hypothesis (F5). |
| 4.1 incl. "Finite thickness", "Strings of any shape" | Correct at leading order [M]. |
| Prop. 4, (4.2), table | Correct. |
| "ε ≤ 0.1 for actual rings" | True as far as I can test it, but *not supported by the text as written* and not labelled (F2). |
| Prop. 5, off-plane [N] | Correct. |
| "Local maxima" | Correct, and weaker than what the argument gives (F7). |
| Prop. 6 | Correct for r₀→0 at fixed hole and radius. |
| Scan table | Reproduced. The claim for actual Saturns at ε ≤ 0.1 does **not** follow (F1). |

## 1. Findings that must be fixed

### F1 - must fix (most serious) - thin Saturns, ε ≤ 0.1: the claim includes the corner that the text itself declares uncontrolled
*Where:* l. 286-289. The text says that at a → −1, x → ∞ "the test-ring approximation says nothing about the hole's response", and in the next sentence claims the inequality for thin Saturns at ε ≤ 0.1
"where the gain 2.75 S_r would have to be compensated by corrections". But 2.75 is attained exactly in that corner.

*Numbers (t11, t13).* At my minimum for ε=0.1 (gain 2.751): M_r/E_c = 6·10¹⁷, S_c/S_r = 7·10⁻⁸. I confirm the closed form: with λ=2m/(x(1+a)²) fixed, |K|²=(1−2λ)/3 and
gain+1 = [9s/8+3/(8s)]/(2√3 r₀), s=√(1−2λ), minimum 3/(8r₀) at λ=1/3 (agreement to 4 digits for six values of λ). So |K|² drops from 1/3 to 1/9 because of the hole: this very light hole acts on the ring at *order one*.
By reciprocity the response of the hole cannot be assumed small, and no small parameter in the text bounds it. If I require M_r ≤ E_c the smallest gain I find is 7.9 (own search, not a proof),
but that restriction is not a control either: the second-order response of the hole has to be compared with M_r−Ω_{c,1}J_r, which is ≪ M_r for R ≫ 1.
There is also no measured size of corrections for Saturns anywhere in the text ("As for rings" has no counterpart of 4.3).

*Fix.* Keep two statements: Prop. 6 [M] (r₀→0 at fixed hole and radius), and "the test-ring *formulas* satisfy S_c+S_r < S*_K for ε ≤ 0.3" [N]. Drop the claim about actual Saturns at finite ε, or restrict it and
support it, e.g. with the exact flat black Saturn (R→0) and with numerical Saturns that include the back-reaction. Put the derivation of 3/(8r₀)−1 into the text.

### F2 - must fix - evidence is taken from Sec. 6, which is a placeholder; the ε ≤ 0.1 claim for rings has no label
*Where:* l. 232 "the uniformity in R is confirmed by the numerical solutions of Sec. 6"; l. 237 "(iii) Own solutions at larger R: Sec. 6"; l. 191-192; also l. 214.
As it stands, the written evidence for actual rings is: the exact flat ring (R→0) and ten rings at R = 1.66-1.91 with ε = 0.12-0.21. Nothing is shown at ε ≤ 0.1 for R > 0, and nothing at all for R > 2. "Confirmed" is therefore not true of the text.
[M] is defined as "exact at leading order", so it does not cover a statement at finite ε.

*What I found when testing the claim* (t9; own first-law integration of the files L*, C* in `solution/data`, snapshot 14:29, points with xi2 < 10⁻²; I did not review the solver):

| 70 rings with ε ≤ 0.1, R = 0.20-3.88 | range |
|---|---|
| S/S_leading at the same (E,J) | 1.09-1.17 |
| (S/S_leading−1)/ε | 1.2-1.9, no growth with R (1.106 at ε=0.057, R=3.9) |
| S/S*_K | ≤ 0.293 (leading order: 0.257) |

As a check of these data, interpolation at E=10 gives the published M=10 entropies of 1412.5680 within 0.5-2.2 % at J = 7.61, 7.75, 7.91 (t14).
So the claim is very probably right, and the uniformity is supported up to R ≈ 3.9. Beyond that the converged data stop and only the scaling argument of 4.3 remains.
*Fix.* Put such a table into 4.3 and label the claim piecewise: [M] for ε→0; [N] for 0.2 ≤ R ≤ 3.9 at ε ≤ 0.1; [A] (scaling argument) for larger R. Replace "confirmed" by "supported for R ≤ 3.9".

### F3 - must fix - definition of "regular member"
*Where:* l. 87-88, used in l. 92-96, 115, 260. "Regular" is defined by rank 3 of the *total* charges (E,J₁,J₂).
(a) For a Saturn this always holds, because the hole alone gives rank 3. So a Saturn whose ring sits at its fold (l. 260) is "regular", yet Lemma 1(c) fails for its ring. The rescue clause l. 96 ("independent changes of (S_I,J_{I,i}) …, as in Sec. 5") is false exactly at those folds, and l. 260 uses the word in the opposite sense.
(b) A family with J₂=0 (the χ=0 rings as a two-parameter family, all fat rings of 1.5 and Sec. 6) has rank 2, so *no* member is regular and the lemma does not apply to it.
*Fix.* "A member is regular if all T_I>0 and the map from the family parameters to the component data (S_I,J_{I,1},J_{I,2})_I (without J_{I,2} for families with J₂=0) has full rank." The proofs then go through unchanged.
Say in the header and in l. 115 that [P] means *given (G1)-(G4) and the multi-component first law in AdS*, which are [A]; the "no local maximum" clauses of 4.1 and 5.1 inherit this.

### F4 - must fix - the turning-point paragraph misstates Gao-Wald
*Where:* l. 109-111: the area changes by (mΩ−ω)/T "(physical-process first law, Gao-Wald, gr-qc/0106071), whether or not the final state is stationary".
Only the abstract page was opened, and it does not say this. The standard derivation integrates the linearised Raychaudhuri equation with vanishing expansion at late times, i.e. it *assumes* that the horizon settles down. At a fold of an unstable ring that is the point in question.

*Better argument.* Theorem 1 of arXiv:1512.02644 (I read it; no assumption on the horizon topology is made in the statement) gives a perturbation with initial data of compact support near a point where K is spacelike, hence δM=δJ_i=δA=0, and with canonical energy 𝓔<0.
The identity 𝓔 = δ²M − Σ_AΩ_Aδ²J_A − (κ/8π)δ²A (Hollands-Wald, arXiv:1201.0463; I checked the abstract page only) then gives δ²A>0 at δ²M=δ²J_i=0: the area is not a local maximum at fixed charges among initial data.
This holds at folds too and needs neither a final state nor cosmic censorship. Open 1201.0463 before citing it and check the AdS version of the identity (it is stated for ADM charges); keep [A] until then. It covers a ring alone (one common K).

*Wording in the same paragraph.* "At a fold the family has no member with charges q_h−ε(1,sgnΩ e_i)" holds only if this direction points out of the image of the family; otherwise (c) applies. "Sits exactly at a fold" should be "at a fold or at the edge of the family" (thin rings have no fold).

### F5 - must fix (small) - missing hypothesis J₁ ≥ Ĵ(δ) in the statement on long rings
*Where:* l. 215 "For long rings of any thickness (3.4) gives … its input is Φ>0". (3.4) also needs J₁ ≥ Ĵ(δ), δ>0.
This is not automatic. For J₁<Ĵ(δ) one has S*_K<𝒮(δ) (t2: at δ=10, J₂=0 the ratio is 0.63 at J₁=0 and 0.96 at J₁=Ĵ/2), and long rings with the leading-order charges violate the condition for r₀ > 2/3.
For κ>2 the leading-order r₀ is < 0.144, and in all 214 rings of the data above J₁/Ĵ(δ) ≥ 2.9 and Φ>0, so the conclusion survives. *Fix:* state both inputs and drop "of any thickness".
In l. 156, "|Ω₂|=1 or J₂=0" must read "Ω₂ ≥ 1 or J₂=0" (for Ω₂=−1, J₂>0 the term (Ω₂−1)J₂ is negative).

### F6 - must fix (small) - Prop. 3 is labelled [P] but uses a numerical fact
*Where:* l. 132-133, "the heat capacity at fixed J is positive at T=0; checked on 2·10⁴ extremal holes in the review". Not needed:

> Let the hole be extremal with entropy S₀, |Ω₁|>1, and J'=J−ε sgnΩ₁ e₁. Then E(S₀,J') = E₀−ε|Ω₁|+O(ε²) < E₀−ε. Since E(S,J')→∞ for S→∞, there is a smallest S'>S₀ with E(S',J')=E₀−ε, and there ∂E/∂S ≥ 0, i.e. T ≥ 0. So a hole with larger entropy has the charges q_h−ε(1,sgnΩ₁e₁).

(t10: E(S₀,J')−(E₀−ε) = −(|Ω₁|−1)ε on 2·10⁴ extremal holes.) Also give the one-line reason for "∂ln S/∂ln r > 0": with A=(r²+a²)/Ξ_a and A²−(r²−1)A=r²(1+k²), k=2πJ₁/S, one finds
∂ln A/∂ln r|_k = 2(A+1)/(2A+1−r²) > 1, the same for b, and ln S = ln A+ln B−ln r+const, so ∂ln S/∂ln r > 1 (t1: minimum 1.0000 over 2·10⁶ holes).

### F7 - should fix (it strengthens the result) - "Only folds with T_r<T_c and |Ω_{c,i}| ≤ 1 rest on [A]" is too pessimistic
*Where:* l. 260-265. The exchange r₀→(1−e)r₀ at fixed x stays in the family for *both signs* of e. So ΔS/e = (M_r−Ω_{c,1}J_r)/T_c − 2S_r only has to be non-zero; T_r ≥ T_c is not needed.
The only exception is r₀ = r₀* := the thickness where the two terms are equal. At 625 folds around 670 random holes with |Ω_{c,i}| ≤ 1 (r₊ = 0.003-50, both signs of a) I find r₀*/min(1, distance) ≥ 0.58, although T_r<T_c does occur inside ε<0.3 at all of them (t10).
So no fold in the thin regime is exceptional [N], and [A] can be dropped for thin Saturns. For |Ω_{c,i}|>1 add "at leading order in r₀", because at the ring's fold the hole cannot be varied at exactly fixed (S_r,J_r).

### F8 - must fix - "in the review" is not a source
*Where:* l. 133, 236-237, 258, 286, 290, 295. The task asks for code that reproduces every number. The scripts of review 1 are described there as not permanent, and a reader of the submission will not have the review.
*Fix.* Move the computations into `solution/code`. Usable from my scripts: t3 (correction factors 1.235-1.338 at M=10; flat ring 1.140 and 1.299), t13 (3/(8r₀)−1), t12 (counterexample (11,5,5): S*=2.941, rank 4, and every hole with |J₂|=5 has δ ≥ 1.892 > 1).

### F9 - should fix - the [word removed] statement itself is never written down
There is no sentence of the form "S*_ring(q) ≤ …". It follows at once: S*_ring(q) = sup_g S_ring(q−g) ≤ c·sup_g S*_K(q−g) ≤ c·S*_K(q), with c = 0.257 for the leading-order charges at ε ≤ 0.1 (0.29 on the 70 numerical rings). This is stronger than l. 213.
Add it as a proposition, together with the Saturn statement (sup equal to S*_K in rank 0 and 2, not attained).

## 2. Minor points
* **m1** Table l. 209: for ε = 0.2 and 1/3 the maximum is the R→∞ limit (4/√3)r₀, reached at the grid edge R=10³. Say "supremum".
* **m2** "Strings of any shape" is a leading-order statement. The order-one imbalance of l. 180-182 is shown for circles only: for a folded radial string with |Ω₁|=|Ω₂|=1, d ln F/d ln λ = r/(√(1+r²) arcsinh r), i.e. 0.19 at r=100. Do not extend the finite-thickness argument to arbitrary shapes without a remark.
* **m3** Prop. 5 has a more transparent form: |K|² = 1+(1−Ω²)Y−2m(1−aΩ)²/((x+b²)Ξ_a²), Y=(x+a²)/Ξ_a (Kerr-Schild form of the metric), so the monotonicity for |Ω| ≤ 1 can be read off.
* **m4** Prop. 6: say that the back-reaction shifts the total charges at fixed (S_c,J_c) by O(r₀²), below the O(r₀) margin.
* **m5** (G3) can be shown for every g∈C at once: a gas in AdS₅ with energy ~1/G has S ≲ E^{4/5} ~ G^{−4/5}. The text covers only ω→1.
* **m6** Remark l. 293: a reader will ask whether Saturns with r₀→0 as G→0 are *degenerate* with the Grey Galaxy. A possible answer [A]: r₀ ≳ G^{1/3} at fixed GJ_r forces R ≲ G^{−1/12}, so M_r−J_r ≳ G^{−5/6}, much more than the G^{−1/2} of the gas; the Grey Galaxy wins at subleading order.
* **m7** l. 289: the script's default is 240000 samples, the text says 120000. Quote the exact call.
* **m8** Several thin rings (di-rings, multi-ring Saturns) are not mentioned. State that they are not covered.

## 3. Review 1, item by item (against the current text)

| Item | Status |
|---|---|
| I1 range of ε | Rings: resolved in wording, evidence and label incomplete (F2), hypothesis missing in the long-ring bound (F5). Saturns: **not resolved** (F1); it asked for an estimate of the hole's response or for cutting the corner, neither was done. |
| I2 turning points | Mostly resolved: relabelled [A], 1512.02644 opened, no fold for thin rings, exchange with the hole. Left: F3, F4, F7. |
| I3 control of Ω>1 | Resolved. Checked: imbalance ≥ 1 for circles without hole; (x−x₊)d ln[…]/dx ≥ 1.36 in 7.7·10⁵ cases with hole. |
| I4 scope | Resolved ([M] for any closed string in AdS₅, [N] off-plane with hole). |
| I5 rank-4 remark | Resolved; the counterexample is right but only cited (F8). |
| I6 numbers of Sec. 3 | Resolved. I ran `gg_entropy.py`: 2670 holes, 1.8·10⁻¹³; 250 holes; 3·10⁵ holes, 150 charges, 0.998924, 0 violations. |
| I7 citations | Resolved. I checked (2.26), (2.32)-(2.35), (2.41), (4.1)-(4.6) of 2412.06904, (3.11)-(3.15) of 2305.08922, (2.17), (2.18), (2.23), (3.8) and p. 22 of 0806.1954. The missing 1/4 in (2.35) is real. |
| I8 (G1) | Resolved. |
| I9 sign in 4.3 | Resolved; formula and range [1.55, 1.67] checked. |
| I10 extremal components | Resolved. |
| I11 Prop. 3 | Stated, but one of the two facts is numerical inside [P] (F6). |
| I12 Prop. 6 | Resolved. |
| I13 scan | Resolved except m7 and the missing derivation of 3/(8r₀)−1. |
| I14 definitions | Partly: S_X, order of limits, first law are fixed; "regular" is not (F3). |
| I15 uniform in R | **Not resolved**: "expected" became "confirmed by Sec. 6" (F2). |

## 4. What I checked and found correct

| Item | How |
|---|---|
| 1.1, 1.2 | 40-digit numerics: first law 10⁻³⁹, E−J₁−J₂ closed form, (1.1), (1.2) |
| Lemma 1 (a)-(c), Lemma 2 | by hand |
| Prop. 3 | S maximised over *all* holes (r,a,b), both signs of a,b, inside the gas cone, without using the phases: 60 charges (17 rank 2, 24 rank 4, 19 bare); never above the phase formula (2·10⁻¹⁶), at most 1.2·10⁻⁵ below (grid) |
| (3.1), convexity, tangents, (3.2), (3.3) | by hand; (3.1) is sharp to a factor 1.54; tangent inequality on 4·10⁵ pairs; (3.2)/(3.3) on 1500 random (δ,J₁,J₂,T,S) in all phases, no violation |
| (1.3), (4.1), charges with χ | from my own grand potential F=2πD g(T/\|K\|,Ω₂/\|K\|) of the exact Kerr string: equilibrium, M, J₁, J₂, S to 10⁻²⁶ |
| no fold for thin rings | formula by hand; script output |
| strings of any shape | derivation redone by hand (d/dλ(z'·z') ≥ 2\|z'\|²/(1+r²)²); 4000 random closed curves with the metric computed from the embedding in R^{2,4}: dF/dλ>0 always, also pointwise |
| Prop. 4 (i)-(iii), (4.2) | by hand (constants 2.283, 6.301, 0.763; discriminant 0.2524−0.3318<0); no violation of (4.2) on the grid |
| table of Prop. 4 | own S*_K: 0.0245, 0.0776, 0.1354, 0.2572, 0.4619, 0.7698 |
| 4.3 | formula for δ by hand; M=10 factors 1.235 (ε=0.124) to 1.338 (0.206); flat ring 1.140, 1.299; table of 1.5 |
| 5.1 | −det h and \|K\|² from the Kerr-Schild form; 8.1·10⁵ equilibria: 766688 decided in double precision, all 42993 undecided ones redone with 60 digits; \|Ω\|>1 in every case; first law of the ring at fixed hole 10⁻¹¹ |
| "Local maxima" | T_r ≥ T_c, \|Ω_c\| ≤ 1: ΔS>0 in 1271 of 1271 |
| Prop. 6 | by hand (Smarr relations, sign of K·∂_φ, monotonic dragging) |
| scan table | own optimiser: 6.396, 2.750, 0.875, 0.250; own random scan: 4239 Saturns with χ and both signs of J₂, no violation |
| scripts | check_kerr_ads_ring_potential, check_thin_ring, check_thin_bounds, check_folds, gg_entropy run and pass. `scan_thin_saturn.py` was not run to the end (it exceeds a minute on one core); the table is confirmed by my own code instead |

## 5. Does the text support the [word removed]?

[Quotation of the run's instructions removed.]

**Yes at leading order in the ring thickness**, given (G1)-(G4): no thin ring and no thin Saturn in thermal equilibrium has |Ω₁|,|Ω₂| ≤ 1 (4.1, Prop. 5), S*_ring < S*_K (Prop. 4 with Lemma 2), and S_c+S_r < S*_K for r₀→0 (Prop. 6).
**Not yet as written at finite thickness.** Claims to weaken or repair:
1. Thin Saturns at ε ≤ 0.1 as a statement about actual solutions: withdraw, or restrict and support (F1). Prop. 6 and the [N] statement about the formulas stay.
2. Thin rings at ε ≤ 0.1: keep, but show the data, label [N] for R ≤ 3.9 and [A] beyond, and do not cite Sec. 6 as confirmation before it exists (F2).
3. "Long rings of any thickness": add J₁ ≥ Ĵ(δ) (F5).
4. "[P]" for "never a local entropy maximum": [P] only given (G1)-(G4), with the corrected definition of regular (F3).
None of these changes the direction of the result. Secs. 1-5 say nothing about fat or membrane-like rings.

## 6. Not checked, and process notes
* Not checked: the ring solver and its data files (used only for F2, F5), Secs. 6-7, the digitisation, the full text of Gao-Wald and Hollands-Wald, the response of the hole at second order.
* The optimiser results (7.9 in F1, the table of 5.2) are searches, not proofs of minimality.
* Three of my runs exceeded one minute (110 s, stopped by timeout; 115 s, stopped by timeout after ε=0.1; 97 s). All ran on core 15. Two arXiv abstract pages were requested (one under a wrong number that I remembered).
* One temporary copy of a script of mine was made in a temporary folder and removed at once; nothing else was written outside `reviews/review2.md` and `reviews/review2_scripts/`.
* Two errors of my own were found and corrected on the way: a missing factor |K| in my first ring charges (caught by the first law), and a wrong arXiv number for Hollands-Wald.

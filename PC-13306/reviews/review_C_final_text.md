# Referee report C: the final text as a whole

Reviewed: `solution/solution.md` (Sections 0-7), `README.md`, `status.json`, against [JZ] = arXiv:2509.01687 and [HSZ] = arXiv:1904.13380.
Line numbers refer to these versions. The reviewed `solution.md` is kept as `drafts/solution_v1_reviewed_by_C.md`.

| File | sha256 (first 16 digits) | Time (UTC, 2026-12-31) |
|---|---|---|
| `solution/solution.md` | `7561f17139a9e269` | 15:22 |
| `README.md` | `d254cc6eb9133484` | 15:23 |
| `status.json` | `2b0a1944fea0716a` | 15:23. In the version of 16:11 only the time stamp and the note on this review changed. |

**Later changes.** I saved this report at 16:29. At 16:30 the authors repaired all three files. I read every change; the result is in the last section. Parts (i) to (v) describe the reviewed versions.

**Order of work.** I read Sections 0-4, re-derived them, ran my checks and wrote down my findings (`scratch_revC/own_findings_before_reviews.txt`, 15:47). Only then did I open reviews A and B and the old version.
One deviation: before writing the findings, but after the reading and the checks, I opened `log.md`, which contains short summaries of reviews A and B.

**This list replaces my notes file.** The authors read that file while I was still working (`drafts/apply_revC.py` cites it, and `status.json` of 16:11 speaks of "eight minor objections").
The final list differs: objections 1, 3 and 4 are new, and 1 is a must-fix. Notes m1, m2, m3, m6, m7, m8 became objections 8, 7, 7, 2, 5, 6. I dropped m4 and m5, which were not errors.

---

## (i) Verdict

**No gap found.** Sections 1-4 prove the Theorem as it is stated, both (a) and (b), and there is no step I could not follow. There is no fatal objection.
One sentence had to be corrected. It is in `README.md` and is not part of the proof. All other points are minor or optional. **All of them have been repaired since, without new errors** (last section).

---

## (ii) Objections

### Must fix

**1. README.md, line 20: "for θ₁θ₂ < 0 neither failure occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof".**

- *Reason.* The two failures listed just above this line are failure of local existence and failure of *continuous dependence in the H² topology*. For opposite signs [JZ] prove existence, uniqueness, a bound for L (hence for the Ḣ² norm)
  on a common time interval, and stability in the weaker quantity D (Prop. 6.4). I found no statement in [JZ] that the solution map is continuous into L^∞_tḢ², and boundedness does not imply it. The README sentence may well be true, but it is neither proved nor cited.
- *History.* This is part of objection 1 of review B. `solution.md` was repaired: its Remark says "neither (a) nor (b) can occur", which is correct. The README still has the stronger wording.
- *Repair.* "The same-sign contact is the cause: for θ₁θ₂ < 0 neither (a) nor (b) occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof. (Continuity of the solution map in the H² topology is not claimed for that case.)"

### Minor

**2. solution.md, Section 6, line 409 (opposite signs), and README.md, line 73 ("opposite signs: no growth").**

- *Reason.* Only δ = 1e-5 up to τ = 8 is reported, where the response stays bounded. The stored runs at larger δ, which I reproduced, show later growth (the linear prediction stays below 1):

  | δ | τ | response, curves 1/2 |
  |---|---|---|
  | 1e-3 | 4 | 3.35 / 3.08 |
  | 1e-4 | 8 | 2.69 / 1.63 |
  | 1e-4 | 10 | 14.6 / 9.3 |
  | 1e-4 | 12 | 35.9 / 23.7 |

- *This does not contradict the Remark.* The solution *without* the bump grows as well, as a function of physical time t and not of δ: its norm is 2.72 at t = 0.172 (δ = 1e-5), 2.77 at 0.186 (1e-4), 2.82 at 0.200 (1e-3), 7.09 at 0.371 (1e-4) and 8.16 at 0.400 (1e-3).
  My own code shows the same in a different geometry. The Remark only claims bounds on a short common time interval. But the explanation is only in `log.md`, and a reader who runs the script at δ = 1e-4 will be puzzled.
- *Repair.* Add the numbers and this explanation to Section 6. In the README write "no growth up to τ = 8".

**3. solution.md, Section 5: scope of the linearisation.**

- *Reason.* The linearisation is about a flat strip. In the family of the heuristic the gap (3 + sin nx − cos nx)/n² varies between (3−√2)/n² and (3+√2)/n², so the perturbation is not small compared with the gap. The statements are correct as statements on the linearised flow.
- *Repair.* Add one sentence: they do not describe the nonlinear evolution of that family.

**4. status.json, milestone M2: "with error control".**

- *Reason.* The errors are shown to vanish by a compactness argument. There is no explicit threshold and no rate.
- *Repair.* "with errors that vanish as the gap tends to 0 (qualitative, by compactness)".

**5. README.md, lines 3, 26 and 90: terms the reader cannot resolve.**

- *Reason.* `task.md` asks one question and does not number any "alternatives", so "first alternative of the target" is unclear. "The brief", with the results #11220 and #661, is not in the repository.
- *Repair.* Say "local ill-posedness, as asked in `task.md`". Say what the brief is, or delete the sentence.

**6. README.md, lines 42 and 52: "copy of the scripts and outputs of `num/`".**

- *Reason.* `out_tp_a16_11_1e-5_dt01.txt` is missing in `solution/code/`.
- *Repair.* Copy it. In line 45 also add `scratch_revC/`.

### Optional

**7. solution.md, lines 86-87 and 96.** How large j must be also depends on r₀ and on the limits f_i⁰ (through r and (3.2)). The displayed bound for τ₁ is for M ≥ 1, but the reduction to M ≥ 1 is not needed anywhere in the proof.

**8. solution.md, line 98: "only α < 1/4 is used".** Not even that is needed. For 1/4 ≤ α < 1/2 the last term of (3.13c) is O(δ^(1/2) log(1/δ)) and still tends to 0. Section 3 therefore works for all 0 < α < 1/2.
Since Section 4.2 has no restriction on α either, part (b) holds in that range too, as far as I can see.

---

## (iii) What I re-derived and confirmed

### Step by step

**Definition 1.5 to F1-F4.**
- *Sign.* Green's theorem turns (1.5) into +Σθ∮K dz, so the manuscript is right and (1.6) of [JZ] has the wrong sign. In arXiv:2512.16128, (1.3), the same authors use the opposite sign of K, which agrees with (1.5). Only the sign of θ₁θ₂ matters.
- *F1.* Rearrangement, and near/far splitting at 2|x−x'|.
- *F2.* The linear homotopy stays within ε of im γ, so winding numbers agree outside the ε-neighbourhood.
- *F3.* The upper right Dini derivative of N is at most C(πN²)^(1/2−α) ≤ C(1+N), then Gronwall. (1.4) gives ℓ ≤ N²M². *F4* follows.

**Lemma 3.1.**
- Constants: ϱ ≤ r₁/512, |𝐓₂| ≤ 3/32, |y| < r₁/8, slopes ≤ 0.095, ‖f''‖ ≤ 1.02 M.
- The component argument is complete. It excludes single points, a decreasing component, a second component and the empty set. Orientation puts Ω₂ above and Ω₁ below.
- In (iv), h and |x| are chosen first, then j. The radius r depends only on r₀ and the f_i⁰.

**Lemma 3.2.** The first coordinate of q_h tends to x, so q_h lies on the graph. The first-order expansion gives (3.3). ∂_xf_i is continuous in (x,t) by interpolation, so f_i is C¹.

**(3.4)-(3.6).** Orientation gives σ₁ = −1, σ₂ = +1. I recomputed the boundary terms B_ik and S_i. The approximation step is sound: |x−x'|^(−2α) is a majorant for i = k, and there is no singularity for i ≠ k.

**Lemma 3.4.** ∫min(|X|^(−2α), |g||X|^(−1−2α))dX = C|g|^(1−2α). The small slope supplies the factor ε. The sign of g is not used.

**Lemma 3.5.**
- The formula for G' is right. G^(2α) changes by at most 2αετ₁δ^(2α), compared with G(0)^(2α) ≥ (δ/2)^(2α).
- Backward characteristics: y^(2α) changes by at most Cτ₁δ^(2α), which is much smaller than δ^(4α/3), so they start inside the window of (H2).
- Slope: with h = ½δ^(2/3) the bound is (2 + 2.83M + o(1))δ^(1/3).

**(3.10)-(3.12).** All powers of δ, the cancellation of the f_i''-terms into −λ_if_i'', and both parts of e_i. The first part is δ^(2α−1)·O(δ). The second is δ^(2α−1/2)·O(δ^(1/2)), using ∫ψ' = 0.

**(3.13), (3.14).**
- (a) Uniform convergence for |X'| ≤ R; the tail is O(R^(−1/2−2α)) in L², uniformly in j and τ.
- (b) λ₁^∞ = 0 and λ₂^∞ = −θ₁∫(K₁−K₀) + θ₂∫(K₀−K₁) = (θ₁+θ₂)a; the tail is O(R^(−2α)).
- (c) The powers are δ^(1/6), δ^(1/2), δ^(1/3), δ^(2α). The zero mean of ψ' is really needed: my numerics show that Q_ii itself can grow when α is small.

**Compactness, (3.15), (3.16).** Every product is weak × strong or weak × uniform.

**Step 6.**
- The matrix 𝒜 with all signs, from Plancherel with ψ̂(−ξ) = h. N² = −s²Id. At p(k_*) = a one has n₀ = 0 and s² = θ₁θ₂q² > 0.
- n₀/s is real on B, so the modulus is at least cosh. c_φ > 0 because φ̂ is analytic. arccosh y ≤ log 2y gives the bound for τ₁. 5M² > 4M² gives the contradiction.

**Section 4.1.** V·ν > 0 on Γ. Ψ_δ is a diffeomorphism because DΨ_δ − Id is O(δ + bδ^(1/2)). Ψ_δ(Γ) ⊂ Ω₂⁰ because Γ is C^{1,1/2} and deviates from its tangent by O(δ^(3/2)). (H0)-(H3) hold with r₀/2. Both cases Tₙ > 1/n and Tₙ ≤ 1/n are covered.

**Section 4.2.**
- (4.1), and (4.2) for all small x_k: 7/8 − 4m ≥ 2/3 once m ≤ 5/96.
- Supports are disjoint, because 5x_{k+1}/4 ≤ 5x_k/16 < 3x_k/4. The gap on supp β_k is at least (2/3 − 1/4)δ_k. ‖Σβ_k‖_{H²} ≤ C(φ)ε₂ for all admissible sequences.
- In (H0) the sum is at most 0.162 r₀ ≤ r₀/4.

### The places where such proofs usually fail

| Question | Answer |
|---|---|
| Does everything for t > 0 follow from Definition 1.5? | Yes. Used are only z_iᵗ ∈ PSC(ℝ²), (1.7), continuity in d_F and the Ḣ² bound. Non-crossing is not assumed; the gap is shown to be positive near c(t), and crossings elsewhere are harmless. |
| Are the constants uniform in j? | Yes. U, ℓ_*, r and the C(r) do not depend on j. |
| Does the gap stay ~ δ at c(t) and positive on the δ^(2/3)-window? | Yes, for every solution with norm ≤ M (Lemma 3.5), and for all characteristics at once. |
| Order of limits? | First j → ∞ at fixed R, then R → ∞. |
| End point τ₁? | Included: the solution lives on the closed interval [0, T_j], so (3.15) holds at τ₁. |
| Escaping mass? | Harmless: k_ik^j → k_ik strongly in L² on the whole line. |
| Quantifiers for τ₁? | τ₁ depends on M, b, φ, α, θ only and is fixed before j. |
| Arbitrary touching pairs? | Yes. The normal form uses one contact point and f₁⁰ ≤ f₂⁰ near it. Contact segments, infinitely many contacts, contact sets of positive measure and other contacts elsewhere are covered. |
| Choice of the x_k circular? | No. ξ_n is uniform over all admissible continuations and depends only on earlier choices. |
| Is the final datum admissible? | Yes: a touching pair of positive simple closed H² curves with disjoint interiors, touching at 0. |

**Statements.** (a), (b) and the summary after the Theorem say what is proved and no more. (b) uses only the definitions of [JZ] and the elementary inequality (1.4).

### Remark in Section 0 (opposite signs)

This is a fair reading of [JZ]:
- The distance term in (1.11) runs over λ' ∉ Σ^λ. For disjoint interiors that means θ₁θ₂ > 0.
- L ≥ 2Q ≥ 2‖z‖²_Ḣ².
- (5.1) has T₀ = 1/((p−1)C(60L(z⁰))^(p−1)) with p = 3+2α and C = C(α, |θ|, W₀). The proof of Prop. 5.2 gives L ≤ M₀ on [0,T₀] with the same dependence.
- Δ_{1/Q} stays bounded below along H²-convergent sequences, because the limit curves are simple.

### Sections 5 and 7

I re-derived every formula of Section 5:
- the limit 2πp(1)·(strength of the other patch), the limit matrix, and the limiting factor (6.16 for θ = (1,2));
- the nilpotent case θ₁ = θ₂. There the exponential rate in original time is ~ n^(2α−1) → 0, so at fixed t the growth is algebraic, as stated;
- both conserved forms, and that the second is definite exactly where s² < 0.

The heuristic of [JZ, pp. 10-11] is described fairly, and the quotation from p. 11 in the README is exact. Section 7 is correct; the curvature of the bumps in (b) is at least c·2^(k/2).

### Numerical checks

My scripts and outputs are in `scratch_revC/`.

| Script | What it tests | Result |
|---|---|---|
| `c1_linear.py` | p, q, a, k_*, growth rate, cosh bound; α = 0.05, 0.1, 1/6 | transforms to 1e-22; growth equals ξs to 4e-15; unstable for all four same-sign pairs θ tested, growth 0 for (1,−1) |
| `c2_identities.py` | (3.6) by finite differences; (3.12) with explicit e_i | differences ≤ 3.3e-10 and ≤ 3.2e-7; \|e_i\| ≤ 0.064 δ^(2α) |
| `c3_limits.py`, `c6_k313a.py` | (3.13b,c) and (3.13a) on graphs whose slopes are only ½-Hölder at all scales | converge. At δ = 1e-10: ∫ψ'Q ≤ 2.3e-5, error of Λ ≤ 1.1e-3. (3.13a) at δ = 1e-8: relative error ≤ 2.7e-3 |
| `c7_large_alpha.py` | (3.13b,c) for α = 0.25, 0.4, 0.45 (objection 8) | same behaviour |
| `c4_hsz.py` | dictionary to [HSZ] | matrices differ by a multiple of Id, to about 5e-30 |
| `c5_fronts.py`, `c5b_chunk.py` | own nonlinear code, two periodic fronts, α = 1/6 | see below |

Deviation of the nonlinear response from the linear prediction (curves 1/2):

| θ | δ | τ = 2 | τ = 4 | τ = 6 |
|---|---|---|---|---|
| (1,1) | 1e-2 | +0.1% / −18.9% | −26.7% / −39.3% | not run |
| (1,1) | 1e-3 | +0.7% / −3.8% | +18.2% / +4.5% | +20.8% / +13.4% |
| (1,1) | 1e-4 | −0.9% / −1.1% | +5.0% / +1.4% | +20.7% / +16.5% |
| (1,1) | 1e-5 | −0.7% / −0.7% | +0.1% / −0.5% | +4.8% / +3.7% |
| (1,−1) | 1e-4 | +2.2% / +2.6% | +11.3% / +17.7% | +40.6% / +38.3% |
| (1,−1) | 1e-5 | +0.4% / 0.0% | +2.1% / +1.8% | +6.1% / +2.5% |

- At τ = 6 with equal signs there is no improvement from δ = 1e-3 to 1e-4. I therefore added δ = 1e-5, where the deviation falls to 5%. A coarser resolution at δ = 1e-4 changes the values by at most 0.3%, so the deviation is an effect of the finite gap.
- For θ = (1,1) the gap at c(t), divided by δ, is 0.949, 0.988, 0.997 at τ = 2 and 0.739, 0.941, 0.988 at τ = 4 for δ = 1e-2, 1e-3, 1e-4. The slope difference there, divided by δ^(1/3), stays below 0.18 and decreases with δ. Both agree with (3.8).

Re-runs of the authors' scripts: the seven short scripts, `strip_rhs_check.py`, and `two_patches.py` for θ = (1,1) and (1,−1) at δ = 1e-3 and 1e-4 reproduce the stored numbers exactly.

Errors in my own scripts, all corrected; none concerns the manuscript:
- `c5`: time step too large, an under-resolved far field, and a reused variable name.
- `c6`: a rounding error in ∫ψ' at large |X'|.
- `c7`: the first mesh did not resolve |X|^(−0.8) and gave a false error of 0.4 in Λ₂.

### What I did not check

- The proof of Theorem 1.6 of [JZ] (used only in (a)). For the Remark in Section 0 I read Prop. 4.7, Lemma 5.1 and the part of the proof of Prop. 5.2 that gives L ≤ M₀, but not the proofs of all lemmas behind them.
- The novelty claim. I only read what arXiv:2512.16128 and arXiv:2611.31923 say about touching patches: they quote [JZ].
- `two_patches.py` for δ = 1e-2 and 1e-5, α = 0.1, θ = (1,2) and the refinement runs. There I compared the text with the stored outputs only; they agree.
- The wall times in the README.

---

## (iv) Status of the objections of reviews A and B

All are resolved in `solution.md`. One of them (B1) left a trace in `README.md`. Line numbers refer to `solution.md`.

| No. | Objection | Status |
|---|---|---|
| A1 | (3.17), equality case gives τ₁ = 0 | resolved, line 302 |
| A2 | remark after Prop. 2.1 sounded uniform; constant depends on φ | resolved, lines 86-90 (see objection 7) |
| A3 | Lemma 3.5: uniformity, backward existence, first zero | resolved, lines 186-194 |
| A4 | Lemma 3.3: approximation step | resolved, lines 159-162 |
| A5 | Lemma 3.1: dependence of r₁ and j₀ | resolved, lines 111-112 |
| A6 | (3.13c): constants depend on M, R₀ | resolved, lines 260-264 |
| A7 | say which range of α is used | resolved, line 98 (can be sharpened, objection 8) |
| A8 | K₀, K₁ as tempered distributions | resolved, line 283 |
| A9 | small wording points | resolved, lines 96, 141, 143 |
| B1 (must fix) | "not continuous" without a topology; opposite signs | resolved in `solution.md`, lines 16-27 and 427. **README line 20 still goes too far: objection 1** |
| B2 (must fix) | Section 5 wrong for θ₁ = θ₂; n ≥ n₀ missing | resolved, lines 377-384 |
| B3 | why z₂^δ is a simple closed curve | resolved, line 326 |
| B4 | definition of H²-distance | resolved, lines 11-12 |
| B5 | disjoint interiors in (a) | resolved, line 16 |
| B6 | remark after Prop. 2.1, range of δ | resolved, lines 86-90 |
| B7 | d_F against the Hausdorff metric | resolved, lines 11 and 429 |
| B8 | limitations in Section 7, "if any" | resolved, lines 427-430 |
| B9 | conversion to [HSZ] | resolved, lines 288-289 |
| B10 | order of choices in 4.2, (H0) spelled out | resolved, lines 342, 354, 357, 360 |
| B11 | paragraph "Idea" | resolved, lines 36-40 |
| B12 | suggested remark on opposite signs | added, lines 31-34; correct |

I read the complete diff between the two versions. The repairs introduced no new error in `solution.md`.

---

## (v) The label "full solution"

**I agree.** `task.md` asks whether the contact causes local ill-posedness "through a failure of local existence, uniqueness or continuous dependence". One of these is enough.
- (b) proves failure of local existence in exactly the solution class in which [JZ] prove well-posedness, for an H²-dense set of touching pairs. It does not rely on the preprint's theorem.
- (a) adds, at *every* touching pair, that the Ḣ² norm is not locally bounded for nearby separated data. So continuous dependence into L^∞_tḢ² fails there.

The label has these limits. All of them are stated in `solution.md`, Section 7, or in the README, except where noted:
- Non-existence is proved for a dense set, not for every touching pair.
- Uniqueness, and continuity in weaker metrics such as d_F, are not addressed.
- The result concerns Definition 1.5 with d_F. Solutions in the sense of the Hausdorff metric, or with Ḣ² norm unbounded as t ↓ 0, are not excluded.
- The thresholds are not explicit.
- (a) relies on Theorem 1.6 of an arXiv preprint. The reviewed text said that the theorem is used, but not that its proof was not checked. The repaired text says so.

---

## Check of the repaired files (state of 16:31 UTC)

| File | sha256 (first 16 digits) |
|---|---|
| `solution/solution.md` | `92e7b0715a9d9cc7` |
| `README.md` | `4771794984bd695d` |
| `status.json` | `16f91a2198ae808d` |

I read the complete diff of `solution.md` against the reviewed version, and the new README and `status.json` in full.

| Objection | Status |
|---|---|
| 1 (must fix) | repaired: README line 20 now says "neither (a) nor (b) occurs" and adds that continuity in H² is not claimed |
| 2 | repaired: Section 6 gives the later growth and its cause, and the numbers agree with the stored outputs. The README comment is corrected and the command is added. |
| 3 | repaired: sentence on the scope added in Section 5; correct |
| 4 | repaired: "qualitative, by compactness, no explicit rate" |
| 5 | repaired: README lines 3, 26 and 92 |
| 6 | repaired at 16:30 (`diff -rq` empty). At 16:31 a new script, `arxiv_search4.py`, was added to `num/`, so the copy must be refreshed once more at the end. |
| 7, 8 | repaired: Section 2; Section 3 and the end of the proof of (3.13c) |

**Further additions by the authors, not asked for by me. All are correct:**
- Section 1: the sign of K in arXiv:2512.16128, (1.3). I compared it with the paper.
- Lemma 3.2: the Lipschitz bound in t is now stated first. Section 4: a sentence on invariance under rigid motions.
- Section 6: halving the time step at δ = 1e-5 changes only the fourth digit. The stored files confirm this up to τ = 6.
- Section 7 and README: the proof of Theorem 1.6 of [JZ] was not checked, and (b) does not need the theorem.
- Section 7: a remark on analytic boundaries. It is a heuristic and is marked as one; nothing in the proof depends on it.
- References: titles added. They match the first pages of the downloaded papers.

**One wording left, optional.** README line 89 (new numbering) says that [JZ] contains "no ill-posedness statement". Line 26 quotes their expectation that the contact "should cause ill-posedness", so "no ill-posedness theorem" would be more exact.

`status.json` now calls the result new "as far as these searches show". That is a suitable wording; I did not check novelty myself.

The verdict in (i) and the opinion in (v) also hold for the repaired files. Changes made after 16:31 are not covered by this report.

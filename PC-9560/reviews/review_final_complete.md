> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report on the complete document (PC-9560)

* Written Thu Dec 31 13:22:51 UTC 2026, last corrected Thu Dec 31 13:25:35 UTC 2026 (`date -u`); first script output 12:59 UTC the same day.
* Version (md5): `solution/solution.md` 738a3140…, `README.md` 20a579ef…, `solution/novelty.md` f3dedd2b…, `status.json` 6520ffc8…. `solution.md` is identical to the concatenation of `solution/parts/`. "l. n" is line n of `solution.md` unless another file is named.
* My opinion was formed before I read earlier reports, with one exception: a broad `grep` for an arXiv number printed a few lines of four of them (a citation, a wording point, lists of unchecked sources). Afterwards I read `review_thin_collar_followup.md`, `review_thin_collar.md`, `review_oneclass_section4.md`, `review_final_part1.md`, `review_final_part2.md`. Finding 1 is in none of them, and a text search in the other reports did not find it either.

**Result.** No wrong statement and no gap in Sections 0–4. In Appendix A, one step in the proof of (I5) quotes an existence theorem whose hypothesis is not satisfied as stated (finding 1). The repair takes two or three sentences and changes no statement, but (I5) is used for Theorem 3.1, and so for every lower bound with a > |b|. The other findings are wording. README, novelty.md and status.json claim no theorem beyond the document.

## 1. Verdicts

"Correct" means: proved as stated, relative to the quoted published theorems.

| Item | Verdict |
|---|---|
| Section 1, (1.1)–(1.4) | correct |
| Theorem 2.1 | correct (uses none of the modules) |
| Proposition 3.3, Lemmas 3.4, 3.5, Proposition 3.6 | correct |
| Modules (I1)–(I4), (I6), (I7) | correct |
| Module (I5) (A.4) | **correct after minor changes** (finding 1) |
| Theorem 3.1, Corollary 3.2 | correct, given (I5) |
| Lemma 4.3 (a), (b) | correct; the hypotheses of [E1, Theorems 1.1, 5.1] are verified, also for non-orientable X |
| Proposition 4.4, Lemma 4.5 | correct |
| Theorem 4.1(i) | correct, given (I5) |
| Proposition 4.6 | correct (independent of Section 3) |
| Theorem 4.1(ii) | correct, given (I5) |
| Corollary 4.2 (1), (2) | correct, given (I5) |
| Corollary 4.2 (3) | correct |
| "What is not covered" | correct: exactly the complement, see below |
| Remarks 1, 2, 3 | correct; the heuristic part of Remark 2 is marked as such |
| Remark 4 | heuristic and marked as such; I checked the signs only |
| **Remark 5** | **correct**; wording: findings 2 and 4 |

*The five points of the assignment.*

* **(i) Section 4.5 and Remark 5.** (4.14)–(4.18), the exponents of the iteration, the choice of δ_1, ρ and C_*(Λ), and the scaling h_0 = C(ε,Λ)r⁴ ≥ C_*(Λ)A_0 are right. In Remark 5 I checked: 1−N = (t−s)²N' and N' > 0 in X; H_- > H_+ because e_2 < e_1; the gain N'(2 min H−Ct²); the hypotheses of (I2); X^♯ ∈ 𝒳_{r−δ} ∩ ℬ_{r−δ}(3,δ/2) if X^♯ obeys rule (b); (1−ε/4)(1−δ/r)³ ≥ 1−ε/2 for small r; and the argument that every horizon meets the collar. That argument does not depend on the choice of the normal, because the rule is H² = (tr_ΣK)².
* **(ii) Theorem 4.1 → Corollary 4.2 → open case.** For a sequence with a fixed deficit ε that obeys rule (b), (α) is the diagonal form of "X_n ∉ 𝒜_{r_n}(c) for every c", and (β) is the literal negation of the metric conditions of ℬ. A sequence for which (α) or (β) fails along a subsequence is excluded by the theorem. If the liminf of the quotient is below the claimed limit, some subsequence has a fixed deficit, so nothing falls between the two descriptions.
* **(iii) External theorems.** Hypotheses compared with the sources for all of them (list in Section 5). The only mismatch is finding 1.
* **(iv) Transition Section 3 → Section 4.** Decay (q > 1/2, μ, J ∈ L¹), smoothness up to ∂X, one end, arbitrary topology and the non-strict DEC agree. Section 4 uses from Theorem 3.1 only that A_0 ≤ C_εr⁴. The corner along S_r occurs only in Prop. 3.6, in Step 1 of 3.4 and in Remark 5, each time through (I2) with strict DEC on both sides and H_- > H_+.
* **(v) Signs and normalisations.** No error found in any formula that is used later.

## 2. Findings, sorted by severity

**1. A.4, Step 1, l. 922–924 (also l. 321–322): the quoted theorem requires a strict outer barrier. Small gap, easy repair.**
The text says: "This MOTS exists by the theorem that [HKK] quote for the two-fold covers (Eichmair–Galloway–Pollack …, Theorem 4.2, with the extension to barriers that are not strict in Andersson–Metzger arXiv:0708.4252, Theorem 5.1 and Section 7) … boundary components that are MOTS (MITS) belong to the inner (outer) boundary".
On a MITS component θ_+ = H + tr_ΣK = 0 for the normal out of the region, so the *outer* barrier is not strict. The sources do not allow this:
 * Eichmair–Galloway–Pollack, Theorem 4.2: strict on both sides.
 * Andersson–Metzger, Theorem 5.1: θ⁺ ≤ 0 on ∂⁻M, but θ⁺ > 0 on ∂⁺M. Section 5 is announced there as an extension "to allow interior boundaries where we just have the weak inequality". Section 7 also assumes θ⁺[∂⁺M] > 0.
 * Eichmair, arXiv:0805.4454, Remark 4.1 (quoted in l. 322): non-strict conditions "for the inner boundaries" only; the change of p vanishes near the outer boundary.

MITS components can occur: they are the surfaces where Jang's graph tends to −∞. [HKK] quote the same sources for the same situation in the proof of their Prop. 2.1, so the point is inherited, and it concerns the two-fold covers as well as the additional cut for non-orientable M̃. The sentence "The statements used were checked in the sources" (l. 322) is not accurate here.
*Repair, either of the following:*
 * (a) Add: "[AM, Theorem 5.1] is stated for a non-strict inner boundary. Its proof treats each boundary component separately. The substitution (ν,K) → (−ν,−K) exchanges inner and outer boundary and changes the sign of θ_+, so the same construction applies to the MITS components in the outer boundary."
 * (b) Without going into that proof: before each application replace K by K+ηζ_-g near the MITS components, as is done a few lines later under "Strictly trapped boundary". Then θ_+ = 2η > 0 there, the strict DEC is kept for small η, and [AM, Theorem 5.1] applies as stated. In this version K_* = π^*K'' holds only outside thin collars, and the boundary conditions become inequalities with the right sign. This is enough for the rest of A.4, because (I5) asserts only that ρ_* is L¹-close to 16π(μ''−|J''|)∘π.

**2. l. 430 and README l. 31: short versions of Remark 5 omit the DEC. Wording.**
"the corner at S_{r_n} is smoothed in a sufficiently thin collar, then … there is a horizon" (README: "is smoothed in a thin enough collar, then a horizon encloses …") reads as a statement about every smoothing. The proof needs that the smoothed data satisfy the DEC; otherwise Theorem 4.1(ii) does not apply to X^♯. Remark 5 itself is precise.
*Repair:* "is smoothed within the DEC in a sufficiently thin collar (this is possible)".

**3. Theorem 4.1, l. 410–412; README l. 17 and 31: dependence of the constants. Wording.**
r_1(ε,c), r_2(ε,Λ) and C(ε,Λ) = C_*(Λ)C_ε also depend on (g,K) near p; C_ε contains the factor m_*² = V²(a²−|b|²) and depends on |v| = |b|/a. Theorem 3.1 and Remark 5 say this, Theorem 4.1 does not.
*Repair:* "(they also depend on (g,K) near p, but not on X)".

**4. Remark 5, l. 818–826, and l. 292–293: order of the choices, use of the modules. Wording.**
 * The order is t (depending on X), then e_1 (depending on t), then e_2 < e_1, then the mollification scale of (I2), applied inside {|s| < t}. The text leaves this to the reader.
 * (I1) cannot be quoted for X, since H < 0 for the outward normal of X. The text correctly says "As in the proof of (I1)"; half a sentence giving the reason would help.
 * The list "The hypotheses are verified where the modules are applied" (l. 292–293) omits the use of (I2) in Remark 5.

**5. novelty.md l. 39 and status.json l. 4: "contains all maximal exteriors". Wording.**
The class contains all maximal exteriors *that obey rule (b)*, as l. 404–405 say. The context suggests it, the sentence does not say it.

**6. Section 4.5: letters with a second meaning. Wording.**
J (area element; elsewhere the momentum density), U, s, k, b_j and ρ are reused. Only V is announced (l. 393). One sentence at the start of 4.5 is enough.

**7. Sources and status. Housekeeping.**
 * arXiv:2601.07140 (used in Lemma 4.5) is missing in `sources/`; the only copy is in `reviews/final_checks_2/`.
 * README l. 26 and `verified` in status.json report the review of an earlier version of Remark 5, whose construction has since been replaced. The present text is covered by this report.

## 3. Statements in README, novelty.md and status.json that the document does not cover

* No theorem-level statement. The upper bound, rule (a), conditions (A) and (B) with their constants, the case μ = |J|, the two readings of rule (b) and the description of the open case agree with `solution.md`.
* Two sentences are wider than the document in their wording: README l. 31 (finding 2) and novelty.md l. 39 / status.json l. 4 (finding 5).
* What README and status.json say about the five earlier reports that I read agrees with those reports.
* Not verifiable from the document, and not checked by me: the search record, the status of the GitHub issues, "no erratum was found".

## 4. What I did not check

* The proofs of the quoted published theorems. I compared statements and hypotheses, and read the proof of [HKK, Prop. 2.1], whose first step is an outline.
* The lemma-by-lemma correspondence of (I1)–(I7) with the text of PC-9558, and the text of PC-6431. I checked the proofs given in Appendix A, not the attributions.
* Remark 4 beyond its signs (Raychaudhuri's equation, creases, smoothing).
* Novelty: no search was repeated and no network was used.
* `plan.md`, `log.md`, `scratch/` (status.json refers to them), the older review reports, and the scripts of earlier reviewers.
* No numerical test of the arguments of 3.4, Prop. 4.4 or A.4 on an actual exterior; these rest on the proofs, which I followed by hand. My test of the gluing in Remark 5 is spherically symmetric.

## 5. What was checked, and how

**By hand:** every displayed formula and every numerical constant in Sections 1–4 and Appendix A, except as listed in Section 4. There was no step that I could not follow.

**Sources compared (statement, hypotheses, numbering):** arXiv:2002.01534 (Theorems 1.1, 1.2, Prop. 2.1), 0711.4139 (Section 3, Theorem A.1, Remark A.3), 0805.4454 (Theorems 1.1, 5.1, Remark 4.1), 1206.2553 (Props. 6, 7, 9), 1205.4301 (Appendix A), 1204.0278 (Theorem 4.2), 0708.4252 (Theorem 5.1, Section 7), 1508.01896 (Theorem 1.2), 0808.2614 (Theorem 3.2 to Remark 3.5), 1402.0549 (Theorem 1.10, Lemmas 2.8, 6.1), 1407.4834 (Theorem 1.5), 1710.08067 (second variation), 2601.07140 (Theorems 1.1–1.3), 2302.07414 (area bound), 2401.05128 (definitions), 0910.5042, 2110.12771, 2405.03993. All agree with the text except in finding 1.

**Scripts of the submission:** all 13 run without error. The 11 that print a verdict pass. The other two print values only, and these agree with the text: `gah_slice_check.py` (69 points, relative error at most 1.7·10⁻⁶) and `gah_minkowski.py` (max |Δt|/distance = 0.920 < 1). No file outside my directory was changed.

**Own scripts,** in `reviews/final_complete_checks/`, output in `runs/`:

| Script | Content | Result |
|---|---|---|
| `k1_remark5_profile.py` (56 s) | Remark 5 for random data without symmetry; constraints from the full metric, not from (A.1) | gain ≥ N'(2H−Ct²) with C stable as t → 0 and for e_2 = 1/2, 1/1000; change in the ball is O(e_1); H/N(0±), P, ω as stated |
| `k2_remark5_end_to_end.py` (4 s) | Remark 5 with mollification, spherical, K ≠ 0, X vacuum (DEC nowhere strict) | min 16π(μ−\|J\|) = 0.0085 and 0.013 after smoothing, stable for σ = 10⁻³ to 10⁻⁶; control without the profiles: negative |
| `k3_references.py` | files, equation, section and theorem numbers cited in the four documents | all exist |
| `k4_weak_barriers.py` | signs in finding 1 before and after repair (b) | 0 before, ∓2η after |

The first version of k1 printed "CHECK FAILED". The cause was my script (40 digits are too few for e^{−1/(t−s)} near s = t); the present version uses 140 digits.

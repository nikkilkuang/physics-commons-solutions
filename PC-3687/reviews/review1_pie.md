> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Sections 0-4 of the
> first version (Theorem 1 there: the PIE bound for the earlier examples), in the first version (`solution_draft.md`,
> 14:37 UTC) of the text; line and section numbers refer to that version. The report is unchanged below the line, except
> that the container path of the run folder is removed (paths are now relative to the run folder) or replaced by "the
> run folder" (1 places; `../EDITS.md`). A paragraph in which the reviewer commented on its own operating instructions
> (where to put the report) is deleted (`../EDITS.md`). The reviewer's own scripts are in `scripts_pie/` (same path
> edits). Its session record is `../trace/subagents/review1_pie-afb9e4727cb5a32e2/`. See `README.md` in this folder.

---

<!-- Report of a fresh-context reviewer (started 2026-12-31 14:37 UTC, finished 15:31 UTC). It saw only the written files in review_pack/ (solution_draft.md, the paper, task.md, exact_checks.py).
The reviewer returned the report as a message; it is saved here verbatim. The reviewer's scripts are in reviews/scripts_pie/. -->

# Referee report: Sections 0–4 (Theorem 1, PIE bound)

**Theorem 1 is proved as written, for the PIE definition in `task.md`.**
- **Serious gaps:** none.
- **Errors:** one false statement, in an unused remark (defect 3).
- **Caveat:** under the literal text of GJ Def. 5, neither amplitude is PIE (defect 1).

## (ii) Defects, by severity

1. **Reading of PIE (Theorem 1, Section 1): the result depends on it.**
   - Def. 5 excludes branch points only for D = ℂ. For PIE it just says |f_i′| is "bounded within D". GJ Sec. 6.1 even describes IE as f_n′ having no singularity.
   - Read literally, both amplitudes fail for every allowed D. M_I has a real branch point at t* = 3.36524 in [3,4]: two real zeros in [−1.5, −0.2] at t = 3.30, none at t = 3.45 (ball arithmetic). M_II has them at 1.26662 and 1.54664.
   - Repair: state the reading in the theorem and quote the 6.1 sentence. "Lemma 3 would be empty otherwise" is also too strong; it would only be weaker than necessary.

2. **Last sentence of Theorem 1, and "stronger than" in Section 1: minor gap.**
   - The radius r can be limited by a singularity outside D, so singularities near D must be algebraic too. This is true by Steps 1–3 on Re t > 3/8, |Im t| < 1/2, but it is not said.
   - "Branch points" must include those just outside D. For M_I at t ≈ 81185.912 + 0.25i, |f′| = 371, yet the nearest branch point inside D is 1.03 away. The one responsible lies 2.8·10⁻⁷ outside D. (PIE) itself is unaffected.
   - Repair: write "branch points of f_n, inside D or not". Or shrink D to |Im t| < c/log(Re t + 2) with c small and generic; (4.8) with its factor Λ_j then gives the clean statement.

3. **Remark 4.1, last paragraph: false, but unused.**
   - It says non-real branch points enter D only when log(2 Re t) > 4π, and that real ones sit near odd integers.
   - M_II has t* = 31.0749 ± 0.0496i and 73.0361 ± 0.0075i in D (confirmed by monodromy), and real ones at 18.493, 20.490, 22.520 and 130.726.
   - Even for M_I, entry starts at log(2 Re t) = 12.0, below 4π = 12.57.
   - Repair: call it asymptotic, and for M_II restrict it to large Re t.

4. **Section 0, "≤ 1.7 for all 1032 zeros (Sec. 9)": unsupported.**
   - There is no Section 9, and the pack has no code for this number.
   - I get 1.7002 at t = 51.5 + 0.2499i and 1.835 at t = 200.5 + 0.2499i. The case χ = 2 forces C ≥ 2.

5. **Step 5, "|t_j − t_j*| ≥ r_j": minor gap, not argued.**
   - Repair: 𝒯_j is two-to-one near ω_j*, on a neighbourhood of size independent of j that contains ω_j. Continuing the germ along the segment to t_j* ends at ω_j*.
   - A holomorphic extension would give 𝒯_j′(ω)·ω′ = 1 there, contradicting 𝒯_j′(ω_j*) = 0.

6. **Step 5, m₀ < ∞: minor gap.** The Claim as stated says nothing about multiplicity. Add that D_s + ∂_s log E ≠ 0 in every case except (c); its proof shows this.

7. **Step 4b starts very late (presentation).** Its Rouché sum must be below 0.375. I get 2.26 at T = 200, 0.441 at 10¹⁰ and 0.355 at 10¹². Compactness covers smaller T, but numerics at Re t ≤ 200 do not test 4b.

8. **Outside my scope: "NR: no" in Section 8 looks wrong.** Def. 4 concerns only S̃_i, which omits the smallest zero. The colliding pair is {f_{k−1}, f_k}, and f_k is that smallest zero at t = k−1 (followed for k = 21 and 101). Both amplitudes appear to be NR in GJ's sense, which would strengthen the result.

## (i) Verdict per step

**Section 2**
- **2.1, (2.1): OK.** Beta integrals; term ratio tends to −½·¼; f has residue −κ_n.
- **2.2: OK.** Res Γ(1−s) = (−1)ⁿ/(n−1)! and Γ(1−t)/Γ(1−n−t) = (−1)ⁿ(t)_n.
- **2.3: OK.** I re-derived 1.556, b ≥ 0.5353, a total of 3.11 ≤ 3.2, and the margin 0.28 − 0.032.
- **2.4: OK.** R₂(−ε/2) = −3ε/4; the resultant is 60161/10240000.

**Section 3**
- **Lemma 1(a), (3.1)–(3.4): OK.** The path above z = −1, 2 puts B′₋ below x = 1, so λ = 2−i0 and arg(1−2v) = +π, which is 𝒞₊. Valid for Re t > 0 and all s.
- **Lemma 1(b): OK** for all s, t with Re w < 1.
- **Lemma 2: OK.** (i) is uniform because (1−v)/(1−v/2)² ≤ e^{−v²/4}. (ii) is Riemann–Lebesgue on an L¹-compact family, plus B(s,t) → 0.
- **Lemma 3: OK.** Uniform for |arg s| ≤ π/2, since E′ = 2 sinh λ cos λ ≥ 0 and E = sinh|λ| − 1 beyond π/2. For α < 0 the path crosses u < 0, where k is analytic.
- **Lemma 4: OK.** Uniform, since |B(s,t)| ≤ B(Re s, Re t).
- **Lemma 5: OK.** The connected-component argument plus Cauchy is complete.

**Section 4**
- **(4.1): OK** for both σ.
- **Step 1: OK.** All points used have Re s ≥ 5/16, so zeros just above Re s = ½ are not lost.
- **Step 2: OK.** It already holds from T = 2, where |εP| ≤ 0.111.
- **Step 3: OK.** |X₂/X₁| ≤ C|Im s|^{−T}.
- **Step 4a: OK.** Constants 0.14786 and 2.4453; product 0.3616.
- **Step 4b: OK.** 0.2568 < 3/8, and there is no zero on the circle |s+½| = 3/8.
- **(4.4), (4.5), formula for f′: OK.**
- **χ = ∞: OK.** log|G| ≥ T[log(|Im A|/T) − 2 log 2] − C.
- **χ non-real: OK.** The limit of D_s vanishes only at χ = 2.
- **0 < χ < 2, including χ = 1: OK.** The exponential rate g(χ) is negative.
- **χ = 2: OK.** f′ → −2.
- **χ = 0: OK.** In (a) and (b), f′ → 0 or stays bounded. In (c), b_j → −e and 𝒯_∞ = 1+ω+log(−ω) has one simple critical point.
- **Coverage: complete.** Step 1 takes Re s ≥ ½, Step 2 takes Re w ≤ −(T−1), and 4b and 4c take the rest, with shared boundaries.
- **(4.8): OK.**
- **Step 5: OK with repairs 5 and 6.** The contradiction runs over all zeros and all of D at once, so it gives one C, with r the radius of holomorphy.
- **Remark 4.1:** first paragraph OK, last paragraph wrong (defect 3).

**Conditions of the definitions**
- Def. 3 (reality, crossing, real t-independent poles, positivity) holds with no special reading, with 4m_φ² = ½.
- There are no constant zeros.
- Only Def. 5 needs a reading.

## (iii) Numerical tests

Everything uses N from its defining series unless stated.

| Test | Result |
|---|---|
| Lemma 1(a), (3.4), (4.1), both σ | relative error ≤ 2.6·10⁻²⁶ |
| Lemma 1(b); (3.3) | 1.5·10⁻⁴¹; 2.7·10⁻³⁸ |
| Lemma 2(i): sup \|ρ\|√T; sup (\|∂_sρ\|+\|∂_tρ\|)T | 9.5 falling to 0.43; 38 falling to 1.06 (T = 1 to 2000) |
| Lemma 3(ii): relative error × \|ζ\| | at most 2.92, tends to 2.17 (\|ζ\| ≤ 400) |
| Lemma 3(iii): error / \|s\|^{1/2}, all arg s | 3.2 to 5.7 (\|s\| = 2 to 1000) |
| Residues against contour integrals; positivity | 1.8·10⁻²⁰; exact for n ≤ 160 |
| 41,692 germs, Re t ≤ 200.5, \|Im t\| ≤ 0.2499 | \|f′\| ≤ 1.8352 away from branch points |
| Random search, 5,118 zeros near s = 0 | 19 with \|f′\| > 1.5, all within 0.17 of a branch point |
| Argument principle, 8 rectangles | equals the number of zeros located, every time |
| Coefficient in (4.8), M_I, k = 201 | 0.2540 measured, 0.2503 from my expansion |
| T = 10⁴ to 10¹² (reduced formula) | \|f′\|·min(1, dist)^{1/2} ≤ 0.72 |

- **No counterexample to (PIE) appeared.** The large-T formula was validated against the definition at T = 200, to about 10⁻⁴.
- **By derivation only:** Lemmas 4 and 5.
- **Authors' script:** `exact_checks.py` reproduces its claims.
- **Superseded output:** in `t04_lemma3.py` the rows with |ζ| ≥ 200, and in `t16_check.py` the "False", are precision artefacts. `t04b.py` and `t16b.py` replace them.
- **Run time:** some scripts exceeded a minute (`t14` 6 min, `t11` 2 min, the largest `t07` runs about 2 min), never with more than 6 worker processes.

My scripts are in `reviews/scripts_pie/`.

## (iv) Overall judgement

Theorem 1 is proved as written under the `task.md` definition, and the repairs are a few sentences each. If a judge insists on the literal Def. 5, these examples do not qualify, and nothing in Sections 0–4 covers that case.

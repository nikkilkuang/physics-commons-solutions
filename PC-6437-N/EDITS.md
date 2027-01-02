# Edits against the run's files

The files in `solution/` are files of the follow-up run PC-006437-s2 in their final form (2027-01-02); the
scripts `solution/code/*.py` are byte-identical to the run's. They have the changes listed here.
`SHA256SUMS.txt` gives the hashes of the shipped files.

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "fix" numbers refer to the list "Fixes
required before posting" of our review of the run's final files, "decision" numbers to our instructions for the
packaging, "audit" to the findings of our audit of the package. Words of ours inside a proof are marked in the text itself ("added during the preparation of this
submission"; in Parts A-C, which are the text of #18133, "of our submission #18133").

### 1. `solution/solution.md`: fix 3 (the title of the run named the results of #18047 and #18133 first)
Before:
```text
# PC-006437 in the strong readings: overlap costs mass, contact does not (`H > 0`), and for small overlaps near nondegenerate contacts a static vacuum exterior could attain the infimum only with exponentially large boundary curvature
```
After:
```text
# PC-006437 in the strong readings: for small overlaps near nondegenerate contacts, a static vacuum exterior could attain the infimum only with exponentially large boundary curvature
```

### 2. `solution/solution.md`: fix 1 (conditional framing; lead with the rigidity form), fix 4 ("prior run"), fix 3, decision 2 (attribution)
Before:
```text
**Claim: partial result.** What is new here relative to the prior run and to the accepted issue #16152, in the two strong readings (S) and (U) of the no-horizon condition and with exact data:
```
After:
```text
**Claim: partial result, conditional.** New here, relative to our accepted issues #18047 and #18133 and to the accepted issue #16152, in the two strong readings (S) and (U) of the no-horizon condition and with exact data, are Theorems N, N⁺, N⁺⁺, S and C with their corollaries (Parts D-I; item 1 below). They are a-priori estimates for static vacuum exteriors of small mass: they exclude attainment of the infimum by static vacuum exteriors of natural classes, but they do not decide attainment for any `F`. Their constants are not explicit, because the proofs are by contradiction.

*Rigidity form.* Let `F_0` be injective on the open ball, but not on `B̄`, with `H > 0` and nondegenerate contacts. Every static vacuum exterior with (S) or (U) of an `F` near `F_0`, with small positive mass `m`, has `∫_{∂M}u|S|² log(1 + |S|) >= 4π - ε` (Theorem N⁺⁺ (a)), `∫_{∂M}u|S|² <= Cm^{1/2}` and `‖A_M‖_{L^q(∂M)} >= exp(cm^{-1/2})` (Theorem N⁺⁺ (b)); there is no such exterior with `u >= θ` on `∂M` (Theorem N⁺). Item 1 states the consequences for the exteriors that attain the infimum, together with Theorems S and C:
```

### 3. `solution/solution.md`: fix 3, decision 2 (attribution) (the order d² is #18133's)
Before:
```text
the exact-data Bartnik infimum is positive, of the order `d²`, and it is not attained by any static vacuum exterior `(M,g,u)` whose boundary
```
After:
```text
the exact-data Bartnik infimum is positive, of the order `d²` (Theorems P and Q of #18133), and it is not attained by any static vacuum exterior `(M,g,u)` whose boundary
```

### 4. `solution/solution.md`: fix 4 (split the paragraph at line 5)
Before:
```text
(Theorem N⁺⁺). It is also not attained
```
After:
```text
(Theorem N⁺⁺).
   - It is also not attained
```

### 5. `solution/solution.md`: fix 4 (split the paragraph at line 5)
Before:
```text
in the sense of Theorem N⁺⁺ (c). In a static
```
After:
```text
in the sense of Theorem N⁺⁺ (c).
   - In a static
```

### 6. `solution/solution.md`: fix 4 (split the paragraph at line 5)
Before:
```text
degenerate contacts). If `F_d` and the exterior
```
After:
```text
degenerate contacts).
   - If `F_d` and the exterior
```

### 7. `solution/solution.md`: fix 3, decision 2 (attribution)
Before:
```text
2. *Value of the infimum (Theorems P, Q, 2, 3).*
```
After:
```text
2. *Value of the infimum (not new here: Theorems P, Q and the dichotomy are the results of #18133, Theorems 2 and 3 those of #18047).*
```

### 8. `solution/solution.md`: fix 3, decision 2 (attribution) (the contact answer is #18047's; the weak reading is answered there)
Before:
```text
This settles the question of PC-006437 (answer: yes) for all `F` with `H > 0` that are injective on the open ball.
```
After:
```text
Theorem 2 of #18047, with Theorem 1, settles the question of PC-006437 (answer: yes) for all `F` with `H > 0` that are injective on the open ball; in the weak reading of #18047 (no *single* immersed minimal sphere encloses `∂M`, free topology) the question is answered for all `F` (Section 1.3).
```

### 9. `solution/solution.md`: fix 4 ("this run", "prior run"), fix 3, decision 2 (attribution)
Before:
```text
*Relation to other Commons issues of the same project.* While this run was working, its results in item 2 were submitted to the Physics Commons: Theorems 1, 2, 3 in issue #18047 (accepted), Theorems P, Q and the dichotomy in issue #18133 (accepted; it says that attainment in the overlap case stays open). They are included here because Theorems N⁺ and N⁺⁺ build on them. (Theorems 2 and 3 were drafted in the prior run, and completed and reviewed in this one.) **Not contained in any Commons issue: Theorems N, N⁺, N⁺⁺, S and C** (Parts D-I).
```
After:
```text
*Relation to our earlier issues.* Theorems 1, 2 and 3 are the results of our accepted issue #18047 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437), Theorems P, Q and the dichotomy those of our accepted issue #18133 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P), which says that attainment in the overlap case stays open. They are restated here because Theorems N⁺ and N⁺⁺ build on them; the proofs of Theorem 1 (`theorem1.md`) and of Theorems P and Q (Parts A-C) are included as in #18133, those of Theorems 2 and 3 are in #18047. **Not contained in any Commons issue: Theorems N, N⁺, N⁺⁺, S and C** (Parts D-I).
```

### 10. `solution/solution.md`: fix 4 ("a separate, shorter proof" for "independent")
Before:
```text
Part D contains an independent and shorter proof
```
After:
```text
Part D contains a separate, shorter proof
```

### 11. `solution/solution.md`: fix 4 (split the paragraph of Corollary C at line 60)
Before:
```text
as in Theorem C.* (a)
```
After:
```text
as in Theorem C.*

(a)
```

### 12. `solution/solution.md`: fix 4 (split the paragraph of Corollary C at line 60)
Before:
```text
satisfies this inequality.* (b)
```
After:
```text
satisfies this inequality.*

(b)
```

### 13. `solution/solution.md`: fix 4 (split the paragraph of Corollary C at line 60)
Before:
```text
at all these points.* (c) *With
```
After:
```text
at all these points.*

(c) *With
```

### 14. `solution/solution.md`: fix 4 (split the paragraph of Corollary C at line 60)
Before:
```text
from `c`.* (d) *(No symmetry
```
After:
```text
from `c`.*

(d) *(No symmetry
```

### 15. `solution/solution.md`: fix 4 (split the paragraph of Corollary C at line 60)
Before:
```text
<= exp(K/d)`.* (e) *(The lapse
```
After:
```text
<= exp(K/d)`.*

(e) *(The lapse
```

### 16. `solution/solution.md`: fix 4 (split the paragraph after Corollary C)
Before:
```text
. (c) follows from (b) and Lemma I4:
```
After:
```text
.

(c) follows from (b) and Lemma I4:
```

### 17. `solution/solution.md`: fix 4 (split the paragraph after Corollary C)
Before:
```text
. Corollary C (b) contains Corollary S (b)
```
After:
```text
.

Corollary C (b) contains Corollary S (b)
```

### 18. `solution/solution.md`: fix 3, decision 2 (attribution) (Theorem 1 is #18047's, also #16152, §2)
Before:
```text
**Theorem 1 (rigidity; essentially known; all exteriors).**
```
After:
```text
**Theorem 1 (rigidity; essentially known; all exteriors; Theorem 1 of #18047, also #16152, §2).**
```

### 19. `solution/solution.md`: fix 3, decision 2 (attribution)
Before:
```text
**Theorem P (overlap; readings (S) and (U)).**
```
After:
```text
**Theorem P (overlap; readings (S) and (U); the result of #18133).**
```

### 20. `solution/solution.md`: fix 3, decision 2 (attribution)
Before:
```text
**Theorem Q (small overlaps; readings (S) and (U)).**
```
After:
```text
**Theorem Q (small overlaps; readings (S) and (U); the result of #18133).**
```

### 21. `solution/solution.md`: fix 3, decision 2 (attribution); `contact_case.md` is not part of this submission (as in #18133)
Before:
```text
**Theorem 2 (contact; readings (S) and (U)).** *Let `F` be of Case I, and let `H > 0`, or more generally let (A) or (B) of `contact_case.md` hold.
```
After:
```text
**Theorem 2 (contact; readings (S) and (U); the result of #18047).** *Let `F` be of Case I, and let `H > 0`, or more generally let (A) or (B) of #18047 (Theorem 2 of its `solution/strict_v2.md`) hold.
```

### 22. `solution/solution.md`: fix 3, decision 2 (attribution) (as in #18133)
Before:
```text
So `m_S(F) = m_U(F) = 0`, and the infimum is not attained by any exterior, static or not.*
```
After:
```text
So `m_S(F) = m_U(F) = 0`, and the infimum is not attained by any exterior, static or not.*

This is Theorem 2 of #18047, proved there in reading (S); reading (U) follows, because exteriors that satisfy (S) satisfy (U). It is not a result of this submission.
```

### 23. `solution/solution.md`: fix 3, decision 2 (attribution) (as in #18133)
Before:
```text
**Theorem 3 (an overlap class without exteriors; every reading).** *For the immersions `F_ε` (for all small `ε > 0`) of a thick shell with a thin tunnel and an overlapping finger (`contact_case.md`, Section 3) the data have no exterior at all.* (Here `H < 0` on the wall of the tunnel.)
```
After:
```text
**Theorem 3 (an overlap class without exteriors; every reading; the result of #18047).** *For the immersions `F_ε` (for all small `ε > 0`) of a thick shell with a thin tunnel and an overlapping finger (#18047, `solution/strict_v2.md`, Section 3) the data have no exterior at all.* (Here `H < 0` on the wall of the tunnel.) This is Theorem 3 of #18047.
```

### 24. `solution/solution.md`: fix 3, decision 2 (attribution)
Before:
```text
**Corollary (dichotomy).**
```
After:
```text
**Corollary (dichotomy; the result of #18133).**
```

### 25. `solution/solution.md`: fix 3, decision 2 (attribution) (as in #18133)
Before:
```text
*Proof.* Theorem 2 and Theorem P. ∎
```
After:
```text
*Proof.* Theorem 2 (#18047) and Theorem P. ∎
```

### 26. `solution/solution.md`: fix 4 (split the table cell at line 101; the details follow the table, in the run's words)
Before:
```text
| positive, `~ d²` (Theorems P, Q; #18133) | no attainment by static vacuum exteriors with `max_{∂M}|Ric_g| < exp(c/d)`, or with `|A_M| < exp(c/d)`, or with an `exp(-c/d)`-separated boundary, `d < d_1` (Theorem N⁺⁺; the bound for `A_M` is needed only near the contact points, if `|A_M| <= exp(K/d)` elsewhere with any fixed `K` and `d` is small depending on `K`: Corollary C (d)), or with `u >= θ` on `∂M`, `d < d_θ` (Theorem N⁺; it is enough that `u >= θ` at the points of `∂M` whose distance in `M` from the contact points is less than a fixed `ι > 0`, for `d < d(θ,ι)`: Corollary C (e)); **open** for static vacuum exteriors with none of these properties; if such an exterior attains the infimum and `d` is small, its energy is concentrated at the contact points (Theorem C); for an (S)-exterior with the reflection symmetry of `F_d` a condition near one curve far from the contact points is enough to exclude this (Corollary C (b), (c)) |
```
After:
```text
| positive, `~ d²` (Theorems P, Q; #18133) | no attainment by the static vacuum exteriors of (i) and (ii) below, for small `d`; **open** for static vacuum exteriors with none of these properties; see (iii) and (iv) |
```

### 27. `solution/solution.md`: fix 4 (split the table cell at line 101: its text, after the table)
Before:
```text
| Case I, neither (A) nor (B) (then `H > 0` fails) | (S), (U) | not known | **open** |
```
After:
```text
| Case I, neither (A) nor (B) (then `H > 0` fails) | (S), (U) | not known | **open** |

The row of the small overlaps in detail:
- (i) no attainment by static vacuum exteriors with `max_{∂M}|Ric_g| < exp(c/d)`, or with `|A_M| < exp(c/d)`, or with an `exp(-c/d)`-separated boundary, `d < d_1` (Theorem N⁺⁺; the bound for `A_M` is needed only near the contact points, if `|A_M| <= exp(K/d)` elsewhere with any fixed `K` and `d` is small depending on `K`: Corollary C (d));
- (ii) no attainment by static vacuum exteriors with `u >= θ` on `∂M`, `d < d_θ` (Theorem N⁺; it is enough that `u >= θ` at the points of `∂M` whose distance in `M` from the contact points is less than a fixed `ι > 0`, for `d < d(θ,ι)`: Corollary C (e));
- (iii) if a static vacuum exterior with none of these properties attains the infimum and `d` is small, its energy is concentrated at the contact points (Theorem C);
- (iv) for an (S)-exterior with the reflection symmetry of `F_d` a condition near one curve far from the contact points is enough to exclude this (Corollary C (b), (c)).
```

### 28. `solution/solution.md`: fix 4 ("prior run", `prior/`), fix 3, decision 2 (attribution)
Before:
```text
this was shown in the prior run, `prior/solution/solution.md`.
```
After:
```text
this is the weak-reading result of #18047 (`solution/solution.md` in its materials).
```

### 29. `solution/solution.md`: fix 4 ("prior run", `prior/`, the reviews R1, R2 of #18047), fix 3, decision 2 (attribution)
Before:
```text
*Relative to the prior run* (`prior/`): that run treated the weak reading (no *single* immersed minimal sphere encloses `∂M`, free topology). There a body can be hidden behind a handle, and the infimum is `0` for every noninjective `F` whose data have an exterior. Theorems P, Q, N, N⁺, N⁺⁺, S, C and the dichotomy are new. Theorems 2 and 3 were drafted in the prior run, but their reviews had not been finished; they have now been reviewed (`reviews/review_R1_theorem2.md`, `reviews/review_R2_theorem3.md`).
```
After:
```text
*Relative to our accepted issues #18047 and #18133.* #18047 proves Theorem 1, Theorem 2 (the contact case in reading (S): infimum `0`, not attained, for every `F` injective on the open ball with `H > 0`, and under (A) or (B)) and Theorem 3, and, in the weak reading (no *single* immersed minimal sphere encloses `∂M`, free topology), that the infimum is `0` whenever an exterior exists, because a body can be hidden behind a handle. #18133 proves Theorems P and Q and, with Theorem 2 of #18047, the dichotomy; it leaves attainment in the overlap case open. New here: Theorems N, N⁺, N⁺⁺, S and C with their corollaries. We do not claim the results of #18047 and #18133 again.
```

### 30. `solution/solution.md`: `comparison_16152.md` is not part of this submission (it is in #18133)
Before:
```text
*Relative to the accepted issue #16152* (`comparison_16152.md` gives the details; its theorems are marked with #):
```
After:
```text
*Relative to the accepted issue #16152* (its theorems are marked with #):
```

### 31. `solution/solution.md`: fix 3, decision 2 (attribution) (the comparison of P, Q and 2 with #16152 is #18133's; the credit for Theorem Q stays)
Before:
```text
- #Theorem 2 bounds the distance of two points with the same image by `C_bΛ^{11}√m` if `B̄ ∪ M` has global coordinates in which the metric is `Λ`-bi-Lipschitz to `δ`. As `Λ` is not controlled by the data `(γ,H)`, this gives no positive lower bound for the infimum. Theorem P has no such hypothesis; its bound depends only on `F`, has the same exponent (`depth <= C√m`), and is valid for all exteriors that satisfy (S) or (U). (#Theorem 2 also bounds the distance of boundary points with the same image and allows horizons for finite `Λ`; Theorem P says nothing about that.)
- #Theorem 1 gives infimum `0` for contact immersions that can be opened by locally rigid fields. Theorem 2 covers all contact immersions with `H > 0`, for example a hook around a rod, where no such field exists.
- Theorem Q (two-sided bound) has no counterpart there as a statement. The construction of its upper bound is the method of the proof of #Theorem 1 (see the credit in Part C).
```
After:
```text
- The comparison of Theorems P and Q (#18133) and of Theorem 2 (#18047) with #Theorem 1 and #Theorem 2 is in #18133 (Section 1.4 and `solution/comparison_16152.md` of its materials). The construction of the upper bound in Theorem Q is the method of the proof of #Theorem 1 (see the credit in Part C).
```

### 32. `solution/solution.md`: fix 4 ("this run"); the sentence is merged into the paragraph on #18047 and #18133 above
Before:
```text
*Relative to #18047 and #18133* (submitted from the files of this run): Theorems N, N⁺, N⁺⁺, S and C. #18133 leaves attainment in the overlap case open.
```
After:
```text
(deleted)
```

### 33. `solution/solution.md`: fix 3, decision 2 (attribution) (this paragraph concerns Parts A-C)
Before:
```text
*Relative to other work.* The key lemma (Part B)
```
After:
```text
*Relative to other work.* For Parts A-C (#18133): the key lemma (Part B)
```

### 34. `solution/solution.md`: fix 3 (the conformal identity is classical; only its use is new)
Before:
```text
whose Ricci tensor is `2dlog u⊗dlog u`.
```
After:
```text
whose Ricci tensor is `2dlog u⊗dlog u` (this identity for static vacuum metrics is classical; new is only the way it is used here).
```

### 35. `solution/solution.md`: decision 5 (`novelty_check.md` is not shipped; the searches are in the Notes)
Before:
```text
The novelty checks of 2027-01-01 and 2027-01-02 are in `novelty_check.md`.
```
After:
```text
The searches for related work are summarised in `README.md` and in the Notes of the submission (the run's file `novelty_check.md` is not included).
```

### 36. `solution/solution.md`: fix 3, decision 2 (attribution); `contact_case.md` is not part of this submission
Before:
```text
- `theorem1.md`: proof of Theorem 1. `contact_case.md`: Theorems 2 and 3 with proofs.
```
After:
```text
- `theorem1.md`: proof of Theorem 1 (as in #18047 and #18133). Theorems 2 and 3 with proofs: #18047, `solution/strict_v2.md`.
```

### 37. `solution/solution.md`: decision 5 (files not shipped)
Before:
```text
- `comparison_16152.md`, `novelty_check.md`; `code/`: scripts for the numerical and symbolic checks (Section 1.6).
```
After:
```text
- `code/`: scripts for the numerical and symbolic checks (Section 1.6).
```

### 38. `solution/solution.md`: fix 4 (the R1-R28 history and "not independent in a stronger sense" replaced by three sentences)
Before:
```text
Every proof was read by reviewing subagents that were asked to find the gap. They are instances of the same model as the author, each with a fresh context; they are not independent in a stronger sense. Theorem P: R4 (an earlier form), R5 (Sections 1-2), R6 (statement and Section 3), R8a (Section 4, exteriors that are not orientable); Lemma NT: R3a, R3b; Lemma NT′: R5, R8a; Theorem 2: R1; Theorem 3: R2; Theorem Q: R7; Theorem N: R9 (an earlier form; it found a false step in the proof of Lemma 2, which was replaced) and R10 (the repaired form); Theorem N⁺: R11a (Part E, Sections 0-3) and R11b (Sections 4-6). Review R8b read the assembled text of Parts A-D, `theorem1.md`, `contact_case.md` and an earlier form of this header. None of these reviews found a fatal or major gap in the final form; the minor points were repaired. Theorem N⁺⁺ (Part F): first round R12a (Sections 0-3 and 5), R12b (Section 4), R12c (Section 6 in an earlier form), R12d (Section 7 in its first form); after the repairs a second round with new reviewers, R13a (Sections 0, 1, 6, 7) and R13b (Theorem L: Sections 0-5), which found no fatal and no major gap. After that the proof of Proposition 11 (Section 6) was replaced by a new one, which gives the exponent ½ instead of smaller ones; the new Section 6 was reviewed by R14 (no gap; 7 minor points). Part G: R15 (no gap; 2 minor points). Theorem S (Part H): R16 and R17a (a first form, which is now part (b); no gap, minor points), R18 (present form, parts (a) and (b); no gap, 2 minor points). Theorem C and Corollary C (Part I): R19 (Sections I.1-I.5; no gap; 1 minor point, 6 cosmetic ones), R20 (Section I.6, exteriors that are not orientable; no gap; 1 minor point, 5 cosmetic ones), R23 (Section I.7, Corollary C (c); no gap; 1 minor point, 4 cosmetic ones, repaired), R24 (Corollary C (d); no gap; 2 minor points, 2 cosmetic ones, repaired), R26a and R26b (Section I.8, Theorem C′, one half each; no gap; 7 minor points, 6 cosmetic ones, repaired), R27 (Section I.8, the form with the single condition (8.1) and Corollary C (e); no gap; 4 minor points, 3 cosmetic ones, repaired), R28 (the final text of Section I.8, and what the header,  and the other files say about Corollary C (e); no error in Section I.8; 5 minor points, 5 cosmetic ones, corrected). R17b, R21 and (after the last additions) R25 compared the header, `README.md` and the other files with each other and with the theorems of the parts. (R21 found four and R25 three sentences in the summaries, not in the parts, that were too strong or wrong as written, and smaller points; all corrections are included.) The minor points of R13a, R13b, R14, R15, R16, R17a, R18, R19 and R20 were repaired (one or a few lines each). The repairs that were made in Parts E-I after the last review of a part (92 changed passages, listed in `reviews/input_R22/changes.md`; not the later repairs in Section I.7 after R23 and R24) were then read by two further reviewers, R22a (Parts E, F) and R22b (Parts G, H, I, header, README): no fatal and no major finding, 2 minor points (order of the quantifiers in Lemma 11a of Part F; the meaning of "contains the end" in Section G.1) and 8 cosmetic ones, all corrected. Verdicts and repairs: `reviews/`.
```
After:
```text
Every proof was read by reviewing subagents of the run, which were asked to find the gap. They are the same model as the author, each with a fresh context and a brief written by the run; they are not independent. None of them found a fatal or major gap in the final form of the text it read (a review of an earlier form of Part D found a false step in the proof of its Lemma 2, which was replaced, and comparisons of the summaries with the parts found sentences that said too much, which were corrected); the minor points were repaired. Their sessions are in `trace/subagents/` of the materials; their reports are not included.
```

### 39. `solution/solution.md`: fix 4 (split the paragraph at line 140)
Before:
```text
(Corollary C (e)). For (S)-exteriors
```
After:
```text
(Corollary C (e)).

   For (S)-exteriors
```

### 40. `solution/solution.md`: fix 4 (split the paragraph at line 140)
Before:
```text
excluded for symmetric (S)-exteriors. What a static
```
After:
```text
excluded for symmetric (S)-exteriors.

   What a static
```

### 41. `solution/solution.md`: fix 4 (split the paragraph at line 140)
Before:
```text
grows like a logarithm. We expect
```
After:
```text
grows like a logarithm.

   We expect
```

### 42. `solution/solution.md`: fix 4 (split the paragraph at line 140)
Before:
```text
is an affine function. To turn
```
After:
```text
is an affine function.

   To turn
```

### 43. `solution/solution.md`: fix 4 (split the paragraph at line 140)
Before:
```text
matters here. We do not know
```
After:
```text
matters here.

   We do not know
```

### 44. `solution/solution.md`: fix 3, decision 2 (attribution); `contact_case.md` is not part of this submission (as in #18133)
Before:
```text
2. **Case I when neither (A) nor (B) of `contact_case.md` holds.**
```
After:
```text
2. **Case I when neither (A) nor (B) of #18047 holds.**
```

### 45. `solution/solution.md`: fix 3, decision 2 (attribution); `contact_case.md` is not part of this submission (as in #18133)
Before:
```text
(`contact_case.md`, remark at the end of 2.16)
```
After:
```text
(#18047, `solution/strict_v2.md`, remark at the end of 2.16)
```

### 46. `solution/solution.md`: decision 4 (Parts A-C as shipped in #18133; both names of the proposition are correct)
Before:
```text
We use [DS, Proposition 3.5] (arXiv 2302.07414)
```
After:
```text
We use [DS, Proposition "regular subregion", Section 3] (arXiv 2302.07414)
```

### 47. `solution/solution.md`: decision 4 (Parts A-C as shipped in #18133; its mark names #18133)
Before:
```text
The maximum principles used here are those of B. White, *The maximum principle for minimal varieties of arbitrary codimension*, arXiv:0906.0189: Theorem 1 for `g_n` (strongly mean convex boundary) and Theorem 4 for `g` (each component of the boundary), as in #5950, Lemma 4.5.
```
After:
```text
[Added during the preparation of our submission #18133: the two maximum principles used here are those of B. White [Wh], as applied in #5950, Lemma 4.5. For `g_n` the boundary is strongly 2-convex, and a cycle of least `g_n`-area minimises area to first order, so its support does not meet `∂Ω` [Wh, Theorem 1]; and a stationary integral varifold in a manifold whose boundary is mean convex and connected either does not meet the boundary or contains all of it, with vanishing mean curvature there, and it splits into a part on the boundary and a part disjoint from it [Wh, Theorem 4], applied to each component `S_j` as in #5950, Lemma 4.5.]
```

### 48. `solution/solution.md`: decision 4 (Parts A-C as shipped in #18133; its mark names #18133)
Before:
```text
*Credit.* The construction in Section 2 follows the proof of Theorem 1 of the accepted Physics Commons issue #16152 (its §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (its (8)-(9)); the supported right inverse of the double divergence of [MOT]; the `|x|²` test for closed minimal surfaces (its §4.3). Here it is applied to `C³`-perturbations `F_d` that overlap.
```
After:
```text
*Credit.* [Added during the preparation of our submission #18133.] The construction in C.2 follows the proof of Theorem 1 of the accepted Physics Commons issue #16152 (its §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (its (8)-(9)); the supported right inverse of the double divergence of [MOT]; and the `|x|²` test for closed minimal surfaces (its §4.3). Here it is applied to `C³`-perturbations `F_d` that overlap. `F_0` satisfies condition (1) of #16152 with `A = 0` and `c = -A_1n_i` near `p_i` (Step 1).
```

### 49. `solution/solution.md`: fix 4 / review Question 2 (an internal path of the run, also in #18133's text)
Before:
```text
(file `sources/commons/m5950/proof.md`, Sections 2.4 and 3)
```
After:
```text
(its materials, `proof.md`, Sections 2.4 and 3)
```

### 50. `solution/solution.md`: fix 2, decision 3 (label: the local form of (K2) is argued)
Before:
```text
which is a contradiction for the same reason as there.
```
After:
```text
which is a contradiction for the same reason as there. [Label added during the preparation of this submission: this local form of (K2) is an adaptation of [AKKLT, Section 3.2] that is sketched here, not proved in full.]
```

### 51. `solution/solution.md`: fix 2, decision 3 (complete the Remark after Lemma E.2 with all uses of u >= θ; list of our review, checked against the text)
Before:
```text
*Remark.* In Step 3 we have used the lower bound `u_j >= θ` in order to get that `S_j`, `∂_νû_j`, `∇_Σû_j` tend to 0 in `L^2`.
```
After:
```text
*Remark.* In Step 3 we have used the lower bound `u_j >= θ` in order to get that `S_j`, `∂_νû_j`, `∇_Σû_j` tend to 0 in `L^2`. [Added during the preparation of this submission: the lower bound `u_j >= θ` (on `M_j`, by the maximum principle) is also used in Lemma 1 (ii), in Lemmas 4, 5 and 7, in Proposition 11 (`c_∞ >= θ`), in Lemma 12 and in Section 6. Section I.8, Step 2, says how these uses are localised for Corollary C (e).]
```

### 52. `solution/solution.md`: fix 2, decision 3 (label: the localisation of Part E in Section I.8 is argued)
Before:
```text
This is the result of Sections E.2-E.5. We show that these sections are local.
```
After:
```text
This is the result of Sections E.2-E.5. We show that these sections are local. [Label added during the preparation of this submission: this step is argued by the list of changes (a)-(f) below, not written out in full.]
```

### 53. `solution/solution.md`: fix 4 ("this run", "prior run", `sources/`, `prior/sources/`)
Before:
```text
Opened in this run or in the prior run (arXiv versions; copies of the sources are in `sources/` and `prior/sources/`):
```
After:
```text
Opened by the run or by our first run on PC-6437 (arXiv versions; the run's copies of the sources are not part of this submission):
```

### 54. `solution/solution.md`: fix 4, decision 4 (credit D. Stern through [DS], whose introduction was opened)
Before:
```text
Section 3 is used in Part A, Section 3; Theorem 1.4 is quoted for comparison.
```
After:
```text
Section 3 is used in Part A, Section 3; Theorem 1.4 is quoted for comparison. It builds on the proof of the positive mass theorem in [BKKS], which uses level sets of harmonic maps, a method of D. Stern (see the introduction of [DS]).
```

### 55. `solution/solution.md`: fix 4, decision 4 (arXiv 0907.1193 was not opened: deleted)
Before:
```text
 (R. Beig, G. W. Gibbons, R. M. Schoen, *Gravitating opposites attract*, arXiv 0907.1193: only the abstract was read.)
```
After:
```text
(deleted)
```

### 56. `solution/solution.md`: `comparison_16152.md` is not part of this submission
Before:
```text
; review issue #16837. Compared in `comparison_16152.md`.
```
After:
```text
; review issue #16837. Compared in Section 1.4 and, for Theorems P, Q and 2, in #18133 (`solution/comparison_16152.md` of its materials).
```

### 57. `solution/solution.md`: as in #18133 (#5950 is AI-produced)
Before:
```text
its Lemmas 4.3 and 4.5 are quoted in Parts A and B.
```
After:
```text
its Lemmas 4.3 and 4.5 are quoted in Parts A and B. It is an AI-produced and AI-checked Commons result.
```

### 58. `solution/solution.md`: fix 4 ("this run"), fix 3, decision 2 (attribution); pinned materials
Before:
```text
- Physics Commons issues #18047 (accepted), <https://github.com/OpenRSI-Foundation/physics-commons/issues/18047>, and #18133 (accepted), <https://github.com/OpenRSI-Foundation/physics-commons/issues/18133>: earlier submissions from the files of this run (Theorems 1, 2, 3; Theorems P, Q).
```
After:
```text
- Physics Commons issues #18047 (accepted), <https://github.com/OpenRSI-Foundation/physics-commons/issues/18047>, materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437, and #18133 (accepted), <https://github.com/OpenRSI-Foundation/physics-commons/issues/18133>, materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P: our earlier submissions on PC-6437 (Theorems 1, 2, 3 and the weak reading; Theorems P, Q and the dichotomy). The references of Theorems 2 and 3 are listed in #18047, `solution/strict_v2.md`, Section 4.
```

### 59. `solution/solution.md`: fix 4 (align the [BKKS] wording with #18133; the unopened work it refers to is not named)
Before:
```text
The source was opened only for Proposition 2.1 and its proof (definition of the exterior region, used in Part G); its mass inequality is used as quoted in [DS] and #5950. It refers to G. Huisken, T. Ilmanen, *The inverse mean curvature flow and the Riemannian Penrose inequality*, J. Differential Geom. 59 (2001), Lemma 4.1, which was not opened.
```
After:
```text
Theorem 1.2 (the mass inequality on the exterior region with Neumann conditions), used as quoted in [DS] and #5950; Proposition 2.1 and its proof (the definition of the exterior region), used in Part G.
```

### 60. `solution/solution.md`: `contact_case.md` is not part of this submission (its references are listed in #18047)
Before:
```text

- The references of `contact_case.md` are listed there.
```
After:
```text
(deleted)
```

### 61. `solution/solution.md`: fix 4, decision 4 (arXiv 1908.09754 was not opened: deleted; Stern is credited through [DS])
Before:
```text


Quoted through [DS] or #5950, original not opened: D. Stern, *Scalar curvature and harmonic maps to S^1*, arXiv 1908.09754.
```
After:
```text
(deleted)
```

### 62. `solution/theorem1.md`: fix 4 ("prior run", `prior/`)
Before:
```text
This is Section 1 of the solution of the prior run (`prior/solution/solution.md`), reviewed there,
```
After:
```text
This is Section 1 of the solution of our first run on PC-6437 (#18047, `solution/solution.md` in its materials), reviewed there,
```

### 63. `solution/solution.md`: coordinator decision 7 (no bibliographic entry for a work that was not opened)
Before:
```text
By the weak Harnack inequality for nonnegative supersolutions ([GT, Theorem 8.18], with `n = 2`, `p = 1`, `q = 4`)
```
After:
```text
By the weak Harnack inequality for nonnegative supersolutions (a standard result; in dimension `n = 2`, with the `L^1` mean on the left and the inhomogeneous term in `L^2`) [citation of a source that was not opened replaced during the preparation of this submission]
```

### 64. `solution/solution.md`: coordinator decision 7 (no bibliographic entry for a work that was not opened)
Before:
```text
in Part E: [GT] D. Gilbarg, N. S. Trudinger, *Elliptic partial differential equations of second order*, Theorem 8.18 (weak Harnack inequality), and the `L^p` and Schauder estimates;
```
After:
```text
in Part E: the weak Harnack inequality for nonnegative supersolutions, and the `L^p` and Schauder estimates;
```

### 65. `solution/code/README.md`: decision 5 (pinned versions; no numba: `jets.py` is not included)
Before:
```text
Requirements: Python 3 with numpy, scipy, sympy, mpmath; `numba` for the scripts that import `jets.py`.
```
After:
```text
Requirements: Python 3 with numpy, scipy, sympy, mpmath (the versions of our re-run are pinned in `requirements.txt`).
```

### 66. `solution/code/README.md`: decision 5 (the script for `comparison_16152.md`, #18133, is not included)
Before:
```text
| `check_hook_example.py` | `comparison_16152.md`: the hook around a rod; `H > 0` and failure of condition (1) of #16152 |
```
After:
```text
(deleted)
```

### 67. `solution/code/README.md`: decision 5 (the scripts for `contact_case.md`, Theorems 2 and 3 of #18047, are not included)
Before:
```text
| `check_collar_formula.py`, `collar_local_test.py`, `collar_kappa_test.py`, `collar_rigid_test.py`, `collar_global_test.py`, `collar_global_rigid_test.py` (with `jets.py`) | `contact_case.md`, Section 2: scalar curvature and boundary data of the collars |
| `sealed_cavity_example.py` | `contact_case.md`, Section 2.16: example of a sealed cavity |
| `neck_geometry.py`, `neck_profile.py`, `closing_curve_enclosure.py` (interval arithmetic) | `contact_case.md`, Section 3: geometry of the tunnel and of the capping curves |
| `capillary_second_variation.py` | `contact_case.md`, Section 3: second variation with variable contact angle |
```
After:
```text
(deleted)
```

### 68. `solution/code/README.md`: decision 5 (the exception concerns a script that is not included)
Before:
```text
The scripts support the proofs; no proof depends on a floating-point computation, except where `contact_case.md` says that an enclosure by interval arithmetic is used (`closing_curve_enclosure.py`).
```
After:
```text
The scripts support the proofs; no proof depends on a floating-point computation.
```

### 69. `solution/code/run_all.sh`: decision 5 (only the scripts that are included)
Before:
```text
check_nt_exponents check_theoremQ check_static_identities check_theoremN_identities check_theoremN_example_caps check_hook_example check_collar_formula collar_local_test collar_kappa_test collar_rigid_test collar_global_test collar_global_rigid_test sealed_cavity_example neck_geometry neck_profile closing_curve_enclosure capillary_second_variation check_slab
```
After:
```text
check_nt_exponents check_theoremQ check_static_identities check_theoremN_identities check_theoremN_example_caps check_slab
```

### 70. `solution/solution.md`: audit M2 (Section 1, item 1: Corollary C (e) stated without its label)
Before:
```text
for `d < d(θ,ι)`: Corollary C (e)), or if `∂M` keeps
```
After:
```text
for `d < d(θ,ι)`: Corollary C (e) [Label added during the preparation of this submission: argued, not written out in full; Section I.8, Step 2.]), or if `∂M` keeps
```

### 71. `solution/solution.md`: audit M2 (Section 1.2, after Corollary C: (e) stated without its label)
Before:
```text
(e) follows from Theorem C and a local version of Theorem N⁺ (Theorem C′, Section I.8); nothing is assumed about the points of `∂M` that are not close to the contact points in `M`.
```
After:
```text
(e) follows from Theorem C and a local version of Theorem N⁺ (Theorem C′, Section I.8); nothing is assumed about the points of `∂M` that are not close to the contact points in `M`. [Label added during the preparation of this submission: the proof of Theorem C′ localises Part E by a list of changes (Section I.8, Step 2) that is not written out in full; so (e) is argued, not proved in full.]
```

### 72. `solution/solution.md`: audit M2 (Section 1.3 (ii): Corollary C (e) stated without its label)
Before:
```text
for `d < d(θ,ι)`: Corollary C (e));
```
After:
```text
for `d < d(θ,ι)`: Corollary C (e) [Label added during the preparation of this submission: argued, not written out in full; Section I.8, Step 2.]);
```

### 73. `solution/solution.md`: audit M2 (Section 1.7, item 1 (a): Corollary C (e) stated without its label)
Before:
```text
`‖A_M‖_{L^q} > exp(c/d)` for small `d` (Corollary C (e)).
```
After:
```text
`‖A_M‖_{L^q} > exp(c/d)` for small `d` (Corollary C (e) [Label added during the preparation of this submission: argued, not written out in full; Section I.8, Step 2.]).
```

### 74. `solution/solution.md`: audit M2 (Section I.8: the label next to the statements of Theorem C′ and Corollary C (e))
Before:
```text
In this section `d_M` is the distance in `(M,g)`; discs in `∂M = Σ` and `P_ϱ` are those of `γ`. "E.(2.1)", "Lemma E.2", … are the formulas and lemmas of Part E.
```
After:
```text
In this section `d_M` is the distance in `(M,g)`; discs in `∂M = Σ` and `P_ϱ` are those of `γ`. "E.(2.1)", "Lemma E.2", … are the formulas and lemmas of Part E. [Label added during the preparation of this submission: Theorem C′, and with it Corollary C (e), is argued, not proved in full: Step 2 of the proof localises Sections E.2-E.5 by a list of changes that is not written out.]
```

### 75. `solution/solution.md`: audit m4 (References: [AJ19] says what it is cited for)
Before:
```text
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755, <https://arxiv.org/abs/1611.08755>.
```
After:
```text
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755, <https://arxiv.org/abs/1611.08755>. Section 4 (the proof of its Theorem 1.2 and its Remark 4.4) is the argument of Theorem 1 in `theorem1.md`; its convention on surrounding horizons is reading (S).
```

## 2. Parts A-C

Parts A-C of `solution/solution.md` (Theorem P, the no-touching lemma, Theorem Q) are the text shipped in our
submission #18133 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P,
`solution/solution.md`), checked by the build script, with two differences: its two marks "[Added during the
preparation of this submission" now read "of our submission #18133", and the internal file path of #5950's
proof (edit above) is replaced. The run's final text of Parts A-C differs from #18133's in three passages that
take over wording of #18133 (the name of [DS, Proposition 3.5], the citation of [Wh] in Part B, Section 8, and
the credit paragraph of Part C); the edits above replace them by #18133's text.

## 3. Header notes

`solution/solution.md`, `solution/theorem1.md` and `solution/code/README.md` have a header note above the run's
text (separated by a line); the scripts have none.

## 4. New files

`README.md`, `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/code/requirements.txt`,
`solution/code/expected_last_lines.txt`, `trace/`.

## 5. Not included

- The run's `solution/contact_case.md` (Theorems 2 and 3, the results of #18047, proved in its
  `solution/strict_v2.md`), `solution/comparison_16152.md` (shipped in #18133), `solution/novelty_check.md` (our
  searches are in `README.md` and in the Notes of the submission) and `solution/parts/` (the header and the
  references of `solution.md`).
- From the run's `solution/code/`: `check_hook_example.py`, `check_collar_formula.py`, `collar_local_test.py`, `collar_kappa_test.py`, `collar_rigid_test.py`, `collar_global_test.py`, `collar_global_rigid_test.py`, `jets.py`, `sealed_cavity_example.py`, `neck_geometry.py`, `neck_profile.py`, `closing_curve_enclosure.py`, `capillary_second_variation.py` (the scripts for
  `contact_case.md` and `comparison_16152.md`, and the module that only they use), and the outputs `out/`.
- The run's `README.md`, `log.md`, `plan.md`, `status.json`, `task.md`, `drafts/` (Parts A-I are built from them;
  earlier versions and backups), `explore/` (notes and scripts on the open case), the top-level `code/` (editing,
  build and search scripts) and `reviews/` (the reports of the run's reviewing subagents and their input copies;
  their sessions are in `trace/subagents/`).
- `sources/` (third-party texts and saved search answers).
- The first run's folder, which the follow-up run had as `prior/`: its files and its trace are in #18047's materials.

> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review of the last changes (status paragraph, rule (b⁺) in Remark 1, wording changes)

Date: Fri Jan  1 06:21:49 UTC 2027 (`date -u`; started Fri Jan 1 06:13 UTC 2027). Fresh-context review by an AI agent. Files: `solution/solution.md` as of 06:13 UTC (identical to the concatenated parts) and the diffs in `scratch/consist/`.

## Verdict

**Correct after minor changes.** The mathematical claims about (b⁺) are true: (b⁺) ⇒ (b), (b⁺) ⇒ (a), the exteriors X_{r,ε} obey (b⁺), and the limit for (b⁺) is √(μ(p)²−|J(p)|²) for all data, including μ(p) = |J(p)|. I found no counterexample and no gap in the argument.
But the *definition* of (b⁺) leaves the normal undefined for some surfaces, and with the wrong choice no exterior obeys the rule (changes 1–3). In the other changes I found one sentence that contradicts Theorem 4.1 when read literally (change 4) and one inaccurate credit (change 5). No theorem, proof or constant changes, and the result stays "partial".

## Task 1: attempts to break the paragraph on (b⁺)

* **Sign and normal: the weak point.** See change 1. With "T = ∂U, U on one side, normal into U" everything below holds. U need not be assumed connected: if T ≠ ∂X is admissible for U, then so is ∂U_0 for the component U_0 of U that contains the end.
* **(b⁺) ⇒ (b): true.** |H_S| = |tr_SK| gives H_S ≤ |tr_SK| for both normals, so only the choice of U matters (change 2). U ⊂ int X because S separates and S∩∂X = ∅; ∂U is not empty because X is connected.
* **The hull for every X ∈ 𝒳_r: true without (h1)–(h4).** I went through Step 0 line by line. Used: ∂X compact, one asymptotically flat end (large spheres have H > 0, so a minimizer exists), a smooth extension to the collar N, the calibration field Z and submodularity for (4.1). (4.1) makes E_0 an almost minimizer, so T is C^{1,1/2}, embedded, without singular points. T∖∂X is free, hence smooth and minimal. (h1) enters only through the sign of H_S in (4.2), which is not used here (and it holds anyway for small r). (h2)–(h4) are not used.
* **|T| < |∂X|: true.** If S' separates (and possibly touches ∂X) with |S'| < |∂X|, let U' be the component of X∖S' that contains the end. U' has no point and no limit point on ∂X∖S', so F := X^+∖U' ⊃ N is a competitor with |∂F| ≤ |S'|. So A_0 < |∂X|.
* **T∖∂X empty: impossible for T ≠ ∂X.** A closed surface T ⊂ ∂X is open and closed in the connected surface ∂X, so T = ∂X. Hence max s > 1 in X_{r,ε}, and T is C² near a maximum of s, which is all that Step 4 of Section 2 needs.
* **Non-orientable X, disconnected T: no problem** after change 1. T = ∂E_0 is two-sided as a boundary. It may be disconnected, so (b⁺) has to allow this. T ⊃ ∂X is allowed too (for example T = ∂X ⊔ T_2, a horizon next to ∂X); X_{r,ε} contains no such T either, by the same maximum argument.
* **a = |b|, order of the infima: no problem.** The class for (b⁺) lies in the class for (a), so the infimum is ≥ m_B^{(a)}(S_r) for each small r. It contains X_{r,ε} for r < r_ε, so limsup_{r→0} ≤ √(E_ε²−|P_ε|²)/V for each fixed ε, and then ε → 0. Theorem 2.1 and Corollary 3.2 both include a = |b|.

## Required changes

Line numbers and old texts refer to `solution.md` as of 06:13 UTC; there each old text occurs exactly once (also in the named part), and all five changes fit (tested on copies).

**State at the end of this review:** at 06:21:16 UTC, while I was finishing, the run applied changes 1–4 word for word, change 5 in its own wording (it names arXiv:1609.09460 directly), and optional suggestion 1. I re-read these passages in the new `solution.md` (identical to the concatenated parts): they are correct. No required change is left. The old texts below therefore no longer occur in `solution.md`.

**1. `solution/solution.md` line 792 (= `parts/04_lower_b.md` line 396)** [definition of (b⁺): the normal is not defined]
As written, "normal pointing away from ∂X" has no meaning for a component of T that does not enclose ∂X, and the choice matters. Take T = ∂X ⊔ Σ with a small round sphere Σ ⊂ int X: T ≠ ∂X, T contains ∂X, hence separates, and is smooth. With the inner normal H_Σ ≈ −2/ϱ ≤ |tr_ΣK|, so *no* exterior, and in particular no X_{r,ε}, would obey (b⁺). One-sided components (X non-orientable) have no global normal at all. The formulation of Lemma 4.3(a) (T = ∂U, normal into U) removes this. The added parenthesis is what justifies the sentence "exists only because … touch": (b⁺) differs from (b) also by "≤" instead of "=", and Lemma 4.3(a) shows that this makes no difference for surfaces in int X.

Old:
```text
Consider the stronger rule (b⁺): X contains no closed embedded C¹ surface T ≠ ∂X that separates ∂X from infinity (it may touch ∂X), is C² away from ∂X and satisfies H_T ≤ |tr_TK| on T∖∂X (normal pointing away from ∂X).
```
New:
```text
(For surfaces in int X the condition H ≤ |tr K| excludes no more exteriors than H² = (tr K)², by Lemma 4.3(a).) Consider the stronger rule (b⁺): there is no open set U ⊂ int X, U ⊃ {|x| > ϱ} for some ϱ, whose boundary T = ∂U in X is a closed embedded C¹ surface ≠ ∂X (it may touch ∂X and may be disconnected) such that U lies on one side of T, T is C² away from ∂X, and H_T ≤ |tr_TK| on T∖∂X for the normal pointing into U.
```

**2. `solution/solution.md` line 793 (= `parts/04_lower_b.md` line 397)** [the two implications, adapted to change 1]
(i) A surface S that violates (b) may have components that are not part of a boundary ∂U with U on one side; they have to be dropped. (ii) Step 0 is written inside the proof of Prop. 4.4, under (h1)–(h4); here it is used for every X ∈ 𝒳_r. This is legitimate (Prop. 4.6 says the same), but it has to be said.

Old:
```text
Then (b⁺) implies rule (b), and it implies rule (a): if ∂X is not area outer-minimizing, the hull T = ∂E_0 of Step 0 in Section 4.3 has |T| < |∂X|, so T ≠ ∂X, and H_T = 0 on T∖∂X by (4.2).
```
New:
```text
Then (b⁺) implies rule (b): if S violates rule (b), let U be the component of X∖S that contains the end, together with those components of S that have it on both sides; then ∂U ⊂ S violates (b⁺), because |H_S| = |tr_SK|. And (b⁺) implies rule (a): if ∂X is not area outer-minimizing, the hull T = ∂E_0 of Step 0 in Section 4.3 (what is used of Step 0 here does not need (h1)–(h4)) has |T| < |∂X|, so T ≠ ∂X, and H_T = 0 on T∖∂X by (4.2); take U = X∖E_0.
```

**3. `solution/solution.md` line 793 (= `parts/04_lower_b.md` line 397)** [sign at the maximum of s, adapted to change 1]
Step 4 of Section 2 uses the normal ∇s/|∇s|. One has to say why this is the normal of (b⁺) at the maximum.

Old:
```text
on a surface T ≠ ∂X as above, max s > 1, and at a point where s is maximal H_T > |tr_TK|, as in Step 4 of Section 2.
```
New:
```text
on a surface T ≠ ∂X as above, s_0 := max s > 1. The connected set {s > s_0} does not meet T, so it lies in U, and at a point where s = s_0 the normal into U is ∇s/|∇s|. There H_T > |tr_TK|, as in Step 4 of Section 2.
```

**4. `solution/solution.md` line 797 (= `parts/04_lower_b.md` line 401)** [Remark 2, contradicts Theorem 4.1 when read literally]
Theorem 4.1 covers exteriors with |tr K|r³ of order log(1/r) and larger: in (ii) K is arbitrary, in (i) only R_g is restricted. There contact is excluded with surfaces H = 0, without K, and from the small enclosing area alone (Prop. 4.4, 4.6). The sentence says that this is impossible; the clause added now ("and only if the small mass itself is used as well") makes the conflict sharper. What is meant is the case R_g ≈ −κ² of the preceding sentences, without control of the metric. Remark 6 has the right qualifier ("Without such a condition this is not enough").

Old:
```text
and contact can then only be excluded with the help of K, that is,
```
New:
```text
and, if the metric near S_r satisfies neither the condition of 𝒜_r nor that of ℬ_r, contact can then only be excluded with the help of K, that is,
```

**5. `solution/solution.md` line 9 (= `parts/01_setup.md` line 9)** [status paragraph, credit for the time-symmetric limit]
McCormick's survey, cited in the same sentence, says that Wiygul was the first to examine this limit in an *earlier* paper (Commun. Math. Phys. 358 (2018) 269–293) and calls arXiv:2110.12771 the "subsequent paper" that improves the higher order terms (`sources/2401.05128/src`, lines 314–320). arXiv:2110.12771 itself obtains m_B = Rr³/12+O(r⁵) as an immediate consequence of known inequalities; its new result is the fifth-order upper bound. Also, "these four boundary data" refers to nothing at this place. (If the 2018 paper itself is opened, cite it directly; `sources/search/search1.txt` lists it as arXiv:1609.09460.)

Old:
```text
(definition by these four boundary data); the time-symmetric case of the limit is due to D. Wiygul, arXiv:2110.12771.
```
New:
```text
(definition by the four boundary data of Section 0). The time-symmetric case of the limit goes back to D. Wiygul, Commun. Math. Phys. 358 (2018) 269–293 (cited after McCormick's survey); his later paper arXiv:2110.12771 states it as m_B(S_r) = R_g(p)r³/12 + O(r⁵) and adds an upper bound to fifth order.
```

## Task 2: the other changed sentences

Correct and consistent, no change needed:
* *Status paragraph*, items (1)–(3), "Open", and the sentence on the seven modules: they agree with Theorem 2.1, Corollary 3.2, Theorem 4.1, Corollary 4.2 and Section 3.3. Hypotheses complete. Only the credit line needs change 5.
* *Section 1, `check_quadratic_form.py`*: correct. Item (1) of the script is |Hess f|²−(Δf)² = div(Hess f(∇f,·)−Δf df) for a general function f. I checked L(df⊗df) = −div(Hess f(∇f,·)−Δf df) separately with sympy. `check_expansions.py` does test (1.2) and (1.1) for f = q.
* *Remark 4*, new last sentences: correct, and clearly marked as an expectation.
* Section 3.4 Remark 2, Section 4.1, "(for a > |b|)" in Remark 1, the cap S_1∩Z̄, [Ei1] = [E2], "Ros–Souam", "Section A.4": correct. The list of what `reviews/remark6_checks/` tests agrees with the scripts c1, c2 and their output.
* README, `status.json`, `novelty.md`, `plan.md`: the changed sentences agree with `solution.md` and with the stored text of #2882. `status.json` is valid JSON. The last output lines quoted in the README for the two `gah_` scripts are right (0.0; 69 points, 1.65e-6).

## Optional suggestions

1. Remark 1, at the end of the new paragraph: "This says nothing new about rule (b), because (b⁺) admits fewer exteriors." So nobody reads the sentence "for all data" as a result for the rule of the problem.
2. Remark 4: "have a smaller mass" → "have a mass below this value".
3. README ("Prior art to credit") and `novelty.md` (table, row arXiv:2110.12771): name Wiygul's 2018 paper as in change 5.
4. README: mention the consistency check (`review_final_consistency.md`), this review, and the new paragraph on (b⁺) in the list of reviews. (I read `status.json` as of 06:12 UTC; it was changed again at 06:17 UTC, and I did not review that version.)

## Not checked

The proofs of Theorem 3.1, Prop. 4.4 (Steps 1–4), Prop. 4.6, Remark 6 and Appendix A (I used their statements; of Section 4.3 I checked Step 0 only). The regularity theorem for almost minimizing boundaries [E2, Theorem A.1] is taken as quoted. Of the 14 scripts I ran five (`expansions`, `quadratic_form`, `upper_linear`, `gah_minkowski`, `gah_slice_check`; exit code 0 each). Wiygul's 2018 paper is not stored; what I say about it comes from McCormick's survey and from arXiv:2110.12771. `plan.md` and `log.md` only through the diff and the last log entries.

> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Consistency check of the final files after the addition of Remark 6

Date: Fri Jan  1 06:12:22 UTC 2027 (`date -u`; started Fri Jan 1 06:01 UTC 2027). Fresh-context reader, an AI agent. This is not a proof check.

Versions (md5): `solution/solution.md` 88cc6a47…, `README.md` 2673861b…, `status.json` 18ced10e…, `solution/novelty.md` 2fb4f4d0…, `plan.md` 7e02e1b9….
`plan.md` (06:03 UTC) and `status.json` (06:04 UTC) were changed by the run while I was reading. I re-read both; everything below refers to the versions listed here. `solution.md` is identical to the concatenation of `solution/parts/0*.md`.

## Verdict

**Consistent after small changes.** No file claims a limit for rule (b) without restriction, and no theorem, proof or constant has to change. The result is the same in all files: upper bound for both rules, limit for rule (a), limit for rule (b) only over 𝒜_r(c) and ℬ_r(Λ,h), rule (b) without restriction open if μ(p) > |J(p)|.

There are 20 required changes, all short. The ones that matter most:
* `solution.md` never says that the result is partial (change 1).
* Two passages of Section 4.6 do not fit Remark 6: one sentence in Remark 2 (change 2) and the end of Remark 4 (change 3). One sentence in `novelty.md` describes the open case too narrowly (change 16).
* README and `status.json` say that the last complete review read the document "in its present form". It did not see Remark 6 (changes 7, 13).
* `status.json` and `novelty.md` state condition (B) without Λ ≥ 3, and `status.json` also without h(r) ≤ r/4 (changes 12, 17).

## Required changes

Each old text occurs exactly once in its file. I applied all changes to copies outside the workspace: they fit, and `status.json` stays valid JSON. For `solution.md`, edit the file in `solution/parts/` and rebuild. Line numbers are those before any change.

### `solution/solution.md`

**1. `solution/solution.md` line 1 (= `parts/01_setup.md` line 1)** [claim missing]
`solution.md` never says that the result is partial (the words do not occur in it), and it has no statement of the result before Section 2. README and `status.json` say it at the top, and `novelty.md` ends with what is open. The text below also fixes what `checks/` and `reviews/` mean (see change 4).

Old:
```text
# Leading small-sphere limit of the spacetime Bartnik mass (PC-009560)

## 0. Conventions
```
New:
```text
# Leading small-sphere limit of the spacetime Bartnik mass (PC-009560)

**Status: partial result.** (Notation: Sections 0 and 4.1.) *Proved:*
(1) for both admissibility rules, limsup_{r→0} m_B(S_r)/Vol_g(B_r(p)) ≤ √(μ(p)²−|J(p)|²) (Theorem 2.1);
(2) for rule (a), ∂X area outer-minimizing, the limit exists and has this value (Corollary 3.2);
(3) for rule (b), no closed generalized apparent horizon strictly encloses ∂X (the rule of the problem), the limit has this value if one admits only the exteriors in 𝒜_r(c), c > 0 fixed, or only those in ℬ_r(Λ,h(r)), Λ ≥ 3 fixed, h(r) ≤ r/4, h(r)/r⁵ → ∞ (Theorem 4.1, Corollary 4.2).
*Open:* the lower bound for rule (b) without such a restriction, if μ(p) > |J(p)| (Section 4.1, "What is not covered"; Section 4.6, Remarks 1, 2 and 4–6). If μ(p) = |J(p)|, the limit is 0 for both rules.
The lower bounds for μ(p) > |J(p)| use seven modules from the solution of Physics Commons PC-9558 (issue #6081, not refereed; Section 3.3, condensed proofs in Appendix A).
Files: `checks/` means `solution/checks/`; `reviews/` is the directory next to `solution/`.

## 0. Conventions
```

**2. `solution/solution.md` line 784 (= `parts/04_lower_b.md` line 397)** [implies K alone is enough]
Remark 2. After Remark 6 this is the one sentence left in `solution.md` that suggests that contact can be excluded with K alone. For the exteriors of Remark 6 (named in the parenthesis just before) contact does occur and no closed surface with H = |tr K| strictly encloses ∂X, so the help of K is not enough.

Old:
```text
and contact can then only be excluded with the help of K,
that is, for surfaces with H = |tr K| instead of H = 0.
```
New:
```text
and contact can then only be excluded with the help of K, that is, for surfaces with H = |tr K| instead of H = 0,
and only if the small mass itself is used as well, not just the small enclosing area (Remark 6).
```

**3. `solution/solution.md` line 816 (= `parts/04_lower_b.md` line 429)** [dangling reference]
Remark 4, end. (i) The sentence inserted before it ends with the exteriors of Remark 6, so "such exteriors" now points to them; exteriors of too small mass are meant. (ii) "This is why we expect" follows directly on "does not exclude" and reads as if the failure were the reason.

Old:
```text
For general data neither the development nor T̂ is available, so this does not exclude such exteriors. This is why we expect the same limit √(μ²−|J|²) for rule (b) without restriction, but do not claim it.
```
New:
```text
This argument, for data with such a development, is the reason why we expect the same limit √(μ²−|J|²) for rule (b) without restriction. We do not claim it: for general data neither the development nor T̂ is available, so exteriors that obey rule (b) and have a smaller mass are not excluded.
```

**4. `solution/solution.md` line 37 (= `parts/01_setup.md` line 37)** [path]
The only review path with `../`; all others are written `reviews/…`.

Old:
```text
`../reviews/upper_bound_numeric/`
```
New:
```text
`reviews/upper_bound_numeric/`
```

**5. `solution/solution.md` line 36 (= `parts/01_setup.md` line 36)** [check overstated]
`check_expansions.py` tests (1.1) only for the quadratic function f = q (its line 89), but (1.1) is used for f = ζq in Section 2. The general identity is item (1) of `check_quadratic_form.py`, which is in the README command and is not mentioned anywhere in `solution.md`. (I checked L(df⊗df) = −div(…) for a general f with sympy.)

Old:
```text
The formula for H_r, the Gauss lemma, the fluxes and (1.1)–(1.2) are checked in `checks/check_expansions.py` with free symbols for Ric, ∇Ric, K, ∇K; (1.3), (1.4), (2.1), (2.2)
```
New:
```text
The formula for H_r, the Gauss lemma, the fluxes, (1.2), and (1.1) for f = q are checked in `checks/check_expansions.py` with free symbols for Ric, ∇Ric, K, ∇K; the first identity in (1.1) for every f is item (1) of `checks/check_quadratic_form.py`, because L(df⊗df) = −div(Hess f(∇f,·) − Δf df); (1.3), (1.4), (2.1), (2.2)
```

**6. `solution/solution.md` line 314 (= `parts/03_lower_a.md` line 161)** [ambiguous reference]
(A.4) is also the number of an equation in Section A.2 (moments); here Section A.4 is meant.

Old:
```text
with the good sign (A.4). On M_*
```
New:
```text
with the good sign (Section A.4 of the appendix). On M_*
```

### `README.md`

**7. `README.md` line 27** [out of date]
Out of date: the review of 2026-12-31 did not see Remark 6 or the sentences changed with it.

Old:
```text
Finally, on 2026-12-31, a fresh-context reviewer read the complete document in its present form, including Remark 5
```
New:
```text
Then, on 2026-12-31, a fresh-context reviewer read the complete document as it was on that day, with Remark 5 and without Remark 6
```

**8. `README.md` line 28** [incomplete; wording]
Incomplete list of the changed sentences (the diff against `scratch/folded/solution_before_remark6.md` shows five places), and "an exact obstruction for the open case" can be read as "the expected limit is false or cannot be proved".

Old:
```text
Remark 6 of Section 4.6 (an exact obstruction for the open case, see below) was added and reviewed by a fresh-context reviewer (`review_remark6.md`: no gap, correct after minor changes, inserted; two older sentences in Remarks 4 and 5 were made consistent with it).
```
New:
```text
Remark 6 of Section 4.6 (it proves that the method of part 3 cannot settle the open case by itself, see below) was added and reviewed by a fresh-context reviewer (`review_remark6.md`: no gap, correct after minor changes, inserted; older sentences in the introduction of Section 4, in Section 4.1 and in Remarks 2, 4 and 5 were made consistent with it; the credit to #2882 in Remark 6 was added after the review).
```

**9. `README.md` line 33** [constant differs]
C(eps) is not defined in the README and looks like C_eps of Theorem 3.1. Remark 5 and Section 4.1 have δ = 2C(ε/4,3)r⁵.

Old:
```text
delta = C(eps) r^5, is added
```
New:
```text
delta = 2 C(eps/4,3) r^5 with the constant C(eps,Lambda) of (B), is added
```

**10. `README.md` line 35** [reads as more certain]
The argument concerns only data with a regular development; the last entry of `plan.md` (06:03 UTC) names the opposite, a smaller limit, as an open lead. The README should not sound more certain than that.

Old:
```text
Section 4.6, Remark 4 explains why we expect the same limit (a heuristic argument, not a proof).
```
New:
```text
Section 4.6, Remark 4 explains why we expect the same limit (a heuristic argument for exteriors with a regular spacetime development, not a proof; a smaller limit for rule (b) is not excluded).
```

**11. `README.md` line 36** [wording; "slightly"]
"For every a = mu(p) > |J(p)|" is hard to read; and a mass is compared with the limit of a quotient. "Slightly" holds only for small eps: for mu = 1, |J| = 0.99, eps = 0.01 the quotient is about 2.7 times the limit.

Old:
```text
For every a = mu(p) > |J(p)| and every small r there are exteriors that obey rule (b) and have such a surface, with area as small as one likes; their mass is slightly above the expected limit, so they are not counterexamples.
```
New:
```text
If mu(p) > |J(p)|, then for every small r there are exteriors that obey rule (b) and have such a surface, with area as small as one likes. Their masses, divided by Vol, are above the expected limit (the excess tends to 0 with the parameter eps of Theorem 2.1), so they are not counterexamples.
```

### `status.json`

**12. `status.json` line 4** [hypotheses differ]
Hypotheses of (B) incomplete compared with Section 4.1, Corollary 4.2(2) and the README: Lambda >= 3, h(r) <= r/4, diffeomorphism. Without Lambda >= 3 the sentence is false (for Lambda < 2 the class is empty for small r, because S_r itself has mean curvature about 2/r).

Old:
```text
(B) controlled metric (parallel surfaces: metric >= 1/Lambda times that of S_r, mean curvature <= Lambda/r, for a fixed Lambda) in a collar of S_r of width h(r), where h(r)/r^5 -> infinity,
```
New:
```text
(B) controlled metric (normal exponential map of S_r a diffeomorphism; parallel surfaces: metric >= 1/Lambda times that of S_r, mean curvature <= Lambda/r, for a fixed Lambda >= 3) in a collar of S_r of width h(r), where h(r) <= r/4 and h(r)/r^5 -> infinity,
```

**13. `status.json` line 5** [out of date]
Out of date, as in the README.

Old:
```text
Final fresh-context review of the complete document in its present form, including Remark 5 (reviews/review_final_complete.md, 2026-12-31)
```
New:
```text
Fresh-context review of the complete document as it was on 2026-12-31, with Remark 5 and without Remark 6 (reviews/review_final_complete.md)
```

**14. `status.json` line 18** [out of date]
Out of date: does not mention Section 4, and the obstruction is now proved in `solution.md`.

Old:
```text
For the no-horizon rule the obstruction is stated in plan.md, step 8.
```
New:
```text
No-horizon rule: limit for the exteriors with (A) or (B) in solution/solution.md section 4 (Theorem 4.1, Corollary 4.2); open case in section 4.1 ('What is not covered'), obstruction in section 4.6, Remark 6, and plan.md, step 8.
```

**15. `status.json` line 22** [undefined symbols; wording]
a and b are not defined in this file; "Theorem 3.1(B)" can be confused with condition (B) of the same file; mass against limit of the quotient.

Old:
```text
for every a > |b| there are exteriors that obey the no-horizon rule although a surface of arbitrarily small area encloses S_r (their mass is slightly above the expected limit), so Theorem 3.1(B) alone cannot give the lower bound and the small mass must be used in another way as well;
```
New:
```text
if mu(p) > |J(p)|, then for every small r there are exteriors that obey the no-horizon rule although a surface of arbitrarily small area encloses S_r (their masses, divided by Vol, are above the expected limit, so they are not counterexamples); so alternative (B) of Theorem 3.1 (a small enclosing surface, not condition (B) above) cannot give the lower bound by itself, and the small mass must be used in another way as well;
```

### `solution/novelty.md`

**16. `solution/novelty.md` line 29** [out of date]
Conflicts with `status.json` and `plan.md`, which name two gaps (G1: contact of a tiny horizon; G2: reduction of a large horizon to a tiny one), and with Section 4.1, where the open case is described without assuming a tiny horizon. With Remark 6 the reason can now be stated exactly.

Old:
```text
A Penrose inequality alone would not settle rule (b): the open case is contact of a tiny horizon with S_r
```
New:
```text
A Penrose inequality alone would not settle rule (b): it turns a small mass into a small area, and a small enclosing area does not contradict rule (b) (Section 4.6, Remark 6)
```

**17. `solution/novelty.md` line 40** [hypotheses differ]
Hypotheses of (B) incomplete, as in `status.json`.

Old:
```text
(parallel surfaces: metric >= 1/Lambda times that of S_r, mean curvature <= Lambda/r),
```
New:
```text
(for a fixed Lambda >= 3: normal exponential map of S_r a diffeomorphism, parallel surfaces with metric >= 1/Lambda times that of S_r and mean curvature <= Lambda/r),
```

**18. `solution/novelty.md` line 47** [wording]
Same wording points as in the README.

Old:
```text
4. An exact obstruction for the open case of rule (b) (Section 4.6, Remark 6; proved and reviewed on 2027-01-01): for every mu(p) > |J(p)| and every small r there are exteriors that obey rule (b) although a surface of arbitrarily small area encloses S_r; their mass is slightly above the expected limit. So the small enclosing surface from Theorem 3.1 cannot give the lower bound by itself.
```
New:
```text
4. A proof that the method of Section 4 cannot settle the open case of rule (b) by itself (Section 4.6, Remark 6; proved and reviewed on 2027-01-01): if mu(p) > |J(p)|, then for every small r there are exteriors that obey rule (b) although a surface of arbitrarily small area encloses S_r. Their masses, divided by Vol, are above the expected limit, so they are not counterexamples; but the small enclosing surface from Theorem 3.1 cannot give the lower bound by itself.
```

**19. `solution/novelty.md` line 48** [says less than proved]
Says less than is proved: for mu(p) = |J(p)| the limit is 0 without restriction (Theorem 2.1). All other files have the condition.

Old:
```text
Still open: the no-horizon rule for exteriors that satisfy neither (A) nor (B).
```
New:
```text
Still open, when mu(p) > |J(p)|: the lower bound for the no-horizon rule without such a restriction (exteriors that satisfy neither (A) nor (B)).
```

### `plan.md`

**20. `plan.md` line 317** [wrong factor]
Wrong factor: for mu = 1, |J| = 0.5, eps = 0.01 the quotient is 1.08 to 1.11 times the limit (depending on the cutoff), not 1.01 times.

Old:
```text
(the masses are (1+eps) times the limit)
```
New:
```text
(the masses, divided by Vol, are above the limit; the excess tends to 0 with eps)
```

## Optional suggestions

1. `solution.md` l. 860: [Ei1] of the appendix is the paper called [E2] in Section 4 (arXiv:0711.4139), while [E1] of Section 4 is a different paper (arXiv:0805.4454). Add "(= [E2] of Section 4)" after "[Ei1] = Eichmair, arXiv:0711.4139".
2. `solution.md` l. 430: "(In general we only know E ≥ |P|, Section 3.)" now follows two long parentheses, and it is no longer clear what it refers to. Better: "(For a general exterior that obeys rule (b), the only lower bound proved here is E ≥ |P|, Section 3.)"
3. `solution.md` l. 385 (Remark 2 of Section 3.4): after "an area-minimizing enclosure may touch ∂X" add "(rule (b) alone does not prevent this, see Remark 6 in Section 4.6)".
4. `solution.md` l. 781: "**This remaining case is open here.**" → "**This remaining case is open here (for a > |b|).**"
5. `solution.md` l. 834: "the cap of S_r over Z" → "the cap S_1∩Z̄ of the boundary"; Z itself lies outside the ball.
6. `solution.md` l. 855 (*Checks* of Remark 6): name the reviewer's scripts `reviews/remark6_checks/`. According to `review_remark6.md` they test points that the author's script leaves out (G_ti, the lower bound (1+η)^{-3}, the function f on the tube, cap and folds together in a curved metric).
7. `solution.md`, Section 0: the two sources of the problem are cited in the README and in `novelty.md`, but not in `solution.md`. Add: definition by S. McCormick, arXiv:2401.05128; time-symmetric case by D. Wiygul, arXiv:2110.12771.
8. `solution.md` l. 515: "Ros–Souam" is the only research paper named without an identifier. Write "(Ros–Souam, cited after C. Li, arXiv:1710.08067; …)". Li's paper does refer to it.
9. `novelty.md` l. 32: "the no-horizon rule fails for specially shaped spheres" can be read as "the rule is inconsistent". Better: "under the no-horizon rule the Bartnik mass of specially shaped spheres in Schwarzschild of mass m is smaller than m (below any given fraction of m, with the sphere chosen for it)".
10. `novelty.md` l. 3: "10:3x" is not a time. L. 45: "any constant theta" → "any constant theta >= 1", as in (h4).
11. README, "What the results depend on": the second variation formula of arXiv:1710.08067 is starred in the source list but not named there (part 3 (A)).
12. README, *Checks*: `check_quadratic_form.py`, `gah_minkowski.py` and `gah_slice_check.py` print no final "ALL PASS". Say what to expect: exit code 0, deviation from the stored profile 0.0, worst relative error 1.7e-6 at 69 points.

## Answers to the seven questions

1. **Claim.** README and `status.json` say "partial result"; the content is the same there, in `novelty.md`, in `plan.md` and in the theorems. `solution.md` has no such statement (change 1). Overstated: nothing about the theorems. Understated: change 19. Constants c, C(ε,Λ)r⁵ and the factor 1−ε agree; exceptions: changes 9, 12, 17.
2. **Small enclosing surface and rule (b).** Left over: changes 2 and 16. The introduction of Section 4, Section 4.1, Remarks 1, 5, 6 and the README agree with Remark 6. Remark 4 is clearly marked as not proved (title "evidence, not a proof", "once this smoothing is carried out", "do not claim it"); only its last two sentences need change 3.
3. **References in `solution.md`.** All sections, theorems, lemmas, propositions, remarks and equation numbers that are referred to exist and fit; equations (4.1)–(4.20) are defined once each and in order. Remarks 1–6 of Section 4.6 occur once each. All named scripts, review directories and item numbers exist. Exceptions: changes 4, 5, 6.
4. **Numbers.** 14 scripts: correct. "Last complete run 05:47 UTC": agrees with the log and with `scratch/runs/final_0550/`, and no script was changed after 05:33 UTC. README, `status.json` and `novelty.md` quote no md5 and no file size. 69 points, error < 2·10^{-6} and C_*(3) ≈ 2.4·10^{20} agree with the output.
5. **Reproduction.** The README line contains all 14 scripts, and all file names exist. I ran the 14 scripts in parallel (06:01 UTC, 19 s in total, exit code 0 for each) and then the README line as printed (about 94 s one after the other): no failure. Nothing was written into `solution/`.
6. **Citations.** All 16 arXiv ids and the issues #2882, #5950, #6081, #14836 of `solution.md` are in the source list of the README. None is missing. Every arXiv id of `novelty.md` is in the README too. Without an id: Ros–Souam (suggestion 8). The description of #2882 in Remark 6 agrees with the stored text of that issue.
7. **Language.** Changes 3, 8, 10, 11, 15, 18, 20 and suggestions 2, 5, 9.

Not checked: the proofs, the content of the cited papers (no network), `log.md` (only its last entries read), and the sections of `plan.md` between 2026-12-30 15:27 UTC and 2027-01-01 00:51 UTC (headings only).

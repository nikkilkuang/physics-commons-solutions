# Review 4: the 47 changed places in extension.md; README_draft.md; novelty_extension.md

Material: `reviews/ext_material_4/` (not changed; `SHA256.txt` is still correct). Own programs and outputs: `reviews/ext_4/`.
"Place n" is the n-th block of `changes.diff`. "l." is the line in the new version of the file.

## 1. Verdicts

**(1) The 47 changed places:** all of them are mathematically correct, the changed proofs (Lemma 4.3(d), Lemma 4.4, Lemma 5.2(a), the argument in Section 1.2, Example (2)) are complete, the numbers are right, and the descriptions agree with the programs up to two harmless omissions (Nos. 10, 11); what should be corrected is wording and credit in Section 8 and l.113.

**(2) The texts as a whole:** no sentence claims more about the mathematics than the paper proves, the relation to #148, #11278 and #17213 is described correctly, and a specialist would not object to the novelty claim in `extension.md`, which is hedged; but the README and the note contain two absolute sentences and one wrong theorem number (Nos. 2, 3, 4), and the credit for the planar curves of slow orbits is missing in `extension.md` although `solution.md` has it (No. 1).

(3) Nothing in (1) or (2) made me doubt a proof.

Answers to the direct questions: the exception named in "Rounding" (first condition in (4.19)) is the only one. The two lists there are complete except for D(v) with v < 0 (No. 10). "Evaluation" and "The case c = 0" agree with the program.

## 2. Findings

No finding concerns the truth of a theorem, lemma or computed bound.

| No. | File, section, line | Explanation | Severity | Suggested replacement text |
|---|---|---|---|---|
| 1 | extension.md, Section 2, l.113 (place 10) and References l.1060 (place 47) | The comparison of the curves (x(t), x(t−1)) is credited only to Mallet-Paret and Sell (1996). For slow orbits it is older. [KS, p. 5]: "A first major step in this understanding was made by Kaplan and Yorke in [10], who considered the orbits traced out by slowly oscillating solutions in the (x(t), x(t − 1)) plane"; "In [16], Nussbaum built on the phase plane approach in [10] to give conditions under which this SOP solution is unique"; "Also using a phase plane approach, Cao [4] established uniqueness". [K, p. 14] is similar. [10] is the paper of 1975; `extension.md` mentions only the one of 1974. `solution.md`, Section 9, has this credit, and the text below is taken from there. A specialist would miss it here. | unclear (credit incomplete) | l.113, after "[LN2, (1.5)–(1.7)].": "For slow orbits these planar curves were introduced by Kaplan and Yorke (1975), and Nussbaum (1979) and Cao (1996) used them to prove uniqueness under concavity conditions; we quote this from [KS, p. 5]." — l.1060: "- J. L. Kaplan, J. A. Yorke, *Ordinary differential equations which yield periodic solutions of differential delay equations*, J. Math. Anal. Appl. 48 (1974), 317–324; *On the stability of a periodic solution of a differential delay equation*, SIAM J. Math. Anal. 6 (1975), 268–282." |
| 2 | novelty_extension.md, l.4–5 | "All statements about other papers in this note and in `extension.md` were compared with the papers by a referee … (`reviews/review3_citations.md`)". The same note says (l.44) that Beretka and Vas 2020 was noticed "after the citation check". So the sentence is not true as it stands. | overstated | "The statements about other papers in this note and in `extension.md` were compared with the papers by referees with a fresh context: `reviews/review3_citations.md`, and for what was added or changed after that check (among it Beretka and Vas 2020) `reviews/review4_changes.md`. The corrections are worked in." |
| 3 | README_draft.md, l.32; novelty_extension.md, l.47–48 | "uniqueness of the slow orbit was known only for large μ" and "uniqueness was known for large μ only, and the remaining range … is new" are absolute. `extension.md` l.17 says "we found … only", and the note itself says (l.58) that journals were not searched systematically and (l.53) that Cao 1996 was not opened. The README also does not say that Xie is known only from a quotation. | overstated | README: "* *For 0 < c < 1* we found uniqueness of the slow orbit in the literature only for large μ (Xie, quoted in Kennedy's dissertation, without an explicit bound; Beretka and Vas 2020 for Nazarenko's equation, with bounds between μ = 84 and μ = 382 in their examples)." — Note: "So for $0<c<1$ we found uniqueness in the literature only for large $\mu$, and nothing for the remaining $\mu>\frac\pi2$." |
| 4 | README_draft.md, l.22 | "the second is his Theorem 1.2". Theorem 1.2 of Jaquette (p. 3) is the rescaling theorem: "Let x0 be a periodic solution to (1) at parameter α0 with period L0 and lap number N. Then there exists a SOPS x1(t) = x0(rt) to (1) …"; README l.45 cites it correctly for this. That there are no isolas is the conclusion after it (p. 3): "Thus, every periodic orbit is on a branch originating from one of the Hopf bifurcations", and it needs Theorem 1.1. | error (small: wrong theorem) | "With Jaquette's uniqueness theorem both statements were known: the first follows from #148 + #11278, the second is the conclusion that Jaquette draws from Theorems 1.1 and 1.2 (arXiv:1801.09806, p. 3). New is the proof without this theorem." |
| 5 | extension.md, Section 8, l.990 (place 35) | "P′ > 0 is not needed to exclude isolas; it is needed for the uniqueness at fixed μ and for the absence of folds." For k = 0 it is not needed: with [LN2, Theorems 2.1, 2.5] a curve α ↦ X_α with (ii), (iii) already contains every slow orbit, one for each α. Section 2.2 (l.197) says this: "Part 1 would also follow from the theorems of [LN2]". | unclear | "So, given these theorems, neither the exclusion of isolas nor the uniqueness of the slow orbit needs $P'>0$. It is needed for the branches $k\ge1$: $1+kP'>0$ gives the uniqueness at fixed $\mu$ and the absence of folds." |
| 6 | README_draft.md, l.33 | Says for 0 < c < 1 only that nothing was found on folds. `extension.md` (l.990) and the note (l.64–67) add that the absence of isolas may be accessible from López-Nieto's theorems. In the README this part looks more clearly new than in the other two texts. | unclear | "We found nothing that excludes folds away from the Hopf points, and no statement that there are no isolas; the latter may be accessible from López-Nieto's theorems (arXiv:2506.07660), see `extension.md`, Section 8." |
| 7 | extension.md, l.980 (place 35), l.1041 (place 45); README_draft.md, l.103 | "We could read only the abstract, the table and the list of references" of [BV]. But the next bullet (l.981) uses a sentence from the text of [BV], known through Semantic Scholar; the note (l.44) says so. | unclear (inconsistent) | l.980: "(We could read only the abstract, the table and the list of references, and through Semantic Scholar the sentences in which the paper cites others.)" — l.1041 and README: "(only the publisher's page with the abstract, Table 1 and the references, and the citation contexts on Semantic Scholar)" |
| 8 | extension.md, Section 8, l.988 (place 35) | Only the preprint v1 of Balázs and Röst is cited. The later version (README l.99, [BR] in [S]) has "the absence of folds" in its title, so a reader will ask. It does not weaken the claim. P. 7: "Theorem 14. The kth Hopf bifurcation branch of Wright's equation (2) has no folds on the parameter interval (π/2 + 2kπ, π/2 + 2kπ + 6.83 × 10−3(4k + 1)]". | unclear | After "This is a local statement at the Hopf points.": "The later version of this paper ([BR] in [S]) also has a theorem on folds, but only for $c=0$ and only for $\mu\le\mu_k^*+6.83\cdot10^{-3}(4k+1)$ (Theorem 14 there)." |
| 9 | extension.md, Section 8, l.965, last sentence (place 31) | "They note that Krisztin proved the conjecture for a class of odd functions". [LR, p. 13]: "As noticed by Krisztin (see [13, 14] and references therein), Conjecture 1 is true for a class of odd functions with a convexity property." | overstated (slightly) | "They note, with reference to Krisztin, that the conjecture is true for a class of odd functions with a convexity property, with $-a\tanh(bx)$ as an example [LR, p. 13]." |
| 10 | extension.md, Section 4.3 "Rounding", l.559 (place 23) | `check_tail_family.py` l.169 computes D(v) for v < 0 as `v / lo(c)`, that is, v/c₀ with the left end c₀ of the interval of c. So D is replaced by a smaller number, and D (or 1/c in it) is not in the list. This is allowed: D occurs only in −X₂ − D(·), where it serves as a lower bound. | cosmetic | "* $\lambda$, $t_0$, $X_2$, $A_0$, $m$, $g_1$, $v_5$, $D(v)$ for $v<0$ (the program divides $v$ by the left end of the interval of $c$), $\mu_-$ and $\Phi(y_0)$ (where it serves as a lower bound of $F(a)$) are replaced by smaller numbers, with $\lambda,t_0>0$, and" |
| 11 | extension.md, Section 3.6, l.471 (place 20) | "10^−280 is added for underflow" is true for the columns and for the norm of Au (l.304, l.320 of `certify_family.py`), not for M (l.414). Harmless, because M ≥ 1/τ_m and the factor leaves room. | cosmetic | "they are multiplied by $1+2^{-30}$, and $10^{-280}$ is added for underflow (not for $M$, which is at least $1/\tau_m$)." |
| 12 | extension.md, Section 8, l.965 (place 31) | The two quotations from [LR] contain "(1.1)", which means the equation of [LR]. In this text (1.1) is the definition of f_c. | cosmetic | "[LR, Conjecture 1] says (there (1.1) is the equation just written):" |
| 13 | extension.md, Section 8, l.995 | "So dμ/dα > 1 for k ≥ 1 is not sharp." Nothing in the text shows this for 0 < c < 1. | cosmetic (unproved remark) | "So the bound $\frac{d\mu}{d\alpha}>1$ for $k\ge1$ is probably not sharp; for $c=0$ and $c=1$ it is not." |
| 14 | extension.md, Section 1.1, l.53 (place 4) | n > 0 with the reference [BV]; the abstract of [BV] has n ∈ ℕ. The computation is correct for all n > 0. | cosmetic | "with $a,b,r,h,n>0$ and $b>ar$ ([BV]: $n\in\mathbb N$) is a model for a population of cells." |
| 15 | README_draft.md, l.67 | `check_tail.py` is called "part of the proof"; l.57 says "Section 5 (α ≥ 3, by hand)", and `solution.md` l.613 says "the inequalities can also be checked by hand". | cosmetic | "its programs (`certify_curve.py`: part of the proof; `check_tail.py`: the inequalities of Section 5, which can also be checked by hand), centres, certificate, outputs" |
| 16 | extension.md, Section 8, l.979 (place 35) | "one of his examples. He states": pronouns, if the project avoids them (also "his" in No. 4). | cosmetic | "$-\mu\tanh$ is an example there. [Kr, Proposition 4] states that there is at most one periodic orbit for every oscillation frequency, and [Kr, Theorem 7] gives the number of periodic orbits and the structure of the global attractor." |

Suggestion, not a defect: l.998 says "Nothing is proved about stability". With quoted theorems Theorem E gives more. [KS, p. 5] (after Kaplan and Yorke 1975): if a monotone equation with f′(0) < −π/2 "has a unique SOP solution in this case, this SOP solution is necessarily asymptotically stable"; [LR, p. 13] (after Walther, Mallet-Paret and Walther): it "attracts a dense and open subset of the phase space". So for all 0 ≤ c ≤ 1 and μ > π/2 both follow for the slow orbit, that is, [LR, Conjecture 1(b)] and not only (b′). One sentence on this, marked as quoted and not checked, would help the reader.

## 3. What was checked, and how

`changes.diff` was reproduced from the two versions: 47 blocks, identical.

| Place | New line | Checked against / how | Result |
|---|---|---|---|
| 1 | 13 | logistic form by hand and numerically (`own_checks.py`); c = 1 gives tanh | correct |
| 2 | 16–17 | [Kr] Prop. 4, Thm 7; [LN1] Thm 1.3; [KS] p. 5; [K] p. 14; page of [BV] | correct |
| 3 | 19 | own computation: 2πc/(1+c)² = 37/24 at c = 0.760287; [DHKT] Thm 1.4, Props 1.5, 1.6 | correct |
| 4 | 51–55 | own computation, by hand and numerically: Kⁿ = b/a − r = rκ, b = ar(1+κ), w = nu/(1+κ) for κ ≤ 1, w = −nu/(1+1/κ) for κ > 1, μ = ahnκ/(1+κ) = ahn(1 − ar/b) in both cases; [LPRTT] p. 4 for (1.5) and the Schwarzian −1/2 | correct; No. 14 |
| 5 | 61 | argument followed step by step | correct |
| 6, 7 | 71, 81 | definition of Π; Theorem E with the examples | correct |
| 8 | 89 | list compared with what Sections 2 to 6 use | correct |
| 9 | 95 | Lemma 2.1 here and in `solution.md` have different proofs | correct |
| 10 | 113 | [BJ] Lemma 1.6; [Kr] Prop. 2, p. 4–5; [LN2] p. 4; [BR2] Section 4; [J] Thm 1.2, p. 3 | correct; No. 1 |
| 11 | 197 | [LN2] Lemmas 5.1, 5.2 (p. 25–27); [LN1] proof of Thm 1.3 (p. 16–18) | correct |
| 12 | 247 | [LN1] Thm 1.3, Section 1.6 | correct |
| 13 | 266 | `LEVELS` in both programs, windows in Section 4.3 | agrees |
| 14, 15 | 274, 319 | `Cell.exact`: symmetry, z₀ = 0, z₁ = 1 | agrees |
| 16, 17 | 395, 443 | argument; constants 1/27 ≤ 0.0371, 20·1.6312 ≤ 33, 20/(24·81) ≤ 0.0104 | correct |
| 18, 19 | 461, 465 | `junction`, `Cell`, `Columns` | agrees |
| 20 | 471 | `times_A`, `Columns`, `Cell` | agrees; No. 11 |
| 21, 22 | 473, 475 | own count of the rounding error of C − C′; program | correct |
| 23 | 559 | every `lo(...)`, `up(...)` in `chain` and every number defined in (4.7)–(5.27) | complete except No. 10 |
| 24 | 562 | every inequality with ▸, every case distinction and every use of a listed number tested for monotonicity by hand; `round_direction.py` moves everything that a copy of the program rounds with `lo` or `up` a little further in that direction: (5.27), (5.24), (4.23) and N get worse in all 21 cases (three c per window) | the only exception |
| 25 | 566 | program l.171–210; d(t) increases | agrees |
| 26 | 568 | every branch on `pos` and `c == 0` in the program; p/(4(1−δ)) ≥ δ | agrees, complete |
| 27, 28 | 614, 632 | proof followed, with (c), Lemma 4.2 and the later uses of z < 3a | correct |
| 29 | 656 | proof followed, also for the rounded X₂, g₁ and for c = 0 | correct |
| 30 | 720 | proof followed, also c = 0 and the step "then j₀ > 0" | correct |
| 31 | 963–969 | [LR] p. 3, 12–13 (quotations literal); the count of N by hand | correct; Nos. 9, 12 |
| 32 | 971–973 | [LPRTT] p. 3; [DHKT] p. 3–5; max f_c′ = (1+c)²/(4c) | correct |
| 33, 34 | 975, 977 | [DHKT] p. 4; [LPRTT] p. 4; the reflection | correct |
| 35 | 979–991 | [KS] p. 5, 6; [Kr] p. 2, 6, 8 ff.; [LN1]; [K] p. 13, 14; [BV] page, table, citation contexts; [BR2] Cor. 5.1; abstract of [GK]; [LN2] Thms 2.1, 2.2, 2.5, p. 6, 11; [J] p. 2; the five Commons files. [BV, Table 1] recomputed for all eleven sets: 0.2825 ≤ c ≤ 0.7778, 84.18 ≤ μ ≤ 381.23. h(x) > 1 on one side of 0 for every c < 1 | correct; Nos. 5, 7, 8, 16 |
| 36 | 996 | Sf = (QQ″ − ½Q′²)(f), derivative QQ‴, by hand | correct |
| 37 | 1005 | `import` lines of all programs | correct |
| 38, 39 | 1012, 1014 | `summary.py` (same columns as the table in 3.6), `make_figure_extension.py` | correct |
| 40 | 1016 | `tail.json`: 997 intervals that cover the seven windows; `tail.txt`: one line per window, then "VERIFIED"; `job`, `all_strips`; one strip run | correct |
| 41, 42 | 1018, 1024 | names `chain`, `x1`; own run: 43 identities, 0 wrong | correct |
| 43, 44 | 1035, 1037 | printed page numbers; stamp of [LR] | correct |
| 45, 46 | 1040–1050 | title pages and version stamps of all files in `sources/` | correct; No. 7 |
| 47 | 1052–1061 | reference lists of [K], [BV], [Kr], [BJ], [J], [LR], [KS] | correct; No. 1 |

*Programs, run from a copy.* `check_tail_family.py 1000 2`: VERIFIED, 37 s of CPU time, `tail.json` byte for byte as supplied. `tests/check_algebra.py`: output identical. `tests/recompute_tail.py`: 63 sets, nothing on the unsafe side, at most 6.5 % away, (5.27) 15.6 %, as Section 9 says. `tests/compare_tail.py`: 63 orbits, 0 of 52 statements violated. `certify_family.py all part1.json 1 270/1000`: one strip, 40 cells, "VERIFIED (part)", with the data that l.1016 describes.

*For (2).* Sections 0, 1, 8, 9, the README and the note were read completely and compared with each other, with Theorem E and with Section 9 of `solution.md`. #148 and #11278 treat only Wright's equation and identify the orbit by the uniqueness theorem; #17213 names "nonlinearities other than e^x − 1" as not addressed; the three texts say the same. The quotations in the note from Garab and Krisztin 2011, Krisztin 2008, Krisztin 2000 (p. 6) and Kennedy (p. 14), and the sentence of [BV] on Cao, are literal or correct. Among the 30 papers that cite Cao 1996 in the supplied file I saw no title or citation sentence that indicates a uniqueness theorem for a non-odd f_c for all μ.

## 4. Not checked, or not checkable here

* The acceptance of #17213 on 2027-01-01 with the status "AI-checked" (extension l.991, README l.16, note l.12): the supplied `i17213.json` is the state of 2026-12-31 23:49:30, open, without labels. Also the "two small edits" (they are in a file that is not supplied).
* `period-curvature.md` and `RETURN.md` of #148 and #11278: the credit for methods in l.963 was compared only with the issue texts and with `solution.md`.
* [Le] (arXiv:0909.4107) and arXiv:1705.02432 are not in `sources/`. All DOIs and links: no network.
* The papers that the text names as not opened (Nussbaum, Cao, Xie, Mallet-Paret, Sell, Walther, Kaplan and Yorke, Bánhelyi et al., Nazarenko), and the full texts of [BV] and [GK]: only through the quoting sources. So whether Cao's original conditions fail for f_c remains open, as the text says.
* The search records in the note (queries, times, numbers of hits, the four arXiv titles of its l.26).
* The full run of `certify_family.py` (about 10 h); its outputs are not supplied, so the table in Section 3.6, "479 strips" and "n ≤ 103" (l.473) were not checked. The other tests in Section 9 and the figure program were read or listed but not run; the figure is not supplied.
* The unchanged proofs, except where a changed place uses them (Lemmas 4.2 to 4.5, Step 5 in Section 5.2, Theorem 2.6).

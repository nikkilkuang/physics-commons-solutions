# Referee report on the proofs: sections 4, 5, 6 of solution.md

Reviewed file: `solution/solution.md`, last modified 2026-12-31 07:35:54 UTC, sha256 `7fa7fe24f0a45281cfb6275d03d171c276c12d4fd4b33a1592abf93fa7e97de5`; it did not change while I worked. I did not read the other files in `reviews`. My scripts are in `work/review_proofs/`; none imports code from `solution` (they read only the printed text and `classification.csv`).

## 1. Verdict

**No gap found.** Lemmas 1-4 hold. Every labelled step of J, F and C holds, for the construction as defined, including the nested one. The coefficients add up to the stated ones. The 26 orbits in the table and the 1,155 ZY orbits violate the instances listed for them, so they are not almost entropic. The paragraph "Reach of four-variable inequalities" is logically correct.

I found one misleading number (problem 1), one overstated claim about verification (problem 2), and a list of small wording points. None affects a conclusion.

Useful extra: **C alone already excludes all four newly decided types.** On 333, 419 and 612 it is violated by 2. The text excludes these three only through F and lists no second certificate for them (problem 15).

## 2. Labelled steps

How each step was checked: (H) by hand from the text; (A) exactly, in my own algebra (`alg.py`, `steps.py`). For each "≤" I supplied the explicit slack as a nonnegative sum of conditional mutual informations. For each use of the construction I supplied the exact equality, and a separate rule tested whether the construction really gives it. 60 statements, 0 failures. (N) Numerically (`numdist.py`): on 400 random distributions per inequality, with U, A₁, A₂ built literally by the formula in Lemma 3. This covers 175 relations, including the intermediate ones inside each label; the worst violation is 4e-15, i.e. rounding. Negative controls (`neg.py`): the final certificates of J, F, C are rejected when one coefficient of the statement is lowered, and nine illegal independences or exchanges are refused.

"Slack" is right side minus left side.

### Lemmas

| step | finding |
|---|---|
| Lemma 1 | Holds. A linear form is continuous, and a homogeneous violation excludes the whole ray. |
| Lemma 2 | Holds (H, N). Given X_K=k, the tuples X_{S_1},…,X_{S_n} are n finite random variables; averaging over k gives h(K∪S_T)−h(K). Overlaps are harmless, because the inequality holds for any n variables, also when they share components or coincide. The result is a linear inequality valid for all five-variable entropy vectors, so Lemma 1 applies to it. T=∅ contributes 0. Numerical check: all 32,596,531 instances (S₁..S₅\|K) of J, F, C on 60 random distributions, minimum −3e-14. |
| Lemma 3 | Holds (H, N). (a) is read off the product formula. (b): the marginal of (X_D,A₀..A_k) is p(x_D)∏_{i=0..k} p_{A\|D}(a_i\|x_D), which is symmetric. (ind) and (iso) follow. Iteration is legitimate: the lemma is applied to the enlarged finite vector, and the old marginal is unchanged, so the first set of equalities survives. |
| Lemma 4 | Holds (H, A, N). For j=2 the slack is I(A₁;A₂\|Q); for j=1 it is an equality. The two uses in F have D=BCD, the two in C have D=DEU. If roles overlap (C=D in F, B=E in C), the labels stay formally disjoint and only the random variables coincide, so nothing breaks. |

### J (U copy of A over BC)

| step | independence / exchange used | slack | holds |
|---|---|---|---|
| J1 | none | I(D;U\|A)+I(A;E\|DU) | yes |
| J2 | none | I(C;D\|U) | yes |
| J3 | none | I(B;U\|ADE)+I(B;C\|DEU) | yes |
| J4 | U⊥DE\|BC; (U,B,C)~(A,B,C) | I(U;E\|CD) | yes |
| J5 | U⊥ADE\|BC; same exchange | I(DE;U\|B)+I(C;U\|ABDE) | yes |
| J6 | U⊥A\|BC; same exchange | equality | yes |
| J7 | U⊥A\|BC (twice); same exchange | I(B;C\|AU)+I(U;A\|C)+I(U;A\|B) | yes |
| J8 | none | equality | yes |
| sum | J1-J5 give α+β, J7 gives α+β+γ, J8 removes β: 2α+β+γ | | yes |
| "E=B is ZY" | | identical as a linear form | yes |

### F (A₁, A₂ over BCD)

| step | independence / exchange used | slack | holds |
|---|---|---|---|
| F0 | none | equality | yes |
| F1 | U⊥E\|BCD; Lemma 4 with P=CD, Q=B | I(E;U\|B)+I(D;U\|BCE)+Lemma 4 | yes, j=1,2 |
| F2 | U⊥AE\|BCD; Lemma 4 with P=B, Q=CD | I(E;U\|CD)+I(B;U\|ACDE)+Lemma 4 | yes, j=1,2 |
| F3 | none (the terms in h(A\|EU), h(C\|EU) cancel) | equality | yes, j=1,2 |
| F4 | F1, F2, F3, F0 | the four terms of F3 + those of F1, F2 | yes, j=1,2 |
| F5 | exchange (A,A₁)↔(A₁,A₂) and A↔A₁; A₁⊥A₂\|BCD; U₂⊥A\|BCD | equality | yes |
| F6 | U₂⊥A\|BCD (twice); Lemma 4 twice | I(U₂;A\|B)+I(CD;B\|AU₂)+I(U₂;A\|CD)+Lemma 4 | yes |
| sum | δ: (1+2)+2=5; I(B;CD\|A): 1 | | yes |

### C (U copy of C over BDE, then A₁, A₂ over DEU)

The second copy step is applied to the vector (A,B,C,D,E,U), so A, A₁, A₂ are exchangeable over DEU, and A₁, A₂ and (A,B,C) are mutually independent given DEU. The first-step relations U⊥AC|BDE and (U,B,D,E)~(C,B,D,E) persist.

| step | independence / exchange used | slack | holds |
|---|---|---|---|
| C1 | U⊥A\|BDE; U↔C over BDE (gives e₃) | I(B;D\|AEU)+I(A;U\|BE) | yes |
| C2 | U⊥A\|BDE; U↔C over BDE (gives e₁) | I(B;U\|ADE) | yes |
| C3 | U⊥C\|BDE (U against its own original); U↔C (e₃) | I(B;D\|CEU)+I(C;U\|BE) | yes |
| C4, C5 | Lemma 4 with (P,Q)=(X,D) and (D,X) | j=1: equality; j=2: I(A₁;A₂\|D), I(A₁;A₂\|X) | yes |
| C6 | none | equality | yes, j=1,2 |
| C7 | U⊥A\|BDE; Y⊥B\|ADX; U↔C over BDE (e₂) | I(A;U\|BE)+I(B;Y\|AX) | yes, j=1,2 |
| C8 | Y⊥C\|ADX; Y⊥C\|DX | I(Y;E\|CD)+I(A;E\|CY)+I(Y;C\|A)+I(Y;DU\|ACE)+I(D;C\|Y)+I(D;U\|CEY)+I(Y;C\|X) | yes, j=1,2 |
| C9 | none | I(D;B\|AXY) | yes, j=1,2 |
| C10 | A⊥Y\|DX | equality (all three displayed forms) | yes, j=1,2 |
| C11, C12 | C4, C5 | as C4, C5 | yes, j=1,2 |
| T_j | insertion as described; ±I(D;BE\|AY), ±I(D;U\|ABEY), ±I(Y;D\|AX) cancel | sum of the above | yes, j=1,2 |
| C13 | as F5 with BCD replaced by DEU | equality | yes |
| R | C6, C7 (j=2); Y₂⊥A\|DX twice; Lemma 4 twice | I(D;BE\|AY₂)+I(Y₂;A\|D)+I(D;U\|ABEY₂)+I(Y₂;A\|X)+C7+Lemma 4 | yes |
| sum | 3(d₁+d₂)+2d₃+3e₂ gives e₁:3, e₂:2+3, e₃:3+2, e₄:3, e₅:3 | | yes |

### Independent certificates

* `lpcert.py`: with my own constraint sets and LP I found exact integer certificates for ZY, E1, E2, J, F, C, from the copies named in the text. For E1 and E2 this matters most, since the text gives no written proof of them. Controls: plain Ingleton, and J, F, C from Shannon alone, are infeasible.
* `raylp.py`: without using the inequalities, the rays 333, 419, 612 do not extend to the F construction (roles as in the table), nor to the C construction (roles as in problem 15); 1313 does not extend to the C construction. Each has an exact Farkas certificate. A linear control ray gives no obstruction.

## 3. Falsification results

**No negative value was found. The smallest value is 0, which is attained (for example on every linear ray).** Values are (larger side − smaller side)/H(ABCDE) or, in a second series, divided by the sum of the positive terms. The minima of the first row leave out my first short run, see the disclosure below.

| search | size | smallest J | smallest F | smallest C |
|---|---|---|---|---|
| gradient, multi-start, continuation from violators of weakened versions (`falsify.py`, `falsify_big.py`, `frontier.py`; alphabets up to 5) | 50,594 / 51,631 / 52,222 local optimisations | −4e-13 | −1.4e-12 | −1.8e-12 |
| the lowest points of those runs re-evaluated with 60 digits (`hp.py`, `hp2.py`) | 33 points | all > 0 | all > 0 | all > 0 |
| simulated annealing over functions on 4-16 atoms, uniform or small integer weights (`anneal.py`) | 39 million evaluations each | −6e-15 | −1e-14 | −6e-14 |
| subgroups of S₄, exhaustive, and of S₅, annealing (`groups.py`) | 24.3 + 50 million each | −1e-15 | −2e-15 | −6e-15 |
| all instances on all 139 linear orbits, exact integers (`allinst.py`) | 139 × 32,596,531 each | 0 | 0 | 0 |

Disclosure: my first 40-second run showed double-precision values down to −2.5e-7. These were at points with joint entropy about 1e-9, where rounding dominates; with 60 digits they are positive. From then on I required a normaliser of at least 1e-3.

The starts were: random distributions, near-degenerate ones, random functions of few atoms, linear/AND/OR functions of 2-5 uniform bits, the same with noise in the full product space, and violators of weakened inequalities.

**The search is able to find violations.** Known or weakened statements are violated clearly:

| weakened statement | value found |
|---|---|
| Ingleton | −0.0894 (known four-atom value); −0.0135 on S₅ |
| J with 2α+β+γ multiplied by 0.6 / 0.7 | −0.022 / −3e-5 |
| J with 1.2α instead of 2α | −0.0041 |
| F with 3 / 3.1 instead of 5 | −0.014 / −0.0057 |
| F with 0.27·I(B;CD\|A) instead of 1 | −6e-4 |
| C with 2 / 2.06 instead of 3 for I(D;BE\|A) | −0.028 / −0.0056 |
| C with all e-coefficients multiplied by 0.46 | −3e-4 |

So the claimed constants are not sharp as far as I can see, and there is a visible margin. Not every search saw every control: the S₅ search did not violate the weakened J, F, C, and the annealing did not violate F with 3.

A direct attempt to approach the rays 333, 419, 612, 1313 by entropy vectors (`dist.py`) stayed well outside the distance forced by F and C. **I give this no weight**: with the same small alphabets the search also failed to reach two rays that are entropic (1319 and 1153).

## 4. Rows of the table

By code (`table.py`, own evaluator reading only the printed text and the csv): all 26 rows, all 17 second certificates, all 1,155 ZY instances. Values, orbit sizes, representatives, elemental inequalities and the counts in the table of section 1 agree. The five label maps p in section 2 are right.

By hand, 15 orbits (the zero terms are omitted, contraction written after the bar):

| type | instance | nonzero terms | value |
|---|---|---|---|
| 1313 | C(1,2,3,4,5) | I(CD;E)=2, I(D;BE\|A)=1 | 3−4=−1 |
| 333 | F(5,1,4,3,2) | I(A;CDE)=1, I(A;C\|E)=1, I(A;BCD)=1, I(B;CD\|A)=1 | −2+1=−1 |
| 419 | F(2,1,5,4,3) | same four values | −1 |
| 612 | F(4,1,3,2,5) | same four values | −1 |
| 874 | E2(1,45,2,3) | I(A;B)=3, I(A;B\|C)=1, I(A;B\|D)=1 | −2+1=−1 |
| 874 | F(2,1,4,5,3) | I(A;CDE)=2, I(A;C\|E)=1, I(A;BCD)=2, I(B;CD\|A)=1 | −1 |
| 373 | E1(3,1,4,5\|2) | I(A;B)=1, I(B;C\|A)=1 | −2+1=−1 |
| 373 | C(3,1,4,5,1\|2) | I(CD;E)=4, I(AC;E)=2, I(D;BE\|A)=1 | 7−8=−1 |
| 442 | E1(5,34,1,2) | I(A;B)=1, I(B;C\|A)=1 | −1 |
| 442 | C(5,3,1,2,34) | I(CD;E)=4, I(AC;E)=2, I(D;BE\|A)=1 | −1 |
| 1122 | E2(1,2,4,5) | I(A;B)=3, I(A;B\|C)=1, I(A;B\|D)=1 | −1 |
| 1122 | F(4,1,2,2,5), C=D | I(A;CDE)=2, I(B;C\|E)=1, I(A;C\|E)=2, I(A;BCD)=2, I(B;CD\|A)=1 | −1 |
| 346, 492, 973, 981 | the J instances listed | I(A;B)=1 | −1 each |
| 1000 | J(1,2,3,5,4) | I(A;B)=2, I(A;E\|D)=1 | −1 |
| 219 (orbit 269) | ZY(1,2,4,5) | I(A;B)=1 | −1 |
| 352 (orbit 284) | ZY(3,4,1,2\|5) | I(A;B)=1 | −1 |

## 5. "Reach of four-variable inequalities"

The argument is correct (H), and I confirmed its inputs independently:

* The count 1,172 + 139 + 9 = 1,320 and the nine types are right.
* All Ingleton expressions of the nine are ≥ 0, for all nonempty groups with overlaps and all K (`reach.py`; the minimum is 0, and the controls 874 and 219 give −1). ZY, E1 and E2 have minimum 0 on them.
* The cited fact is right (`cone4.py`): the four-variable Shannon cone has 41 extreme rays, adding the six Ingleton inequalities leaves 35, and all 35 have explicit representations over GF(3) or GF(2). As the closure of the entropy region is a convex cone, every four-variable polymatroid with nonnegative Ingleton values is almost entropic. Both cited papers contain the statement.
* An instance (S₁..S₄|K) turns the ray into a four-variable polymatroid whose six Ingleton values are among those tested, so it satisfies every valid four-variable inequality.

## 6. Problems found, by severity

1. **Misleading number, section 6.** "1,155 orbits violate an instance of ZY, 820 of them without contraction (K=∅) and 335 with |K|=1." This is the split of the *chosen* certificates, not a property of the orbits. With K=∅ and pairwise disjoint groups, 833 orbits violate ZY; the 13 extra ones are orbits 965, 966, 968, 1076, 1077, 1079, 1082, 1085, 1105, 1169, 1170, 1174, 1176. With overlapping groups, which Lemma 2 allows, all 1,155 do. Reason: see problem 14. Write "in the listed certificates".
2. **Overstated verification claim, sections 1 and 4.** "Every displayed step" is said to be certified. The data file certifies the 50 *labelled end statements*. Not included are the intermediate relations inside a label, the unlabelled displays (the two bounds on I(A;U) in 5.2, the display before "This is (T_j)", the sum in Step 3 of 5.4), Lemma 4, and "for j=1 equality holds". All of these are true; I checked them. Write "every labelled statement".
3. **"Linear" is used in two senses.** In "Reach" it must mean "limit of multiples of representable polymatroids", as in the cited papers. Elsewhere it means "contains a rank function". In the second sense the sentence is false (take an irrational combination of two rays). The conclusion "almost entropic" is right. Write "is a nonnegative combination of linearly representable ones".
4. **5.4, "independent of each other and of ABC".** This must be *mutual* independence of A₁, A₂ and (A,B,C) given DX, as Lemma 3(a) provides. Pairwise independence would not give Y₂⊥ABC|DX, which is used in C7, C8, C10, C13 and R.
5. **Missing opening sentence in 5.2-5.4.** The proofs should start with "Let A,…,E be arbitrary finite random variables and h their entropy function"; the passage to limits comes only afterwards, by Lemma 1. As written, h could be taken for the vector on the ray, for which copies need not exist.
6. **Reasons not given.** (F5): 2h(A|BCD)=h(U₂|BCD) needs (iso) as well as (ind); the same holds in (C13). (J6): the second equality needs U⊥A|BC and the third the exchange U↔A. (F1), (F2), (C4), (C5): say which P, Q are used in Lemma 4 (they are in the tables above).
7. **"Certificates", section 4.** The claim is stated for every inequality obtained from Lemma 3 and Shannon's inequalities. In that generality, terms h(i|N∖i) are needed too, since they are not combinations of I(i;j|K) with i≠j. For the six inequalities here none is needed.
8. **Definition of "value".** "The larger side minus the smaller side" is ambiguous exactly when the inequality is violated. Say "the side claimed to be larger minus the other".
9. **Overloaded letters.** D is the base set in Lemmas 3 and 4 and a variable in section 5 (Lemma 4 is then used with base BCD or DX). C is a variable, an inequality and a family of labels; E, E1, E2, e₁..e₅ and A, A₁ are also close. Rename the base set in section 4.
10. **"Milestone M2"** is not defined in solution.md (only in status.json).
11. **Origin of C.** The sentence suggests that e₁=…=e₅=0 is the hypothesis of the proof in #504. In that proof e₁ (there I(A:B|CE)) is not among the premises; it is a premise in the repository linked in the comment. Simply say that #504 shows ray 1313 is not entropic.
12. **(F4), punctuation.** "by (F1), (F2), (F3) and (F0) give" reads as a list of four. Write "by (F1) and (F2), the relations (F3) and (F0) give".
13. **E1 and E2 have no written proof in the text**, only data certificates and citations (5.1 says so). This is acceptable: E1 and E2 match the two families in arXiv:2512.02767, E1 also matches arXiv:2512.23316, I certified both independently, and the 17 orbits have a second certificate from J, F or C.
14. **Contraction is never needed (simplification).** For all six inequalities the coefficients over nonempty sets sum to 0. So the instance (S₁..S_n|K) has the same value as (S₁∪K,…,S_n∪K|∅).
15. **Missed second certificates (improvement).** C(1,3,2,5,4) on 333, C(1,4,2,3,5) on 419 and C(1,2,4,5,3) on 612 all have value −2 (checked by hand: e₁=…=e₅=0, I(D;BE|A)=0, I(CD;E)−I(AC;E)=1). All four newly decided types therefore follow from C alone, and 333, 419, 612 have two independent proofs. Among J, F, C, inequality F is needed only for 874 and 1122.

No sign error, wrong coefficient or illegitimate exchange was found.

## 7. What was and was not checked

* **By hand:** Lemmas 1-4, all steps of J, F, C with the final sums, both worked examples, the 15 orbits in section 4 of this report, the three instances in problem 15, the logic of "Reach".
* **By code only:** the remaining table rows and ZY instances, E1 and E2, the Ingleton values, the four-variable cone, the falsification.
* **Read in the local copies:** the passages of arXiv:2512.02767, 2512.23316, 2509.12439 and of the two PC-5395 repositories cited in 5.1, 5.3, 5.4 and 6. They say what the text claims, except for the point in problem 11; the quotation in 5.3 is exact.
* **Not checked:** completeness of the list of extreme rays, the linear representations of section 3, `verify.py` and the authors' certificate files (I only read parts of them), type numbers other than the five registered ones, novelty, sections 2, 3, 7, 8 except where stated.
* All searches in section 3 of this report are finite and heuristic. They support the proofs but prove nothing by themselves.

Scripts: `alg.py`, `steps.py`, `neg.py`, `numdist.py`, `lpcert.py`, `raylp.py`, `optlib.py`, `falsify.py`, `falsify_big.py`, `frontier.py`, `anneal.py`, `groups.py`, `allinst.py`, `hp.py`, `hp2.py`, `dist.py`, `table.py`, `handrows.py`, `zy_all.py`, `zy_disj.py`, `diff13.py`, `cinst.py`, `reach.py`, `cone4.py` in `work/review_proofs/`.

# Follow-up review of the text (fresh context)

Date: 2026-12-31. Reviewer: an AI agent with a fresh context.
Reviewed: `solution/solution.md` (42,703 bytes, sha256 `16ac4b72…cf389a`) and `README.md` (sha256 `5287f021…e582f3`).
Line numbers below refer to this version of `solution.md`.

## Verdict

**No gap found: the claim "full solution" is justified.**

Every one of the 1,320 orbits has a decided outcome for both properties. Every outcome has a certificate, and I confirmed all of them with my own programs. I found no false statement on which the result depends.

I found eleven small errors or imprecise places. They should be corrected before publication. None of them changes the result. The most important ones concern credit (problems 1 and 2) and the exact form of the Fact in 5.5 (problem 3).

## Problems

### A. Errors that affect the result

None.

### B. Small errors and imprecise statements

**1. Credit for the common-information argument is incomplete** (lines 153, 191, 219, 272).
The text credits the argument for 333, 419 and 612 only to the repository of D. Hernandez. The proof file of issue #504 by Jing-Hong Han (`sources/gh/pc5395_a/submission/Proof.md`, section "Rays 333, 419, 612 and 874") has it too. It uses one common-information variable G and exact Shannon certificates. Its premises are the same as in the text: (S,T,Z) = (B, CD, E) for 333, (A, DE, B) for 419 and (A, BE, C) for 612, in catalogue letters. I checked this through the maps p of section 2. Issue #504 was posted first (11 December 2026, 09:37 UTC). The repository was linked there at 16:03 UTC; it calls itself an independent confirmation and claims no priority.
*Correction:* name both sources in the "Origin" paragraphs of 5.3 and 5.5 and in section 7. For 1313 say: "Issue #504 uses one common-information variable, conditioned on E, and then an argument with conditional laws."

**2. The status of J is not stated** (5.2, section 7, README).
5.3 and 5.4 have an "Origin" paragraph, 5.2 has none. "New here" names only F and C. The README lists J, F, C together after "the published four-variable inequalities". A reader cannot tell whether J is claimed as new.
There are published five-variable inequalities from one copy step: arXiv:2509.12439, Claim 44(iii). The text does not mention them. I evaluated all four variants on all groupings: they exclude none of the nine types of section 6. So J is not a consequence of them.
*Correction:* add to 5.2, if it is true: "*Origin.* I did not find J in the sources. It is a routine consequence of one copy step, and the types that it settles were already excluded by BBS. I do not claim it as a new result. The one-copy inequalities of arXiv:2509.12439, Claim 44(iii), do not exclude these types."

**3. The Fact in 5.5: three conditions are missing in the derivation from Lemma 7** (line 199). The Fact itself is correct.
(a) Lemma 7 of arXiv:2607.16773 is stated for k>1, not "for every k".
(b) It is stated for a base set xyab or xyabcd, and x, y, a are single elements. So *every* group with more than one element must first be added as a new single variable, not only overlapping groups. Example: Y=CD for type 333.
(c) With the new variables the base set can be larger than xyabcd. For type 1313 it is (BE, CE, D, A, B, C, E). The proof of Lemma 7 still works, because Construction 2 of that paper allows any base set N=aMT. The text should say so.
*Correction:* "for every k≥2 …"; "First add the groups A, X, Y to h as new single variables. The lemma is stated for at most three further variables, but its proof (Construction 2) works for any number."
The case I(X;Y)=0 is harmless: the bounds are then 0.

**4. The double counting proves less than the program says** (line 35; docstring of `enum/adjacency_check.py`).
The docstring says that check (2) "would fail if a local computation had missed or invented a neighbour". This holds only if the error occurs at one end of the edge. An edge missed at both ends is not seen. Above all, a neighbour that is not in the list is not seen: it has no orbit in the table, so there is no second count. This is exactly the dangerous case.
*Correction:* "Double counting shows an error at one end of an edge. It does not show an edge that is missed at both ends, or a missed neighbour outside the list. These cases are covered by the independent double-description runs of the reviewers." My own run is described under question 2.

**5. "This proof does not use 5.2–5.4" is not literally true** (line 195).
The proof uses the identities (F0) and (F3), and the notation CDM, δ₁, δ₂, e₁…e₅.
*Correction:* "It does not use the inequalities J, F, C. From 5.3 and 5.4 it takes only notation and the identities (F0) and (F3)."

**6. The opening sentence of section 5 does not fit 5.5** (line 97).
It says that A,…,E are arbitrary finite random variables "in this section". In 5.5, h is only almost entropic.
*Correction:* "In 5.1–5.4 …".

**7. The reason for h(A|W)=h(A|BCD) is incomplete** (line 203).
The text says "as W is a function of B and also of CD". That is enough for the other two equations. For this one, I(A;BCD|W)=0 is needed as well.
*Correction:* "As I(A;BCD|W)=0 and W is a function of BCD, h(A|W)=h(A|BCD). As W is a function of B and also of CD, …".

**8. "None of the inequalities of Zhang–Yeung, Matúš and Dougherty–Freiling–Zeger does"** (line 262).
The argument covers four-variable inequalities. Matúš's families also have a five-variable form, as section 7 says.
*Correction:* "none of the four-variable inequalities of …". The five-variable form is covered by item 2 of "New here".

**9. "They are not consequences of the published families that I know"** (line 279).
The statement is correct for all families listed. But "consequence" is not explained, and Claim 44(iii) of arXiv:2509.12439 is missing. That family is not of the Ingleton form. It is covered by the sentence on self-adhesivity.
*Correction:* "They do not follow from these families, applied to all groupings, together with Shannon's inequalities." Add: "The one-copy inequalities of arXiv:2509.12439, Claim 44(iii), are covered by the last sentence."

**10. Place of a quotation** (line 273).
"For 333, 419, 612 and 1313, almost-entropicity is not decided by our certificates." is in the comment on issue #504. The repository says: "Almost-entropicity of 333, 419, 612 and 1313 is not decided." The word "there" points to the repository.
*Correction:* "The comment says: …".

**11. "Here U plays the role of the first"** (line 191).
This is loose. U is a copy of C over BDE. The first variable of the repository belongs to B, with the pair CE and DE. In 5.5 it belongs to D, with the pair BE and CE.
*Correction:* add "(with another choice of variables)", as 5.5 already does.

### C. Matters of taste

* 5.5, step 3: say that I(B;D|X)=0 by step 2 and that BX determines and is determined by BE.
* 5.5, step 6: give the reasons. I(CV;E) ≤ I(ACV;E) = I(AC;E)+I(V;E|AC). V is a function of X, so I(D;C|XV)=I(D;C|X). X is a function of BE.
* Section 1: "entropic includes almost entropic" for a whole ray uses that the closure of Γ₅* is a cone. One sentence would do.
* Section 1, "In short": the almost-entropic status of the other twelve of the 16 types is not mentioned there. Section 7 has it.
* Section 7, item 2, "the four types are self-adhesive (BBS)": BBS state this for the independence structures. For the vectors one can also cite the computation in the PC-5395 repository and `search/one_copy.py`.
* Section 2: one more argument is available. The list consists of 117,983 different extreme rays, and this is the published number. So nothing can be missing if the published number is right.
* Section 2: by Balinski's theorem the graph of a 25-dimensional polytope stays connected after removal of any 24 vertices. So it would even be enough to check all orbits except some with at most 24 rays in total.
* Section 9: say that the first proof is self-contained and that the second one depends on arXiv papers and on the Ahlswede–Körner lemma.

## What I checked and how

All programs are my own, in `work/review_followup_text`, unless a file of the solution is named. I used no network.

**Basic data** (`own_final.py`, `certs.py`, `table.py`).
* All 1,320 representatives satisfy the 85 inequalities, and their tight inequalities have rank 30. The orbits are pairwise different. Together they have 117,983 rays.
* All 139 linear representations have the right rank for all 31 subsets: 124 over GF(2), 13 over GF(3), 2 over GF(5).
* All six inequalities: the exact certificates are correct, and the inequalities are the ones printed in the text.
* All 1,181 violated instances and the 21 second certificates have the stated values.

**Question 1 (section 4).** All statements are correct as written. Lemma 2 is enough. In every application the groups are nonempty subsets of N, and overlaps are harmless because the lemma is applied to the variables X_{S_i}. The coefficient sum is 0 for all six inequalities, so the remark on conditioning is correct. Lemmas 3 and 4 are correct. Lemma 4 is used only with G=PQ, as stated.

**Question 2 (completeness).** The argument is logically complete. This includes the split into modular and tight rays. The program `enum/adjacency_check.py` computes exactly what the text says: the local cone modulo r, the other end y+s·r with the smallest possible s, and a lookup in the list closed under permutations. I ran it: 383,289 neighbours, all in the list; 74,779 ordered pairs without a violation; connected orbit graph.
I also wrote my own double description for all local cones (`owndd2.py`, with nothing from the author's programs and without Normaliz). Result: 1,319 representatives, 383,289 neighbours, none missing in the list. This is the number given in the text. So the completeness of the list is confirmed independently.
A partial check in the opposite direction agrees (`localdual.py`): for 1,022 representatives the listed neighbours generate the whole local cone. I stopped it there because the remaining cases were slow.
What double counting misses: see problem 4.

**Question 3 (5.5).**
(a) The numbering of the cited statements is right. Corollary F is stated for a tuple (X,Y,A,B,…), so further variables are allowed. Its hypothesis holds for every ε>0 when both terms are 0. Its error terms are O(√ε)·I(X;Y). Since h(W)≤h(XY), all values stay bounded, so a subsequence converges, and the closure is closed. So the Fact follows. I also derived it from the construction itself (k copies, reduction, telescoping sum). For the derivation from Lemma 7 see problem 3.
(b) Every step of both proofs is correct. For 333, 419, 612 the proof uses: W is a function of B, W is a function of CD, and I(A;BCD|W)=0. For 1313: step 2 uses I(D;BCE|W)=0; step 3 uses step 2 and that W is a function of BE; step 4 uses both functional dependencies of W; step 6 uses that V is a function of D and of X, and I(A;DX|V)=0; step 7 uses that V is a function of D and of BE.
A linear program of my own confirms the conclusions (`wlp.py`). With W there is no extension for 333, 419 and 612. For 1313, W alone is not enough, and with W and V there is no extension. As a control, 39 instances on linear types were all feasible. `w16.py` confirms the last sentence of 5.5: the argument excludes all 16 types left open by BBS (15 with one variable, 1313 with two).
The author's `second_proof.py` ran without error (29 relations).
(c) Values by hand:

| type | premises | values | conclusion |
|---|---|---|---|
| 333, F(5,1,4,3,2) | δ₁=4+5−6−3=0, δ₂=5+5−6−4=0 | CDM=1+0−1−1=−1, I(B;CD\|A)=1 | F=−1 |
| 419, F(2,1,5,4,3) | δ₁=6+6−8−4=0, δ₂=6+6−8−4=0 | CDM=1+0−1−1=−1, I(B;CD\|A)=6+6−8−3=1 | F=−1 |
| 612, F(4,1,3,2,5) | δ₁=4+5−6−3=0, δ₂=5+5−6−4=0 | CDM=1+0−1−1=−1, I(B;CD\|A)=4+5−6−2=1 | F=−1 |
| 1313, C(1,2,3,4,5) | e₁=…=e₄=6+6−7−5=0, e₅=5+5−7−3=0 | I(CD;E)=2, I(AC;E)=0, I(D;BE\|A)=1 | C=−1; second proof: 2≤1 |

**Question 4 (section 6).** Both worked examples are right. "J, F and C alone exclude all 1,181 orbits" is true. All 1,155 ZY instances are instances of J with E=B. The 17 orbits excluded by E1 or E2 have a second certificate from J, F or C.
The paragraph on four-variable inequalities is correct. I scanned all groupings with my own code. A negative Ingleton expression exists for exactly 1,172 orbits, and these are the orbits excluded by ZY, E1, E2. For the nine types the minimum is 0. The step "nonnegative Ingleton expressions, hence almost entropic" is in the two papers cited.

**Question 5 (attributions).** Those of 5.1 are correct. I compared the printed forms with the TeX sources. For 5.2–5.5 see problems 1, 2 and 11. The rest is correct.

**Question 6 (sections 1, 7, 9, README).** All quotations are word for word, apart from the place of one (problem 10). The numbers taken from BBS are right, and so are the 11, the 5 and the 6 types in connection with rule (I:2) and [4cI] (own code, `conding.py`). Item 2 of "New here" is correct for every listed family and every parameter: each is a nonnegative combination of Ingleton expressions and Shannon terms. The sentence on a single copy step is correct: 333, 419, 612 and 1313 have a one-copy extension over every set of variables (own linear program, `selfadh.py`). The four dual pairs and the 672 classes are right (own code, `dualq.py`), and Kaced's theorem is used correctly. The caveats on works that were not compared are fair and clearly visible. The five label maps p in section 2 are right.
I found nothing known that is presented as new, apart from the unclear status of J (problem 2). The main conclusion is presented with the right modesty: the text says that it follows in a few lines from published results.

**Question 7 (first round).** I went through all points of `review_literature.md` and `review_proofs.md`. All are resolved in the current text. Two remarks: the new opening sentence of section 5 became slightly wrong when 5.5 was added (problem 6), and the added credit names only one of two sources (problem 1).

**Question 8 (target).** Yes. The text decides both properties for every orbit: 139 orbits are entropic, 1,181 are not almost entropic, none is in between, none is undecided. Each orbit has an exact certificate. The list of orbits is complete by exact computation, not by a hand proof. The text says so.

## What I did not check

* `verify.py`, `reproduce.sh` and `extra_checks.sh` as a whole. The second reviewer has them.
* The certificates in `handproofs.json`. I checked the proofs of J, F and C by hand instead.
* The enumeration from scratch. I checked that all listed rays are extreme and that the list is closed under adjacency. That is enough for completeness.
* The match with the type numbers of the BBS catalogue, except for the five registered rays.
* The Ahlswede–Körner lemma itself. Only the second proof needs it.
* Papers that are not in `sources`, and the abstracts quoted from Semantic Scholar.
* The novelty search. I did not repeat it. In particular I cannot say whether a work that is not on arXiv already states the main conclusion.

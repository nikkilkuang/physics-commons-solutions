# Review: literature claims, attributions, novelty and scope

Fresh-context referee, 2026-12-31. Reviewed versions (sha256): `solution/solution.md` 7fa7fe24…, `README.md` 916eb867…, `solution/data/classification.json` bccf2bbe….
My scripts, downloads and outputs are in `work/review_lit/` (`chk/`, `dl/`, `api*/`). Nothing outside that folder and this file was changed.

**Changed since the first version (08:24 UTC):** P5 (a direct published reason), P12 and 3.4 (abstracts of the works that are not on arXiv), wording of the P1 correction, letters in P14, details in P7 (a), (b), references in P4, P8 and in the table of 3.2. Verdict and list of problems are the same.

## 1. Verdict

**Revise before making any claim. The theorem itself is not affected; one literature statement is false and the novelty claim built on it is too strong.**

* Good: every quotation is word for word correct, the counts attributed to the sources are right, E1 and E2 are exactly the published inequalities named, the Ingleton statement is in both cited papers, and the conditional inequality, the four-term sum and the argument for type 1313 are credited to the right places.
* Wrong: section 5.3 says that the common-information variable W "is not available for limits of entropy vectors" and that replacing it by conditionally i.i.d. copies, with telescoping errors, is "the new point". arXiv:2512.02767v2, which is on the author's list of opened sources, proves the opposite as **Corollary G: "Lemma 1 holds for almost-entropic points"**; its Lemma 1 is the lemma that provides W. The proof there uses conditionally i.i.d. copies and telescoping gaps.
* Consequence: that corollary plus the public PC-5395 certificates give "not almost entropic" for 333, 419, 612, 1313, and for all 16 types left open by BBS, in a few lines. I checked this exactly (16 of 16, section 3.1). I found no source that states the result, so it can still be called new, but only if this short route is disclosed.
* What still looks new: that observation, the explicit unconditional inequalities F and C (and J) with finite certificates, and the complete certified table.
* The title is fair. Two paragraphs of the README are not. No orbit is missing.

## 2. Checked statements

| # | Statement (place) | Source location | Result |
|---|---|---|---|
| 1 | Open problem, quoted (§7) | arXiv:2509.12439, "Open Problems", second problem | correct, word for word |
| 2 | 117,983 rays, 1,320 orbits (§2) | arXiv:2509.12439, Table 1 | correct |
| 3 | 672 classes for n=5 (§2) | arXiv:2410.15502, Table I (117 978 rays, symmetry 240, 672 orbits); its "reflection" is the duality formula of §2 | correct; I recomputed 672 |
| 4 | BBS: 1,319 types, 138 linear, 16 left, 11 of them violate (I:2) (§7) | arXiv:2402.14053 §7.6, §8 remarks 2 and 3 | correct; the redistributed list of 154 types equals 138 linear + the 16 |
| 5 | "1,165 of the 1,319 tight types" (§1, §7) | BBS print 1319 and 154 only | right by subtraction, number not printed: imprecise |
| 6 | "But only 5 of these 11 types can reliably be excluded from being almost entropic" (§7) | BBS §8 remark 3 | correct, word for word (first half of the sentence) |
| 7 | The 11 types and the split 5 (M=∅) / 6 (\|M\|=1) (§7) | own computation | correct; the remark "6 (not 5)" in the log of the second PC-5395 repository is not confirmed |
| 8 | BBS "hedge" on six types (§1, §7, README) | BBS §8 remark 3; README of the second repository | imprecise, see P5 |
| 9 | E1, E2 are the members k=2 of the two families in the remark of arXiv:2512.02767 (§5.1) | Remark 4 of v2 | correct as an exact identity: first family gives E2, second gives E1 |
| 10 | E1 is the case z=c, k=2 of the Matúš theorem in arXiv:2512.23316 | Theorem 22 with [abcd] | correct |
| 11 | E1, E2 "due to F. Matúš (2007)" | arXiv:2512.02767 Remark 4; arXiv:1207.5742 Theorem 2: (i) with E=D gives E2, (iii) with E=B gives E1 | supported second-hand (the text says so); see P8 for E2 |
| 12 | Nonnegative Ingleton expressions imply linear (§6) | arXiv:2509.12439 Claim 21; arXiv:2512.23316 section "Computation", before Lemma 9; linear implies almost entropic: Claim 22 and Preliminaries | correct in both |
| 13 | Nine types with all Ingleton expressions ≥ 0; 1,172 + 139 + 9 (§6) | own scan of all 1,320 orbits, all groupings and contractions | correct |
| 14 | "820 of them without contraction and 335 with \|K\|=1" (§6) | own scan | misleading, see P6 |
| 15 | Quote from issue #504 (§7) | issue body, "Notes" | correct, word for word |
| 16 | Comment on #504: link, date, 874 by [3cI], quote (§2, §7) | comment 7626539095 | correct |
| 17 | "need not hold for limits of entropic vectors" (§5.3) | second repository, README "Consequence" | quoted correctly, but the content is overtaken by Corollary G, see P1 |
| 18 | Conditional inequality and four-term sum credited to that repository (§5.3) | its README, "The argument" | correct; (F3) is that sum term by term with W replaced by U |
| 19 | **"W is not available for limits of entropy vectors. The new point is that conditionally i.i.d. copies can replace it"** (§5.3) | arXiv:2512.02767v2 Lemma E, Corollaries F and G; arXiv:2607.16773 Constructions 1, 2, Lemmas 4, 7 | **incorrect**, see P1 |
| 20 | 1313: one common variable in #504, two nested ones in the repository (§5.4) | `Proof.md` "Ray 1313"; README "Ray 1313" | correct; first half of the sentence is loosely worded, see P14 |
| 21 | The repository notes that the entropic half is settled (§7) | README "Consequence" | correct |
| 22 | He–Chen: section II-A and scope (§3) | arXiv:2612.38333 | correct |
| 23 | Correspondence of the five registered rays, maps p; 1,319 catalogue numbers | own check against the vectors | correct |
| 24 | 18 matroidal orbits, 154 rays, all entropic (§3); type lists for GF(2), GF(3), GF(5) | own check | correct |
| 25 | Commits aeb4954b and cb35e202; authors of the sources | `.git` files; TeX sources | correct |
| 26 | "papers citing BBS listed by Semantic Scholar" (§7) | the saved `s2_2402.14053.json` contains only an HTTP 429 message; `log.md` names five papers | I obtained the same five; evidence file missing, see P13 |
| 27 | "its two preprints named in the task" (§7) | not named in `task.md` | cannot be verified by a reader, see P12 |

## 3. Novelty

### 3.1 Main finding: the result is a short corollary of two sources the author had

arXiv:2512.02767v2 (Matveev and Romashchenko; local copy `sources/x_2512.02767/arxiv-matus-v2.tex`):

* Lemma 1 (= Studený's Lemma 8): if I(X;A|Y)=I(Y;A|X)=0 there is W, a function of X and of Y, with I(XY;A|W)=0.
* "Lemma 1 was proved in [Stu21] for entropic points, but not for almost-entropic ones." "We prove a robust version of Lemma 1 that applies to almost-entropic points, see Corollary F and Corollary G." (tex lines 341, 346)
* "**Corollary G. Lemma 1 holds for almost-entropic points.**" (lines 691–695). Corollary F and the construction are stated for tuples (X,Y,A,B,…) of any length, so W exists jointly with the other variables.
* Proof (lines 1160–1462): k conditionally independent copies of A over (X,Y), then an Ahlswede–Körner reduction; the gaps telescope and their sum "does not exceed I(X:Y)".
* The paper even names the recipe: "one may apply Corollary F in a suitable form, take the properties (a)–(c) for the resulting auxiliary variable W, include all basic Shannon-type inequalities involving the variables under consideration (including W), and then use a linear-programming solver to deduce the desired conclusion."

The PC-5395 repository of the comment on #504 contains exactly such linear-programming certificates for all 16 leftover types. They were stated for entropy vectors only.

**Derivation.** Let h be almost entropic on one of these rays, with A and the groups X, Y as in the certificate. Then I(A;X|Y)=I(A;Y|X)=0 and I(X;Y)>0. By Corollary G, h extends to an almost entropic, hence submodular, vector with h(W|X)=h(W|Y)=I(A;XY|W)=0. The certificate says that no polymatroid has these rows. For 1313 use the corollary twice; the premises of the second use are forced by Shannon inequalities.

**Exact check** (`chk/check_w.py`, my own code, certificates read as data): for all 16 types the first premises are zeros of h, I(X;Y)≥2, both second premises for 1313 are forced, and every certificate uses only values of h, the three rows for W, and elemental Shannon inequalities with nonnegative multipliers. All 16 give a contradiction with margin 1. The 16 vectors lie in the orbits listed in `classification.json`.

I also went through the proof of Lemma E and Corollary F and the passage to limits (compactness, since h(W)≤h(XY)); I found no gap, taking the Ahlswede–Körner reduction as known. arXiv:2607.16773 (L. Csirmaz, July 2026) proves the same for almost entropic vectors with explicit error terms: Construction 2 and Lemma 7, with k→∞.

No opened source states that 333, 419, 612 or 1313 is not almost entropic. The repository explicitly leaves it open: "Whether these 16 types are **almost** entropic remains open, apart from the 5 of the 11 that BBS exclude and ray 874".

This is also good news for the solution: it is a second, independent proof of the only new part of the theorem. I recommend including it.

### 3.2 F and C are not contained in the published families

Exact evaluation on the representatives, over all contractions K and all nonempty subsets for a,b,c,d,z with overlaps (32,596,531 instances per inequality and type):

| published inequality | parameters | minimum on 333, 419, 612, 1313 | control 277 | control 874 |
|---|---|---|---|---|
| Ingleton expression | | 0 | −1 | −1 |
| arXiv:2512.23316 Theorem 11, and its z=c, z=d forms | all 419 triplets from downward closed s⊆D₆ (controls: D₄) | 0 | −14 | −14 |
| arXiv:2512.23316 Theorem 16 | k=1..8 | 0 | −7 | 0 |
| arXiv:2512.23316 Theorem 22 (Matúš), both forms | k=1..8 | 0 | −7 | 0 |
| arXiv:2512.23316, family displayed after the proof of Theorem 22 ("strikingly similar") = arXiv:2509.12439 Claim 42, both forms | k=1..8 | 0 | −7 | −7 |
| arXiv:1207.5742 Theorem 2: (i)–(iii), scaled by 2k, and the conditional (I4)–(I6) | k=1..8 | 0 | −14 and −1 | not run |
| arXiv:2509.12439 Claim 44(iii), four variants (one copy, five variables) | | 0, also on 346, 492, 973, 981, 1000 | control type 2: −2 | |

The linear types 88 and 1153 never go negative (families of arXiv:2512.23316 and Claim 44(iii)). All families except the last are a multiple of an Ingleton expression plus nonnegative Shannon terms, so for these types the result holds for **every** parameter value. The same applies to both forms of the inequality of Makarychev et al. (arXiv:2509.12439 Claim 41), to arXiv:2607.16773 Theorem 11 and to the conditional Ingleton inequalities of arXiv:2012.04092 (for [3cI] and [4cI] also checked directly, `chk/cond4.py`).

So F, C and J are not consequences of these families together with Shannon's inequalities: 333, 1313 and 346 satisfy all of them and violate F, C and J. The text could say this; it supports the novelty of the inequalities.

### 3.3 Duality does not give the result for free

Under polymatroid duality the four new types are exactly the duals of four J types that BBS already exclude: 333↔346, 419↔1000, 612↔492, 1313↔973 (981 is self-dual). A referee will notice this. It does not settle the types, because the almost entropic region is not closed under duality for n≥5 (T. Kaced, arXiv:1611.04109, Theorem 1). This paper should be cited.

### 3.4 Searches

36 arXiv queries (≥4 s apart), Semantic Scholar citation lists of 2402.14053, 2509.12439, 2512.02767, 2512.23316 and 2607.16773, and read-only GitHub issue searches. Topical searches on Semantic Scholar: "almost entropic" since 2025 (17 hits); "extreme rays" with entropic, polymatroid, entropy or Shannon, 2026 (8); non-Shannon, information inequalities, entropy region, 2026 (122); Hexagon preprints on entropy or polymatroids, 2026 (257); double Markov or common information with entropic, polymatroid or Ingleton, since 2025 (22). By title and abstract, none of these works decides extreme rays of Γ₅. No PC-5396 submission was found. Issue #8315 (2026-12-26, upheld) concerns the same five rays but only their non-entropicity.

Works that are not on arXiv, read only as abstracts on Semantic Scholar (I did not open zenodo.org or hexagonmath.org):

| title, author | DOI | subject according to the abstract |
|---|---|---|
| Irredundancy and Extremal Staircases in Five-Variable Information Inequalities, J.-H. Yeo (= 2612.07371, title given in issue #9839) | 10.5281/zenodo.25575366 | which members of two families of Csirmaz and Csirmaz are necessary over Γ₅ (it cites arXiv:2512.23316; by 3.2 the families of that paper do not exclude the four types) |
| Matúš Inequalities and Book Extensions in Polymatroid Rank Completion, J.-H. Yeo | 10.5281/zenodo.25575717 | number of pages needed in book extensions; five labels |
| Information in Conditional Copies and Approximation of Overlapping Entropy Profiles, J.-H. Yeo | 10.5281/zenodo.25575490 | lower bounds for the information shared by two conditional copies |
| A five-variable threshold for non-Shannon constraints on pairwise entropies, "Dfr" | 10.5281/zenodo.25634353 | projection to singletons and pairs; uses a lift of Zhang–Yeung |
| The almost-entropic cone of four random variables is not semialgebraic, J. Chandler | 10.5281/zenodo.25218743 | four variables, sharpness of the stability bound of arXiv:2512.02767 |
| The Departure from Linearity, J. Montoya | 10.5281/zenodo.25496934 | four variables, group representations |
| Ingleton Stability and Induced Matchings of Linear Size: A Converse for Palette Parity Laws, Y.-F. Li | 10.5281/zenodo.25694516 | four variables, stability bound |
| Tensor product of polymatroids and linear rank inequalities on five and six variables, C. Padró | 10.5281/zenodo.25684825 | linear representability on five elements, not entropicity |
| The quantum entropy cone beyond strong sub-additivity, M. Berta, M. Fanizza, T. C. Fraser | none listed | linear inequalities for five-party quantum entropies |

None of these abstracts says which extreme rays of Γ₅ are entropic or almost entropic. One possibility stays open: the inequalities of the last paper hold for five classical variables too. The abstract does not say what they give there, and I could not test them. A human with access should.

## 4. Problems, by severity

**P1 (major). False statement about W and a claimed "new point" that is published.** solution.md line 129; echoed in README "Method" (last sentence) and line 229.
See 3.1. The quoted caution of the repository ("need not hold for limits") is also overtaken: by Corollary G the conditional inequality does hold for limits. The general strategy (a conditional inequality as a limit of unconditional ones, hence valid for almost entropic points) is described in arXiv:1207.5742, section "The second approach".
*Correction:* "The existence of W also holds for almost entropic vectors (arXiv:2512.02767, Corollary G; explicit error terms in arXiv:2607.16773), so the conditional statement holds for them too. The proof there builds W from a growing number of conditionally i.i.d. copies, followed by an Ahlswede–Körner reduction, and the gaps telescope. The proof above uses the same idea with two copies; new is the explicit unconditional inequality."

**P2 (major). Novelty item 1 and "Open part addressed" do not disclose the short route.** solution.md lines 18, 225–227; README line 13; `status.json` "novelty".
*Correction:* "That types 333, 419, 612 and 1313 are not almost entropic is stated in no source I found. It also follows in a few lines from Corollary G of arXiv:2512.02767 and the exact Shannon certificates of the PC-5395 repository (the corollary is used twice for 1313); the same argument covers all 16 types left open by BBS. New are this observation, the explicit inequalities F and C with finite certificates, and the complete table." Add the derivation as a second proof.

**P3 (medium). arXiv:2607.16773 is missing.** It is in the author's own download `sources/s2_2012.04092.json` (list of papers citing Studený) but was neither opened nor cited. Its Lemma 4(c), H(z_i|S)−H(z_i|M) ≤ i·I(S̄;a|S), **is** the solution's Lemma 4, and Construction 1(b), H(Saz_i)=H(Sz_{i+1}), is the step used in (F5).
*Correction:* open it, cite it, and mention it in the novelty paragraph.

**P4 (medium). Lemmas 3 and 4 carry no credit for more than one copy.** solution.md lines 68–75. Only k=1 is attributed. Known names and places: "book extension" (L. Csirmaz, arXiv:1312.6490; also named in arXiv:2509.12439, section "Many instances", after Lemma 45; BBS §9 (Conclusions) describe the same k copies under the name "book inequalities"), "n,m-copy" (arXiv:2512.23316, Definition 1 and Claims 4, 5), Step 1 of the construction in arXiv:2512.02767. Lemma 4 is also the computation in the proof of Lemma E(c) there.
*Correction:* one sentence with these references.

**P5 (small to medium). "Hedge" is the wrong word for types 373, 421, 590, 940, 1185, 1198, and their exclusion is not new content.** solution.md lines 18, 228; README line 13. BBS leave them open and the repository says "remains open". But all eleven types that violate (I:2) also violate [4cI] of arXiv:2012.04092 for groups of variables (overlaps allowed), without contraction. This is (V′) of arXiv:1207.5742, about which that paper says "These conditional inequalities are also valid for almost entropic points." 874 violates [3cI] = (IV′). I checked this with my own code (`chk/cond4.py`); 333, 419, 612 and 1313 violate neither, for any groups and contractions. (A second short reason: contraction preserves almost entropic vectors, arXiv:2509.12439 Claim 9, and the contraction by M violates (I:2) with M=∅, the case BBS call reliable.)
*Correction:* "left open by BBS"; list ten open types (these six and 333, 419, 612, 1313); call the six a direct consequence of a published inequality. The current `status.json` already does so; solution.md and README do not.

**P6 (small). "820 of them without contraction (K=∅) and 335 with |K|=1" is misleading.** solution.md line 173. All 1,155 orbits violate ZY with K=∅, because Lemma 2 allows overlapping groups and the coefficients of each of the six inequalities sum to 0: the instance (S₁,…,S_n | K) has the same value as (S₁K,…,S_nK | ∅). I checked this on all 1,198 listed instances. The same holds for "E1 after contraction" (line 228).
*Correction:* "the listed instance uses K=∅ for 820 orbits and |K|=1 for 335; contraction is only a convenience."

**P7 (small). Credit to the PC-5395 repository is incomplete.** (a) The instances of F for 333, 419 and 612 are exactly the rows of its table, translated by the maps p (for 874 the table has another instance, also violated with value −1). (b) The Ingleton scan over merged and conditioned variables for 333, 419, 612, 1313, part of milestone M2, is already in its log (each variable used at most once; the solution also allows overlaps), and its README says the same for [1cI]–[5cI]. (c) The name CDM comes from its log. (d) Neither #504 nor the repository is credited by author name (Jing-Hong Han; Danilo Hernandez, as given there).

**P8 (small). E2 is also in two opened sources that do not attribute it to Matúš.** It is the case z=c, k=2 of arXiv:2509.12439 Claim 42 and of the family displayed after the proof of Theorem 22 in arXiv:2512.23316, which that paper distinguishes from his ("strikingly similar"). The attribution to Matúš is supported by arXiv:1207.5742, Theorem 2 (i). Cite these places.

**P9 (small). "1,165"** is not printed in BBS. Write "1,165 (= 1,319 − 154)".

**P10 (small). Fields.** Theorem (iii) and §3 name GF(2), GF(3), GF(5). arXiv:2509.12439 (before Claim 21) and arXiv:2512.23316 (Preliminaries), citing Dougherty–Freiling–Zeger, say that for |N|=5 the extreme rays of the linear cone contain polymatroids representable over every field. So one field is enough after scaling. Mention this next to "that no smaller field works is not claimed". The Dougherty–Freiling–Zeger paper is on arXiv (0910.0284) and could be opened.

**P11 (small). Duality.** Add the pairs of 3.3 and Kaced's theorem. In §8 the "consistency check" that outcomes agree under duality needs its reason: linear polymatroids are closed under duality, almost entropic ones are not.

**P12 (small). Unopened preprints.** "As instructed" and "named in the task" mean nothing to an outside reader; `task.md` does not name them. For 2612.07371, issue #9839, which the author read, gives the title "Irredundancy and Extremal Staircases in Five-Variable Information Inequalities" and describes it as "on the separate question of irredundancy inside the relaxation". The abstract agrees (3.4) and does not touch the extreme rays. Say this. I could not identify 2612.08293: Semantic Scholar shows no Hexagon numbers. Among the 257 Hexagon preprints it lists for entropy or polymatroids, none is on this question by title or abstract. Say plainly that 2612.08293 has not been compared.

**P13 (small). Novelty paragraph.** The saved Semantic Scholar file for BBS is an error message; save the real list. Mention that the citers of Studený were also listed. Add the citers of arXiv:2512.02767 and arXiv:2509.12439, issue #8315, and the works in the table of 3.4 (seen as abstracts only).

**P14 (small). Wording in 5.4 "Origin".** "That e₁=…=e₅=0 (together with further independences) is impossible for an entropy vector on ray 1313": #504 proves that ray 1313 is not entropic. In the letters of the solution its premises are e₂=e₃=e₄=0, I(E;AD)=0 (which gives e₅=0), I(E;AC)=I(C;D)=I(A;C|BE)=0 and the values I(B;C|E)=I(D;BC|E)=2, I(A;C)=1; e₁=0 is a premise in the repository, not in #504. Say simply that #504 proved the ray non-entropic. Add the credit of P1 for the replacement of W by copies.

**P15 (small). Line 229, "For four variables the same mechanism … is behind Matúš's families",** has no citation and is too narrow: Matúš's theorem in arXiv:2512.23316 has five variables, and Lemma E of arXiv:2512.02767 holds for tuples of any length.

**P16 (small, clarity).** The question asks for two properties per orbit; the data have one field with two values. State once that "entropic" includes "almost entropic" and that "not almost entropic" includes "not entropic".

## 5. Title, README, completeness

* **Title:** fair.
* **README:** "Result" and "Limitations" are fair. "Open part addressed" needs P2 and P5; the last sentence of "Method" needs P1 (it suggests that the earlier variables could not work for limits).
* **Completeness:** nothing is missing. All 1,320 orbits have an explicit outcome in JSON and CSV: 139 entropic (6,383 rays), 0 almost entropic but not entropic, 1,181 not almost entropic (111,600 rays), 0 undecided. With my own code I confirmed the tallies, 117,983 distinct rays, Shannon inequalities and rank 30 for every representative, all 139 linear representations, all 1,181 + 17 violated instances, and the integer certificates of ZY, E1, E2, J, F, C.
* **Only implied:** completeness of the ray list is described as resting on two programs. A stronger argument is available: the list consists of 117,983 distinct vectors that are each verified to span an extreme ray, and the total 117,978 + 5 is published independently (BBS §7.6; arXiv:2410.15502, Table I; arXiv:2509.12439, Table 1). I suggest saying so.

## 6. What I did not check

* The hand proofs (J1)–(J8), (F0)–(F6), (C1)–(C13), (R). I checked only the final certificates.
* The enumeration from scratch, `verify.py`, `reproduce.sh`, the self test, and the claim that `search/one_copy.py` reproduces the 1,165 exclusions.
* Matúš 2007, Zhang–Yeung, Makarychev et al., the Dougherty–Freiling–Zeger papers and the BBS website: not opened. Attributions to them are second-hand.
* hexagonmath.org and zenodo.org: not opened. The works in the table of 3.4 and about 20 further recent arXiv papers: abstracts only. The content of 2612.08293 is unknown to me.
* Rate limits (for the record): arXiv API queries were at least 4 s apart. For Semantic Scholar the spacing was not kept everywhere: two of my scripts overlapped for a while, and after replacing a script one request came about 25 s after an HTTP 429 instead of 60 s.

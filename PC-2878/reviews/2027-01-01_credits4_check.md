> **Header note (added for the submission).** This is the report of a fourth checker of the credits of the run: a
> subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by
> the run; it is not an independent review. The report is unchanged below the line, except that the container path of
> the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was
> written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the passages changed after `2027-01-01_credits3_check.md`

Reviewer: AI agent with a fresh context. Scope: only the changed passages (older literature, the remark on the rotating Kepler problem, the last reading, README, `status.json`, `log.md`, `plan.md`, `archive/cold_read/`). Not in scope: the proof, the C++ programs, a new literature search.

- Start: 2027-01-01 15:14:38 UTC. End: 15:39:56 UTC.
- SHA-256 of the files as I read them:
  - `solution/solution.md` `9a34aa5b1ad85498e8137dcd566db84a1d1e8dc047f7ce8b3ac9b42cc30886c2`
  - `solution/novelty.md` `9185849e7767f444609aa428ab606074edb4437b871c587986a3d6bfd7549799`
  - `README.md` `2eeb0ff69787328bcd16dd46e53c0fd917a37e36959ecba9bd66f466e38f4be0`
  - `status.json` `9563a258b1ed5b242c59ae57284010f6834bfe5ce627e95c424008614802ed06`
  - `log.md` `2b556cb8cb6c284fac136eb6f6495cef79ab9d9bef7f6cb8a82a2f75dabf980e`
  - `plan.md` `d1608b61513f7c65275b313a45955f3b3b91a288873a78f918d96e920711dc4a`
- At the end all six files have the same SHA-256, and by their time stamps none of them was changed during my work.
- During my work the author's session began a new draft in `next_rev/` (`solution.md` l. 333 and 372, the action map, `kepler_check.py`). It is not part of this check. If it is released, the wording of no. 5 has to be joined with the new half-sentence in l. 372.
- I changed no existing file and used no network. My scripts are in `reviews/scratch_credits4/`.

"l." is a line of the file named; for a source it is a line of the LaTeX file in `sources/<id>/x/`. "Lee" is arXiv:1510.07248, version 1.

## Verdict

**The new credits are right. I found no false statement about a source, no wrong number of a theorem, corollary, proposition, remark or section, and no error in the mathematics of the remark on the rotating Kepler problem. Its conclusion for S^3 is complete.** No formula of the proof was changed: the 58 displayed formulas are identical, and no inline formula is lost.

- "The answer was known before in essence" (mu -> 1) is right and fair.
- "New here" (§11) and the claim do not have to be changed.
- One sentence of the README is false as it stands (no. 1). One statement on the last reading says more than was done (no. 2). The others are two omissions, one unclear passage, small inexact numbers and updates.

| no. | place | level |
|---|---|---|
| 1 | README l. 22; `status.json` l. 6 | README: false if taken literally, contradicts l. 14; `status.json`: unclear |
| 2 | `solution.md` l. 313, README l. 38, `status.json` l. 5, `archive/README.md` l. 12 | inexact: only 31 of the 63 comparisons use the Hamiltonian |
| 3 | README l. 5, 116, 120, `status.json` `open_issues`, `solution.md` l. 391–394, 417 | omission: one more unread work |
| 4 | `solution.md` l. 373 | omission: what Lee proves about the smallest action in Hill's problem |
| 5 | `solution.md` l. 371–372 | not wrong, but hard to follow: undefined letters, no source for the parity rule |
| 6 | README l. 49 | inexact numbers, one reference not named |
| 7 | README l. 37–38, `status.json` l. 5, `plan.md` l. 70 | update |

If the wordings below are used as they stand, no further check is needed.

## Problems, in order of importance

### 1. README l. 22: "nothing of this kind was found" (false for the index, inexact for the action)

*What is there:* "In the limit mu -> 1 [...] the answer was known before in essence: for the index by arXiv:1201.2032, for the action by arXiv:1510.07248 [...]. For 0<mu<1, the range of the theorem, nothing of this kind was found in the literature."

*What is wrong:* "Of this kind" refers to the index and the action. For the index the answer is in the literature for all 0<mu<1, and the README says so itself in l. 14: "That the index of B is 3 (Theorem C) [...] is contained in arXiv:2612.30195". For the action there is a partial result: arXiv:2407.19159, Theorem 3.6 (`soir_revised.tex` l. 1151–1154): "every symmetric periodic orbit with action less than A is a reparametrization of gamma [...] In short, in this parameter range, the retrograde orbit is the unique symmetric action minimizer." (indices left out). `novelty.md` l. 9 and `status.json` l. 6 describe both correctly.

*Proposed:* "For 0<mu<1, the range of the theorem, the index is known from arXiv:2612.30195 (see above), and arXiv:2407.19159 compares the action with that of the other *symmetric* orbits for small sets of parameters; a comparison with the action of all closed orbits was not found in the literature."

`status.json` l. 6 has "for 0<mu<1 nothing (named in solution.md, section 11); nor do the papers that cite the sources (Semantic Scholar)". This is meant as the result of the eight queries and is right in that sense, but it can be read like the README sentence, and "nor do" has lost its verb because of the insertion. *Proposed:* "...; on the action of the retrograde orbit for 0<mu<1 these older papers have no result (they are named in solution.md, section 11). None of the papers that cite the sources (Semantic Scholar) claims it either."

### 2. "63 formulas [...] compared [...] with values that are computed from the barycentric Hamiltonian" (inexact)

*Places:* `solution.md` l. 313; README l. 38; `status.json` l. 5; `archive/README.md` l. 12; docstring of `formulas_check.py`; as a record also `log.md` l. 404 and `plan.md` l. 68.

*What is wrong:* `formulas_check.py` makes 63 comparisons, and all agree, but only 31 of them use the Hamiltonian. I tested this by adding a small perturbation to `H`, and then to the effective potential, in a copy of the script (`depends_on_H.py`): a comparison that does not react does not test a formula against the Hamiltonian.

- 29 react to `H`: (1.1), (3.2) twice, (3.3) twice, (3.4), (3.5), (5.2), (5.3), (5.5), (5.6), (5.7) three times, Lambda and XS of §6, (6.1), (6.2), (7.1), (12.1) twice, (12.3), (13.1), (13.2) twice, (13.4) twice, (13.5), (13.6). Two react to the effective potential: the place of L1 and Gamma_L. These are the formulas that matter most.
- 32 react to neither. They compare typed formulas with each other or with numerical derivatives of the typed h or R: kappa, (1.4), the series of §1.2, (1.3), (3.1), lambda in (s,u), ell, U, (5.1), (5.4), (5.8), (5.9), (5.10), L > 0, q, rho-4, f_1, (12.2), the series for a' and b', the map to arXiv:2407.19159. This is a sensible test of definitions and algebra, but not one against the Hamiltonian. (1.3) is true by construction, because R is solved from it. That the points lie on the level of the barycentric Hamiltonian is not tested in the script; I added this test, and it holds to 3e-84.
- The docstring says "every numbered formula of solution.md". (4.1), (7.2), (7.3), (12.4) and (13.3) are not tested; (1.2), part of (1.6) and Lemmas 1 and 5 are tested as inequalities by `assert`, outside the 63.

*Proposed* for `solution.md` l. 313: "63 formulas of §§1, 3, 5–7, 12 and 13 were typed again from the text and tested at 840 random points with 90 digits (`formulas_check.py`): 31 of them, among them (1.1), (3.2)–(3.5), (5.2), (5.3), (5.5)–(5.7), (6.1), (6.2), (7.1), (12.1), (12.3) and (13.1), against values computed from the barycentric Hamiltonian or its effective potential by numerical differentiation; the others, for instance (1.4) and (5.8)–(5.10), against each other or against numerical derivatives. All agree."

For README l. 38 and `status.json` l. 5: "63 formulas were typed again from the text and tested at 840 points (31 of them against values computed from the Hamiltonian, the others against each other or against numerical derivatives)". In the docstring: "63 formulas" in place of "every numbered formula".

### 3. The unread book of Frauenfelder and van Koert is named only in `novelty.md` (omission)

*What is there:* `novelty.md` l. 18 says that the book *The Restricted Three-Body Problem and Holomorphic Curves* (2018) was not read. README l. 5 speaks of "three works that could not be opened", README l. 116 and `open_issues` in `status.json` do not name it, nor does "Not checked" in `solution.md` §11.

*Why it matters:* It is the place where a statement about the action in the two limits is most likely to be found.
- arXiv:2005.12046, l. 345 (Remark 1.6), on the period of the retrograde orbit: "For details, we refer to a beautiful exposition [book]"; `real_systole.bbl` l. 81–84 is this book.
- It is the only work that Semantic Scholar lists as citing Lee (`sources/search6/citing/1510.07248.json`).
- arXiv:2407.19159 cites its Lemma 4.2.1 for the star-shapedness (`soir_revised.tex`, after Proposition 2.4).

The remark in `novelty.md` that an answer "is not to be expected there" is convincing for 0<mu<1, but not for the limits.

*Proposed:* in README, Limitations (and in short form in `open_issues`): "The book of U. Frauenfelder and O. van Koert, *The Restricted Three-Body Problem and Holomorphic Curves* (Birkhäuser, 2018, https://doi.org/10.1007/978-3-319-72278-8), was not opened either. arXiv:2005.12046 refers to it for its remark on the period of the retrograde orbit, and it cites arXiv:1510.07248; it may contain more about the action in the limits mu -> 1 and mu -> 0." README l. 5: "look at the works that could not be opened", without a number. (Two manuscripts of Grisa on Zenodo are also named only in `novelty.md`, l. 17; they concern surfaces of section and convexity.) The same sentence can be added to "Not checked" in `solution.md` §11; then the list in l. 417 and the number in README l. 120 and in the last item of `open_issues` ("four works are named") change too.

### 4. `solution.md` l. 373: Lee's bound for the smallest action in Hill's problem is missing (omission)

*What is there:* "Lee gives bounds for some values in the action spectrum (Theorem D). That the retrograde orbit has one of these values is stated there as a guess without evidence (end of §6)".

*What is missing:* The same paper proves an upper bound for the smallest action itself, on the quotient RP^3: Corollary 6.3 (l. 1956–1962), l_1(Sigma_H^c) < 2 pi L_R(c-3^{-2/3}) "for the systole of the regularized Hill's lunar problem", and l. 1973–1977: "Because the upper bound of these estimates is global, we can say l_1 < pi for every c > c_H^0" (notation shortened). (Section 6 has Theorems 6.1 and 6.2, Corollary 6.3, Theorem 6.4; they share one counter.) In a paragraph on older work about the smallest action this belongs in the text. `novelty.md` l. 151 has the second half.

*Proposed:* "Lee gives bounds for some values in the action spectrum (Theorem D) and an upper bound for the smallest action on the quotient, which is less than $\pi$ at every energy below the critical one (Corollary 6.3 and the text after it)."

### 5. `solution.md` l. 371–372: the remark in parentheses is right, but cannot be checked from the text alone (clarity)

- L_R, L_D and gamma_{k,l} are not defined, and everywhere else in the text k is the energy parameter of §1.1.
- For "contractible if and only if k-l is even" no source is named. It is in arXiv:1201.2032, §7: "The circular orbits are contractible if and only if they are evenly-covered" (l. 575), and in the proof of Corollary 7.2: "the only contractible orbits are those which are evenly covered [...] the covering number of T_{k,l}-type orbit is given by (k-l)" (l. 586).
- The direct orbit: its lift (two turns, action 4 pi |L_D| > 4 pi L_R) is not mentioned, so the list of closed orbits on S^3 looks incomplete, although the inequality is there.

*Proposed* (m, n in place of k, l): "(In Lee's notation the energy is $-a<-\frac32$, and $L_R>0$ and $-1<L_D<0$ are the zeros of $a=\frac1{2x^2}-x$; so $L_R<|L_D|$, and $L_R=\frac2k$ with the $k$ of §1. The retrograde and the direct orbit, run through once, have the actions $2\pi L_R$ and $2\pi|L_D|$ and are not contractible; so the direct orbit closes on $\mathcal L$ after two turns, with the action $4\pi|L_D|>4\pi L_R=\mathcal A(B)$. The other closed orbits are the $\gamma_{m,n}$, $m>n\ge1$: $m$ turns on a Kepler ellipse, or on a collision orbit, during $n$ turns of the frame. They are contractible if and only if $m-n$ is even (arXiv:1201.2032, §7, proof of Corollary 7.2). They exist for $L_R^3<\frac nm<|L_D|^3$. For fixed $m,n$ their action $2\pi(\frac32m^{2/3}n^{1/3}-na)$ decreases in $a$ and tends to $2\pi(m-n)(\frac nm)^{1/3}$ when $a$ tends to the largest value for which they exist; so it is greater than $2\pi(m-n)L_R$. For even $m-n$ this is at least $4\pi L_R$; for odd $m-n$ the action doubles when the orbit is lifted, and the same bound results.)"

(L_R = 2/k holds exactly in the limit: there Gamma = 2a = k^2/4 - 4/k, and a = 1/(2x^2) - x at x = 2/k. So 4 pi L_R = 8 pi/k, in agreement with (T).)

### 6. README l. 49: sizes and references (small, inexact)

- "only files inside `solution/` (1.7 MB)": the 100 files have 2,159,132 bytes together, that is 2.2 MB. 1.7 MB is the space that `du` shows on this file system. In the same way the files in `reviews/scratch_*` have 495 MB together and not "about 250 MB" (`du`: 247 MiB). *Proposed:* "(2.2 MB)", "(about 0.5 GB)".
- The list of references that lead out of `solution/` leaves out l. 4 of `solution.md` ("recorded in `../README.md` and `../status.json`, the reviews are in `../reviews/`"). Two more are in comments or reports: `code/build.sh` l. 2, `independent/results/portable.txt` l. 42 and 71. *Proposed:* "Line 4 and the list of checks (§10) of `solution.md`, one remark [...]".

The statement itself is right: text, programs and logs of the three proofs are inside `solution/`, and no program there reads a file outside it.

### 7. Updates

- README l. 37 ("were not checked again"), `status.json` l. 5 ("were not checked again"), `plan.md` item 28 ("open"): out of date with this report.
- README l. 38 "After all reviews": the last reading was before this check. *Proposed:* "After the reviews of the proof".

## Optional remarks (no mistakes)

1. **Lee's formulas give more than the text says.** The lift of gamma_{k,l} has the linking number (k-l)/2 with B if k-l is even, and k-l if it has to be run through twice; for the direct orbit it is 1. So "action > 2 pi (k-l) L_R" is exactly action(gamma) > lk(gamma,B) * action(B), the whole inequality of Theorem 1(a) in the limit mu -> 1. I checked this with explicit lifted orbits (see below); `kepler_limit.py` tests the same inequality (`A > (k-l)*LR`) without saying so. One more sentence in the parentheses would be fair. It does not touch "New here", because the theorem is for 0<mu<1.
2. **Theorem 1 contains the comparison on the quotient for 0<mu<1.** A contractible closed orbit there has action >= action(B), which is twice the action of the retrograde orbit; for another one, twice its action is >= action(B), with equality only for the retrograde orbit. So the statement of Lee's Corollary 7.1 holds for all 0<mu<1 and all energies below L1. This would answer the natural question after "On L the comparison is another one".
3. arXiv:1201.2032 states the index result in its abstract also for S^3 ("in the universal cover there is always precisely one periodic orbit with Conley-Zehnder index 3, namely the lift of the doubly covered retrograde circular orbit"). Journal: Math. Proc. Cambridge Philos. Soc. 154 (2013), 243–260. That L covers the component in Moser's regularisation twice is in arXiv:2407.19159, Proposition 2.4.
4. For mu -> 0 the new paragraph speaks only of the action. The index in Hill's problem (dynamical convexity up to the critical energy) is in arXiv:2606.12912, which the README lists as context. The boxes of Theorem 4 contain Hill's problem itself (D = 1). If the part made by hand is valid there as well, which I did not check, Theorem 1 holds for Hill's problem too; that would be worth a sentence here, because Lee has only a guess for it.
5. arXiv:2407.19159, Theorem 3.6, contains the rotating Kepler problem (its mu = 0) on S^3 at the energies -c with 1.62 <= c <= 2.1: the retrograde orbit has the smallest action of all symmetric orbits. In this limit every closed orbit is a symmetric one turned by an angle, so there the theorem covers all closed orbits. It could be named next to Lee's formulas.
6. The last reading is called the author's own everywhere, which is right. In `solution.md` it stands under "10. Independent checks", and the link leads to the scripts only; no record of the derivations is stored. "(the author's own reading; only the scripts are stored)" would be more open.
7. `plan.md` l. 68 ("had read no titles older than 2024-06") and `log.md` l. 406 are a little too strict against the author; `novelty.md` l. 135 ("of most queries only the titles from 2024-06 on") is the right version, see its record of the second search.
8. `novelty.md` l. 149: "counted in the LaTeX sources" does not hold for arXiv:1804.03844, which is a PDF.
9. The filter by words in `novelty.md` l. 136 would not have found arXiv:2005.12046 (no such word in title or abstract; query v1 found it). So remarks inside papers on other subjects can be missed. The statement "no paper was found" stays right.
10. `archive/cold_read/`: the output of the 840-point run is not stored (I repeated it, see below). "1.2 series" compares h with itself for r >= 0.7. One of the 38 tests of `flint_semantics.py` is the constant `True`. `theorem4_prec.py` contains the absolute path `solution/code/arb`.
11. arXiv:2202.04009: its first weight is W_1 = sqrt(2) r_1 with r_1 = L_R/2 (I compared the two formulas at five energies), so it is the action of B up to a factor. The paper does not say this, and the word "retrograde" does not occur in it. No credit is needed.

## Checked without finding a problem

**Statements about the sources** (each compared with the source; numbers counted from the LaTeX files, with the counters as declared there and without commented-out environments).
- arXiv:1201.2032: Theorem 1.1, Corollary 7.2 (one counter per section); "contractible", index 3, all energies below the critical one; nothing on the action.
- Lee: Proposition 3.5, Corollary 7.1 (§7 is the appendix; "We already know that the systole periodic orbit is the retrograde orbit"), Theorem D, end of §2 ("A challenging problem is to get a suitable action spectrum estimate or systole bound for the restricted three body problem"), end of §6 ("Conjecturally, the author guesses [...] However, there is no evidence for this guess"). The object is the quotient RP^3, as the text says. Lee writes out no comparison with gamma_{k,l} ("it is easy to see", l. 816); the remark in `solution.md` supplies it.
- arXiv:2005.12046, Remark 1.6, and arXiv:1804.03844, Observation 11: only remarks, as the text says.
- arXiv:1010.2140: Proposition 5.1, Remark 1.9, Lemmas 5.2, 5.4, Corollary 5.3. I translated the proof of Proposition 5.1 by hand: it gives q > Ry/2 for every direction, as stated at Lemma 5. Both newer papers cite it for the star-shapedness.
- arXiv:2412.01777 (§11, "Not used"); arXiv:1103.3881 (`novelty.md`).
- None of these older papers has a result on the action of the retrograde orbit for 0<mu<1, also not for a small mass of one primary; nor have 2108.05741, 2101.04438, 2202.04009, 2311.01231, 1505.02713, 1605.06981 and 2001.09714.
- Authors, titles, versions, journal data and DOIs in the lists of references, as far as the stored files show them. All works listed as opened have a folder in `sources/`.

**The remark on the rotating Kepler problem.** Derived by hand from the Hamiltonian: both circular orbits, range of existence, action, its limit, parity, multiple covers, k and l not coprime, collision orbits, factor 2, action(B) = 4 pi L_R. Numerical check with explicit orbits lifted to S^3 (`lee_check.py`, `lee_collision.py`): 219 orbits gamma_{k,l}, 13 of them through collision and 71 with k, l not coprime, and the direct orbit at 5 energies. Closing after one or two turns, Lee's action (relative error below 5e-7, from the quadrature), the linking number with B and the inequality: no failure.

**`novelty.md`.** The eight query strings and numbers of hits (1, 1, 1, 7, 18, 15, 20, 1) agree with the XML files. All quotations are exact. Citing papers: one (the book) and four, none of the four on the three-body problem. Recount of the older papers with my own filter: 118 dated before 2024-06-01 (the text says 120), out of 174 older hits. I read the titles of all 174 and the abstracts of the closest ones and found no overlooked paper on the action of the retrograde orbit. arXiv:1510.07248 was among the hits of the first search (n5, s3), as the text says; so was arXiv:1201.2032 (n5).

**`archive/cold_read/`.**
- `formulas_check.py 20 77`: 63 comparisons, 0 failures. The 840-point run repeated (60 points each, seeds 11 to 24): 0 failures. I compared the typed formulas with the text: they are the same. Ten errors that I planted in them were all found (`planted.py`).
- `flint_semantics.py`: 38 of 38. `kepler_limit.py`: 387,000 orbits at 400 energies, all inequalities true; it takes Lee's formulas and the parity rule as input, which is what `novelty.md` says.
- `theorem4_prec100.log` against `solution/data/arb.log`: the 64 lines of the slabs, the sums (903680, 261068, 1162700 and 1475, 231, 682), the largest values and the lines PROVED are identical; only the times and the header differ. The script does run the unchanged `theorem4.py` with 100 bits, also in the processes of the pool.

**Files.** 99 of 99 checksums correct. Compared with the lists of checksums in `archive/`, only `solution.md`, `.html`, `.pdf` and `novelty.md` have changed since the package test of 12:04 UTC, as README and `status.json` say. HTML and PDF (19 pages) contain the new paragraph and the new item of §10. `status.json` is valid JSON. Times, numbers and results agree among README, `status.json`, `log.md` and `plan.md`.

**Novelty.** "New here" (§11), the summary of `novelty.md` and "New is ..." in README and `status.json` do not contradict the new paragraph: they claim the comparison for all parameters 0<mu<1, and the older results are for the limits.

## Not checked

- The proof and the programs of the proofs; whether the author's reading was complete (there is no record of it).
- Whether literature exists that is not among the stored hits (no network). The book of no. 3, Birkhoff's article, Grisa's article, Joung's thesis and the supplement of arXiv:2612.30195 are not in the files.
- The refused requests at Semantic Scholar for arXiv:1804.03844 (not stored) and the four planted errors mentioned in `log.md` l. 404 (not stored).
- The layout of the PDF; I read only its text.
- The draft in `next_rev/`.

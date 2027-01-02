> **Header note (added for the submission).** This is the report of a checker of the corrections after the complete
> review of the run: a subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and
> a brief written by the run; it is not an independent review. The report is unchanged below the line, except that the
> container path of the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as
> they were when it was written; what it asked for was done by the run afterwards, as `../log.md` records. Its working
> folder (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the corrections made after the complete review of 2027-01-01

Reviewer: AI agent with a fresh context. Scope: only the changes in `reviews/scratch_corrections2/changes.diff`, the new version of `next_rev/code/algebra_appendix.py`, and `README_draft.md`.

- Start: 2027-01-01 11:39:17 UTC. End: 2027-01-01 11:55:40 UTC.
- SHA-256 of `next_rev/solution.md`, at the start: `dc1f5856b1000e47bf7d2aad6801d8bf77626fa310ec63d8c216d80322c74e53`
- at the end: `dc1f5856b1000e47bf7d2aad6801d8bf77626fa310ec63d8c216d80322c74e53`
- My programs: `reviews/scratch_corrections2/own/`.

## Verdict

**No change to the mathematics is wrong.** I derived every changed formula myself and found no error and no gap. All ten findings of the last review are carried out.
**One sentence of the README draft is false** (finding 1). It has nothing to do with the proof.
Findings 2 to 5 should also be corrected before the release: a missing credit (2), statements that say more than was done or than the files show (3, 5), and two missing half-sentences in §9 (4). The rest is cosmetic.

## Findings

**1. README draft, l. 36-39 and l. 64: the new command stands in the wrong place, and two statements are not true for it. Level: error (README only).**
- `algebra_appendix.py` was put into the list "Its tests" (the tests of the third proof), with "output in `solution/data/arb_test.txt`". That file contains the output of three commands only. The output of `algebra_appendix.py` is not in it. The program also does not test the third proof.
- l. 64 says that the commands were run on 2026-12-31 and 2027-01-01 "with the final files" and names `2027-01-01_last_check.md`. `algebra_appendix.py` and `mut/mutate_appendix.py` are newer than these runs.

*Correction:* l. 36 as before ("10 s, 2 to 5 min, 1 to 4 min"). Move the command out of this block, for instance: "`python3 solution/code/algebra_appendix.py` (10 s, needs only sympy; expected last line: all true: True 30) checks the hand derivations of §13."
Add to l. 64: "`algebra_appendix.py` and `mut/mutate_appendix.py` are newer; the reviewer of the corrections ran them (`reviews/2027-01-01_corrections2_check.md`)."
This is true for the files with SHA-256 `2a5baeb5...` and `5bcb5c49...`.

**2. §5 l. 178, §13 l. 447, table in §11 l. 354: the argument for L > 0 is in arXiv:2612.30195, and the text does not say so. Level: unclear (credit).**
§4.4 of that paper (step (i), after the formula for the derivative of R along the segment; `main.tex` l. 1137) says: L is positive for Im u < k, because the difference of the two sides of (3.1) is R/(2 kbar) (|u - i kbar|^2 - y^2), and |u - i kbar| - y has a positive derivative at its zero. This is the same argument. New here is only the explicit formula for k kbar L.
*Correction:* l. 178: "Here $L>0$ (arXiv:2612.30195, §4.4), because ...". l. 354: "the first formula of (5.8) and $L>0$".

**3. Note at the beginning, l. 3: two statements say more than the files show. Level: unclear (honesty).**
- "worked without human help". §11 says that the plan (bound the action by an angle; arg W_* as a candidate) was part of the instructions at the start. The text does not say who wrote them. A reader must learn this here, not only in §11.
- "each of which started from the written files only". The author started these agents and gave them a written task (for example `scratch_final/BRIEF.txt`, and my own task). The last reviewer and I also saw the memory index of the author (one line of it says that the claim is "full solution").

*Correction:* "This text and the programs were written by an AI agent (a language model). Its instructions contained a plan (see the end of §11); after the start no human took part. The reviews, the audits and the second proof mentioned in §10 are the work of other AI agents. The author started them with a short written task; they had the files, but not the author's working session."
(I cannot check "no human took part". The log names only an automatic "stop hook". The author must know whether it is true.)

**4. §9, l. 283 and l. 291 (degree definition): two small steps are missing. Level: unclear.**
- (a) The new text divides by the root of dlambda(e_1, e_2), but e_2 is the projection of "±IJp", and the sign is never fixed. With the lower sign dlambda(e_1, e_2) = -|p|^2, and the root does not exist. The upper sign is the right one: dlambda(e_1, e_2) = |p|^2.
  Proof: dlambda(a, b) = <Ia, b>. So dlambda(p, .) = 2 lambda_p is zero on Jp and IJp, and dlambda(Jp, IJp) = |IJp|^2 = |p|^2.
  *Correction:* l. 283: write "+" in place of "±" and add "$d\lambda(e_1,e_2)=|\mathsf p|^2>0$". l. 291: "both vectors divided by $|\mathsf p|=\sqrt{d\lambda(e_1,e_2)}$".
- (b) "turns by exactly this angle" is true, but the text only shows that the two directions agree at the end. So the two angles could still differ by a multiple of 2 pi.
  *Correction:* add "(at every time the positive factor changes a direction by less than $\frac\pi2$, so the two angles cannot differ by a multiple of $2\pi$)".

**5. §10, l. 310: "about 35 million points, for mu from 10^-12 to 1-10^-12 and for k down to the relative distance 10^-15". Level: unclear (sounds like more than was done).**
The widest ranges belong to only 0.55 million of the points. According to the report it was: 33.6 million points in double precision, mu from 10^-9 to 1-10^-9, distance from the critical k at least 10^-9; 1.44 million at low energies with 220 bits; 0.55 million with 220 bits, mu from 10^-12 to 1-10^-12, distance down to 10^-15. The sum is 35.6 million.
*Correction:* "It tested (2.1) at 35.6 million points: most of them in double precision for $10^{-9}\le\mu\le1-10^{-9}$, and 0.55 million close to the critical energy with 220 bits, for $\mu$ from $10^{-12}$ to $1-10^{-12}$ and for $k$ down to the relative distance $10^{-15}$ from its critical value."

**6. §10 l. 313, §13 l. 408, README draft l. 20: "checks the steps of §13", "the steps between them". Level: cosmetic.**
Not all steps are in `algebra_appendix.py`. Missing are, for example: (1.3), (3.4) and the formula for lambda; the step from (3.5) to (5.5), (5.6); the derivative of (5.4) in the direction e^{i chi}; h~_r, h~_phi, Q_2, E_2 in (5.9); the last step to (6.1), (6.2); the formula for rho - 4 in (7.1). Except for the derivative in the direction e^{i chi} (one line by hand) they are in `algebra.py`.
*Correction:* "checks (13.1)-(13.6), most of the other steps of §13 and the map ...".

**7. §0, l. 30 and l. 40: only `code/algebra.py` is named for "all algebraic identities" and "the identities used". Level: cosmetic.**
The formula for k kbar L is now used in the proof. It is checked in `algebra_appendix.py`, not in `algebra.py`.
*Correction:* name both programs.

**8. §1.1, l. 60-62: which coordinates? Level: cosmetic.**
A few lines above, Z, w^ and the scaled lambda were introduced "from now on". The new formulas are in the unscaled z, w. Also z', w' are fixed only up to a common sign.
*Correction:* "this means, in the unscaled coordinates $z,w$ and up to a common sign of $z',w'$,".

**9. Run with python-flint 0.8.0. Level: cosmetic.**
- §10 l. 305 does not name the file. *Correction:* add `../archive/arb_dev/complete_run_flint_0.8.0.log`.
- README draft l. 78: "gave the same log". *Correction:* "the same log apart from the version and the times".
- `archive/README.md` does not mention this file. *Correction:* add it to the entry for `arb_dev/`.

After these corrections the PDF, the HTML file and `data/SHA256SUMS` have to be made again. At present all 99 sums are right.

## The ten findings of the last review

| no. | subject | state |
|---|---|---|
| 1 | map to the surface in arXiv:2407.19159 | done, correct (wording: finding 8) |
| 2 | L > 0 after (5.8), and in §9 | done, correct (credit: finding 2) |
| 3 | degree definition of the index | done, correct (two half-sentences: finding 4) |
| 4 | the unread article in §11 | done; author, title, journal, date and DOI agree with the stored answer of Semantic Scholar |
| 5 | who are author and reviewers | done (wording: finding 3) |
| 6 | derivation of (1.1) | done, correct |
| 7 | factor kappa in §4 | done, correct |
| 8 | "about 0.49" in §8 | done; agrees with both reports (0.490 and 0.48980) |
| 9 | origin of the plan | done; it agrees with `log.md`; the instructions themselves are not among the files |
| 10 | checksums, paths | done; 99 of 99 sums right; all paths to `reviews/` and `archive/` begin with `../`, and the files exist (this report was the only missing one) |

## What I checked and how

**The change list.** `changes.diff` is the complete difference between the reviewed file (SHA-256 `9cb04806...`, as in the last report) and the present one. `theorem4.py`, `algebra.py` and `algebra_extra.py` are unchanged.

**§1.1 and §13 "(1.1)".** I derived by hand: the shift of the Hamiltonian, K^ = (4R/kappa^2)(H + C/2), and X = R times the field of H on {K^ = 0}.
For the surface in arXiv:2407.19159 I used the source (Hamiltonian, sense of the frame, q + mu = 2z^2, p = w/conj z, K_{mu,c}) and derived the map, mu' = 1-mu, energy parameter C/2, the factor mu/8, the factor 1/4 and the cancellation of the terms with c. All signs are right.
`own/map_own.py` starts from the definitions in both papers, 300 random points, 60 digits: all differences are below 10^-57. The map has determinant 1/16 > 0 and multiplies dw^dz by 1/4, so it keeps the orientation and the direction of the flow. The conclusions about closed orbits, linking numbers, indices and actions follow.

**Sign of L.** By hand: the two forms of K^/R, d/dR of M = kL, and the final formula. All quantities are used only where they exist. (5.8) is used on segments and rays with |u^| <= 0.8 < 1 (§§5, 8, 12 (iii)) and on B (§9). There Im u < k and Z is not 0, the point lies on L, and R < R_L. So the argument covers all uses.
`own/sign_L.py`, 400 points, 50 digits: formula for L right to 7*10^-48, L > 0 at all points, and dR/du_2 from (5.8) agrees with difference quotients to about 10^-25 and is positive.

**Index by the degree definition.** I counted the statements in the source: Proposition 2.15 is the right number, and it says what is used. Its map rho is (psi psi^T)^{-1/2} psi, so the positive factor stands on the left, as the text needs. Trace < 2 follows, because a trace >= 2 would give a positive eigenvalue. Dividing both vectors by the same positive periodic function changes no angle and not the matrix at the end.
`own/index_own.py` at 8 parameter points (mu from 10^-4 to 0.999): with the frame of §9 the matrices are symplectic, vartheta/pi is between 3.54 and 3.96, all vectors turn by 1.66 to 1.999 turns, and the special vectors turn by exactly vartheta. With the Hamiltonian, the frame and Proposition 2.15 of arXiv:2407.19159 the index is 3 at all 8 points.
`own/frame_sign.py` and `own/polar.py`: the sign in finding 4 (a), and the argument in 4 (b) for 300 random paths.

**§§4, 8, 10, 11.** I compared every new number with the last report and with the files of that review (volumes, counts, 12 parameter points, ranges). They agree, except for the wording in finding 5. The log of the run with python-flint 0.8.0 differs from `data/arb.log` only in the version and in two lines with times.

**`algebra_appendix.py`.** I ran it: 30 of 30 true (5 s). `mutate_appendix.py`: 44 of 44 errors found (37 s), and every one of the 30 checks fails for at least one of them. I read the six new checks line by line: they test what their names say. 17 errors that I planted myself in the new checks were all found (`own/my_mutants.py`). `algebra.py`: ALL OK.

**HTML and PDF.** All changed passages are in the HTML file, and it has as many formulas as the Markdown file (1256). With a small program of my own I found 12 of the new passages in the PDF.

**README draft.** I compared the changed sentences with the reports and files. Apart from findings 1, 6 and 9 they are true. The statement that one more agent checked the corrections is true with this report.

## What I did not check

- Anything outside the changes: the rest of the proof, the second proof, the C++ programs. I did not run `theorem4.py`.
- The instructions with which the work was started, and whether a human took part.
- Two numbers that are only in the last report and not in its stored output: 33.6 million points, and 920 points for the identities.
- The layout of the PDF: there is no program here that shows its pages.
- The network: not the article of Grisa, not the supplement of arXiv:2612.30195.
- The compiled version of arXiv:2407.19159. The number 2.15 is from my count in the source; the same count gives Theorem 3.6, which `task.md` names.

I wrote only in `reviews/scratch_corrections2/` and this file. At most seven of my processes ran at the same time. No network, no git, no compiler.

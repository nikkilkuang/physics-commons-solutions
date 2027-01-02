> **Header note (added for the submission).** This is the report of a referee of the whole text of the run: a subagent
> of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it
> is not an independent review. The report is unchanged below the line, except that the container path of the run folder
> is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what
> it asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Referee report on "The lift of the retrograde orbit is the unique closed orbit of least action (PC-2878)"

Start 2027-01-01 17:06:21 UTC, end 18:09:42 UTC (`date -u`).
Text: `reviews/scratch_referee/solution.md`, 514 lines, SHA-256 `4bc3752c9ce28775b26e667c02e978fe63ae7386874b4e8800e83c8f62f359bb`; `solution/solution.md` has the same checksum.
The referee is an AI agent with a fresh context. I had not read any other review, the log, the plan, the README, the status file or the contents of the archive when I wrote this. (Two listings showed me file names there; I opened none of the files.)

## Recommendation

Accept after a minor correction: I followed every step of the proof from (1.1) to the index, found no gap, and my attempts to refute the theorem failed. One sentence about the literature (line 24, uniqueness of the retrograde orbit) is false as written and has to be corrected; the proof does not use it.

## Findings in the order of the text

**1. Line 24 (and line 366). ERROR** (a remark on the literature; Theorem 1 and its proof are not affected)

> "By uniqueness (U. Kandel, arXiv:2612.30195, Theorem 4.1) there is only one such orbit; the proof does not need this."

"Such an orbit" is, by Theorem 1, a symmetric periodic orbit "which goes once around the primary, against the rotation of the frame and without collision". Theorem 4.1 of the cited paper proves uniqueness in a smaller class. Part (1) is about orbits whose curve is *embedded* (this is the definition of a retrograde orbit there), part (2) about orbits along which the polar angle never increases. The paper says expressly: "The word *embedded* cannot be dropped: numerically there are periodic orbits with winding number −1 that intersect themselves", with an example for μ = 0.7, C = 3.925 (also in "Scope", §1.1 there).

I checked the example with my own integrator. It is a second orbit of exactly the kind described in Theorem 1:

- it meets the axis orthogonally twice (up to 1e-9), so it is symmetric; winding number −1.000000; no collision (smallest distance from the primary 4.0e-5); its curve crosses itself 60 times (counted with 16,000 and with 48,000 points);
- its closed lift has action 8.8523 A(B) and linking number 7 with B (Gauss integral and winding of W_*), so A/(lk·A(B)) = 1.2646. Theorem 1(a) holds for it.

My own scan finds the same family at a second energy (k/k_c − 1 = 1e-5: 8.8541 A(B), linking number 7).

The point deserves care, because the problem statement says that uniqueness "of such retrograde orbits" is not known in general. Proposed text for line 24:

> "The polar angle decreases strictly along the orbit found here (§4), so its curve has no self-crossings, and by U. Kandel, arXiv:2612.30195, Theorem 4.1, it is the only orbit of this kind without self-crossings; the proof does not need this. Without this condition uniqueness fails numerically (ibid., §4.1, for μ = 0.7, C = 3.925). Theorem 1(a) holds for the lift of such a second orbit as for every other closed orbit."

Line 366: "uniqueness of the retrograde orbit among curves without self-crossings (Theorem 4.1)".

**2. Lines 15–16 and 147. MISSING** (small)

> "a curve that goes once around the primary for $s\in[0,\pi]$ in the negative sense, without collision"

Apart from the words "simple type" the text nowhere says that this curve has no self-crossings. It follows at once from Xs = Ω > 0, but it is what identifies B with the retrograde orbit of the literature (definition and Theorem 4.1 of arXiv:2612.30195; the orbits of Birkhoff as described there). Add in line 147 "a closed curve without self-crossings, because θ is strictly monotone", and preferably the same property in Theorem 1.

**3. Line 26. MISSING** (small; a matter of logic in the presentation)

> "By the dynamical convexity proved in the same theorem (cited here, not proved) every closed Reeb orbit on $\mathcal L$ has index at least $3$. So $B$ minimises the index as well as the action, and the answer to the question of PC-2878 is yes."

This order suggests that the answer rests on a cited theorem. It does not: the question asks for the minimum of the action and for index 3 of the minimiser, and dynamical convexity is expressly not part of it. Proposal: "Theorem 1 answers the question of PC-2878: yes. With the dynamical convexity proved in the same theorem (cited here, not proved) B also minimises the index."

**4. Line 58. STYLE**

> "A few letters have different meanings in different sections and are defined where they are used: $q$ …, $f$ …, $t$ …, $h$ …, $\nu$ …, $\zeta$ …"

The list reads as complete but is not. Also with two meanings: ϑ (½√m_g in lines 207, 433; an angle in line 291), τ (lines 142 and 176; line 185; line 283), Y (√R·y, line 158; the Picard set, line 224), M (line 448; line 495), m (number of turns in Theorem 1 and §11; the bound in (4.1)), A (brackets in §6; A_0, A_± in §12), J (𝖩 in §9; Im(Z̄ŵ) in §13), α (§7; §11). Every use is defined where it occurs and I was never misled. Write "among them", or rename ϑ in line 291.

**5. Lines 4 and 293–342 (§10). STYLE**

§10 is mainly a history of reviews and corrections with relative paths (`../reviews/…`, `../archive/…`). For a journal, keep the list of independent proofs and tests and move the history to the supplement.

**6. Line 399. STYLE**

> "A person should look at the supplement, the article, the thesis and the book before the result is submitted."

Honest and useful now, but an instruction to the authors. It has to be carried out or reworded before submission.

**7. Lines 370–371. STYLE** (optional addition)

The comparison with Lee's Corollary 7.1, which is about the quotient ℒ/±1, would be immediate with one more line: by Theorem 1(a) the simple retrograde orbit also has strictly the least action on the quotient, and every contractible closed orbit there that is not one of its covers has more than twice its action. (If a closed orbit lifts to a closed orbit, the action is the same and A(B) is twice the action of the retrograde orbit; otherwise apply the theorem to the orbit run through twice.) arXiv:2108.04581 and arXiv:2202.04009 (rotating Kepler problem as a toric domain) could be cited there; they contain no statement about the least action.

**8. Lines 449, 491, 492. STYLE**

The numbers (12.4), (13.4), (13.5) are never referred to in the text ((12.4) is used in `theorem4.py`). Harmless.

No finding is a GAP. I found no contradiction between sections, no wrong equation reference and no number that differs from `data/`.

## Answers to the six questions

**1. Does the theorem answer the question?** Yes. μ ∈ (0,1) is the mass of the primary in question, so both components are covered; C > C_{L1}(μ) is E < L_1(μ); "every closed Reeb orbit different from B as a set" includes collision orbits, non-symmetric orbits and covers; covers of B are treated separately. The action is the one meant in the problem: I checked the linear map at the end of §1.1 to the surface of arXiv:2407.19159 by hand (the form becomes ¼ of the one used here, the terms with c cancel). Theorem 1(b) gives index 3 in a trivialisation that extends over a disk; B is non-degenerate, so the semicontinuous extension is not needed. The quantifiers are right and no hypothesis is hidden. The problem asks about "a retrograde orbit of this kind", so the error in line 24 does not weaken the answer.

**2. Is the reduction complete?** Yes. I derived each implication myself:
regularisation and (1.1); Lemma 1 with the closed box in (D,p) and its limits; Proposition 2 including covers and the sign ε; (3.1)–(3.5) and the values at collision; gluing, that is (2.1) from min(F_W,F_g) − m and min(G_W,G_g) − m; smoothness of W_* and its zero set; λ(X) > 0 also on B from the second half of (I); closing of B after two turns; symmetry; Lemma 5 and the neck criterion including y = 0; (7.1)–(7.3) and the intermediate value argument; ω·A(B) ≤ 2π(1 − δ²); the index in both definitions.
Orbits close to B need no separate argument, because (I) is proved up to and including B in every direction. The only thing missing is the remark of finding 2.

**3. What is left to the computer?** Exactly (E), (T), (O), (I), (A) in §4. The list is complete: I found no other place where a numerical fact is used. I compared `theorem4.py` function by function with the text and read its main functions a second time. The boxes fill the parameter domain by construction (each is accepted, shown to be empty, or halved), and the formulas are those of the text. I also read the 730 lines of C++ completely; I found no unsound step, and the formulas are right (calculation 4 below).

**4. Contradictions, leftovers, numbers.** Apart from the findings above none. I compared the numbers in §8 and most of those in §10 with the files in `data/` and `independent/results/` by my own scripts: box counts, largest values, times, 84 parameter points with 140 orbits, 84,651 lower bounds and 161,408 enclosures, 2,005,259 comparisons, 55 and 11 planted errors, the 512 / 640 / 2830 / 370 parameter boxes of the second proof. All agree. All checksums in `SHA256SUMS` are right. The PDF has the same words, all 40 equation numbers and all long numbers of the Markdown file.

**5. Literature.** Except for finding 1 I found every statement right that I could compare with the stored sources (arXiv:2407.19159, 2612.30195, 1510.07248, 1201.2032, 1010.2140, 2005.12046, 1804.03844, 2006.06266, 2506.17867, 2606.12912, 2612.32098, 2612.41346, 2412.01777, PC-1147, PC-5945). In particular arXiv:2612.30195 contains lk ≥ 1 and index 3, but no comparison of actions. I found nothing in them that the text calls new. What is proved, what is only numerical and what is cited is clearly separated.

**6. What I demand before acceptance.**
Necessary for correctness: the correction of line 24 (and the word in line 366). Nothing else.
Recommended for the reader: findings 2 and 3.
Taste: findings 4–8.

## My own calculations

All programs are in `reviews/scratch_referee/own/`; the formulas were typed from (1.1) or from the barycentric Hamiltonian, not from the repository.

1. **Formulas.** 132 random parameter and phase points, 60 digits, also D to 1e-6, 1 − D to 1e-7, k/k_c − 1 to 1e-9: every formula of §§1, 3, 5, 6, 7, 12, 13 agrees with values computed from the barycentric Hamiltonian (1e-30; 1e-19 to 1e-16 where I used nested difference quotients). Smallest ratio in Lemma 5: 1.02 (> 1). The three `algebra*.py` programs, run in my copy, report all identities true.
2. **Complete rerun of `theorem4.py`** (copy with the published checksum, 3 processes): 899 s, PROVED; (O) 903,680 accepted, 261,068 empty, 1,162,700 halved; (E), (T), (I), (A) 1475, 231, 682; largest values 23.944, 0.02168, 0.07007. Identical to `data/arb.log` except for the times.
3. **Is the program vacuous?** No. With "F > a" in place of "F > 0" it accepts thresholds only below the true minimum that I computed independently, and close to it (11 parameter pairs, no exception). Example μ = 1e-6, k → k_c: F/(8p²) accepted up to 0.1155, true minimum 0.1933; 4G/k up to 0.547, true minimum 0.625. Inclusion test with boxes of random size: 14,436 enclosures by (5.2), (5.3), 7,300 neck bounds, 7,218 tests that a box with a point is not discarded, 903 values for B; no violation. Assumptions about the library (NaN, order of arguments, intersections): 68,000 random operations, no violation.
4. **C++ source.** I converted the expressions of `model.hpp` and `inner.cpp` mechanically and evaluated them at 94,000 points, 6,775 of them with κR ≥ 0.8: F_W, G_W, F_g, G_g and Re(Xu/ku) agree with my vector field (largest relative deviation 2e-10). The tide formulas also agree next to the second primary (475 points with 60 digits, D down to 1e-9). The neck criterion held for F at 24,906 and for G at 51,185 points, never where F_W ≤ 0 or G_W ≤ 0.
5. **Attack on the inequalities.** 208 parameter pairs (μ from 1e-12 to 1 − 1e-7, k/k_c − 1 from 1e-10 to 8), 31.2 million points with local refinement: always 0 < Xφ < ωλ(X). Smallest Xφ/(ωΛ) 0.478; smallest (1 − Xφ/(ωΛ))·k³/12 0.664. Smallest margins: (O) 0.490 and 0.482, (I) 0.264 and 0.747, (A) 0.190 and 0.625, as quoted at the end of §8.
6. **The orbit B** at 48 pairs: (kT_B/8π − 1)k⁶ between 0 and 15.996 (needed ≤ 24), |u_B|/k ≤ 0.0157 (needed < 0.03).
7. **Search for closed orbits with A ≤ lk·A(B).** None.
   - Newton iteration from 17,500 random points at 35 parameter pairs: 2,307 hits (with repetitions), smallest A/(lk·A(B)) 1.0205.
   - Symmetric shooting at 220 pairs (μ from 1e-9 to 1 − 1e-6, k/k_c − 1 from 1e-7 to 3): 879 orbits up to about 3.1 A(B), smallest ratio 1.0025, at k = 18.7. The ratio tends to 1 like 1 + 16/k³.
   - Longer symmetric orbits, of one type, up to 12 A(B) at 8 pairs: 112 orbits, smallest ratio 1.215.
   - Newton iteration for actions between 2.6 and 5.2 A(B) at 10 pairs, no symmetry needed: about 500 hits (with repetitions), smallest ratio 1.163. In a repeated run with a fine test every orbit was symmetric; three orbits of the first run did not recur and were not tested for symmetry.
8. **Linking numbers without W_***: Gauss integral of polygons in S³, oriented by λ∧dλ, for 46 orbits at 9 pairs. All equal the winding number of W_*, including the sign.
9. **Index of B in another frame** (J∇K̂, K∇K̂ with quaternionic J, K, modulo the flow) at 50 pairs: every transverse vector turns by 1.662 to 1.9992 turns, so the index is 3.
10. **Volume test** (necessary for (0.1)) at 11 pairs: the mean of Xφ/(ωλ(X)) lies between 0.671 and 0.9998, and A(B)² < V.

## What I did not check

- I did not compile or rerun the C++ programs (no compiler allowed), and did not read or run the second proof in `independent/`. I read only its result files.
- I did not run `reproduce.sh`, `test_theorem4.py`, `algebra_arb.py`, or the programs in `code/num` and `code/mut`.
- I did not check what §10 reports about other reviews, other compilers and the author's last reading, nor the non-symmetric orbits mentioned there. My Newton searches met no orbit that I could establish as non-symmetric, so I have no numerical evidence of my own about non-symmetric ones. The proof does not distinguish them, and the test of the pointwise inequalities (calculation 5) covers them.
- I did not check the correctness of Arb/FLINT, of Python or of the processor.
- Not stored, so not seen: Birkhoff 1915, the article of Grisa, the thesis of Joung, the book of Frauenfelder and van Koert, the supplement of arXiv:2612.30195. The claim of novelty is therefore checked only against the stored sources.
- I had no renderer for the PDF, so its layout is not checked.

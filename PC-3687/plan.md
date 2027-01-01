> **Header note (added for the submission).** This is the run's plan with checklist, unchanged below the line, in its
> final state (all items finished). It records intermediate states and the checklist of the first design (version 1,
> superseded). Where it leaves a decision "to the user", it means the person who would read the run's files afterwards;
> the review it leaves open (Sec. 6.6 and the passages changed after review 6) was done before submission by our
> separate AI review (`README.md`). The submitted claim is stated in `README.md`. Folders and files of the run that it
> names but that are not included here: the root `code/` (working scripts), `archive/` (earlier versions), `sources/`
> (downloads), `review_pack*/` (the copies given to the reviewers), `tmp_*/`, the first design (`solution/part1-9.md`,
> `solution/solution_draft.md`, `solution/code_v2/`, `solution/data_v2/`) and the scripts and data files of `solution/`
> that the final `run_all.sh` does not use (`EDITS.md`, section 6); paths into them are kept as the run wrote them.

---

# Plan (PC-3687)
**Target.** For every PIE positive S-matrix (Def. 3, 5 of 2502.18033): decide (A1) all singularities of each f_n isolated; (A2) no infinite-order branch point. Proof or explicit PIE counterexample
for each, plus the consequence for the canonical factorization (6.7).

## Current design (since 16:35 UTC, after review 1; text complete since 17:12 UTC)
- **M_I** = [(s+1/2)(t+1/2)+1]A+B, A=V*2F1(-s,-t;1-w;1/4), B=[A(s,t-1)-A(s,t)]/s: self-adjoint pencil, no branch point in D, real recombinations accumulate at t=-1/2. Replaces the old M_I and the reviewer-type example (s+1/2)(t+1/2)[V-J/4]+delta.
- **M_II** = (s+1/2)(t+1/2)[V+(beta(s)+beta(t))/4]+[f(s)+f(t)-f(-1/2)]/100, beta(s)=int_0^1 z^-s/(1+z)dz, f with exponent 7/2.
- **Theorem 3**: factorization with single-valued finite products over O if and only if (A_O): over each compact subset of O only finitely many zero germs are singular, at finitely many points (finite order is then automatic); so imposing (A_D) suffices. Near t=-1/2: this form fails for M_I and M_II; the printed (6.7) has no uniform extension to -1/2 for M_II (it holds on a slit neighbourhood); for M_I it holds globally with the f_n on a cut plane (formula (PF)).

| Step | Content | Route used (alternatives) | Status |
|---|---|---|---|
| N1 | Theorem 1: positivity, pencil, PIE, branch points at -1/2, infinitely many branches (Sec. 2) | self-adjoint pencil (exchange of dominance; reviewer-type example: F6, F7) | reviews 2, 3, 4: proved as written; small repairs after review 4 (F3, F6, F8) done |
| N2 | Theorem 2: positivity, PIE of M_II, logarithmic point (Sec. 3-5) | Gamma factors + compactness (saddle analysis F2; interval arithmetic not needed) | reviews 2, 3, 4: proved as written, incl. Remark 4.1 (M_II is not literally PIE) |
| N3 | Theorem 3: equivalence and consequences (Sec. 6) | monodromy + Runge (termwise A_n of the paper: impossible for M_II, 6.5(iv)); Hadamard for (PF) | reviews 2, 3, 4: equivalence (now 3(a)), (PF), 6.5(iii)-(v) correct |
| N3b | Theorem 3(b): literal PIE => (A_O) near all pole segments; Theorem 3(c): accumulating poles => not PIE and (A_O) false (Sec. 6.3, 6.4) | gap bound from crossing symmetry; winding numbers + open mapping (from review 4, F1; re-derived); open-closed argument on I_1 (review 5, finding 1; re-derived) | review 5: 3(b), 3(c) correct as written; review 6: literal version of Step 0 correct, two repairs; their final wording is not independently reviewed (N5f) |
| N3c | Theorem 3(d), example M_III (Sec. 6.6, 6.7): PIE as in the problem statement and Assumptions 1, 2 on D for each f_n do not give (A_O) | two contact points 3/2, 5/2 and first term V*2F1(..;-1); near-double zeros for odd n, Hurwitz; PIE by scaling limits, exact identities, Casoratian, summation formula (uniform saddle analysis avoided) | new version written 01:16 UTC (1 Jan), numerics ass_on_d.py, miii_lemmas.py, miii_pie.py, miii_int.py; Sec. 6.7: review 7 "no gap"; Sec. 6.6 not independently reviewed (N5f) |
| N4 | final code, data, figure (Sec. 8) | | done; run_all.sh: 29 runs in three lanes, 6 min 1 s on 14 cores, all exit 0, data reproduced byte for byte (1 Jan, 02:30 UTC) |
| N5 | second fresh-context review (three reviewers) | | done 18:14 UTC: Theorems 1-3 proved as written; findings repaired |
| N5b | third fresh-context review of the changed parts (two reviewers) | | done 19:24 UTC: Theorems 1-3 confirmed; 6 + 12 findings on wording and precision, all repaired by 20:05 UTC |
| N5c | fresh-context review of the passages rewritten after review 3 (one reviewer) | | done 21:36 UTC: Theorems 1-3, (PF), Remark 4.1 confirmed; findings F1-F8, all repaired by 22:06 UTC |
| N5d | fresh-context review of Sec. 6.3, 6.4, 6.5(i),(ii), Sec. 0, 1, 9, Remark 2.2 (one reviewer) | | done 22:52 UTC: no gap in Theorem 3(b), (c); 9 findings, all repaired by 23:09 UTC |
| N5e | fresh-context review of the passages changed after review 5 and of Sec. 6.6 (one reviewer) | | done 00:13 UTC (1 Jan): no false theorem; 6 findings, repaired by 01:25 UTC (findings 2, 5 by the new example) |
| N5f | review 7: part 1 Sec. 6.7; part 2 Sec. 6.6 and the passages changed after review 6 | | part 1 done 02:08 UTC: no gap, "(d2) is proved as written"; 8 findings, repaired by 02:16 UTC (the reviewer was stopped by a safeguard afterwards, while correcting details of finding 2); part 2 stopped by a safeguard before a report was written; not restarted, decision left to the user |
| N6 | fix findings of review 7, full rerun of run_all.sh, final README and status; novelty re-check | | done: findings of review 7 (Sec. 6.7) repaired; final rerun with all 29 runs done 02:30 UTC; novelty re-check done 01:32 UTC (nothing new) |

## Checklist of version 1 (archived in archive/v1; finished, superseded by N1-N6)
1. [done] Read sources, definitions with equation numbers (definitions.md).  2. [done] Novelty check of 12:42 UTC; repeated, last time 1 Jan, 01:32 UTC (N6).
3. [done] Local analysis; obstruction for multiplicative dressing (notes.md A).
4. [done, version 1] Explicit amplitudes M_I, M_II: entire numerators, crossing, reality, simple poles, polynomial residues, positivity, no constant zeros (solution.md Sec. 2, exact_checks.py).
5. [done, version 1] PIE on D, uniform in n (solution.md Sec. 3-4). Route used: R1/R2 merged: exact formulas (Lemma 1) + uniform asymptotics + normal families by contradiction, no interval arithmetic needed.
6. [done, version 1] A1 violation at every point of Re t=0 (solution.md Sec. 5). Route used: local model cos(pi x)=e^{-y} + Rouche.
7. [done] Fresh-context reviews: (a) PIE proof, (b) Theorems 2-4. Reports in reviews/ (review1_*).
8. [done, version 1] A2 violation: isolated logarithmic branch point (solution.md Sec. 6). Route used: R1 with a flat function f.
9. [done, version 1] Factorization: holds on C x D iff (A_D) (only finitely many singular germs over compact sets; finite order then automatic); not global in the single-valued form (solution.md Sec. 6).
10. [done] Fix review findings, second fresh-context review, novelty re-check, final README/status: see N5-N6.

## Failed or superseded routes (obstructions)
- F1 *Multiplicative dressing* of the Veneziano numerator by an entire factor equal to 1 at the poles (the route suggested in the task): PIE bounds the number of zeros of the factor B(s,t) near D uniformly, and a holomorphic family of entire functions of s whose
  number of zeros is finite over an open set of t has a finite number for all t outside a small exceptional set (scarcity theorem for analytic multifunctions, quoted from memory, not used in the result); the extra zeros are then algebraic functions, with finite-order isolated singularities only. So A1 and A2 cannot fail this way.
- F2 *Kernel 1/(1-z+z^2)* (first candidate): same mechanism as M_I, but two complex-conjugate zero lattices compete; no single exact Gamma-factor formula, the uniform PIE proof would need a two-term saddle analysis. Replaced by 1/((1+z)(2-z)).
- F3 *f with exponent 0*, f=int z^{-s} exp(-z/(1-z)) dz: f_0 has an infinite-order singularity at t=-1/2, but branch points of other zeros accumulate there (f decays faster than the power correction), so it is not an isolated logarithmic point. Exponent 7/2 cures this.
- F4 *Strict PIE without any branch point in D* (not asked by the problem statement): for kernels of the type used here two real zeros collide near every large odd t; a bounded correction on all of D forces the correction to depend on s+t only (heuristic Carlson-type argument, not written up). Not decided; stated as a limitation.
- F5 *First numerical check of the zero count* (sum of cell windings = winding of the coarse boundary) is an identity and tests nothing; replaced by an independent fine boundary count.
- F6 *Version 1 of the A1 example* (line Re t=0): correct, but the review found that the violation is visible only on the full multivalued function; every single sheet has isolated singularities. Superseded by the new M_I.
- F7 *Reviewer-type example* (s+1/2)(t+1/2)[V-J/4]+delta: works on the principal sheet (checked numerically up to m=1e7), but has branch points inside D. Superseded by the new M_I, which has none.
- F8 *A2 without branch points in D* (literal text of Def. 5): not decided, stated as a limitation. Obstructions found, all heuristic and not written up:
  (a) contiguous functions of A give only algebraic, pole-type divergence at t=-1/2; (b) without branch points in D the real zeros must run through all of s<0<t, so the amplitude must be exponentially small there; a contact term (function of s or of t alone) destroys this and creates recombinations near s=0;
  (c) flatness at a real t_0 gives M(t_0,t) a phase drift theta(t)->infinity for t->+infinity, while N(.,t) has only one zero in the small transition region near s=t_0: recombinations at arbitrarily large t in D; (d) complex t_0 avoids (c), but for superpositions of V*2F1(-s,-t;1-w;x) over x (signed measure with vanishing moments, as in the indeterminate Stieltjes moment problem) the flat part is of size exp(-(|s|t)^a), a<1/4, larger than V for t^(1/3)<<|s|<<t, so the lattice zeros recombine there. Supersedes F4.
- F9 *Can (A_O) fail for every O if M is PIE only with finite-order branch points excepted?* Yes, by the new M_III (N3c, 1 Jan 01:16 UTC). Earlier attempts that failed: Mechanism: residues R_n(t) that almost vanish at an interior point x of a segment for infinitely many n make pairs of large zeros almost collide at x. Candidate P*V(s,t)+Q*[V(s/2,t)+V(s,t/2)],
  P=(s-3/2)^2(t-3/2)^2, Q=k(s+1/2)^2(t+1/2)^2: positive, and R_n(3/2)/n^(7/2)->0 for odd n; but it is not PIE: the term with V(s,t/2) has poles in t at even t only and dominates near s=-t/2 for t->infinity except at odd t, so the zeros of consecutive residue polynomials are not at bounded distance. Alternating
  residues built with (1+z)^(-t) (e.g. int z^(-s-1)(1+z)^(-t)dz + (s<->t)) grow like 2^|s| for s->-infinity and give zeros with speed ~log|s|. A proof along the lines of 6.3 fails because the inverse functions are not uniformly Lipschitz. (Heuristic, not used in the text.)
  Further obstructions (heuristic, 22:20-22:55 UTC): (i) PIE forces the zeros of consecutive residue polynomials to stay at bounded distance and, in zero-free real regions s~-sigma t, alternating signs of R_n(s); terms like V(s,t/2) violate this for s<-t/2. (ii) Adding G=-int_0^1 z^-t(1-z)^-s/(1+z)dz
  (alternating residues ~2^-s) repairs Re s<0, but for |s|~t it has the same growth 2^|s| as V(s,t/2), and where the logarithmic derivatives in s coincide the speeds grow like sqrt(T/log T). (iii) Incomplete beta functions with (1+z)^-s grow like 2^|s| at fixed t: speeds ~log|s|. (iv) Candidate of
  reviewer 5 with 2F1(-s,-t;1-w;-1): reviews/scripts5/m4*.py, tested only for small t. Not used in the text.
- F10 *Can points of divergence of zero functions accumulate for a PIE S-matrix* (narrow reading of "singularity" in Assumption 1; 1 Jan, 01:40-01:50 UTC)? Not decided; the natural construction fails (heuristic + numerics, not used in the text). For s->-infinity a zero escapes to infinity at the zeros of the leading coefficient c(t).
  (a) With finitely many building blocks of the types used here (polynomial * V*2F1(..;x), polynomial * contact term) c(t) is meromorphic, so these points are isolated. (b) Superpositions over x=1-y->1, G=int_0^1 (A_{1-y}-1) y^(-b-1) phi(log 1/y) dy with 0<b<1/2, have c(t)=Gamma(1-t)*(Laplace transform of phi at t-b),
  e.g. cos(1/(t-b))/(t-b), and 1+eps*c has infinitely many zeros accumulating at b, outside D. But for s<0<t they behave like (|s|t)^b sin(pi(t+b))/sin(pi t), so near every t=n-b in D a zero runs through the whole range -t<s<0. Check (code/cand2/gb_check.py, 15 s, phi=1, b=0.3): the zero moves from s=-9.1 to s=-67.6 while t
  grows from 90.678 to 90.690, and from -3.1 to -22.6 for t from 30.656 to 30.677: unbounded speed, not PIE in any version. (c) Reason: bounded speed keeps x away from 1 (speed of the zeros of A_x up to (1+sqrt x)/(1-sqrt x)), and then c(t) is entire up to Gamma factors. This is no proof that such points are isolated for every PIE S-matrix.

> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review of the shortened Section 4 (one class of exteriors) and of the summary files

Start: 2026-12-31 07:08:19 UTC. End: 2026-12-31 07:23:16 UTC.
Object: `solution/solution.md` (941 lines, 123191 bytes, version of 07:06 UTC; identical to the concatenated `solution/parts/`), `README.md`, `solution/novelty.md`, `status.json`.
"l." = line of `solution/solution.md` unless another file is named. Taken as given, as instructed: Theorems 2.1 and 3.1, Proposition 4.4, Lemma 4.5.
I saw the work log and parts of earlier reports for context (what was changed, what the cited scripts do); every verdict below rests on my own derivation.
Scripts: `reviews/oneclass_checks/` o1-o4 (outputs `*.out`, a few seconds each, all pass); `work/` holds copies of four author scripts that I ran again.

## Verdict

**Overall: correct after minor changes. No gap, no wrong step in any proof.** Theorem 4.1 and Corollary 4.2 follow from Theorems 2.1, 3.1 and Proposition 4.4 as claimed. The problems are one missing clause, two sentences in Remark 2 that say more than is shown, and stale or inexact wording in `README.md` and `status.json`.

| item | verdict |
|---|---|
| (1) Section 4.1: class, bullets, Theorem 4.1, r_1, connected reading, Corollary 4.2, "What is not covered" | correct after minor changes (P1; P8 optional) |
| (2) Section 4.2: Lemma 4.3 (a), (b); quotation of [E1] | correct |
| (3) Section 4.4: hypotheses (h1)-(h4), scaling, contradiction, functions c(r) | correct |
| (4) Section 4.5: Remarks 1-4 | correct after minor changes (P2, P3; P9, P10 optional) |
| (5) README, novelty, status.json; references to Section 4 in Sections 0-3 and Appendix A | correct after minor changes (P4-P7) |

## What I re-derived

**(1) Section 4.1.**
* Monotonicity: for c <= c' the bound is weaker and the region smaller. First bullet: |K|^2-(tr K)^2+(2/3)(tr K)^2 is a sum of squares (o1, E). Second bullet: R = 2(K_12+K_13+K_23), so |R| <= 6|Rm| for every usual norm. Both right.
* Quantifiers of Theorem 4.1: r_1 depends on (g,K) near p, eps, c, not on X. Right.
* Threshold: C_eps r^4 <= 1e-7 e^{-80th^2} gives r <= 10^{-7/4} C_eps^{-1/4} e^{-20th^2}. Right.
* Connected reading: Lemma 4.3(a) gives Sigma, Lemma 4.3(b) a component that separates and still has H = |tr K|. Right for the lower bound; for the upper bound see P1.
* **The upper bound in Corollary 4.2(1) is proved.** For fixed eps the exteriors X_{r,eps} obey rule (b), and R(original) = r^{-2}R(rescaled) = r^{-2}O(r^2) = O(1) on all of X (for s >= 3/2 the metric is exactly delta+r^2u ds^2, with decay). So the condition holds as soon as c(r)^2r^{-6} >= C, that is when r^{-3}c(r) -> infinity. The order "r -> 0 for fixed eps, then eps -> 0" is respected.
  Shorter: Step 3 of Section 2 gives tr K = O(1) in original units, and the first bullet applies. I also built three explicit rotationally symmetric exteriors with K != 0 by the recipe of Section 2 (o3): boundary data exact, strict DEC on 1 <= s <= 100 for r = 1e-3 and 1e-4 (|J|/r^3 is constant in r, as Section 2 predicts; at r = 1e-2 two of the three examples are still above r_eps), and min R, max|tr K| in original units converge as r -> 0 (for example -33.58 and 21.69).
* Lower bound: thresholds uniform over the class for fixed eps, then eps -> 0. The case a = |b| needs only m >= 0. "o" (not "O") of (log 1/r)^{1/4} is needed because C_eps grows as eps -> 0; the text has "o".
* **"What is not covered" is the exact complement.** X_n obeys rule (b) and is not in A_{r_n}(c), so there is x with dist < r_n^3/c and R < -c^2r_n^{-6}. A diagonal choice c_n -> infinity gives dist = o(r_n^3) and R r_n^6 -> -infinity; conversely such points exclude every fixed c for large n. The DEC gives |tr K| >= (3|R|/2)^{1/2}, hence |tr K|r_n^3 -> infinity. The remark that c may grow with n follows from Corollary 4.2(1).
* The old class B_r(Lambda) is contained in A_r(c) with c = max(Lambda, sqrt(6 Lambda)); nothing was lost by the shortening.

**(2) Lemma 4.3.** I compared with `sources/0805.4454/src/main.tex`. Numbering: basic existence = Theorem 1.1, outermost surface = Theorem 5.1, trapped surface = Definition 1.1, MOTS version = Remark 4.1. All quoted correctly.
* *Normals:* [E1] asks H > |tr p| on d_1 (normal out of Omega) and H <= |tr p| on d_2 (normal into Omega); Sigma has H = |tr p| for the normal into Omega'. This is what the text uses. Equality on d_2 is allowed. [E1] requires a complete oriented manifold and a bounded Omega, not asymptotic flatness, so the half-cylinder is harmless.
* *(a)* Omega'∪{|x| >= rho} is open with boundary Sigma, and its closure misses dX; so Sigma is non-empty, lies in int X and separates.
* *Non-orientable X:* Theorem 5.1 has no connectedness assumption. "Outermost" (Omega' contained in every competitor) gives uniqueness. The deck transformation maps competitors to competitors, because the mean curvature condition uses the normal into the region and no orientation. The action is free, so the quotient surface is embedded and Omega' lies on one side of it: two-sided.
* *(b)* The intersection number with Sigma' is a homomorphism H_1(X;Z_2) -> Z_2. It is zero, so Sigma' is two-sided and separates into exactly two parts; the parity argument is right. H_1 = 0 is really needed: on a ring two walls separate and no single one does (o4).

**(3) Section 4.4.** In rescaled units R is multiplied by r^2 and distances by 1/r: kappa = c r^{-2}, rho_0 = r^2/c, kappa_*^2 = 17c^2r^{-4}, so kappa_*^2A_0 <= 17c^2C_eps <= th; also A_0 <= C_eps r^4, because the surface of Theorem 3.1(B) bounds an admissible region.
(h2): A <= l^2/(4pi-0.2) with 4pi-0.2 = 12.37 > 3.5pi = 11.00, enough reserve for the O(r^2) error. (h1): H_S = 2+O(r^2) for the normal into X. (h3) passes from int X to dX by continuity.
*Contradiction:* E_0 is compact, contains a neighbourhood of S and has connected complement, so U = X\E_0 satisfies all hypotheses of Lemma 4.3(a) with H_T = 0. Complete.
*Functions c(r):* 80 th(r)^2 = max(80, 80*289 C_eps^2 c^4) <= log(1/r) for small r, then 1e-7 r >= C_eps r^4. Right, also if c(r) -> 0.

**(4) Section 4.5.**
* Remark 1: right.
* Remark 2: the equation Delta u = H_S+kappa^2u/2 and its solution are right (derived from the second variation of area, o2); the distance is about 3 kappa^{-1}log kappa. In original units this gives |tr K|r^3 of order log(1/r), as stated. This part is marked as heuristic.
* Remark 3: I re-derived (4.13), (4.14), the signs of H, the monotonicity of t-z and t+z, acausality, the explicit choice (w, chi), the change of sign of tr_S K and the extension to a complete slice. o2 confirms an example with my own parameters (max |dt|/|dx| = 0.946, H = |tr_S K| >= 0 in random slices). The description of arXiv:0910.5042 (E > |P|, Minkowski consequence, inequality (6), boundary condition) agrees with its TeX source.
* Remark 4: the signs are right for K = <Dn,.>; the argument is clearly marked as evidence (but see P3).
* All files and scripts named in the text exist, and so do all equation, theorem and section numbers. The docstrings of `check_null_cone_sign.py` and `gah_symbolic.py` have the new numbers.

**(5)** "class A/B", "two classes", "Section 4.6", (4.15), (4.16) do not occur in `solution.md`, `novelty.md`, `status.json`; in `README.md` only the file name `class_B_alternative_proof.md` occurs, and the file exists. The references to Section 4 at l.14, l.320, l.385 are meaningful; Appendix A has none. The results are stated correctly and the open case is described at its true size.

## Problems

None affects a proof. P1-P7 should be changed; P8-P11 are optional.

**P1 (l.410-411 and l.416-417; missing clause).** For the connected reading H_1(X;Z_2) = 0 is added to the class, but the text no longer says that the exteriors of Theorem 2.1 satisfy it; the clause "and are diffeomorphic to R^3\B" was lost in the rewriting. "Contain no closed immersed surface with H^2 = (tr K)^2" alone does not put them into the smaller class.
*Fix:* l.411 "... contain no closed immersed surface with H² = (tr K)² at all and are diffeomorphic to {|y| ≥ 1}, so that H_1(X;Z_2) = 0"; or restore the clause at l.416.

**P2 (l.711, Remark 2; two unproved statements, only the preceding sentence is marked as heuristic).**
 (i) "Eichmair's theorem provides such a surface": not from what is in the text. Lemma 4.3(a) needs a barrier with H <= |tr K|, and the touching enclosure T has H_T = H_S > 0 on the contact set. The statement refers to the removed construction with K+psi g.
 (ii) "H = |tr_ΣK| is not the Euler equation of a functional" is false as a general statement: for K = lambda g with constant lambda it is H = 2|lambda|, the Euler equation of area minus 2|lambda| volume. [E1, Introduction] says only that generalized horizons "are not known to arise as critical points of an elliptic variational problem" unless p is a constant multiple of the metric.
*Fix:* "If K is replaced by K+ψg in a thin collar of S_r, with ψ so large on S_r that H_r < |tr(K+ψg)| there, then S_r is a barrier and Eichmair's theorem provides a surface with H = |tr(K+ψg)| that strictly encloses S_r; under rule (b) it meets the collar (see scratch/final/class_B_alternative_proof.md). But it minimizes area only with respect to outward variations, and for general K the equation H = |tr_ΣK| is not known to be the Euler equation of a functional; so ...". Also write "(original units)" after "κr³ bounded or growing very slowly" at l.709, since the same letter is used in rescaled units one line later.

**P3 (l.740, Remark 4).** "So no exterior that obeys rule (b), whatever its mass, has a development of this kind" is a flat assertion, but it rests on the smoothing step, which is only announced ("After smoothing, Lemma 4.3(a) would give ..."). *Fix:* "So, if this smoothing is carried out, no exterior ...".

**P4 (`README.md` l.12; wrong).** "r^3 is the size of the mass, so c is a dimensionless number". R >= -c^2r^{-6} forces c to have the dimension length^2 (also from dist < r^3/c). The mass is V sqrt(mu^2-|J|^2) r^3, and mu has dimension length^{-2}. *Fix:* "Up to the factor V sqrt(mu^2-|J|^2), r^3 is the size of the mass; c is any fixed constant (dimension length^2), as large as one likes."

**P5 (`README.md` l.39; stale).** "the thresholds in r come partly from compactness" referred to the removed proof by contradiction for the second class. No remaining threshold in r comes from compactness (the subsequences in Section 3.4 and Appendix A are taken for a fixed exterior; C_eps, r_eps and r_1 are explicit in principle). *Fix:* "(C_eps is enormous, the thresholds in r are extremely small)".

**P6 (`README.md` l.35, also l.19; incomplete).** The moved proof is for exteriors with a normal collar of width r^3/Lambda in which |Rm| <= Lambda r^-6 **and** |D Rm| <= Lambda r^-9, not for "bounded curvature in a collar" alone. *Fix:* "... with a normal collar of S_r and bounds for the curvature and its first derivative there".

**P7 (`status.json`).** (i) l.4, headline: "the same value is an upper bound for all exteriors" can be read as a bound for the mass of every exterior. *Fix:* "limsup m_B(S_r)/Vol is at most the same value, without restriction on the exteriors". (ii) l.5: the published results behind Section 4 also include the gradient regularity for p-Laplace type equations (arXiv:2601.07140, used in Lemma 4.5; README has it). *Fix:* add it. Also replace "PENDING: a fresh-context reading of the shortened Section 4" by a reference to this report, and mention this reading in README l.17-19.

**P8 (l.388, l.385; optional).** The new title "Lower bound for rule (b)" sounds unconditional (the old one had "for two classes of exteriors"). *Fix:* "Lower bound for rule (b) under a lower bound for R_g near ∂X". In l.385 add "and all small r (depending on c)" after "for every fixed c".

**P9 (l.723-724; optional).** The case Δz = 0 is not mentioned in the proof of embeddedness. *Fix:* "If Δz = 0, then z is constant between the two points, so they lie in one cap (z' < 0 on the middle part), where ρ is strictly monotone."

**P10 (l.731-732; optional).** The cited reviewers' scripts c3, c5, c7, r2, r3 use the former numbering ("(4.15), (4.16)", "Section 4.6, remark 4", "Remark 4.6.3"). *Fix:* add "(these scripts use the former numbering (4.15), (4.16), Section 4.6)".

**P11 (l.427; optional).** |∂F| and submodularity are now used only in 4.3. They could be moved there or marked "(used in 4.3)".

(`plan.md` l.122 and l.136 still say "two classes" and "Section 4.6". It is a dated log, so I do not count this as an error; `status.json` points to that file, so a one-line note would help.)

## My scripts

| script | content | result |
|---|---|---|
| `o1_section44_and_41.py` | scaling, (h2), (h4), r_1 for 3000 random (C_eps,c), functions c(r), "o" against "O", algebra of the two bullets, dimension of c | pass |
| `o2_remarks.py` | equation and solution in Remark 2; (4.13), (4.14) and an own closed example for Remark 3; K = lambda g for P2(ii) | pass |
| `o3_exterior_in_class.py` | three explicit exteriors of Section 2 with K != 0, exact radial constraints, r = 0.1 ... 1e-4 | pass |
| `o4_lemma43_topology.py` | discrete models for Lemma 4.3(b), 400 random configurations; the ring if H_1 != 0 | pass |

First versions of o1, o2, o3 reported failures that came from my scripts (too few digits, too strict a tolerance, division by 0, r not small enough for the strict DEC); they are repaired and the reasons are noted in the scripts or here.
`work/`: `check_contact.py`, `gah_symbolic.py`, `gah_slice_check.py` (69 points, 1.65e-6, as quoted), `check_null_cone_sign.py`: exit 0.

## Not checked

* The proofs of Theorems 2.1 and 3.1, Proposition 4.4 (Section 4.3) and Lemma 4.5, and Appendix A beyond a search for references to Section 4. In Section 4.3 I checked only the re-worded passage in (4f), l.680: correct.
* The proofs in [E1]; I checked statements and hypotheses only.
* The other sources of Section 4 (arXiv:1402.0549, 1407.4834, 1710.08067, 2405.03993, 2601.07140, 0711.4139).
* Statements that need the network: no erratum to arXiv:0910.5042, its journal reference, the literature searches, the GitHub links.
* The remaining eight author scripts and the earlier reviewers' scripts: not run again. Of c3, c5, c7, r2, r3 I read headers, key lines or stored outputs.
* Raychaudhuri and the behaviour at creases in Remark 4: by hand only. The discrete test o4 supports Lemma 4.3(b) but proves nothing; the proof is the one in the text.
* The history of reviews told in README and `status.json`: only that the named files exist.

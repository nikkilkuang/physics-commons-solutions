> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review of plan.md, "Step 8, exact form of what is missing" (reduction to (G1), (G2))
Fresh-context review, started 2027-01-01 07:18 UTC, time box 12 minutes, offline, by hand. No computation was run.

**Verdict: correct after the changes listed below.** The three steps are valid and (G1) + (G2) give the lower bound for rule (b). The changes are precisions (definition of "inside N", size of t, dependence of t_0, orientation), not a new idea.
One caveat on the meaning: once (G1) holds, (G2) is *equivalent* to the open lower bound, so (G2) is not a smaller problem.

## Answers
**1. Step 1: yes, with changes.** (verified by hand; the C^1 regularity of minimisers near the two obstacles S_(r-delta) and N is used as a standard fact)
- *Existence, |T| <= |N|.* Let W be the compact region of X# inside N. Minimise |boundary of F| over F in W that contain S_(r-delta) and the attached collar of Step 0. A minimiser E_0 exists (BV compactness), and F = W is a competitor, so |T| <= |N|. This is the reason for the inequality; H_N > 0 is the reason for the next point.
- *T does not meet N.* Pushing T inwards is allowed, so H_T <= 0 weakly near N, while H_N > 0 and T lies inside N. The strong maximum principle excludes a common point.
- *Prop. 4.6.* Its proof uses only |T| and the competitors E_0 + V, where V lies in the collar {d < h_0} of S_(r-delta). They stay inside N, because N is in int X. The regularity in Step 0 is local. So the proof applies to this constrained minimiser.
- *Units.* Divide lengths by r (not by r-delta). Then |T|/r^2 <= C' r^4 and h_0 = delta/(2r) = C_*(3) C' r^4, so C_*(3) A_0 <= h_0 holds, with equality allowed. Dividing by r-delta would miss this by a factor r/(r-delta). The sphere of radius 1-delta/r still has the coordinates required in 4.6 for small r.
- *Lambda = 3* is right: H_d = 2/(1-delta/r+d) + O(r^2) < 3, and gamma_d >= gamma_0/3.
- *Missing:* the collar of width delta/2 must carry the data (g,K), so t <= delta/2 is needed. The text only asks t < dist(N, boundary of X).
- *T* is then a smooth closed minimal surface, E_0 on one side and the region towards N on the other. It may be disconnected, which is harmless: [E1, Thm 5.1] allows it, and only the whole of Sigma has to separate.

**2. Step 2: yes, with a change.** (hypotheses verified against the source; the proof of Theorem 5.1 was only skimmed)
- Strict inequality is required at the outer barrier (N has it), weak inequality suffices at the inner one (H_T = 0 <= |tr_T K|). Disconnected N and T are allowed; the boundary has to be embedded and C^2, which holds.
- The source assumes M complete and oriented. Completeness: attach a half-cylinder, as in Lemma 4.3. X need not be orientable: then use the orientation double cover as in Lemma 4.3(a). The outermost region is unique, hence invariant; all areas double, so |Sigma| <= |N| and the minimizing property descend.
- |Sigma| <= |N|: yes. Theorem 5.1 says that Sigma minimizes area with respect to variations in the closure of Omega', and N is such a variation. (The source also uses the area of the outer boundary as its area bound.)

**3. Step 3: yes.** (verified completely) If Sigma misses {|s| <= t}, each component lies in the shell or in X minus {s <= t}. In the shell, take a point where |x| is maximal: for either choice of the normal |H_Sigma| >= H_(S_|x|) > |tr_Sigma K|, a contradiction. Otherwise Sigma lies in int X, has H^2 = (tr K)^2 and separates the boundary of X from infinity, against rule (b). Neither the mass nor the DEC of X# is used in Steps 1-3.

**4. Quantifiers: consistent after a change.** (verified completely) Order: eps; C'(eps) and r_2(eps) from (G2); r_1(C') from (G1); r; X; N; delta = delta(r,C'); t; X#; T; Sigma. Two defects: t_0 has to depend on N as well as on X, and X#_t is not determined by t alone (e_1, e_2 and the mollification scale also enter).

**5. No contradiction found; neither statement is trivially false.**
- *(G1) and Remark 6.* Steps 1-3 show: (G1) implies that NO exterior obeying rule (b), of any mass, contains such an N. So the exteriors X' of Remark 6 would refute (G1) if they contained one. They do not, for small r (rescaled units; by hand, a sketch, not checked by a second person):
  fill X' by a ball with nearly flat data; the slice then lies in a metric that is O(r)-close to Minkowski in C^2 for |t| <= 2, |y| <= 2. Suppose |N| < 1/10. Then N meets {1 < s < 1+h} in most directions (radial projection to S_1; the metric of X_(r,eps) is delta + O(r^2) for s <= 2 and exactly delta + r^2 u ds^2, u bounded, for s >= 3/2, by Section 2). So the future boundary of the domain of dependence of the region inside N lies at height <= (1-|x|) + 0.3 <= 0.8 over the points x with 1/2 < |x| < 1.
  Its generators start on N, orthogonally, with expansion <= 0 (this is H_N >= |tr_N K|), stay in |y| < 2, and by Raychaudhuri their area elements grow at most by a factor 1+O(r). Hence Vol{1/2 < |x| < 1} = 7 pi/6 <= 0.8 (1+O(r)) |N|, so |N| > 4, a contradiction. So |N| >= 1/10, not O(r^4).
- *(G1) is not vacuous:* for K = 0 there are exteriors with a tiny neck around the boundary and R >= 0 (plausible, standard gluing, not written out). I found no counterexample for general K.
- *(G1) is stronger than needed:* the argument uses it only for X that obey rule (b) and have small mass, for the outermost Sigma inside N, and for one arbitrarily small t.
- *(G2)* is not excluded by rule (b) itself, since N has strict inequality. But given (G1), its conclusion contradicts rule (b) for every mass. So, given (G1), (G2) holds if and only if no exterior satisfies its hypotheses, that is, if and only if the open lower bound holds. Conversely the lower bound makes (G2) vacuously true. Hence (G2) cannot be tested on an example, and the small mass has to be used in it.

**6. The sentence on K = 0: right in substance, needs a change.**
- K = 0 gives R >= 0, so Prop. 4.4 applies and the hull of S_r does not touch S_r. Then X violates rule (b), and (G2) is vacuous for small r. The order matters: "a surface just outside the hull" is easy only after contact is excluded. Then T is minimal, and N is obtained by pushing T out with the first eigenfunction, or, if the first eigenvalue is 0, as a leaf of the CMC foliation (the outermost property gives leaves with H > 0).
- For (G1) one more step is needed, because Prop. 4.4 speaks about hulls and Sigma is only outer area minimizing. Let s' = min of s on Sigma, E_Sigma the inside of Sigma, E' a hull of {s <= s'} inside N. Submodularity and the property of Sigma give |boundary of (E_Sigma cap E')| <= |boundary of E'|. So E_Sigma cap E' is also a hull of {s <= s'}, and it touches {s = s'}, against Prop. 4.4. (Verified, except that Prop. 4.4 is used for minimisers inside N and for the smoothed spheres {s = s'}; this is plausible only.)

## Required changes (replacement text)
1. In (G2), replace "a closed C^2 surface N that separates the boundary of X from infinity, with area |N| <= C' r^6 and H_N > |tr_N K| at every point (normal towards infinity)" by:
   "a closed C^2 surface N = boundary of U, where U is open, contains {|x| > rho} for some rho and lies on one side of N, and X minus U is compact, connected and contains a neighbourhood of the boundary of X; |N| <= C' r^6, and H_N > |tr_N K| at every point (normal pointing into U). 'Inside N' means: not in U or N."
2. In (G1), replace "such that for r < r_1, delta = 2 C_*(3) C' r^5 (C_* from Prop. 4.6), every exterior X of S_r with such a surface N, and all t < t_0(X):" by:
   "such that for r < r_1, delta = 2 C_*(3) C' r^5 (C_* from Prop. 4.6), every exterior X of S_r and every such surface N in X there is t_0 = t_0(X,N) > 0 with the following property for all t < t_0 and all admissible e_1, e_2 and mollification scales in Remark 5:"
3. Replace "Take N from (G2) and t smaller than the distance from N to the boundary of X." by:
   "Let r be smaller than the thresholds in (G2) and in (G1) for C' = C'(eps), and so small that the DEC is strict on B_r, H > |tr K| on S_s for r-delta <= s <= r, and the hypotheses of Prop. 4.6 hold in the shell. Take N from (G2), then t < min(t_0(X,N), delta/2, dist(N, boundary of X)) as in Remark 5."
4. Replace step 1 by:
   "1. Let T be the boundary of a region of least area among the regions inside N that contain S_(r-delta). N is a competitor, so |T| <= |N| <= C' r^6; T does not touch N, because H_N > 0 (strong maximum principle). The data are (g,K) at distance < delta/2 from S_(r-delta). In units of r we have C_*(3)|T|/r^2 <= C_*(3) C' r^4 = delta/(2r), so the proof of Prop. 4.6 applies with Lambda = 3, h_0 = delta/(2r) (its competitors stay in this collar, hence inside N): T does not touch S_(r-delta). So T is a smooth closed minimal surface, possibly disconnected, and H_T = 0 <= |tr_T K|."
5. In step 2, after "(... the inner barrier T)", insert: "(applied as in Lemma 4.3(a): half-cylinder attached; orientation double cover if X is not orientable)".
6. Replace the line "K = 0: ..." by:
   "- K = 0: R >= 0, so Prop. 4.4 excludes contact of the hull with S_r; X then violates rule (b), and (G2) is vacuous for small r. In (G1), contact is excluded by Prop. 4.4 and submodularity (the part of a hull of {s <= min_Sigma s} inside Sigma is again such a hull)."
7. Replace "In the exteriors of Remark 6 (mass above the limit) such an N does not seem to exist (they lie in a nearly flat regular development), so (G2) has to use the small mass." by:
   "The exteriors of Remark 6 (mass above the limit) contain no such N for small r (sketch in reviews/review_reduction_G1_G2.md, answer 5), so (G2) has to use the small mass. Given (G1), no exterior that obeys rule (b) contains such an N; so, given (G1), (G2) is equivalent to the open lower bound and not a smaller problem."

## Not checked
(G1), (G2) themselves; Notes 136 and the sentence in the plan that quotes it; the proofs of Prop. 4.4, Theorem 3.1, (I1), (I2); the proofs inside arXiv:0805.4454; the numerical value of C_*(3) (I read the proof of Prop. 4.6 for its use here, not its constants). The argument in answer 5 on Remark 6 is a sketch by one person.

## Addendum, 2027-01-01 07:27 UTC (which version was reviewed)
- Reviewed: the section as it stood at 07:18 UTC. plan.md was revised at 07:25 UTC, after the first version of this file (07:24:51). I compared the revision with the list above: all seven changes are inserted, with the same meaning. After 07:24:51 I changed in this file only the sketch on Remark 6 in answer 5 (smaller region, better constants), the wording of the confidence note in answer 1, and the list "Not checked"; verdict and required changes are the same.
- NOT reviewed: the paragraph added after the review, "The small mass alone is not enough for (G2) either, rule (b) has to be used as well". It is marked there as not reviewed. On a first reading, its argument covers only nearly round N in a nearly flat region, while (G2) allows every N. So its first sentence says more than the argument shows. Suggested wording: "The small mass alone is probably not enough for (G2); rule (b) would then have to be used as well (argument for nearly round N only)."

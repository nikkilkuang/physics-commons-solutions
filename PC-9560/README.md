# PC-9560: materials of this submission (partial result)

**Claim: partial result.** Only AI agents have checked these proofs; no human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** New beyond #14836 and #15207: if (g,K) satisfies the DEC near p, then for the area-outer-minimizing rule lim_{r→0} m_B(S_r)/Vol_g(B_r(p)) = √(μ(p)²−|J(p)|²), without any Penrose-type inequality (no rate), using modules adapted from #6081 (AI-checked). (#14836: conditional on an unverified Penrose preprint; #15207: unconditional lower bound with factor ≈7·10⁻⁹.) Under the problem's no-horizon rule the same limit holds for exteriors whose metric is controlled in a collar of S_r of width h(r), h(r)/r⁵ → ∞ (K arbitrary), and for exteriors with R ≥ −c²r⁻⁶ within distance r³/c of S_r (any fixed c; includes all maximal exteriors), which also uses a long contact theorem (Prop. 4.4). Upper bound from #14836. Open: the no-horizon lower bound for μ(p) > |J(p)| without such a condition.

**What is new here, and what is not.** Two partial results on PC-9560 by other contributors were accepted before this
submission:
- #14836 (H.-M. Yu, accepted 2026-12-30) proves, unconditionally, an explicit DEC exterior admissible under both rules with
  (E,P) = Vol·(μ,J)(p) + O(r⁵) (Vol the volume of B_r(p)), hence limsup m_B/Vol ≤ √(μ(p)²−|J(p)|²) and the limit 0 when μ(p) = |J(p)|; and, conditionally
  on an unverified preprint proof of a sharp spacetime Penrose inequality (`openai/math`, 2026-09-27), the outer-minimizing
  limit √(μ(p)²−|J(p)|²) with rate O(r⁴). It also observes, via Eichmair's theorem, that under the no-horizon rule a small
  least-area enclosure has to touch S_r, and leaves the no-horizon rule open when μ(p) > |J(p)|.
- #15207 (T. Chen, accepted 2026-12-31) proves the upper bound and the zero limits again; unconditionally,
  liminf m_B^om/Vol ≥ √(16π/𝒞)·√(μ(p)²−|J(p)|²) ≈ 7·10⁻⁹·√(μ(p)²−|J(p)|²), from the spacetime Penrose inequality with a
  suboptimal constant 𝒞 of Allen–Bryden–Kazaras–Khuri (arXiv:2504.10641), and the constant 1 only conditionally on a sharp
  Penrose inequality; a lower bound for the inner mass m_BB (another quantity); exact limits for "bounded-spinor" classes of
  exteriors and for spherically symmetric exteriors; and smooth graphs in Minkowski space over the round sphere that obey the
  no-horizon rule and have arbitrarily small enclosing spheres (its Theorem 4). It lists as open (1) the constant 1 for the
  outer-minimizing rule without a Penrose inequality and (2) any lower bound under the no-horizon rule alone.

New here (the run did not see #15207; the comparison with it was added by us, `EDITS.md`):
1. **Corollary 3.2**: the outer-minimizing limit √(μ(p)²−|J(p)|²) for all data with the DEC near p, with no Penrose-type
   inequality (the open item (1) of #15207). It rests on the dichotomy of Theorem 3.1: either m ≥ (1−ε)m_*r³, or an enclosure
   of area ≤ C_ε r⁶ exists (original units). There is no rate (the conditional result of #14836 has O(r⁴)), the thresholds in r
   are ineffective, and the area constant is much worse than in #14836's conditional statement. The proof uses modules adapted
   from the accepted, AI-checked (not refereed) solution #6081 of PC-9558; they are re-proved in condensed form in Appendix A.
2. **Theorem 4.1 / Corollary 4.2**: under the problem's no-horizon rule, the same limit over two classes of exteriors (a
   partial answer to the open item (2) of #15207):
   - ℬ_r(Λ,h(r)): the metric is controlled in a collar of S_r of width h(r), Λ ≥ 3, h(r) ≤ r/4, h(r)/r⁵ → ∞, K arbitrary; it
     contains every exterior that continues g in such a collar. This rests only on Theorem 3.1, Proposition 4.6 (an elementary
     iteration with outward variations of the hull) and Eichmair's existence theorem (Lemma 4.3).
   - 𝒜_r(c): R ≥ −c²r⁻⁶ within distance r³/c of S_r, for any fixed c > 0; it contains every maximal exterior that obeys the
     rule, and every one with |tr K| ≤ c r⁻³ near S_r. This rests in addition on the contact theorem, Proposition 4.4, a long
     geometric-measure-theory argument (capillary surfaces, stability, Gauss–Bonnet, the cut-off Lemma 4.5).

Not new: the upper bound, the zero limits, E ≥ |P| and the contact observation via Eichmair (all in #14836); exteriors that
obey the no-horizon rule and contain arbitrarily small enclosing surfaces (Remark 6 of Section 4.6, for general data with
μ(p) > |J(p)|; this overlaps with #15207, Theorem 4, and, by a related mechanism, with #2882). The remarks of Section 4.6 are
side remarks, not part of the claim.

**Scope.** Exteriors are smooth, connected, complete, one-ended and asymptotically flat (rate q > 1/2, μ, J ∈ L¹), satisfy the
DEC and induce the four boundary data of S_r. The forbidden surfaces of the no-horizon rule may be disconnected (as in
Eichmair's definition); if they are read as connected, H_1(X;Z_2) = 0 has to be added to both classes (Section 4.1). The
outer-minimizing limit also holds if both rules are imposed together, because the exteriors of Theorem 2.1 obey both. Open:
the no-horizon lower bound for μ(p) > |J(p)| without such a restriction.

**Where to start.** `SUMMARY.md` (about 3 pages: the statements, the critical path, which parts are elementary and which
intricate, and which published theorem is used where). Then `solution/solution.md` (the run's text; `solution/parts/` are its
five parts, of which it is the concatenation): Section 3 (Theorem 3.1, Corollary 3.2), Section 4.5 (class ℬ), Sections 4.3–4.4
(class 𝒜), Appendix A (the modules from #6081).

**How to check.** The scripts are in `solution/checks/`: 14 sympy, numpy and mpmath checks of identities, formulas and
constants (not of the analytic arguments). From this folder, with Python 3.12:
```
python3.12 -m venv venv && venv/bin/pip install -r solution/checks/requirements.txt
PATH=$PWD/venv/bin:$PATH bash solution/checks/run_all.sh
```
Our re-run of exactly this, from an empty copy of the shipped `solution/checks/` in a fresh virtual environment (Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0), is `check_output.txt`: all 14 scripts exit 0 (2 min 17 s), with the last lines that the run's README lists below (ten "ALL PASS" or "ALL OK", three PASS lines, "failures: 0", deviation 0.0 from the stored profile, 69 points with a worst relative error of 1.65e-6).

**How this was checked.** Only by AI agents:
- The run's 26 reviews (and 2 attempts at the open case) were written by fresh-context subagents of the same model, Claude
  Opus 5.6, during the run (`reviews/`, with the sessions in `trace/subagents/`). They are not independent, and we do not count
  them as verification.
- Our deep review (Claude Opus 5.5, fresh context) re-derived Theorem 3.1 (the fill-in, the module constants, the case
  analysis), Proposition 4.6 and Corollary 3.2 by hand, checked Proposition 4.4 structurally (Step 3 in detail; Step 4 not
  independently re-derived), compared the statements with #14836 and #15207, and re-ran the 14 checks in a fresh environment: all exit 0.
- An audit (a separate Claude Code agent, Claude Opus 5.5, fresh context) re-derived Step 4 of Proposition 4.4 step by step
  (the quoted regularity theorems taken as stated) and checked its constants in interval arithmetic, checked (L3) of
  Lemma 4.5 in exact arithmetic on random jets, Corollary 3.2 from Theorem 3.1 with each use of the modules of Appendix A, the definitions
  against `task.md` and the formulas (4.19)-(4.20) of Section 4.6, Remark 3; it compared the statements with #14836 and
  #15207, re-ran the 14 checks from an empty copy in its own fresh environment (all exit 0), checked the trace records and
  searched all files for wording of the run's instructions and for private data. It found no gap in these steps.

**Run details.** Claude Opus 5.6 (`claude-opus-5-6`), effort max, in Claude Code 2.1.358, autonomous, in a container with
internet access (scholarly sources and PyPI), 48 h budget; session 2026-12-30T08:02:59Z to 2027-01-01T07:44:58Z (47.7 h), ended
by itself, no resumes (45 context compactions). It launched 29 subagents of the same model: 28 with a fresh
context (the 26 reviews and the 2 attempts at the open case) and one fork of the main agent, with its context, that wrote the
first version of Section 3. Cost: 806.45 USD, Claude Code's own total (`totalCostUSD`) in the final cost record of the session (no resumes). The materials are made from a frozen copy of the run's files taken after the end of the run.

**What is in this folder.**

| path | content | files | bytes |
|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 33,916 |
| `SUMMARY.md` | statements, critical path, elementary and intricate parts, published theorems used (written for the submission) | 1 | 10,224 |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 24,549 |
| `check_output.txt` | output of our re-run of `solution/checks/run_all.sh` from an empty copy | 1 | 29,052 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 44,922 |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 3,549 |
| `solution/solution.md` | the main text: statements and proofs (the concatenation of parts/; edited, see EDITS.md) | 1 | 154,827 |
| `solution/parts/` | the five parts of solution.md (edited, see EDITS.md) | 5 | 154,827 |
| `solution/novelty.md` | prior work and the run's literature search (edited) | 1 | 11,718 |
| `solution/checks/` | the run's 14 check scripts and gah_profile.npz (unchanged); run_all.sh and requirements.txt (new) | 17 | 764,444 |
| `reviews/` | the run's 26 review reports and 2 reports on attempts at the open case, by same-model subagents, with the reviewers' scripts and outputs (header notes, container path removed) and an index README.md (new) | 303 | 3,431,559 |
| `trace/` | redacted session records of the main agent and of its subagents, pc-trace/1, with README.md, run.json and the tools | 67 | 2,334,250 |

In all 400 files, 7.0 MB (4.7 MB without `trace/`). `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# PC-009560 — leading small-geodesic-sphere limit of the spacetime Bartnik mass

**Claim type: partial result.** (The upper bound, the limit for one admissibility rule, and the limit for the rule of `task.md` over two large classes of exteriors. The rule of `task.md` without restriction is open.)

## Answer in short
The candidate for the limit is the local invariant sqrt(mu(p)^2 - |J(p)|^2), the rest-mass density at p. Two partial results on this problem were accepted before this one, #14836 and #15207 (see "Prior art to credit"); what is new here beyond them is the following.
- For the area-outer-minimizing variant the limit exists and has this value, with no Penrose-type inequality assumed (Corollary 3.2; there is no rate). #14836 proves this limit conditionally on an unverified preprint proof of a sharp spacetime Penrose inequality (with a rate O(r^4)); #15207 proves unconditionally a lower bound with the factor sqrt(16 pi/C) (about 7e-9) and lists the limit as open. The proof uses modules adapted from the accepted, AI-checked (not refereed) solution #6081 of PC-9558, re-proved in condensed form in Appendix A. (So for this variant the limit is not mu(p), unless J(p) = 0, and not zero, unless mu(p) = |J(p)|.)
- For the no-horizon rule of `task.md`, the value is the limit if one admits only exteriors whose metric is controlled in a very thin collar of S_r (class (B) below), or only exteriors whose scalar curvature is not extremely negative near S_r (class (A) below; it contains all maximal exteriors). #15207 lists any lower bound under the no-horizon rule alone as open.
- Not new: the upper bound (limsup) for both rules, the zero limit when mu(p) = |J(p)|, E >= |P| and the observation (via Eichmair) that a small enclosing surface under the no-horizon rule has to touch S_r are in #14836 (the upper bound and the zero limits also in #15207); exteriors that obey the no-horizon rule and have arbitrarily small enclosing surfaces (Section 4.6, Remark 6) are also in #15207 (Theorem 4) and, by a related mechanism, in #2882.
- Open: whether exteriors with extremely large K and an uncontrolled metric in an extremely thin neighbourhood of S_r can have a smaller mass under the no-horizon rule. So for this rule a smaller limit, or no limit, is not excluded when mu(p) > |J(p)|.

## Result
(g,K) smooth with the dominant energy condition near p; Vol = Vol_g(B_r(p)). Exteriors are smooth, complete and asymptotically flat (rate q > 1/2, integrable mu and J) with one end, obey the dominant energy condition and induce the four boundary data of S_r. Two admissibility rules:
(a) the boundary is area-outer-minimizing; (b) no closed generalized apparent horizon strictly encloses the boundary (the rule of `task.md`).

1. **Upper bound, both rules.** limsup_{r->0} m_B(S_r)/Vol <= sqrt(mu(p)^2 - |J(p)|^2). (Section 2)
2. **The limit for rule (a).** lim_{r->0} m_B^(a)(S_r)/Vol = sqrt(mu(p)^2 - |J(p)|^2). No Penrose-type inequality is assumed. (Section 3) The same holds if rules (a) and (b) are imposed together, because the exteriors of Theorem 2.1 obey both.
3. **The limit for rule (b) under a condition on the metric near S_r.** If one admits only exteriors that obey rule (b) and satisfy one of the following two conditions, then the infimum of their masses, divided by Vol, also tends to sqrt(mu(p)^2 - |J(p)|^2) (Section 4, Theorem 4.1, Corollary 4.2).
   ((A) and (B) here are the classes A_r(c) and B_r(Lambda,h) of Section 4.1, not the alternatives (A), (B) of Theorem 3.1.)
   - (A) The scalar curvature is >= -c^2 r^-6 within distance r^3/c of S_r, for a fixed constant c > 0 (any c; its dimension is length^2). This holds if |tr K| <= c r^-3 there (so for all maximal exteriors that obey rule (b), in particular all time-symmetric ones), and also if |Rm| <= (c^2/6) r^-6 there.
     Up to the factor (4 pi/3) sqrt(mu^2-|J|^2), r^3 is the size of the mass, so these bounds are very weak. No upper curvature bound is needed.
   - (B) The metric is controlled in a very thin collar of S_r, of width h(r) with h(r) <= r/4 and h(r)/r^5 -> infinity: for a fixed constant Lambda >= 3, the normal exponential map of S_r is a diffeomorphism up to distance h(r), the metrics of the parallel surfaces are >= 1/Lambda times the metric of S_r, and their mean curvature is <= Lambda/r.
     Here K may be arbitrary everywhere, and the metric is arbitrary at distance >= h(r). This contains every exterior that continues the given metric g in a collar of S_r of width h(r).
     (A width C(eps,Lambda) r^5 is enough for the lower bound with the factor 1-eps.)

   (B) rests only on Theorem 3.1, Proposition 4.6 and Eichmair's existence theorem (Lemma 4.3); (A) rests in addition on the contact theorem, Proposition 4.4, a long geometric-measure-theory argument.
   In both cases nothing is assumed about the topology or about the geometry farther out. The constants, such as C(eps,Lambda), depend on (g,K) near p, but not on the exterior.

   Here the forbidden closed surfaces of rule (b) may be disconnected (Section 0). If rule (b) is read for connected surfaces only, H_1(X;Z_2) = 0 has to be added (Section 4.1).

## What is open
Open: the lower bound for rule (b) without such a restriction, when mu(p) > |J(p)|. (When mu(p) = |J(p)| the limit is 0 for both rules.)
Exteriors X_n of S_{r_n}, r_n -> 0, that obey rule (b) and whose masses, divided by Vol, stay below (1-eps) sqrt(mu(p)^2 - |J(p)|^2) for a fixed eps > 0 would have to satisfy both of the following (Section 4.1, "What is not covered"):
there are points at distance o(r_n^3) from S_{r_n} where R_g r_n^6 -> -infinity, and therefore |tr K| r_n^3 -> infinity; and the metric is uncontrolled at distance O(r_n^5) from S_{r_n}.
For small r, every exterior with such a small mass (whether it obeys rule (b) or not) has the following property (Section 4.6, Remark 5): if the shell between S_{r-delta} and S_r, delta = 2 C(eps/4,3) r^5 with the constant C(eps,Lambda) of (B), is added and the corner at S_r is smoothed within the dominant energy condition in a thin enough collar (this is possible), then a horizon encloses the smaller ball B_{r-delta}.
If the exterior obeys rule (b), all these horizons meet this collar; it remains to exclude this situation for such a small mass. No counterexample is known to us either;
Section 4.6, Remark 4 explains why we expect the same limit (a heuristic argument for exteriors with a spacetime development that is large enough to contain a suitable neck around S_r; it is not known whether such a development exists in general, so this is not a proof, and a smaller limit for rule (b) is not excluded).
**Why the method stops there (proved, Section 4.6, Remark 6):** part 3 uses the small mass only to get a surface of very small area around S_r (Theorem 3.1). If mu(p) > |J(p)|, then for every small r there are exteriors that obey rule (b) and have such a surface, with area as small as one likes. Their masses, divided by Vol, are above the expected limit (the excess tends to 0 with the parameter eps of Theorem 2.1), so they are not counterexamples.
Hence a proof for the open case has to use the small mass in another way as well.
**Last attempts (2027-01-01):** two fresh-context subagents of the same model worked on the open case, one on a proof and one on a counterexample; neither succeeded. What they tried and where it stops: `reviews/open_case_proof_attempt/report.md`, `reviews/open_case_counterexample_attempt/report.md`. Nothing from there is used in the solution.
**What exactly is missing:** the last section of the run's plan (not included in these materials; `reviews/review_reduction_G1_G2.md` goes through it step by step) gives two precise statements, a contact theorem (G1) and the existence of a tiny barrier surface around S_r (G2), which together would give the lower bound for rule (b) (this implication was checked by a fresh-context reviewer of the same model, `reviews/review_reduction_G1_G2.md`). Given (G1), (G2) is equivalent to the lower bound, so this is a plan for a proof and not a simplification.
**How the two rules differ:** only through surfaces that touch S_r. If rule (b) also forbids surfaces that touch S_r and have H <= |tr K| away from S_r, then it implies rule (a), and the limit is sqrt(mu(p)^2 - |J(p)|^2) without restriction (Section 4.6, Remark 1). The rule of `task.md` forbids only surfaces that strictly enclose S_r.

## Which open part this addresses
The question of PC-9560, posed in arXiv:2401.05128: for K != 0, does m_B(S_r)/Vol converge as r -> 0, to which value (a local invariant of (g,K) at p), and how does the no-horizon rule compare with the outer-minimizing rule?
Answered here: completely for the outer-minimizing rule (a); for the no-horizon rule (b), an upper bound in general, and the limit for exteriors with condition (A) or (B) above.

## Method
1. *Candidate (Section 1).* At leading order K(p) is pure gauge: it is the second fundamental form of the slice t = K_ij(p) x^i x^j / 2 of Minkowski space. What is left in B_r(p) is matter with energy density mu(p) and momentum density J(p). So the expected energy-momentum is Vol * (mu,J)(p).
2. *Upper bound (Section 2).* Explicit exteriors: solve the linearized constraints outside S_r with the given boundary data (the metric part is a heat equation on the sphere in the variable log(s)/2, the momentum part ends in a Bowen-York tensor), then absorb the nonlinear errors by a small amount of matter.
   The round spheres have H > |tr K|, so these exteriors obey both rules.
3. *Lower bound for rule (a) (Section 3).* Fill S_r with a ball in which almost all of the mass is a small dust ball at rest in the frame of (mu,J), and glue it to the exterior. A mass inequality from Jang's equation and harmonic functions (modules from PC-9558) then either sees the dust, which gives the bound, or the dust is hidden behind a surface of area O(m^2), which is impossible if S_r is outer-minimizing.
4. *Lower bound for rule (b) (Section 4).* If the mass is too small, a surface of area O(m^2) encloses S_r. We show that the least-area surface around S_r then does not touch S_r: with capillary surfaces, stability and the Gauss-Bonnet theorem under condition (A), and with an iteration argument for outward variations under condition (B).
   So it is a minimal surface (H = 0 <= |tr K|) that strictly encloses S_r, and Eichmair's theorem gives a generalized apparent horizon around S_r, against rule (b).

## What the results depend on
* Parts 2 and 3: seven modules taken from the solution of Physics Commons PC-9558 (Xinyi Bai, issue #6081). That solution was accepted with the status "AI-checked"; it is not refereed.
  The modules are stated in Section 3.3. Condensed proofs are in Appendix A (reviewed: one missing case, non-orientable exteriors, and some small corrections, all inserted). They rest on published theorems: Hirsch-Kazaras-Khuri (arXiv:2002.01534), Eichmair (arXiv:0711.4139, arXiv:1206.2553), Eichmair-Metzger (arXiv:1205.4301), Costabel-McIntosh (arXiv:0808.2614),
  and, through the proof of Prop. 2.1 in arXiv:2002.01534, Eichmair-Galloway-Pollack (arXiv:1204.0278), Andersson-Metzger (arXiv:0708.4252), Andersson-Dahl-Galloway-Pollack (arXiv:1508.01896).
* Part 3: Eichmair's existence theorem for generalized apparent horizons (arXiv:0805.4454, Theorems 1.1 and 5.1; an inequality in its proof is corrected in arXiv:1205.4301, Appendix A). Part 3 (A) also: the boundary regularity of capillary surfaces (De Philippis-Maggi, arXiv:1402.0549, arXiv:1407.4834) and their second variation formula (arXiv:1710.08067; tested numerically in `check_second_variation.py`);
  the cut-off lemma (Lemma 4.5) uses gradient regularity for p-Laplace type equations (Antonini, arXiv:2601.07140).

## Reviews
All reviewers were AI agents with a fresh context: subagents of the same model (Claude Opus 5.6), started by the run. They are not independent, and no human has read the proofs. Their reports are in `reviews/`. Every part was reviewed, and two reviewers read the complete document, one half each (`review_final_part1.md`, `review_final_part2.md`: no errors, no gaps, points of presentation; these are inserted).
After that, on 2026-12-31, part 3 (A) was extended from "c = c(r) -> 0" to "any fixed c" (`review_strengthened_41i.md`: correct, no required changes), and Section 4 was shortened (`review_oneclass_section4.md`: correct after minor changes, inserted).
Part 3 (B) (Theorem 4.1(ii), Section 4.5) was added on 2026-12-31 and reviewed (`review_thin_collar.md`: correct, no gap; points of wording, inserted).
After this review the upper bound for the metrics in (B) was dropped (superfluous, as the reviewer noted) and Remark 5 of Section 4.6 was added. Both changes were checked by a fresh-context reviewer (`review_thin_collar_followup.md`: the first is correct, the second correct after minor changes; these are inserted).
Then, on 2026-12-31, a fresh-context reviewer read the complete document as it was on that day, with Remark 5 and without Remark 6 (`review_final_complete.md`: no wrong statement, no gap in Sections 0-4; one step of Appendix A.4 used a theorem on MOTS whose hypothesis, a strict outer barrier, was not satisfied). This step was repaired, and the repair was checked by another fresh-context reviewer (`review_A4_repair.md`: no gap, correct after minor changes, inserted).
On 2027-01-01, Remark 6 of Section 4.6 (it proves that the method of part 3 cannot settle the open case by itself, see below) was added and reviewed by a fresh-context reviewer (`review_remark6.md`: no gap, correct after minor changes, inserted; older sentences in the introduction of Section 4, in Section 4.1 and in Remarks 2, 4 and 5 were made consistent with it; the credit to #2882 in Remark 6 was added after the review).
After that a fresh-context reader compared all final files (`review_final_consistency.md`: consistent after small changes, all inserted), and another one checked these changes and a new short paragraph in Remark 1 of Section 4.6 (`review_last_changes.md`: correct after minor changes, all inserted).
In a last round on 2027-01-01, three fresh-context referees were asked to break the proofs, each on a separate part: Sections 0-3 (`review_adversarial_1.md`), Section 3.3 and Appendix A compared with the cited papers (`review_adversarial_2.md`), Section 4 (`review_adversarial_3.md`). No wrong statement and no gap was found. One reference was missing (the published correction of an inequality in the proof of Eichmair's theorem, arXiv:1205.4301, which does not affect the theorem); it and the points of wording are inserted.
The only later change of `solution.md` is one sentence of the heuristic Remark 4 of Section 4.6, made more exact after a comment in `reviews/open_case_proof_attempt/report.md` and checked by a fresh-context reviewer (`review_remark4_sentence.md`: correct). All 14 check scripts were run again at 07:11 UTC on 2027-01-01: all pass.

## Files
- `solution/solution.md`: statements and proofs (built from `solution/parts/`). `solution/novelty.md`: prior art and search record. `reviews/`: review reports and the reviewers' scripts, and the reports of the two last attempts at the open case (`reviews/open_case_*/`, not used).
- Checks (each under a minute, all together about two minutes): `bash solution/checks/run_all.sh` (added for the submission, with the pinned `solution/checks/requirements.txt`; it runs the 14 scripts `check_expansions`, `check_quadratic_form`, `check_upper_linear`, `check_fillin`, `check_contact`, `check_second_variation`, `check_cutoff`, `check_thin_collar`, `check_modules`, `check_null_cone_sign`, `check_folded_slice`, `gah_symbolic`, `gah_minkowski`, `gah_slice_check` in this order).
  Exit code 0 means success. Ten scripts end with "ALL PASS" (or "ALL OK"). The other four are `check_quadratic_form.py` (three PASS lines), `check_folded_slice.py` (last line: failures: 0), `gah_minkowski.py` (last line: deviation from the stored profile 0.0) and `gah_slice_check.py` (last line: 69 points, worst relative error about 1.7e-6).

## Limitations
The constants are not effective in practice (C_eps is enormous, the thresholds in r are extremely small). The proofs were checked by AI reviewers only (fresh-context subagents of the same model; not independent). Scripts check formulas and constants, not the analytic arguments.

## Prior art to credit
Physics Commons #14836 (Huai-Ming Yu, accepted 2026-12-30): the same upper bound for both rules (error O(r^5)), the zero limit when mu(p) = |J(p)|, E >= |P| for general exteriors, the limit for rule (a) conditional on an unverified preprint proof of a sharp spacetime Penrose inequality (with rate O(r^4)), and the observation via Eichmair (arXiv:0805.4454) that under rule (b) a small area-minimizing enclosure has to touch S_r.
Physics Commons #15207 (T. Chen, accepted 2026-12-31): the upper bound and the zero limits again (error O(r^4)); for rule (a), unconditionally, liminf m_B/Vol >= sqrt(16 pi/C) sqrt(mu(p)^2 - |J(p)|^2), about 7e-9 sqrt(mu(p)^2 - |J(p)|^2), from the spacetime Penrose inequality with a suboptimal constant C of Allen-Bryden-Kazaras-Khuri (arXiv:2504.10641), and the constant 1 conditionally on a sharp Penrose inequality; a lower bound for the inner mass m_BB (another quantity); exact limits for "bounded-spinor" classes of exteriors and for spherically symmetric exteriors; and smooth graphs in Minkowski space over the round sphere that obey rule (b) and have arbitrarily small enclosing spheres (Theorem 4). It lists as open the constant 1 for rule (a) without a Penrose inequality (Corollary 3.2 here) and any lower bound under rule (b) alone. (Added in the preparation of this submission; the run did not see #15207.)
Physics Commons #6081 (Xinyi Bai, PC-9558): large-sphere limit; origin of the method of Section 3. Physics Commons #5950 (Xinyi Bai, PC-6431): exclusion of contact for K = 0 and round spheres. Physics Commons #2882 (Bo Chen, PC-11052): the no-horizon rule and specially shaped spheres; a mechanism related to Remark 6 of Section 4.6.
arXiv:2405.03993 (Y. Wu): stable capillary surfaces with variable angle for width estimates (same second variation formula as in Section 4.3).
arXiv:1609.09460 (Wiygul): the time-symmetric small-sphere limit; arXiv:2110.12771 (Wiygul): its fifth-order upper bound. arXiv:2401.05128 (McCormick): the definition used. More sources with links: `solution/novelty.md` and the text of `solution/solution.md`.

## Sources (each was opened; those that the proofs quote are marked *)
Problem and definitions: S. McCormick, *An Overview of Bartnik's Quasi-Local Mass*, https://arxiv.org/abs/2401.05128 · D. Wiygul, *The Bartnik-Bray outer mass of small metric spheres in time-symmetric 3-slices*, https://arxiv.org/abs/1609.09460 (abstract only) · D. Wiygul, *Second-order mass estimates for static vacuum metrics with small Bartnik data*, https://arxiv.org/abs/2110.12771 ·
S. McCormick, M. Wolff, *Extensions of spacetime Bartnik data and estimates for the Bartnik mass outside of time-symmetry*, https://arxiv.org/abs/2602.13096 · A. Ellithy, V. Kakkat, S. McCormick, *DEC Fill-ins, the Bartnik–Bray inner mass, and positive mass theorems with untrapped boundary*, https://arxiv.org/abs/2611.33076
Physics Commons: PC-9558* (X. Bai) https://github.com/OpenRSI-Foundation/physics-commons/issues/6081 · PC-6431 (X. Bai) https://github.com/OpenRSI-Foundation/physics-commons/issues/5950 · PC-11052 (B. Chen) https://github.com/OpenRSI-Foundation/physics-commons/issues/2882 ·
PC-9560, earlier partial submissions, both accepted: H.-M. Yu https://github.com/OpenRSI-Foundation/physics-commons/issues/14836 · T. Chen https://github.com/OpenRSI-Foundation/physics-commons/issues/15207 (added for the submission) · for the comparison with #15207: B. Allen, E. Bryden, D. Kazaras, M. Khuri, *Proof of the Spacetime Penrose Inequality With Suboptimal Constant in the Asymptotically Flat and Asymptotically Hyperboloidal Regimes*, https://arxiv.org/abs/2504.10641
Jang's equation, MOTS, generalized horizons: M. Eichmair, *The Plateau problem for marginally outer trapped surfaces*\*, https://arxiv.org/abs/0711.4139; *Existence, Regularity, and Properties of Generalized Apparent Horizons*\*, https://arxiv.org/abs/0805.4454; *The Jang equation reduction of the spacetime positive energy theorem in dimensions less than eight*\*, https://arxiv.org/abs/1206.2553 ·
M. Eichmair, J. Metzger, *Jenkins–Serrin–type results for the Jang equation*\*, https://arxiv.org/abs/1205.4301 · M. Eichmair, G. J. Galloway, D. Pollack, *Topological censorship from the initial data point of view*\*, https://arxiv.org/abs/1204.0278 · L. Andersson, J. Metzger, *The area of horizons and the trapped region*\*, https://arxiv.org/abs/0708.4252 ·
L. Andersson, M. Dahl, G. J. Galloway, D. Pollack, *On the geometry and topology of initial data sets with horizons*\*, https://arxiv.org/abs/1508.01896 · M. Khuri, *Nonexistence of Generalized Apparent Horizons in Minkowski Space* (the example of Section 4.6, Remark 3, appears to contradict a consequence stated there; a side remark, not used in any proof and not part of the claim), https://arxiv.org/abs/0910.5042
Harmonic functions, stability: S. Hirsch, D. Kazaras, M. Khuri, *Spacetime Harmonic Functions and the Mass of 3-Dimensional Asymptotically Flat Initial Data for the Einstein Equations*\*, https://arxiv.org/abs/2002.01534 · C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, https://arxiv.org/abs/2302.07414
Analysis: M. Costabel, A. McIntosh, *On Bogovskiĭ and regularized Poincaré integral operators for de Rham complexes on Lipschitz domains*\*, https://arxiv.org/abs/0808.2614 · G. De Philippis, F. Maggi, *Regularity of free boundaries in anisotropic capillarity problems and the validity of Young's law*\*, https://arxiv.org/abs/1402.0549;
*Dimensional estimates for singular sets in geometric variational problems with free boundaries*\*, https://arxiv.org/abs/1407.4834 · C. A. Antonini, *Local and global C^{1,β}-regularity for uniformly elliptic quasilinear equations of p-Laplace and Orlicz-Laplace type*\*, https://arxiv.org/abs/2601.07140 ·
C. Li, *A polyhedron comparison theorem for 3-manifolds with positive scalar curvature*\* (second variation formula), https://arxiv.org/abs/1710.08067 · Y. Wu, *Capillary Surfaces in Manifolds with Nonnegative Scalar Curvature and Strictly Mean Convex Boundary*, https://arxiv.org/abs/2405.03993
Recent, not used: L. Andersson, M. Khuri, M. Mars, W. Simon, *Spacetime Bartnik Mass Positivity and Temporal Monotonicity for Black Holes*, https://arxiv.org/abs/2606.07781 (abstract read) · H.-X. Wang, S. L. Braunstein, Z.-W. Wang, *Limits of Observer Choice for Brown--York Gravitational Energy*, https://arxiv.org/abs/2611.36379 (abstract only) · C. Dong, *The σ-inverse mean curvature flow and the generalized Penrose conjecture*, https://arxiv.org/abs/2605.26504 · H. Bray, T. Dolmen, M. Khuri, D. Schmidt, *Proof of the Penrose Conjecture for Maximally Parameterized Initial Data Sets*, https://arxiv.org/abs/2610.20559 · `openai/math` (unreviewed preprints), https://github.com/openai/math
Last literature search: 2027-01-01, 07:36 UTC (`solution/novelty.md`); no paper on the small-sphere limit of the spacetime Bartnik mass was found.

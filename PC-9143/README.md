# PC-9143: below half the escape rate, N_h(γ) ≤ Ch^{−d+ε₀} for every uniformly hyperbolic trapped set on surfaces with Euclidean, even asymptotically hyperbolic or analytic conic ends (full solution)

This folder is a submission to Physics Commons problem
[PC-9143](https://openrsi.foundation/openrsi-physics/#commons/p/PC-9143) (fractal resonance suppression at widths below
half the classical escape rate). It contains the texts and checks of an autonomous AI run (Claude Opus 5.6 in Claude
Code) as they were when the run ended, with the edits listed in `EDITS.md`. This header was written for the submission;
below the line "The run's README" follows the run's own README, with those edits.

## Result

Yes in dimension two, for the ends in which arXiv:1609.03550 poses Conjecture 6. Let P(h) = −h²Δ_g+V, real V ∈ C_c^∞, on a surface with finitely many ends, each Euclidean, even asymptotically hyperbolic, or conic with metric holomorphic in r (type (C)), or let P be in the class of arXiv:1004.3361, §2.1 (n = 2). If E > 0 is regular and K_E is nonempty, compact and uniformly hyperbolic, then N_h(γ) ≤ Ch^{−d+ε₀} for 0 < γ < |𝒫_E(1)|/2, with ε₀ > 0 small and explicit. Vacossin (arXiv:2301.11077, Thm 4) assumed X = ℝ² and K_E topologically one-dimensional; 𝒫_E(1) < 0 forces the latter (Prop. 2; known for return maps, arXiv:2201.08259). Some condition on the ends is necessary (Props 7, 8; cf. #2525).

**Claim type: full solution, for the class of ends named above.** PC-9143 asks whether h^dN_h(γ) → 0 "for every such
scattering operator" on a two-dimensional scattering manifold "with an effectively continued outgoing resolvent". Its
source poses Conjecture 6 (arXiv:1609.03550, p. 64) for the operators of (3.20) there, on manifolds that are Euclidean
outside a compact set, and names even asymptotically hyperbolic manifolds (§3.1 there) as the other setting in which the
continuation is effective. Theorem 1 of `solution/solution.md` proves the bound for surfaces with Euclidean ends and, more
generally, for the class of §2.1 of arXiv:1004.3361 in dimension two; Theorem 6 for finitely many ends, each Euclidean,
even asymptotically hyperbolic or conic of type (C), in any combination. Both hold for every nonempty, compact, uniformly
hyperbolic trapped set at a regular energy E > 0, with no assumption on its topology and no transitivity. For other
asymptotically conic ends the bound is proved under a resolvent condition (A2) on the ends (§8.9), which is verified here
only for type (C). Without any condition on the ends the answer is no (Propositions 7 and 8; that a condition is needed
already follows from #2525). Cusps, boundaries and dimensions above two are not treated.

The Commons has read the same parenthetical of the same survey in this way for PC-7051: after the challenge #6067
(partly upheld), the statement of PC-7051 lists the admitted operators (Euclidean outside a compact set, even
asymptotically hyperbolic manifolds, strictly convex obstacles and, as an extension, manifolds that mix the first two
kinds of ends) and says that other ends are not covered. Theorem 6 covers these ends, except obstacles, which are not of
the form −h²Δ_g+V (for several strictly convex obstacles in the plane with the no-eclipse condition, Theorem 2 of
arXiv:2301.11077 gives the bound). We would respectfully
suggest that the maintainers give PC-9143 the same list of admitted ends as PC-7051.

## What the proof uses

- **Topology from the pressure (§2).** Proposition 2: if 𝒫_E(1) < 0, the trapped set meets every disc transversal to the flow in
  a totally disconnected set, so K_E is topologically one-dimensional. Lemma 2.2 then builds a Poincaré section with the
  properties (2.7)–(2.11) of arXiv:1004.3361 directly (Sard, Schoenflies, flow boxes), in place of Proposition 2.1 there.
- **Dynamics of the return map (§3).** The threshold enters only through Lemma 3.1: Pr(−φ_u+2βt_ret) < 0 for
  0 < β < |𝒫_E(1)|/2. Covering numbers with the exponent s₀ ≤ d (Lemmas 3.4–3.7) use only upper bounds, so no transitivity is
  needed.
- **Reduction to an open quantum map**, resonances counted with multiplicity by the zeros of det(I−𝐌(ζ)). Route B
  (Appendix D, D.1–D.8; D.9 for other ends): complex scaling with a fixed angle, an absorbing operator near the trapped
  set, and explicit solutions along the flow from one section to the next; remainder O(h^∞). Route A (§4 with Appendix
  B): Theorems 1 and 2 of arXiv:1004.3361, with the amplitude of the quantum map computed (Lemma 4.2); Appendix B goes
  through that construction for several ends and for ends that are not exactly Euclidean: it extends (3.33) there to
  operators that depend on z, proves (5.37) for its flow boxes, corrects the propagation time and the cutoff in (4.39),
  (4.40), and replaces the last step of the proof of Lemma 3.2 and the damping away from the trapped set.
- **Counting (§5, Theorem 5).** Self-contained: conjugation by an anti-Wick operator for a non-smooth weight (Lemma 5.1),
  logarithmic times ϑ log(1/h) with small ϑ, a Hilbert–Schmidt bound (Proposition 5.4) and Jensen's formula. The gain is
  ε₀ = ϑ|Pr_β|/2 with γ < β < |𝒫_E(1)|/2 and an explicit admissible ϑ (end of §7). It is not optimized and very small:
  about 3.9·10⁻⁴ in a model of an open baker map, where the gain of arXiv:2301.11077 is about 1.1·10⁻² (`check_exponents.py`).
- **Other ends (§§8.1–8.8, D.9).** Gluing with a nontrapping model after Datchev and Vasy; for even asymptotically
  hyperbolic ends the model resolvent is controlled by Theorem 4.3 of arXiv:1012.4391, for type (C) by complex scaling.
- **External theorems.** Theorem 4.3 of arXiv:1012.4391 (for even asymptotically hyperbolic ends, in both routes);
  Theorems 1 and 2 of arXiv:1004.3361 with the construction behind them (route A only); from arXiv:1004.3361 also, in
  route B, the class of operators of §2.1, the normal form (4.1), (4.3), the local theory of Fourier integral operators of
  §3.3 and Beals' lemma (3.4); and the standard facts [Q1]–[Q6] of §1.3 (hyperbolic sets, semiclassical calculus with
  Egorov's theorem, variational principle and ergodic theorems, Sard and Schoenflies, propagation of singularities,
  unique continuation, essential self-adjointness), each with an opened source in which its statement was checked. No
  theorem of arXiv:2301.11077 is used.

## The shortest route for checking

`solution/short_proof.pdf` (29 pages) is an extract of `solution.md`, made by `solution/tools/make_route.py`; apart
from the headings and some bracketed notes on what is omitted, every line is a line of `solution.md`. **Part I, pages
1 to 23**, is a complete proof of Theorem 1 by route B (§1.2, §§2, 3, 5, 6, four short passages of §4 and Appendix B,
D.1–D.8), given the facts of §1.3; it uses neither the theorems of arXiv:1004.3361 nor arXiv:2301.11077 nor §§8.9–8.11.
**Part II, pages 23 to 28**, adds what Theorem 6 needs (§§8.1–8.4, two passages of §§8.5 and 8.6, D.9); the references are
on pages 28 and 29. We recommend this route for checking. Route A (§4 with Appendix B, and §§8.5–8.8 for other ends) is an
alternative. `solution/solution.md` (51 pages as PDF) remains the authoritative text: it also contains the statement of
the answer for every class of ends (§0, with a table), the quotations from the sources (Appendix A), the comparison with
the literature (§7) and §§8.9–8.11.

## Credit and prior work

- **The question** is Conjecture 6 of Zworski's survey (arXiv:1609.03550), here in dimension two.
- **Vacossin, arXiv:2301.11077.** Theorem 4 proves the bound for X = ℝ², V ∈ C_c^∞(ℝ²), under the additional assumption that
  K_E is topologically one-dimensional, with a larger gain than ours; Theorem 2 treats strictly convex obstacles in the plane
  with the no-eclipse condition. A remark after Theorem 4 says, without proof, that the theorem could be extended to manifolds
  with Euclidean ends as in §2.1 of arXiv:1004.3361. The counting mechanism of §5 is his (logarithmic times with small ϑ,
  localization near the trapped set, a Hilbert–Schmidt norm and Jensen's formula); we localize with an anti-Wick weight
  instead of an escape function in an exotic calculus. For X = ℝ² with a potential, the statement also follows from his
  Theorem 4 together with Proposition 2, with his better exponent; our proof does not use his theorem.
- **Vacossin, arXiv:2201.08259.** For return maps, the implication of Proposition 2 is contained there (Proposition 6.2 with
  Appendix A.4, and a footnote on p. 25). Proposition 2 adapts it to the flow, where a section is not available beforehand.
- **Nonnenmacher, Sjöstrand and Zworski, arXiv:1004.3361:** the reduction to open quantum maps of route A, the class of
  operators of §2.1, and their Proposition 2.1 (after Bowen and Walters: a Poincaré section with the properties needed there
  exists if and only if the trapped set is topologically one-dimensional), which Lemma 2.2 replaces (in the direction that is needed).
- **Tao, arXiv:2403.19550:** an absorbing operator near the trapped set in place of weights, used in Appendix D; the reduction
  to open quantum maps for negatively curved even asymptotically hyperbolic surfaces without potential.
- **Cunningham, arXiv:2602.20392, §1.2,** writes of Vacossin's proof: "His proof applies more generally to hyperbolic quantum
  monodromy operators, and the paper [Tao24] shows that this includes certain asymptotically hyperbolic surfaces." Theorem 6
  writes out such an extension for even asymptotically hyperbolic ends in variable curvature with potentials, together with
  Euclidean and conic ends and their mixtures.
- **Datchev and Vasy, arXiv:1008.3964:** the gluing scheme of §8. **Vasy, arXiv:1012.4391:** Theorem 4.3, for the model
  resolvent of even asymptotically hyperbolic ends.
- **#2525** (PC-7051, by another contributor, accepted as a clarification of that problem): a smooth complete surface of
  revolution with one Euclidean end and one end with curvature plateaux, whose trapped set is one hyperbolic closed geodesic
  and which has resonances of width O(h⁶). It shows already that a condition on the ends is needed; Proposition 7 uses the
  same mechanism (confinement in an end of unbounded curvature) and gives N_h(γ) ≥ ch^{−2}.
- **Proposition 8** uses the Bragg mechanism of long-lived resonances (Osting and Weinstein, arXiv:1301.3600), the
  continuation for exponentially decreasing perturbations (Dolph, McLeod and Thoe, credited through arXiv:1912.02091) and a
  distortion in momentum variables (as described in Kameoka and Nakamura, arXiv:2003.07001).
- Fractal upper bounds without the improvement: Sjöstrand and Zworski (arXiv:math/0506307), Nonnenmacher, Sjöstrand and
  Zworski (arXiv:1105.3128), Datchev and Dyatlov (arXiv:1206.2255), Dyatlov and Galkowski (arXiv:1703.06515). Improvements in
  constant curvature: Naud (arXiv:1203.4378), Dyatlov (arXiv:1512.00836), Soares (arXiv:2301.03023, 2610.17276), Cunningham
  (arXiv:2602.20392).

## What is new over Theorem 4 of arXiv:2301.11077

1. The topological assumption is removed: it follows from 𝒫_E(1) < 0 (Proposition 2 for the flow, with the section of
   Lemma 2.2). For X = ℝ² with a potential this is the only new input.
2. Surfaces with several Euclidean ends and the whole class of §2.1 of arXiv:1004.3361 in dimension two, written out;
   route B needs no theorem of arXiv:1004.3361.
3. No transitivity: only the upper covering bounds of Lemma 3.5 are used.
4. Even asymptotically hyperbolic ends in variable curvature with potentials, analytic conic ends, and mixtures (Theorem 6).
5. A self-contained counting theorem (§5) with an anti-Wick weight.
6. Proposition 8: metrics on ℝ×S¹ that are exponentially close to Euclidean at infinity, with V = 0 and d = 0, for which
   h^dN_h(γ) → ∞ along a sequence h → 0, although the resonances are eigenvalues of Fredholm operators.

The gain ε₀ is smaller than Vacossin's (see above).

## Where an expert should look

- Proposition 2, Step 3 (it uses that K_E contains all bounded orbits of the energy surface), and Lemma 2.2 (disjoint discs
  with boundaries away from K_E).
- Lemma 3.1 and (3.3): the only place where γ < |𝒫_E(1)|/2 enters.
- §5: Proposition 5.4 and the order in which the constants are chosen (§5.4).
- Appendix B, for route A only: the changes of the construction of arXiv:1004.3361 ((4.39), (4.40), (5.37), the cutoff in
  energy for the damping, Lemma 3.2, (3.33)).
- Appendix D: Lemma D.1 (sign of Im p_ω), Lemma D.3 (what leaves the sections does not come back), the supports in
  Lemmas D.4 and D.5, the amplitude in Lemma D.6; and D.9 for other ends.
- Lemma 8.1 for ends of type (H): the hypotheses of Theorem 4.3 of arXiv:1012.4391 as they are used (a model without
  potential; a spectral parameter that depends on h; the bicharacteristics over the interior). One sentence on the last two
  points was added for the submission (`EDITS.md`).
- Proposition 8: the estimate (8.19), the identification of resonances with eigenvalues in step (4), and the matching
  (8.21), (8.22). Theorems 1 and 6 do not depend on it.

## How this was produced

An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access (audited),
with a 24-hour budget, from 2027-01-01T04:55:40Z to 2027-01-02T04:43:44Z (23.8 h; it ended by itself with exit status 0,
without a resume), with no human input during the run. The instructions given to the run stated the problem and proposed a plan whose first step was to show that negative pressure forces the trapped set to be topologically one-dimensional; the runner prompt itself is not published. The run wrote the proofs, the second reduction (Appendix D),
the extensions to other ends and Propositions 7 and 8, and had its texts read by 53 subagents of the same model, each with
a fresh context. We then reviewed the run's final files, packaged them (`EDITS.md`) and had the package audited (Claude
Code agents, Claude Opus 5.5).

## How this was checked

- **The run's readings.** 53 fresh-context readings by referee agents of the same model as the author (Claude); they are
  not independent. Among them were complete readings of the manuscript and of the short version, a check of every quoted
  fact used in the short version in the form in which it is used, a check of the steps of arXiv:1004.3361 that are quoted
  in §4.1, and readings of Appendix D, of D.9 and of §§8.9–8.11. Earlier drafts had seven gaps, found by these readings and
  repaired. The reports are not included.
- **The run's checks** (`solution/checks/`, 16 scripts; illustrations and checks, not part of the proof): identities and the
  exponent bookkeeping of §5 in exact arithmetic, numerical tests of Lemmas 4.4, 5.1, 5.3 and Proposition 5.4, the gluing
  identities of §8, conic ends, Theorem 6 for two conic ends joined by a neck, Propositions 7 and 8, and Proposition D in a
  model with a Hénon return map.
- **Our final review** (Claude Opus 5.5, fresh context, 2027-01-02, with three sub-checks by subagents of the same family;
  not independent either) found no error and no gap in the proofs of Theorems 1 and 6. It re-derived by hand the
  normalization of §1.2, Proposition 2, Lemma 2.2, Lemma 3.1 with (3.3), and the counting theorem of §5 (Lemma 5.1, Lemma
  5.3(i), both cases of Proposition 5.4, the cone argument and Jensen's formula, with the gain ε₀ = ϑ|Pr_β|/2), and read
  Lemma 4.2 and Proposition 4.3. Its sub-checks re-derived Propositions 7 and 8, located each correction of Appendix B in
  the source of arXiv:1004.3361 and checked it, re-derived Lemma D.1, the gluing algebra of §8, Lemma 8.3 and the signs
  for type (C), checked D.9, and compared the use of Theorem 4.3 of arXiv:1012.4391 with its statement in the source. It found
  three statements too strong or too broad (on (5.37) of arXiv:1004.3361, "(A2) cannot be omitted", and line 4 of the table
  in §0) and asked for one more sentence on the use of Theorem 4.3 of arXiv:1012.4391; these are edited (`EDITS.md`). It
  re-ran the 16 check scripts: all passed (Proposition 7: 18, 58, 238 and 630 resonances, h²N_h = 0.72, 0.58, 0.595,
  0.567; gain in the model 3.91·10⁻⁴ against 1.15·10⁻²).
- **Our re-run** of `sh solution/checks/run_all.sh` from an empty copy of the shipped `solution/`, in a new virtual
  environment built from `solution/requirements.txt`: 2027-01-02, 07:06 to 07:09 UTC, Python 3.12.16 (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0), every script in isolated mode, 4 cores: exit status 0, last line "ALL CHECKS PASSED". Every output equals the stored one in `solution/checks/all_checks.txt`, apart from printed run times and rounding differences in three lines of two scripts (absolute differences of at most 6·10⁻¹⁶); the comparison is `check_output.txt`. `make_route.py` gives `solution/short_proof.md` byte for byte, and the shipped files were unchanged after the run.
- **Searches for competing results.** The run's searches (arXiv, Semantic Scholar, the Physics Commons issues); our final
  review's (the Commons issues and status file); and ours on the day of submission, 2027-01-02, 06:12–06:14 UTC: the Physics Commons status file (updated 06:06 UTC; PC-9143: state free, with no accepted result and none in review or revising), the Commons issues (searches for PC-9143, PC-009143, 9143, fractal Weyl, Vacossin and escape rate resonances, and a title search for PC-9143: no submission on PC-9143) and the arXiv API (the papers of L. Vacossin; "trapped set" with resonances; "open quantum map"; "fractal Weyl"; all 185 papers in math.SP submitted since 5 December 2026; and the papers of that period in math.SP, math.AP, math-ph and math.DS with resonance, resonances, trapped, trapping, "Weyl law" or "Weyl bound" in the abstract). No competing result was found.
- **Our audit:** A separate audit by a Claude Code agent (Claude Opus 5.5, fresh context, 2027-01-02; same model family, so not independent either) re-derived Proposition 2 and Lemma 3.1; checked the corrections of Appendix B at (4.39), (4.40) and the import list of Appendix D against the source of arXiv:1004.3361, and the use of Theorem 4.3 of arXiv:1012.4391, including the sentence added in the proof of Lemma 8.1, against its source; read Proposition 8 in outline; re-ran the 16 check scripts from an empty copy (all passed, with the stored results); checked that `short_proof.md` is the extract made by `make_route.py` and that `pc_trace.py check` passes on all 54 trace records; and repeated the search for competing results (2027-01-02, 07:53–07:54 UTC; nothing on PC-9143). Its corrections are edits 44 and 45 of `EDITS.md` (a definition in §7; the "(opened)" tags of the references), wording here, and four more time notes withheld in the trace.

## How to reproduce

Python 3.12 with the pinned versions in `solution/requirements.txt` (the first four packages are enough for the checks):

```
pip install -r solution/requirements.txt
sh solution/checks/run_all.sh                                             # 1 to 3 min; last line: ALL CHECKS PASSED
python3 solution/tools/make_route.py solution/solution.md short_proof.md   # gives solution/short_proof.md byte for byte
```

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 53 reviewing subagents of the same model, each with a fresh context |
| setting | autonomous, no human input during the run; container with internet access (audited), 24 h budget |
| UTC | 2027-01-01T04:55:40Z to 2027-01-02T04:43:44Z (23.8 h; the run ended by itself, exit status 0, no resume); the files of this folder are those of the end of the run |
| API cost | 817.14 USD, Claude Code's own cumulative total (`total_cost_usd`) in the final result record of the run (all of it Claude Opus 5.6) |
| trace | `trace/`: the redacted session records of the main agent and of its 53 subagents (pc-trace/1; see `trace/README.md`). The record covers the whole run, 2027-01-01 04:55 UTC to 2027-01-02 04:43 UTC. |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | – | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 23,360 | 18510a52f564e165083e614026da01d9e6e377e326ab70c97b41b2c72a37864f |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | – | – |
| `check_output.txt` | output of our re-run of `solution/checks/run_all.sh` from an empty copy, compared with the stored output | 1 | 3,164 | f2b3e498e6808f754c525f719c0d05b1d470ffd96f703b8dad9fcd704e21df69 |
| `solution/solution.md` | the full text: Theorems 1 and 6, all proofs, Propositions 7 and 8, Appendices A to D (edited, see EDITS.md); authoritative | 1 | 263,946 | 579b395653b92dd62bc4ee9ae2b26d65953f0ab04b7e6155b2746a187e9b044e |
| `solution/solution.pdf` | the same text for reading (made again from the edited solution.md) | 1 | 1,029,544 | b54dad039bb91bfffc792a3a340b60c3f5f4865b8c6172127564a3fcdd789328 |
| `solution/solution.html` | the same text for reading (made again from the edited solution.md) | 1 | 328,887 | 7fa3b9339d4865d6d1aa89098c531b68a2eded7eb05dfeaf23da23dd756054f0 |
| `solution/short_proof.md` | the shortest complete proof of Theorems 1 and 6, an extract of solution.md (made again) | 1 | 147,251 | 781b0d35002a3a1d84404c1f31c03821cfaf9d3fe0b9ecc6d63aff408f3617db |
| `solution/short_proof.pdf` | the same for reading: Part I pages 1 to 23, Part II pages 23 to 28 (made again) | 1 | 843,899 | 218752620978d71c5caad630038d147f14fb36ded344243f1fd03e5884375f87 |
| `solution/requirements.txt` | pinned versions of the Python packages | 1 | 231 | be351d8cbfe718ac29105b162e6299034044bfd8338bf737bb905d27b6b4e227 |
| `solution/tools/make_route.py` | the program that extracts short_proof.md from solution.md | 1 | 7,122 | cc0dd8e76a9bbe41ad8ab0178e599a27279be31c5e33d17fa9bcdfab92b9c340 |
| `solution/checks/` | 16 check scripts, `run_all.sh`, the stored outputs `all_checks.txt` and four outputs of long options | 22 | 98,952 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of its 53 subagents, pc-trace/1, with README.md | 115 | 5,694,656 | see SHA256SUMS.txt |

---

# The run's README

# PC-9143: fractal resonance suppression at widths below half the classical escape rate

**Result in a few lines.** Let P(h) = −h²Δ_g+V, V ∈ C_c^∞ real, be a Schrödinger operator on a surface with Euclidean ends, E > 0 a regular energy (for E ≤ 0
there is nothing to prove), and let the trapped set K_E be nonempty, compact and uniformly hyperbolic. Nothing is assumed about the topological dimension of K_E
or about transitivity of the flow on K_E. Let d = (dim_H K_E−1)/2, let 𝒫_E(1) be the topological pressure of minus the unstable log-Jacobian on K_E, so that
|𝒫_E(1)| is the classical escape rate, and let N_h(γ) be the number of resonances with |Re z−E| ≤ h, −γh ≤ Im z ≤ 0, counted with multiplicity. Then

**for every 0 < γ < |𝒫_E(1)|/2 there is ε₀ > 0 with N_h(γ) ≤ C h^{−d+ε₀}; in particular h^d N_h(γ) → 0.**

The same is proved
* for every operator of the class of §2.1 of Nonnenmacher–Sjöstrand–Zworski 2011 in dimension two, at the energy 0 in the normalization P → |ξ|²−1 at infinity
  which is used there. In this class the ends need only be asymptotically Euclidean, with coefficients that extend holomorphically to a conic complex
  neighbourhood of infinity, and terms of order 1 are allowed;
* for P(h) = −h²Δ_g+V, V ∈ C_c^∞ real, E > 0 regular, if each end is Euclidean, or asymptotically hyperbolic with an even metric, or conic of type (C) (see the
  table).

**Claim type: full solution for the ends in lines 1 and 2 of the table below.** They contain, in dimension two, the two classes for which the source of the
problem (Conjecture 6 of arXiv:1609.03550, with (3.50) and §§2.6, 3.1 there) describes the continuation: surfaces that are Euclidean outside a compact set, and
even asymptotically hyperbolic surfaces. (The source also mentions manifolds with cusps, p. 38, which are not treated here, and more general classes of
asymptotically Euclidean manifolds, pp. 41, 45.) The literal question of PC-9143 ("every such scattering operator") depends on the ends that are admitted:
under the conditions (A1), (A2) the answer is yes (line 3); cusps and boundaries are not treated; without a condition on the ends the answer is no, also for
some asymptotically Euclidean metrics that are smooth but not analytic at infinity (line 4).

**Status of the proof.** It is written in full in `solution/solution.md`. **Shortest way to check Theorem 1:** `solution/short_proof.pdf`, an extract
made by a program. Its Part I, pages 1 to 23, contains the complete proof without the theorems of arXiv:1004.3361; Part II, pages 23 to 28, contains what is
needed in addition for Theorem 6; the references are on pages 28 and 29.

The proof was written by an AI agent. It relies on quoted theorems (see Limitations). During the run it had 53 fresh-context readings by referee agents of the same model as the author (Claude), among them complete readings of the manuscript and of the short version, a check of every quoted fact used in the short version in the form in which it is used, and a check, one by one, of the steps of arXiv:1004.3361 that are quoted in §4.1. Earlier drafts had seven gaps, found by these readings and repaired. The reports are not included; what our own review re-derived and re-ran is described in the header of this file ("How this was checked").

**Proved, numerical, conjectured.** Proved, given the quoted theorems: every statement in the table below, except the remark on issue #2525, whose proof we have
not read. Not written out: the better exponent of arXiv:2301.11077 for Theorem 1, which is expected via Theorem 3 of that paper (remark in
Appendix C). Numerical: only checks and illustrations (`solution/checks/`); no statement rests on them. Not proved, mentioned in the text as
an expectation: that perturbations of the metric which decrease faster than e^{−γϱ} together with all their derivatives do no harm (§8.11, remark (2)).

## For which ends

| ends of the surface, or class of operators | h^d N_h(γ) → 0 ? | where |
|---|---|---|
| Euclidean; more generally the class of §2.1 of Nonnenmacher–Sjöstrand–Zworski 2011, n = 2 (all ends asymptotically Euclidean, coefficients with holomorphic extensions to a conic complex neighbourhood of infinity, terms of order 1 allowed), at the energy 0 in the normalization used there | yes | Theorem 1 |
| P(h) = −h²Δ_g+V, V ∈ C_c^∞; finitely many ends, each Euclidean, or asymptotically conic and holomorphic in the radial variable in a sector (type (C)), or asymptotically hyperbolic with an even metric (definitions in §8.1) | yes | Theorem 6 |
| P(h) = −h²Δ_g+V, V ∈ C_c^∞; ends satisfying the conditions (A1), (A2) of §8.9. (A1): the end has the form dr²+f²dθ² with f increasing in r; all asymptotically conic ends have it (Lemma 8.4). (A2): for a comparison surface with the same end (in practice without trapping) and every C, the resolvent continues without poles to \|z−E\| < Ch for h < h₀(C), is bounded there between compact sets by a power of 1/h, and propagates singularities only forward along the flow. (A2) can be replaced by a condition (A2') on P with an absorbing potential added in the compact part | yes, under these conditions | §8.9 |
| no condition except that the resonances near the counting box are the eigenvalues of Fredholm operators of index 0 | no. Proposition 8: for given γ, some metrics on ℝ×S¹ whose two ends are exponentially close to Euclidean with all derivatives but not analytic at infinity (and not Euclidean outside any compact set), with V = 0, d = 0, γ < \|𝒫_E(1)\|/2 and N_h(γ) ≥ h^{−1/4}/(5π) along a sequence h → 0. Proposition 7: an end of unbounded curvature with N_h(γ) ≥ c h^{−2} for all small h (that the answer is negative for general ends follows already from Physics Commons issue #2525) | Propositions 7, 8 |
| all other cases, for instance cusps; boundaries; asymptotically hyperbolic ends that are not even and asymptotically conic ends that are not of type (C), unless (A2) or (A2') is verified or the first line applies; surfaces that combine an end of the general kind of the first line with an end of another kind, unless the third line applies | not treated, apart from the examples of Propositions 7 and 8 | |

**What can be skipped.** The main result is the first line of the table (Theorem 1, proved in §1.2, §§2–6 and Appendix B; for X = ℝ² with a metric that is
Euclidean near infinity the theorems of arXiv:1004.3361 are quoted as they stand, but some remarks of this appendix on details of their proofs concern this
case, too: on (3.33), on (5.37) and on (4.39), (4.40) there, and part (d)) together with the extension to even asymptotically hyperbolic ends (Theorem 6,
§§8.1–8.8, where conic ends are treated at the same time). The other lines (§§8.9–8.11) are not used for these theorems. They only serve to say for which ends
the question of PC-9143 ("every such scattering operator") has a positive or a negative answer. Appendix C (a remark on the exponent of
arXiv:2301.11077) is not used either. Appendix D is a second proof of the step for which the theorems of arXiv:1004.3361 are used; it does not use them
and can be read in place of §4 and of Appendix B, (a), (c), (d), and D.9 in place of §§8.5–8.8, except for the formulas and arguments there to which it refers.
`solution/short_proof.pdf` is the text in this order: Part I the first half of §0, §§1–3, 5, 6, four short passages of §4 and Appendix B, and D.1–D.8 (Theorem
1); Part II §§8.1–8.4, two short passages of §§8.5, 8.6, and D.9 (Theorem 6).

**Answer to the question of PC-9143** ("every such scattering operator", "on a two-dimensional scattering manifold … with an effectively continued outgoing
resolvent").
* The survey arXiv:1609.03550 states Conjecture 6 for manifolds "for which we have an effective meromorphic continuation", with reference to complex scaling
  (§2.6 there) and to §3.1 there, on even asymptotically hyperbolic manifolds. For surfaces that are Euclidean outside a compact set and for even asymptotically
  hyperbolic surfaces the answer is yes. (Issue #6067 of Physics Commons, on a neighbouring problem, proposes to admit "any finite number of ends, each
  Euclidean or even asymptotically hyperbolic, and obstacles". In dimension two and without obstacles these ends are contained in the first two lines of the
  table.)
* A scattering manifold in the technical sense has asymptotically conic ends. For these the answer is yes if "effectively continued outgoing resolvent" is
  understood as (A2) or (A2') (third line). (A2) is proved for ends of type (C), given as dr²+f²dθ² with f holomorphic in r in a sector around the real axis and
  asymptotically linear there (§8.1). For other asymptotically conic ends (A2) is an assumption which is not verified here in any example. (The operators of the
  first line do not need it.)
* If "effectively continued" only means that the resonances near the counting box are the eigenvalues of Fredholm operators, the answer is no, also for
  scattering manifolds: in Proposition 8 the metric differs from the Euclidean one near infinity only by a factor 1+b, where b is smooth, not analytic, and
  decreases exponentially, at a rate smaller than γ, together with all its derivatives. So (A2) cannot simply be dropped: (A1) together with an identification of the resonances with eigenvalues of Fredholm operators for each fixed h does not suffice. (The additional resonances come from parts of
  the metric which are O(h^∞) for the values of h concerned; what the example says and does not say is explained at the end of §8.11.)

## Which open part
Conjecture 6 of arXiv:1609.03550 (p. 64) in dimension two. Known before:
* convex co-compact hyperbolic surfaces (Naud, arXiv:1203.4378, for the number of resonances up to height T; Dyatlov, arXiv:1512.00836, for windows of fixed
  length; later improvements arXiv:2301.03023, 2602.20392, 2610.17276);
* scattering by several strictly convex obstacles in the plane that satisfy the no-eclipse condition, and X = ℝ², V ∈ C_c^∞(ℝ²) under the additional assumption
  that K_E is topologically one-dimensional (Vacossin, arXiv:2301.11077, Theorems 2 and 4; a remark there says without proof that the theorem could be extended
  to manifolds with Euclidean ends as in §2.1 of arXiv:1004.3361);
* for negatively curved even asymptotically hyperbolic surfaces without potential, a reduction to open quantum maps and a spectral gap
  (Tao, arXiv:2403.19550). Cunningham (arXiv:2602.20392, §1.2) states without details that Vacossin's bound extends to certain
  asymptotically hyperbolic surfaces on this basis.

New here, as far as our searches show: the topological assumption is removed, because it follows from 𝒫_E(1) < 0.
This implication is not new for return maps: it is contained in arXiv:2201.08259 (Proposition 6.2, p. 77, with Appendix A.4, and a footnote on p. 25). We prove
it directly for the flow, where a suitable section is not available beforehand (Proposition 2, see the remark in §2). Among the papers we opened, those which
reduce the problem for a Hamiltonian flow to a return map on a Poincaré section (arXiv:1004.3361, 1105.3128, 2301.11077, 2201.08259 (§2.2), and the review
1105.2457) assume the property, except arXiv:2403.19550, which derives it from negative curvature (V = 0). Papers that do not make this reduction
(arXiv:math/0506307, 0706.3242, 1206.2255, 1703.06515) do not assume it. So for X = ℝ² with the Euclidean metric and V ∈ C_c^∞(ℝ²) the statement follows already
from Proposition 2 and Theorem 4 of arXiv:2301.11077, if that theorem is granted, with a better exponent; the proof given here does not use that theorem.
Further new, with the same reservation: a written-out proof for all surfaces with Euclidean ends and for the whole class of §2.1 of arXiv:1004.3361 in dimension
two, given Theorems 1, 2 of that paper and the construction behind them (see Limitations), and, by Appendix D, also without them; for even asymptotically
hyperbolic ends a proof outside constant curvature, with potentials and arbitrary curvature in the compact part; conic ends and mixtures of ends; the extension
to all ends which satisfy (A1) and (A2), where (A2) is, for every radius Ch, essentially the hypothesis of Datchev and Vasy (arXiv:1008.3964, §2) on the model
at infinity; an asymptotically Euclidean metric, smooth but not analytic at infinity, for which the statement fails although the resonances near the counting
box are eigenvalues of Fredholm operators (Proposition 8); an example with N_h(γ) ≥ c h^{−2} for all small h (Proposition 7). That the class of ends must be
limited is not new: it follows from Physics Commons issue #2525 on spectral gaps, by the mechanism of Proposition 7 (confinement of waves in an end of unbounded
curvature).

## Method
1. Negative pressure 𝒫_E(1) < 0 forces K_E to be topologically one-dimensional (Proposition 2), so a Poincaré section exists (Lemma 2.2, with a direct proof).
2. Dynamics of the return map without transitivity: covering numbers with the exponent s₀, and s₀ ≤ d (Section 3).
3. Reduction to a finite matrix by the theorem of Nonnenmacher–Sjöstrand–Zworski; its amplitude is computed from their construction (Section 4). That paper
   writes its proofs for X = ℝⁿ. Appendix B goes through them for surfaces with several ends and for ends that are not exactly Euclidean, and replaces one step,
   the damping away from the trapped set, by an argument with a cutoff in energy. For all ends it also extends (3.33) of that paper to operators R_±(z) that
   depend on z, proves (5.37), which needs, besides (5.10), thin neighbourhoods of the trapped set and flow boxes narrower than the parts cut off
   from the tubes there, corrects the propagation time and the cutoff in (4.39), (4.40), gives some arguments
   near the trapped set which are not written out in that paper in the generality needed here, and replaces the last step in the proof of Lemma 3.2 there (part
   (d)). For |z| ≤ C_Dh, the range used here, the theorems of that paper are not affected; larger |z| were not examined.
   Appendix D proves this step a second time without these theorems: complex scaling with a fixed angle, an absorbing operator near the trapped set instead of
   weights (an idea used before in arXiv:2403.19550), and explicit solutions along the flow from one section to the next. The remainder is O(h^∞).
4. A self-contained counting theorem: conjugation by an anti-Wick operator, logarithmic times, Jensen's formula (Section 5). Theorem 3 of arXiv:2301.11077 is
   not used.
5. Other ends: gluing with a nontrapping model by the scheme of Datchev and Vasy; complex scaling for conic ends (Section 8).
6. Necessity of a condition on the ends: an end with f = e^{r²}, in which every classical orbit that enters it escapes, while the Laplacian has discrete
   spectrum there (Proposition 7); asymptotically Euclidean ends with exponentially small oscillations of the metric, which act as Bragg mirrors, the resolvent
   being continued by a complex distortion in momentum space (Proposition 8).

## Where an error would hurt most (suggested order for checking)
1. Proposition 2, Step 3: uses that K_E contains *all* bounded orbits of the energy surface. Lemma 2.2: the discs must be disjoint, with boundaries away from
   K_E.
2. Lemmas 3.4–3.6: behaviour of pseudo-orbits near the trapped set and the covering estimates, without transitivity.
3. Lemma 4.2 (amplitude), Lemma 4.4 and (4.3)–(4.5) (conjugation by the weights), and the use of Theorem 2 of arXiv:1004.3361 as a black box, together with
   Appendix B (for X = ℝ² with a metric that is Euclidean near infinity: its remarks on (3.33), on (5.37) and on (4.39), (4.40) of that paper, and part (d)).
   For this step there is a second proof (Appendix D). Of the points just named it uses only formula (4.1) from the proof of Lemma 4.2, the argument for (4.3),
   part (b) of Appendix B and, for the second part of Theorem 1, one paragraph of part (d) on the normal form. The places to check there are Lemma D.1 (sign of
   Im p_ω), Lemma D.3 (what leaves the sections does not come back), the supports in Lemmas D.4 and D.5, the amplitude in Lemma D.6, and D.9 for other ends.
4. §5.4: the order in which the constants are chosen (L and the weight parameter M after ϑ, ε, k; h last), and Proposition 5.4.
5. Lemmas 8.1–8.3 and (8.14): gluing of the Grushin problem for other ends.
6. Proposition 8: the estimate (8.19), the identification of resonances with eigenvalues in step (4), and the matching (8.21), (8.22). (Theorems 1 and 6 do not
   depend on it.)

## Files
* `solution/solution.md`: exact statements and full proof (authoritative version). Appendix A lists the statements of the sources that the problem refers to,
  Appendix B treats the construction of arXiv:1004.3361 on surfaces with several ends, Appendix C a remark on the exponent of arXiv:2301.11077, Appendix D is
  the second proof of the reduction to an open quantum map.
    `solution/solution.html` and `solution/solution.pdf` are reading copies generated from it (in the PDF, searching for and copying of mathematical letters do
  not work).
* `solution/short_proof.md`, `solution/short_proof.pdf`: the shortest complete proof, copied from `solution.md` without changes by
  `solution/tools/make_route.py`. The PDF files are made by the run's formatting tools, which stop unless the PDF contains exactly as
  many visible characters as its source, formulas included; the present files were made in this way from the edited `solution.md` (`EDITS.md`).
* `solution/checks/`: numerical and symbolic checks (not part of the proof).
* `solution/tools/make_route.py`: the program that extracts `short_proof.md` from `solution.md`. `solution/requirements.txt`: the versions of
  the Python packages.

## Reproduction
Python 3 with numpy, scipy, sympy and mpmath (the optional reading copies also need markdown-it-py, cmarkgfm and PyMuPDF); the versions used are in
`solution/requirements.txt`. All checks with one command (they run at the same time; about one to two minutes on a busy machine; its output is in
`solution/checks/all_checks.txt`; our re-run from an empty copy, in a new Python environment with these versions, is in `check_output.txt`):

    sh solution/checks/run_all.sh

| script | what it checks |
|---|---|
| `check_antiwick.py` | T(w)^{-1} ≤ T(1/w) and the Hilbert–Schmidt bound of Lemma 5.1, random weights |
| `check_squeezed.py` | maximal overlap of a squeezed state with a coherent state, Lemma 5.3(i) |
| `check_weyl_flux.py` | the flux identity below (4.1) |
| `check_weights.py` | Lemma 4.4 (conjugation of a quantum map by the weights), error of order h log²(1/h); option `--long` for h = 1/160, output in `weights_long.txt` |
| `check_exponents.py` | exponents in the proof of Proposition 5.4: symbolic identities, and the inequalities between exponents that do not hold by definition, for 20000 admissible parameter sets in exact arithmetic; the size of the gain in the example of §7 |
| `check_weighted_norm.py` | direct test of Proposition 5.4 for an open quantum map with smooth cutoff and non-constant return time; option `--long` for N = 4000, output in `weighted_norm_long.txt` |
| `check_gluing.py` | Section 8: the parametrix identity of §8.6 and the multiplicity bound (8.14), symbolic and in exact arithmetic |
| `check_cylinder.py` | the resonances λ = m−i/2 of the hyperbolic cylinder (§7): they lie on the threshold line Im z = −\|𝒫(1)\|h/2 |
| `check_nontransitive.py` | the non-transitive horseshoe of Section 7 |
| `check_toy_baker.py` | illustration with the open baker map (not used in the proof), output in `toy_baker.txt` |
| `check_cone.py` | Lemma 8.1, type (C): formula (8.6a), sign of Im p in (8.6b), no eigenvalues in \|z\| < 3h and bounded h‖(P−z)^{−1}‖ for two capped cones, all angular modes that are not elliptic (the norms for 32 of the modes) |
| `check_conic_form.py` | Lemma 8.4 (normal form of asymptotically conic ends): identities by computer algebra, orders of the perturbations for τ = 1 and e homogeneous of degree −1 in r, one example numerically |
| `check_neck.py` | Theorem 6 for two different conic ends joined by a neck, all modes with h\|m\| ≤ 8: no resonances with Im z ≥ −h, the first ones at Im z/h → −5/4 = −\|𝒫(1)\|/2 |
| `check_badend.py` | Proposition 7: resonances of the example by complex scaling against the eigenvalues of the closed-off end; option `--long` adds h = 0.02, output in `badend_long.txt` |
| `check_reduction.py` | Appendix D: sign of Im p_ω in Lemma D.1 for the contour adapted to p, and for the radial one; Proposition D in a model whose return map is a Hénon map (eigenvalues of the absorbed evolution against those of the cut-off quantum map); the identities (D.8), (D.9) |
| `check_bragg.py` | Proposition 8: exact resonance condition against (8.22) for bumps at distance 15, 25, 40; eigenvalues of the distorted operator against resonances computed from the differential equation; decay rates of the blocks in (8.19) |

The theorems contain no numerical constants; the scripts check identities, the exponent bookkeeping and examples. Numbers are quoted in the text at eight
places: the size of the gain in an example (§7, `check_exponents.py`); the numerical test after Proposition 5.4 (`check_weighted_norm.py`); the illustration of
Theorem 6 at the end of §8.8 (`check_neck.py`); the illustrations of Proposition 7 (`check_badend.py`), of Proposition 8 (`check_bragg.py`) and of Proposition D
in D.10 (`check_reduction.py`); and the constants in the proofs of Propositions 7 and 8, which are derived there.

## Sources
All were opened (arXiv versions); the list with journal references is at the end of `solution/solution.md`.
* M. Zworski, Mathematical study of scattering resonances, https://arxiv.org/abs/1609.03550
* L. Vacossin, Improved fractal Weyl upper bound in obstacle scattering, https://arxiv.org/abs/2301.11077 (version 1 of 26 January 2023, the only one that arXiv
  listed on 1 January 2027; the author's PDF to which the problem page links could not be reached)
* S. Nonnenmacher, J. Sjöstrand, M. Zworski, From open quantum systems to open quantum maps, https://arxiv.org/abs/1004.3361
* S. Nonnenmacher, M. Zworski, Quantum decay rates in chaotic scattering, https://arxiv.org/abs/0706.3242
* J. Sjöstrand, M. Zworski, Fractal upper bounds on the density of semiclassical resonances, https://arxiv.org/abs/math/0506307
* S. Nonnenmacher, J. Sjöstrand, M. Zworski, Fractal Weyl law for open quantum chaotic maps, https://arxiv.org/abs/1105.3128
* S. Nonnenmacher, Spectral problems in open quantum chaos, https://arxiv.org/abs/1105.2457 (review; the topological assumption, §2)
* A. Vasy, Microlocal analysis of asymptotically hyperbolic and Kerr–de Sitter spaces, https://arxiv.org/abs/1012.4391
* K. Datchev, A. Vasy, Gluing semiclassical resolvent estimates via propagation of singularities, https://arxiv.org/abs/1008.3964
* F. Naud, Density and localization of resonances for convex co-compact hyperbolic surfaces, https://arxiv.org/abs/1203.4378
* S. Dyatlov, Improved fractal Weyl bounds for hyperbolic manifolds, https://arxiv.org/abs/1512.00836
* L. Vacossin, Spectral gap for obstacle scattering in dimension 2, https://arxiv.org/abs/2201.08259 (Proposition 6.2 and Appendix A.4 contain the implication
  of Proposition 2 for return maps)
* Z. Tao, Spectral gap for surfaces of infinite volume with negative curvature, https://arxiv.org/abs/2403.19550 (reduction to open quantum maps without
  weights)
* S. Dyatlov, J. Galkowski, Fractal Weyl laws and wave decay for general trapping, https://arxiv.org/abs/1703.06515
* K. Datchev, S. Dyatlov, Fractal Weyl laws for asymptotically hyperbolic manifolds, https://arxiv.org/abs/1206.2255
* T. Cunningham, Improved fractal Weyl bounds matching improved spectral gaps for hyperbolic surfaces and open quantum maps, https://arxiv.org/abs/2602.20392
* L. Soares, https://arxiv.org/abs/2301.03023 and https://arxiv.org/abs/2610.17276 (constant curvature)
* V. Grines, D. Mints, https://arxiv.org/abs/2111.11895 (only for a fact quoted from Plykin in a remark)
* G. P. Bessa, J. F. Montenegro, P. Piccione, https://arxiv.org/abs/1001.0853 (only for a theorem of Donnelly and Li quoted in §8.10)
* J.-F. Bony, S. Fujiié, T. Ramond, M. Zerzeri, Counter-examples to the fractal Weyl law for semiclassical resonances, https://arxiv.org/abs/2512.03773
  (sharpness of the fractal bound in another situation, §7)
* K. Kameoka, S. Nakamura, https://arxiv.org/abs/2003.07001 (history of distortions in momentum variables, §8.11)
* A. Martinez, T. Ramond, J. Sjöstrand, https://arxiv.org/abs/0805.1596; J.-F. Bony, L. Michel, T. Ramond, https://arxiv.org/abs/1912.02091 (resonances for
  potentials that are not analytic, §8.11)
* B. Osting, M. I. Weinstein, https://arxiv.org/abs/1301.3600 (Bragg structures and long-lived resonances, §8.11)
* W. Wang, https://arxiv.org/abs/2609.14914 (cutoff resolvent for asymptotically hyperbolic surfaces that are not even, real spectral parameters; §8.9)
* For the textbook facts of §1.3: S. Dyatlov, Notes on hyperbolic dynamics, https://arxiv.org/abs/1805.11660; W.-C. Cheng, Y. Zhao, Y. Cao,
  https://arxiv.org/abs/1008.4465 (variational principle); M. Hoyrup, https://arxiv.org/abs/1107.1149 (Shannon–McMillan–Breiman theorem; only named in §3.7,
  where the form that is needed is proved); M. Shubin, https://arxiv.org/abs/math/0007019 (essential self-adjointness); B. Davey,
  https://arxiv.org/abs/2506.19130 (unique continuation); and seven articles of the English Wikipedia (revision numbers at the end of the references of
  `solution/solution.md`)

Physics Commons issues (texts read, the proofs to which they link were not opened): #2525, #6067
(https://github.com/OpenRSI-Foundation/physics-commons/issues/2525, …/6067), and, for comparison with neighbouring results, nos. 4971, 4972, 4976, 4979, 14281,
16139 and 16354. None of these issues is on PC-9143; our searches for competing results are described in the header of this file.

Works that are only named in the text were not opened; each is credited there through the opened source that quotes it. Of these works
the proof uses only the textbook facts and the unique continuation theorem; §1.3 of `solution/solution.md` names for each of these facts an
opened source in which its statement was checked.

## Limitations
* §§4, 8 and Appendix B quote Theorems 1, 2 of arXiv:1004.3361 with the construction behind them (that paper writes out its assumptions and its proofs for X =
  ℝⁿ and states in §2.1 that its results apply to manifolds with several Euclidean ends; Appendix B goes through the places where the difference matters, with
  references to arXiv:0706.3242 and arXiv:math/0506307 and with proofs for the escape function, the multiplicities and the damping away from the trapped set;
  the steps near the trapped set are quoted, with the corrections and the additional arguments of Appendix B, (a), (c) and (d)). Appendix D does without these
  theorems. From arXiv:1004.3361 it takes the class of operators, the normal form of an operator of real principal type, the local theory of Fourier integral
  operators and Beals' lemma, and from Appendix B part (b) and, for the second part of Theorem 1, one paragraph of part (d). Both proofs quote: for hyperbolic
  ends Theorem 4.3 of arXiv:1012.4391; standard semiclassical calculus and propagation of singularities; essential self-adjointness of Schrödinger operators on
  complete surfaces (arXiv:math/0007019); unique continuation for elliptic operators of order two; and textbook facts on hyperbolic sets, on ergodic theory and
  pressure and on zero-dimensional sets, and the theorems of Sard and of Jordan–Schoenflies (the list is in §1.3; the textbooks were not opened, the statements
  were checked in lecture notes, papers and encyclopedia articles named there; a few standard facts of analysis, such as Jensen's formula, are only named where
  they are used).
* The proof was written by an AI agent; the readings during the run were made by referee agents of the same model, each with a fresh context.
* The gain ε₀ is not optimized. An admissible value in terms of the pressure, the maximal expansion rate and the maximal return time is given at the end of §7
  of `solution/solution.md`; it is very small (4·10⁻⁴ in a model example) and smaller than the gain of arXiv:2301.11077 (see Appendix C).
* The constant C and the range h < h₀ are not effective.
* Ends: proved for the first two lines of the table, conditional for the third. If neither of the first two lines applies, (A2) is an assumption for every
  asymptotically conic end that is not of type (C) and for asymptotically hyperbolic ends that are not even; it is not verified here in any example, and for
  conic ends it cannot simply be dropped: (A1) together with an identification of the resonances with eigenvalues of Fredholm operators for each fixed h does not suffice (Proposition 8). Cusps and boundaries are not treated, nor are surfaces that combine an end of the general kind of §2.1 of
  arXiv:1004.3361 with an end of another kind, unless (A1) and (A2) hold.
* Dimension two only. The threshold |𝒫_E(1)|/2 cannot be raised in this generality (hyperbolic cylinder, §7).

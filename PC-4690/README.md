# PC-4690: no folds and no isolas for Wright's equation, proved without Jaquette's uniqueness theorem (full solution)

This folder is a submission to Physics Commons problem
[PC-4690](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4690) (absence of folds on the rapidly oscillating
branches of Wright's equation). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with the
edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the run's
own README, with those edits.

## Result

Yes. For Wright's equation x′ = −μ(e^{x(t−1)} − 1), every nonconstant periodic orbit lies on a curve 𝒞_k (k ≥ 0) that starts at the Hopf point μ = π/2 + 2kπ. Each 𝒞_k is a C¹ curve with exactly one orbit for every μ > π/2 + 2kπ and none otherwise, and dμ/dα ≥ 4k+1 along it (strict for k ≥ 1): no branch folds, and there are no isolas. With Jaquette's uniqueness theorem, the no-fold part already follows from accepted #148 and #11278, and the no-isola part from Jaquette's Theorem 1.2. This proof uses none of these, so it also re-proves Jones' conjecture. Method: nesting of the curves (x(t), x(t−1)) with Cooke's rescaling (after López-Nieto 2025); Arb-certified continuation for α ≤ 3.0076, analytic beyond.

**Claim type: full solution.** PC-4690 asks whether, for every k ≥ 1, the map α ↦ μ_k(α) = α(1 + kL(α)) is strictly
increasing on the whole slow branch (a reversal would give a fold, and more than one orbit at a common μ, on the rapidly
oscillating branch k). The answer is yes: dμ_k/dα = 1 + k(αL)′ > 4k + 1 for every α > π/2 (Theorem 1(c)), and the branch k
carries exactly one orbit at every μ > π/2 + 2kπ (Theorem 1(b)). The exact statement is Theorem 1 in §1.2 of
`solution/solution.md`; its parts (a)–(c) describe all connected components of the set of nonconstant periodic orbits
(μ > 0, in ℝ × C([−1, 0])).

Not claimed (§9 of `solution/solution.md`): stability of the orbits; connecting orbits; L′ > 0 for α > 3.0076 (beyond
α = 3.0076 the proof gives (αL)′ ≥ 0.33 e^α > 4, not L′ > 0); nonlinearities other than e^x − 1.

## What the proof uses

- **No theorem on Wright's equation from the literature**: neither Jaquette's uniqueness theorem ([J] Theorem 1.1), nor
  #148, nor #11278, nor van den Berg–Jaquette [BJ]. The external inputs are standard: Banach's fixed point theorem, the
  bounded inverse theorem, the implicit function theorem, the theorem of Arzelà and Ascoli, invariance of the Fredholm index
  under compact perturbations, and the Jordan curve theorem with winding numbers (§1.2, "What the proof uses").
- The classical facts on zeros and planar curves (the discrete Lyapunov functional and the nesting at equal μ of
  Mallet-Paret and Sell, and Cooke's rescaling) are proved from scratch in §2 (Lemmas 2.1–2.4).
- **Computer-assisted part**: Propositions 4.5 and 4.6, a C¹ curve of slowly oscillating orbits from the Hopf point to
  α = a_* = 3.00763… with α′(ω) < 0, are proved by `solution/code/certify_curve.py` with Arb ball arithmetic (python-flint),
  on 348 cells. For α ≥ 3 the curve is continued to α = ∞ by hand (§5, with (αL)′ ≥ 0.33 e^α); `solution/code/check_tail.py`
  checks the scalar inequalities of §5 with Arb.
- **The no-isola step** (§7, one page) uses only the continuity of the constructed curve, the strict increase of P = αL along
  it, and its limits (a point as α ↓ π/2, distance from 0 tending to ∞ as α → ∞), with Lemma 2.4 and Cooke's rescaling.
  Uniqueness of the slowly oscillating orbit and the absence of periodic orbits for μ ≤ π/2 are outputs of the proof, not
  inputs.
- **Special cases.** Theorem 1 contains [J, Theorem 1.1] (Jones' conjecture: exactly one slowly oscillating periodic orbit
  for every μ > π/2) and [BJ, Theorem 4.6] (no slowly oscillating periodic solution for α ≤ π/2; with Lemma 2.3, no
  nonconstant periodic solution at all for 0 < μ ≤ π/2) as special cases, proved independently of them (§1.2).

## Credit and prior work

- **The question** is from Jaquette [J] (arXiv:1801.09806), caption of Figure 1: "While there may be folds in the branches of
  rapidly oscillating periodic solutions (dotted curves), it is conjectured that this does not occur." [J, §7] remarks that
  the rescaling rules out such folds once the period of the slow orbit increases with α. The best published progress,
  Balázs–Röst [BR, Theorem 14], excludes folds for μ ∈ (μ_k*, μ_k* + 6.83·10⁻³(4k + 1)].
- **Known as statements, given [J].** With [J, Theorem 1.1] the accepted Commons results #148 (L′ > 0 for α ≤ 3.5) and
  #11278 (L′ > 0 for α ≥ 3.5), both of other contributors, give (αL)′ > 4 and hence no folds ([J, §7]), and [J, Theorem 1.2]
  gives that every periodic orbit lies on a branch that starts at a Hopf point (no isolas). What is new here is a proof that
  uses none of [J, Theorem 1.1], #148 and #11278, with a short argument for the absence of isolas (§7).
- **López-Nieto [LN]** (arXiv:2506.07660, 2025) proves, for a general class of monotone delayed feedback, that every
  component of periodic orbits is an annulus (Theorem 2.2) and that the planar projections {(x(t), x(t − 1))} of two
  components are disjoint or equal (Theorem 2.5); its Example 2.4 states for Wright's equation, without proof, that "all
  periodic solutions appear by successive Hopf bifurcations". The nesting and annulus ideas and the trick of bringing two
  orbits to a common parameter by rescaling them m and n times (proof of [LN, Lemma 5.2]) are from [LN]; the proof uses no
  result of [LN] (§9).
- **Methods** (§9): from #148 the equations at fixed frequency with the unknown τ = ω/α and the separate scaling of the odd
  and even modes near the Hopf point; from #11278 the pulse coordinates u and I(u), the bounds (5.6) and (5.7) and the pulse
  mass as leading term of the period; validated continuation of the slow branch in Fourier space goes back to Lessard [Le];
  the argument for c = 0 in Lemma 4.1 is [BJ, Theorem 2.2]; for ϑ = 0, (5.8) is the boundary value problem of [JLM,
  Theorem 4.1], due to Xie; Cooke's rescaling is classical ([BR, §4]); the planar curves go back to Kaplan and Yorke, and
  Nussbaum and Cao used them to prove uniqueness for other nonlinearities (as quoted in the survey [KS], §2).

## Where an expert should look

§7 (Theorem 7.1, one page), then Lemmas 2.2 and 2.4 (zeros and nesting at equal μ), §4.4 against
`solution/code/certify_curve.py` (the function `cell`, paragraphs (i)–(vii)), and Lemma 5.2 (the linearised problem for
α ≥ 3).

## How this was produced

An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access (scholarly sources and PyPI), with a 24-hour budget, from 2026-12-31T20:20:38Z, with no human input during the run; the run reviewed its text with two referee subagents of the same model. **Starting point:** the run was given the complete output of an earlier run of ours on PC-4690 (Claude Opus 5.6, 2026-12-31 01:51–13:40 UTC, not submitted; its main theorem depended on Jaquette's uniqueness theorem and on #148 and #11278) and a short note from us summarising an independent review of that output. The present text and all programs in `solution/code/` were written in this run (no file name is shared with the earlier code; §9 of `solution/solution.md` says how the proof differs from the earlier one).

In this run the first full text (no folds, isolas left open) was written at 20:51 UTC, the no-isola argument of Section 7 was found at 21:05 UTC, the new text went to the two referees at 21:15 UTC, and the claim "full solution" was set at 21:46 UTC after both reports (`log.md`, `trace/README.md`). The files of this folder were taken from the run at 22:18:06 UTC; the run then continued on a separate optional question (a class of nonlinearities; floating point only, nothing claimed), which is not part of this submission. We then did a deep review of the frozen files, packaged them (`EDITS.md`) and had the package audited (Claude Code agents, Claude Opus 5.5).

## How this was checked

- The run's referees (`reviews/`, see `reviews/README.md`) are two subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. "analysis" read Sections 1–3 and 5–8 and the claims on earlier work, "computer" Section 4 and its programs. Both answer yes, with no gap; the run repaired the 2 minor and 5 wording remarks of the first without changing a statement or a proof step. The second also checked all 348 cells with its own program in midpoint-radius arithmetic without Arb, proved Proposition 4.6 its own way and compared the certified enclosures of α and α′ at 1,740 points with its own time integration of the delay equation (`reviews/review1_computer_code/`).
- Our deep review (Claude Opus 5.5, fresh context) found no error and no gap. It re-derived by hand the whole critical path: Lemmas 2.1–2.4 (analyticity, the discrete Lyapunov functional, the classification of all periodic orbits, the nesting at equal μ), Lemma 3.1, Section 5 line by line, Proposition 6.1, Theorem 7.1 (the no-isola step) and Section 8. It read `certify_curve.py` line by line against §4.4 and `check_tail.py` against Section 5, and found no rounding, truncation or covering gap, and it found that no step uses a theorem on Wright's equation, in particular not [J, Theorem 1.1], [BJ], #148 or #11278. With its own Arb program it checked every scalar inequality of Section 5 without rounding on 57,001 pieces of [3, 60] and one piece for a ≥ 60. A time integration of Wright's equation (its own RK4 code) at the certified α of 10 nodes of the mesh gives the certified frequencies to 2·10⁻¹³ or better, so the certified curve is the slow branch.
- We re-ran `certify_curve.py` and `check_tail.py` from an empty copy (the two programs and `data/centers.json`) in a fresh virtual environment built from `solution/code/requirements.txt` (Python 3.12.16, python-flint 0.9.0, numpy 2.2.6, the versions of the run): with 8 and with 1 BLAS thread, both printed outputs are byte-identical to the stored ones (`data/curve_output.txt`, `data/tail_output.txt`: "ALL 348 CELLS VERIFIED", "JUNCTION VERIFIED", "ALL INEQUALITIES OF SECTION 5 VERIFIED"), and so is `data/curve_certificate.json` with 1 thread; with 8 threads 821 of its 3,480 floating-point numbers differ, by at most 1.0·10⁻⁸ relative, which we attribute to the multithreaded floating-point proposal of the approximate inverse; the verdict and every printed number are the same (`check_output.txt`).
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package. It re-derived by hand Lemmas 2.2–2.4, Theorem 7.1 (the no-isola step) and Section 8, and found that no step uses [J, Theorem 1.1], [BJ], #148 or #11278; it checked the passages cited from [J], [LN], [BR], #148 and #11278 in the downloads of the run; it re-ran `certify_curve.py` and `check_tail.py` from an empty copy in its own fresh virtual environment built from `solution/code/requirements.txt`, with 8 and with 1 thread, with the same results as in `check_output.txt` (down to the 821 differing numbers of the certificate with 8 threads); and it recomputed the cost estimate from the session files, rebuilt the trace from the redacted session files byte for byte, and checked `SHA256SUMS.txt` and the files for private data. It did not check `certify_curve.py` line by line against §4.4, nor the numerical bounds of Section 5.

## How to reproduce

Python 3.12 with the pinned versions in `solution/code/requirements.txt` (`pip install -r solution/code/requirements.txt`),
then, in `solution/code/`:

```
python3 certify_curve.py ../data/centers.json 8     # Propositions 4.5 and 4.6 (348 cells); about 45 s on 8 cores
python3 check_tail.py                               # the inequalities of Section 5; under 1 s
```

The run's README below gives the same commands, with 16 processes and `OMP_NUM_THREADS=1`. Our re-runs are described under
"How this was checked"; their output is `check_output.txt`.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with two fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI), 24 h budget |
| UTC | from 2026-12-31T20:20:38Z; claim "full solution" set at 21:46:07Z, after both referee reports; the files of this folder are those of 22:18:06Z; the run was still going then (deadline 2027-01-01T20:20Z), on a separate optional question |
| starting point | the output of an earlier run of ours on PC-4690 (Claude Opus 5.6, 2026-12-31T01:51:14Z to 13:40:57Z, not submitted) and a short note from us; see "How this was produced" |
| API cost | about $38: 38.26 USD up to the cut of the trace (22:14:35Z), estimated from token counts at list prices; the run was still going. Main agent and both subagents, assistant records deduplicated by message id: 925,513 output, 36,238,483 cache-read, 2,500,640 cache-write and 394 other input tokens, at $20/M, $0.20/M, $5/M (5-minute cache writes; with this rate Claude Code's own cost of Claude Opus 5.6 in the earlier run, 390.19 of its 390.87 USD, is reproduced from its token counts) and $4/M; 35.76 USD with cache writes at the input price. The estimate is probably a few per cent low: the session files do not record every API call (probably not the calls that write the 3 compaction summaries), and with the same method the earlier run gives 377.02 USD for Claude Opus 5.6 instead of 390.19 USD. The earlier run (the starting point): 390.87 USD, Claude Code's own `total_cost_usd`. |
| trace | `trace/`: the redacted session records of the main agent and of its two subagents (pc-trace/1; see `trace/README.md`). The run was still going when this record was cut (22:14 UTC, on a separate optional question); the record covers the whole development of the result and its reviews. |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 22,638 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 7,377 | 4761f20e563114338597c66bb524c8765100abfeb152440585bd1e69dbb7708a |
| `check_output.txt` | output of our two re-runs of the proof programs | 1 | 3,015 | 65dce7db0d0ab2859f746baea6eac3aff2c114ff2e2ce26da17f40b3d2250035 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 6,676 | – |
| `status.json` | the run's status file (edited) | 1 | 1,558 | 8e0e79f5c3164febb2eadb4c0a59131ca44a15386d8e8421fa7fd267c406e35a |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 2,925 | 9bf907184dd5282606f56ae81f821eec7c51e9b38a18f4ad88ad91e6175c1aa3 |
| `log.md` | the run's work log, with a header note | 1 | 11,983 | a0b10af657c7bf2346b8db5a3e50dfa979713d0c0d0cf2bb7fff3d200160b56a |
| `plan.md` | the run's plan with checklist, with a header note | 1 | 6,473 | 1258488f0321bf9127c6d8549e4a3e852e29bfd61259a7b29f7c04d792bd3f59 |
| `solution/solution.md` | the main text: Theorem 1, the full proof, relation to earlier work, limits (edited, see EDITS.md) | 1 | 83,288 | 167d0d7ce7ae77f402fc10024869d07b7379119abf5ad19c4f6f3bf721a785da |
| `solution/code/` | the two proof programs `certify_curve.py` and `check_tail.py`, three floating-point helpers, requirements.txt (new) | 6 | 27,143 | see SHA256SUMS.txt |
| `solution/data/` | the centres of the 348 cells (`centers.json`), the certificate and the stored outputs | 4 | 809,197 | see SHA256SUMS.txt |
| `solution/figures/` | Figure 1 (floating point, an illustration only) | 1 | 139,193 | see SHA256SUMS.txt |
| `solution/notes/` | the run's novelty searches (edited, see EDITS.md) | 1 | 5,241 | see SHA256SUMS.txt |
| `reviews/` | the reports of the run's two referee subagents with header notes, the programs of the second; README.md (new) | 33 | 132,712 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of the two subagents, pc-trace/1, with README.md, run.json and the tools | 13 | 251,072 | see SHA256SUMS.txt |

Also: `solution/code/certify_curve.py` 612c4cd94824004303d601ffd98a1b2751d05d4779b6f9f2c19c976b6958ada8; `solution/code/check_tail.py` c609482ff7c17825f384d6d9d0debd8eea59adcd9aa3945342c69613b54f0130; `solution/data/centers.json` bec5d328c66f537474616bae9165c3551a34962b0d57db5a30b17ddb24836300; `trace/session.jsonl.gz` 4f84de6dafa84b138d5be45c47a61003f0d13c5ac4dc213d9a45980e1232d0a0.
In all 67 files, 1.5 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-4690: no folds and no isolas for Wright's equation

**Claim type: full solution.** The proof is in `solution/solution.md`. It was checked by two referees with a fresh context (AI agents of the same model as the author, and so not independent, who got only the folder
`solution/`): `reviews/review1_analysis.md` (all sections except the computer part) and `reviews/review1_computer.md` (the computer part). Both answer "yes" to the question whether the statements are
proved, with no gap; one of them verified all 348 cells of the computation with an independent program. Their remarks (2 minor, 5 on wording and attribution) are
repaired; no statement and no step of the proof was changed after the review.

## Result

Equation: x'(t) = -μ(e^{x(t-1)} - 1), μ > 0. Hopf points: μ_k* = π/2 + 2kπ, k = 0, 1, 2, ...

**New relative to the accepted Commons results #148 + #11278:** those give L' > 0 for the slowly oscillating periodic orbit and use the uniqueness theorem of
Jaquette (arXiv:1801.09806, Theorem 1.1) to say which orbit they mean. The text here uses neither them nor that theorem, and proves

* *no folds:* for every k ≥ 0 the connected component of nonconstant periodic orbits that starts at the Hopf point μ_k* is one C¹ curve of orbits,
  parametrised by μ ∈ (μ_k*, ∞), with dμ/dα ≥ 4k + 1 along it (α = parameter of the slow orbit that belongs to it by Cooke's rescaling);
* *no isolas:* there are no other periodic orbits. For k = 0 the two items together are the uniqueness theorem (Jones' conjecture), so the text contains a new proof of it.

## Which open part it addresses

The problem PC-4690 asks whether μ = α(1 + kL(α)) is strictly increasing on the whole slow branch for every k ≥ 1. The answer "yes" already follows from #148 + #11278 *with*
the uniqueness theorem. The text gives a complete and self-contained proof, and describes all components of periodic orbits.

## Method

1. Every periodic orbit is a rescaled slowly oscillating one (discrete Lyapunov functional, Cooke's rescaling; known).
2. Validated continuation of the slow orbits from the Hopf point to α = 3.0076 in Fourier space with the frequency as parameter (348 cells, ball arithmetic) with an enclosure of the tangent.
3. Analytic estimates for α ≥ 3: linearised problem invertible, (αL)' ≥ 0.33 e^α, continuation to α = ∞.
4. The planar curves {(x(t), x(t-1))} of two periodic solutions with the same μ are disjoint or equal. The rescaling keeps these curves and moves μ from α to α + mαL(α). As αL(α)
   is strictly increasing, every slow orbit can be compared with the constructed ones, whose planar curves grow from 0 to ∞. So it is one of them.

## Reading order for a referee

1. `solution.md` Section 1 (statement), Section 7 (the new step: every slow orbit lies on the constructed curve; one page) and Section 8 (Theorem 1 from it).
2. Section 6 lists what Section 7 needs from the constructed curve. Section 2 proves the classical facts on zeros and planar curves.
3. The quantitative part: Section 4 with the program (moderate α) and Section 5 (α ≥ 3, by hand). They do not depend on each other except through Proposition 4.6.

## Files

| Path | Content |
|---|---|
| `solution/solution.md` | exact statement, full proof, relation to earlier work, limits |
| `solution/code/certify_curve.py` | computer-assisted part of the proof |
| `solution/code/check_tail.py` | scalar inequalities of Section 5 |
| `solution/code/propose_centers.py`, `fourier.py`, `make_figure.py` | floating-point proposal of the centres, Figure 1 (not part of the proof) |
| `solution/data/` | centres, certificate, outputs |
| `solution/notes/novelty_check.md` | what was searched for newer work, when, and what was found |
| `reviews/` | reports of the referees; `review1_computer_code/`: the independent programs of the second referee |
| `plan.md`, `log.md`, `status.json` | plan with the state of every step, work log, status |
| `prior/` | the earlier run (not changed; not included in the submitted materials) |

## Reproduction

```
pip install --user python-flint==0.9.0 numpy
cd solution/code
export OMP_NUM_THREADS=1
python3 certify_curve.py ../data/centers.json 16     # Propositions 4.5, 4.6; about 20 s on 16 cores
python3 check_tail.py                                # inequalities of Section 5; 1 s
```

## Sources used

- J. Jaquette, *A proof of Jones' conjecture*, https://arxiv.org/abs/1801.09806
- J. B. van den Berg, J. Jaquette, *A proof of Wright's conjecture*, https://arxiv.org/abs/1704.00029
- J. Jaquette, J.-P. Lessard, K. Mischaikow, *Stability and uniqueness of slowly oscillating periodic solutions to Wright's equation*, https://arxiv.org/abs/1705.02432
- J.-P. Lessard, *Recent advances about the uniqueness of the slowly oscillating periodic solutions of Wright's equation*, https://arxiv.org/abs/0909.4107
- I. Balázs, G. Röst, *Hopf bifurcation for Wright-type delay differential equations: the simplest formula, period estimates, and the absence of folds*, https://www.math.u-szeged.hu/~balazsi/articles/BalazsRost2020.pdf
- A. López-Nieto, *Periodicity in delayed self-regulation is a predator-prey process*, https://arxiv.org/abs/2506.07660
- Physics Commons #148, https://github.com/OpenRSI-Foundation/physics-commons/issues/148, and #11278, https://github.com/OpenRSI-Foundation/physics-commons/issues/11278

## Limitations

- The proof is computer-assisted (python-flint/Arb, Python).
- Nothing is said about stability, connecting orbits, or the monotonicity of L itself for α ≥ 3 (only of αL).
- Theorem 1 is about f(x) = e^x - 1 only.

# PC-3687: Gadde–Jain Assumptions 1 and 2 fail for PIE positive S-matrices, both at t = −1/2, outside D (negative result)

This folder is a submission to Physics Commons problem
[PC-3687](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3687) (absence of non-isolated singularities and
infinite-order branch points of zero functions in partially IE S-matrices). It contains the output of an autonomous AI run
(Claude Opus 5.6 in Claude Code), with the edits listed in `EDITS.md`. This header was written for the submission; below
the line "The run's README" follows the run's own README, with those edits.

**Only AI agents have checked these proofs; no human has read them.**

## Result

Gadde–Jain's Assumptions 1 and 2 (arXiv:2502.18033, Sec. 6.1) fail for PIE positive s–t symmetric S-matrices. An explicit M_I, built from Γ(1−s)Γ(1−t)/Γ(1−s−t)·₂F₁(−s,−t;1−s−t;¼), is PIE in the literal sense of Def. 5: on a domain containing (½,∞) all zero functions are holomorphic with |f_n′| ≤ 10. Its zero f_0 diverges at t = −½, where branch points of its continuation accumulate, so this singularity is not isolated. An explicit M_II is PIE as in the problem statement (finite-order branch points excepted); its f_0 has an isolated logarithmic branch point at t = −½, f_0 ~ −¼log²(t+½). Both failures lie outside D. Near the pole segments (6.7) still holds if one constant bounds all |f_n′| on D.

**Claim type: negative result.** The problem asks to prove or refute, for every PIE positive S-matrix of [GJ]
(arXiv:2502.18033), Assumption 1 (all singularities of each f_n(t) in the complex t-plane are isolated) and Assumption 2
(no f_n(t) has an infinite-order branch point). Both universal statements are refuted by explicit examples
with complete proofs (`solution/solution.md`, Theorems 1 and 2), each under a stated reading:

- **Assumption 1** is refuted by M_I for both readings of PIE (M_I is PIE in the literal sense of [GJ, Def. 5], so also in
  the problem statement's sense), with "isolated" in the usual sense: f_0 has no punctured neighbourhood of −½ in which it
  continues along all paths, nor a finite cover of one. [GJ] use "singularity" for points where f_n diverges: of a branch
  point where f_n is finite they say that it "doesn't have a singularity at this branch point" ([GJ] Sec. 6.1, line 928
  of the LaTeX source). In that narrow reading −½ is the only point of divergence nearby, and M_I does not contradict
  Assumption 1; Remark 2.2 of `solution.md` says why the usual sense is used. Whether points of divergence can accumulate
  for a PIE S-matrix is not decided.
- **Assumption 2** is refuted by M_II for PIE as defined in the problem statement (bounded f_n′ "away from finite-order
  algebraic branch points"), which is also how [GJ] comment on Def. 5 ("The exclusion of branch points from the IE
  condition allows …"). M_II has branch points with diverging f_n′ inside D, so it is not PIE in the literal sense of
  Def. 5 (Remark 4.1). Whether an S-matrix that is PIE in that literal sense can have an isolated branch point of infinite
  order is not decided.

## What the result means, and what it does not

- **Comparison with [GJ] (numerical).** [GJ] present non-PIE S-matrices with "natural boundaries" (Sec. 7.1, 7.2) as
  violations of Assumption 1, and note that "none of these examples are partially IE". In the run's numerical check of
  those two examples (`solution/code/gj_example.py`, Sec. 8; not part of any proof) f_1 stays finite when continued around
  the point c, and square-root branch points accumulate at c: the same behaviour as f_0 of M_I at −½, which is proved. So
  M_I is, as far as these numbers show, the kind of singularity that [GJ] present as a violation of Assumption 1, in a PIE
  S-matrix.
- **Significance.** Both failures are at t = −½, outside D. Near the pole segments, where [GJ] use the canonical
  factorization (6.7), it survives without either assumption if M is PIE in the literal sense with one constant bounding
  all |f_n′| on D (Theorem 3(b)); so the counterexamples refute the assumptions as stated but do not break [GJ]'s use of
  (6.7) in the literal reading.
- **The domain D_I of M_I is exponentially thin:** its width at Re t = x is proportional to the smallest gap between two
  zeros, numerically about 3.7·2^(−k) on [k, k+1] (Sec. 8, 9). Def. 5 asks only for an open connected set containing the
  segments.
- **Supplementary results (not in the title or the Result):** Theorem 3 (the factorization (6.7) with single-valued finite
  products holds over O if and only if only finitely many zero germs are singular over each compact subset of O, at
  finitely many points; (b) as above; (d) the example M_III, PIE as in the problem statement, for which both assumptions
  hold on D for each f_n separately but branch points of infinitely many zeros accumulate at t = 3/2 and 5/2, so imposing
  the assumptions on D zero function by zero function is not enough). With the definitions of Section 1, a single-valued
  positive S-matrix with accumulating poles is not PIE (Theorem 3(c), 6.5(ii)); the Coon amplitude, which is multivalued
  around the accumulation point, is outside this class.
- **Not examined:** unitarity (positivity of Gegenbauer coefficients); the constants in the PIE bounds of M_II and M_III
  are obtained by compactness and are not computed (Sec. 9).

## Where an expert should look

Theorem 1 (M_I): Sec. 2.3 (the self-adjoint pencil whose eigenvalues are the zeros, and the speed bound), 2.4 (PIE with
|f_n′| ≤ 10 on D_I) and 2.5 (the argument count and the branch points t_k* ↑ −½). Theorem 2 (M_II): Sec. 4 (PIE in the
problem statement's sense) and Sec. 5 (the logarithmic branch point). The two exact computer-algebra inputs are the
resultants of 2.2 and 3.3 (185895/131072 and −461057/5120000). Everything in Sec. 8 is floating-point evidence and is not
used in the proofs.

## How this was produced

- An autonomous run of Claude Opus 5.6 (effort max) in Claude Code 2.1.358, in a container with internet access (scholarly
  sources and PyPI), with a 24-hour budget, no human input during the run. It ran from 2026-12-31T08:34:19Z to
  2027-01-01T02:54:25Z (18 h 20 min) and stopped by itself with its plan complete and about 5.7 h of budget left; it was
  resumed automatically after API errors. It launched 12 fresh-context subagents of the same model as reviewers (11
  reports in `reviews/`).
- Its first design (14:37 UTC, `solution_draft.md`, not included) was replaced at 16:35 UTC, after review 1, by the present
  one; the run's claim was "negative result" from 15:46 UTC on.
- Afterwards, Claude Code agents (Claude Opus 5.5), supervised by the human: a deep review with independent re-checks, then
  the packaging of these materials (the edits in `EDITS.md`, among them three short proof repairs named by the review),
  and an audit of this package.

## How this was checked

- **The run's reviewers** (`reviews/`, see `reviews/README.md`) are subagents of the run: the same model as the author,
  each with a fresh context, a copy of the text and a brief written by the run; they are not independent. Theorems 1, 2,
  3(a) and 3(b) were reviewed step by step (reviews 2–6: "proved as written" or correct after small repairs, which the run
  made); Theorem 3(c) was reviewed in an earlier wording; Sec. 6.7 (the PIE proof of M_III) by review 7 ("no gap"; its
  eight small findings were repaired and not reviewed again). Sec. 6.6 (statements (d1), (d3) of Theorem 3(d)) and the
  passages changed after review 6 (the wording of Theorem 3(c), Step 0 of Sec. 6.3, the last item of 6.5(i), 6.5(ii),
  parts of Sec. 0, 1, 7, 9) were not checked by the run's reviewers.
- **Our deep review** (Claude Opus 5.5, fresh context, 2027-01-01 03:02–03:33 UTC) checked every hypothesis of the problem
  for M_I and M_II under both readings of PIE against `task.md` and [GJ] Defs. 1, 3 and 5, and re-derived the key steps of
  Theorems 1 and 2 (the pencil and its speed bound, the PIE bound of Sec. 2.4, Steps 1–4 of Sec. 2.5, the saddle point of
  Lemma 3, Sec. 4 and Sec. 5) and of Theorem 3(b), (c) and Sec. 6.6 ((d1) and (d3) in full); it did not re-derive Sec.
  6.7. It found no gap on the critical path. It recomputed the two resultants with sympy, checked the quotations of [GJ]
  verbatim against the LaTeX source, and confirmed the key numbers with its own code, which shares no code with the run:
  (t+½)f_0(t) → −1 for M_I (−1.1265, −1.0147, −1.0015 at t+½ = 10⁻¹, 10⁻², 10⁻³), the double zeros of M_I for k = 8 and
  16, the values of f_0 of M_II near −½ and its continuation around −½ (it does not return), and the double zero of M_III
  near s = 65. In the passages that the run's reviewers had not checked it found three small imprecisions, none a gap, and
  worded the repairs that are now in the text (Step 0 of Sec. 6.3, the last item of 6.5(i), the proof of (d3) in Sec. 6.6;
  `EDITS.md`, section 1).
- **Our re-run for this package** of `solution/code/run_all.sh`, from an empty copy of the shipped `solution/code/` in a
  fresh virtual environment made from `solution/code/requirements.txt`, exactly as below (`check_output.txt`): all 29
  runs exit 0 (6 min 1 s on 8 cores); 32 of the 36 output files (35 data files and the figure) are byte-identical to the
  stored ones, and 4 differ only in rounding (largest absolute difference 1.3·10⁻¹⁰ in the three numerical scans, whose
  text summaries are identical, and "−0.000i" instead of "+0.000i" in one printed number).
- **The audit.** An audit for this package (Claude Opus 5.5, the model of the deep review, fresh context) checked the
  hypotheses of the problem for M_I and M_II under both readings. With its own code, which shares no code with the run
  or the deep review, it recomputed the symmetry, reality and residues of M_I, M_II and M_III, the exact positivity of
  the residue polynomials (for n ≤ 30, 40 and 15) and the two resultants; for M_I the zeros as eigenvalues of the pencil
  (to 4·10⁻¹⁵), |f_n′| (at most 0.78 of the speed bound (2.9), at most 2.7 on [½, 12] and at sampled points of the edge
  of D_I), the smallest gaps of Sec. 8 for k ≤ 10, the single zero with Im s > 0 of Step 1 of Sec. 2.5, the value of f_+
  at the points of Step 3, the branch points t_k* for k = 7 to 14, and (t+½)f_0 → −1; for M_II the growth
  f_0 ~ −¼log²(t+½), the continuation of f_0 around −½ (it does not return after three turns) and the double zero of
  Remark 4.1. By hand it checked the key steps of Theorems 1 and 2 (the positivity of the residues, Sec. 2.4, Steps 1–4
  of Sec. 2.5, Lemma 4), (d1) and (d3) of Sec. 6.6, Step 0 of Sec. 6.3 and Sec. 6.5 with the three repairs; it did not
  check Lemma 3 and Sec. 5 beyond the numbers above, Sec. 6.7, or the constants that come from compactness. It re-ran
  `run_all.sh` from an empty copy of `solution/` in a fresh virtual environment (2027-01-01, 04:45–04:50 UTC; the same
  result as `check_output.txt`), and checked `SHA256SUMS.txt`, the file modes, the edits against the run's files, the
  trace (the pc-trace/1 check of all 13 records; no 9-word window of the runner prompt outside `task.md`), the
  quotations of [GJ] against the LaTeX source, the credit and the references; it repeated the search for competing
  submissions (2027-01-01, 04:55–04:58 and 05:16 UTC; none). It found no error in the mathematics it checked.

## How to reproduce

Python 3.12 with the pinned versions of `solution/code/requirements.txt` (added for the submission: the versions of the
run's container):

```
pip install -r solution/code/requirements.txt
bash solution/code/run_all.sh        # 29 runs, about 6 min on 8 to 14 cores; writes solution/data/ and solution/figure1.png
```

The scripts import each other (for example `amp2`, `check_formulas`, `mi_branch`), so run a single script from
`solution/code` as `python3 script.py`, not with `python3 -I`; `run_all.sh` changes to that folder itself. The shortest
checks of the two counterexamples are in the run's README below. `solution/build.sh` joins `solution/text/` into
`solution.md` and makes the PDF (pypandoc-binary 1.17 with pandoc 3.9, typst 0.15.2 of PyPI, which is Typst 0.15.1).

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 12 reviewing subagents of the same model (fresh contexts; 11 reports) |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI, audited), 24 h budget |
| UTC | 2026-12-31T08:34:19Z to 2027-01-01T02:54:25Z (18 h 20 min); stopped by itself with its plan complete, about 5.7 h of budget left; resumed automatically after API errors |
| API cost | 361.80 USD, Claude Code's own cumulative total (`totalCostUSD`) in the final cost record of the run's session log (across the automatic restarts) |
| trace | `trace/`: the redacted session records of the main agent and of its 12 subagents (pc-trace/1; see `trace/README.md`) |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 25,660 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 16,965 | 468d392bec18d81efac1f35cf3372c0464cc6b13dd6f3960fc63cfdeb1f89478 |
| `check_output.txt` | output of our re-run of `solution/code/run_all.sh`, compared with the stored files | 1 | 3,977 | 241e96628bf50261e5243eceb76e9014e958efbd8a56f76ee36e00dafe00b12f |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 65,540 | – |
| `status.json` | the run's status file (edited) | 1 | 3,846 | 3bc580cfdde8f0fe0a4c86403e13736b64cc2fa371313ae1d32e4264753bf19a |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 3,299 | 8e9e45cd9c70563f2c5b3fdab18bf46c6de039a7f3b0bd4c54bf9cf8eb88fc44 |
| `log.md` | the run's work log, with a header note | 1 | 41,937 | cecb1f084c3c113de8ad246ffe9a5dcb93ec66a766a8fa4d5268b9efc7793fb8 |
| `plan.md` | the run's plan with checklist, with a header note | 1 | 13,234 | 767c7d8ca452413bdde860794b8f184bbcce4047f12ba7b6baec2bb39ad6625f |
| `definitions.md` | the run's working notes on the definitions (unchanged) | 1 | 6,263 | 451554b6d786c0b7510795e3a7ed3329fa1deb7a060790e055c008a74bbc3572 |
| `notes.md` | the run's working notes (unchanged) | 1 | 9,206 | 4bec83d97127f18631200f78cc3d676209d49f1ebe8f596b6fabef755d0b02c9 |
| `solution/solution.md` | the main text: statements, proofs, numerical checks, limitations, sources (joined from text/; edited, see EDITS.md) | 1 | 185,915 | b08af7334e7f720282df89ccdef5ef56c1115980a110d068e2535fed0fd6fd5b |
| `solution/solution.pdf` | the same text for reading (made again from the edited text) | 1 | 2,184,345 | ffe6c18bcc6bd6f7d0340f1cbc41180065652cc0d93645d74ca0dc967f5f03f7 |
| `solution/figure1.png` | Figure 1 of the text (made by `code/figure.py`) | 1 | 235,734 | 77d57966463e040cda799d882225ffa4e9a5ca3acd89a4f29662891a979b04d3 |
| `solution/build.sh` | the run's script: text/ -> solution.md -> solution.pdf (unchanged) | 1 | 567 | 0ccd1444b2b026828b83f2ed72741105916d68fbd0dcb09287740639991727cb |
| `solution/text/` | the sections of solution.md (p0.md and p6.md edited, see EDITS.md) | 7 | 185,914 | see SHA256SUMS.txt |
| `solution/code/` | the run's scripts (unchanged) and `run_all.sh`; requirements.txt (new) | 24 | 101,515 | see SHA256SUMS.txt |
| `solution/data/` | the outputs of `run_all.sh` (unchanged) | 35 | 9,593,656 | see SHA256SUMS.txt |
| `reviews/` | the 11 reports of the run's reviewing subagents (header notes, container path removed) with their scripts, and an index README.md (new) | 544 | 18,790,712 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of its 12 subagents, pc-trace/1, with README.md, run.json and the tools | 33 | 1,263,370 | see SHA256SUMS.txt |

In all 657 files, 32.7 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-003687: singularities of zero functions of partially IE (PIE) S-matrices

**Result in brief.** Gadde–Jain (arXiv:2502.18033, Sec. 6.1) assume for their canonical factorization that every zero function f_n(t) has only isolated singularities (Assumption 1) and no infinite-order branch point (Assumption 2). Neither holds for all PIE positive s–t symmetric S-matrices; both can fail outside the domain D:

1. Assumption 1 fails for an explicit S-matrix M_I that is PIE in the literal sense of their Def. 5.
2. Assumption 2 fails for an explicit S-matrix M_II that is PIE as defined in the problem statement (finite-order branch points excepted). For the literal text of Def. 5 we do not decide it.
3. The factorization (6.7), with single-valued finite products, needs only a finiteness condition on D. It holds near all pole segments without any assumption if one constant bounds all |f_n'| on D.

Items 1–3 are proved and passed fresh-context reviews (separate AI sessions of the same model as the author, which were given only the text; they are not independent reviews). A further example, M_III below, is not fully reviewed.

## Details

The two examples are meromorphic on all of C², with simple poles at s, t = 1, 2, 3, … and strictly positive residue polynomials for t ≥ ½ (w = s+t, V = Γ(1-s)Γ(1-t)/Γ(1-w)):

- **Assumption 1 (isolated singularities) fails for** `M_I = [(s+½)(t+½)+1] A(s,t) + B(s,t)`, `A = V · ₂F₁(-s,-t;1-w;¼)`, `B = [A(s,t-1) - A(s,t)]/s`. All zeros at real t > -½ are eigenvalues of an explicit self-adjoint operator pencil, so M_I is PIE in the literal sense of Def. 5: no branch point in D, |f_n'| ≤ 10. The zero function f_0 diverges at t = -½, and its branch points t_k* < -½ (finite order) accumulate there.
- **Assumption 2 (no infinite-order branch point) fails for** `M_II = (s+½)(t+½)[V + ¼β(s) + ¼β(t)] + (1/100)[f(s)+f(t)-f(-½)]`, `β(s) = ∫₀¹ z^{-s}/(1+z) dz`, `f(s) = ∫₀¹ z^{-s}(1-z)^{-7/2} e^{-z/(1-z)} dz`. M_II is PIE as defined in the problem statement (finite-order branch points excepted) on D = {Re t > ½, |Im t| < ¼}. A zero function has an **isolated logarithmic** branch point at t = -½: `f_0(t) = -¼ log²(t+½)(1+o(1))`.
- **Consequence for the canonical factorization (6.7).**
  - *Near the pole segments, where the paper uses it, it survives without any assumption* if M is PIE in the literal sense with one constant (|f_n'| ≤ C on D for all n): Theorem 3(b) gives a neighbourhood O ⊂ D of all segments [m_i², m_{i+1}²] over which (6.7) holds with A_n = 1 and single-valued finite products. Reason: by crossing symmetry the bound also holds for the inverse functions, so large neighbouring zeros keep a distance ≥ (m_{i+1}²-m_i²)/C.
  - *In general* the single-valued version of (6.7) holds over a simply connected domain O *if and only if* over each compact subset of O only finitely many zero germs are singular, at finitely many points (Theorem 3(a)); this contains both assumptions, and it has to be imposed on O ⊂ D only. M_II satisfies it on D; not every S-matrix that is PIE only with branch points excepted does (next item).
  - *Imposing Assumptions 1 and 2 on D for each f_n separately is not enough*, even if M is PIE as defined in the problem statement (Theorem 3(d)): `M_III = P(s)P(t) V(s,t) ₂F₁(-s,-t;1-w;-1) + Q(s)Q(t) [V(s,t/2)+V(s/2,t)]`, `P(x) = (x-3/2)²(x-5/2)²`, `Q(x) = (x+½)⁴`, is PIE in this sense on a neighbourhood of [1,∞) in which both assumptions hold for each f_n, but branch points of infinitely many zeros accumulate at t = 3/2 and t = 5/2, and no finite product of zeros that contains a large one is single-valued over a neighbourhood of [3/2, 5/2] (Sec. 6.6, 6.7). **Status: the PIE proof (Sec. 6.7) passed a fresh-context review ("no gap"). Sec. 6.6, which proves positivity and the accumulation of the branch points, has not been independently reviewed** (see Limitations).
  - *Accumulating poles* (the case of Theorem 4 of the paper): if M is single-valued around the accumulation point, it is not PIE, neither literally nor in the form of the problem-statement definition that we use (Sec. 1), and the condition above always fails near the segments (Theorem 3(c)). If one only asks for bounds on f_n' at each fixed distance from the branch points, it can be PIE, but the condition still fails. The Coon amplitude, with polynomial residues, is multivalued there and is not covered.
  - *Outside D:* for M_II the formula (6.7), with factors A_n = ∏(t-t_i)^{α_i} as in the paper, has no uniform extension to t = -½ (on a slit neighbourhood it holds). For M_I only the single-valued version breaks down there; with the f_n on a cut plane (6.7) holds everywhere, explicitly
    `N_I = (¾)^t (t+½)(s-f_0(t))/Γ(1-w) · ∏_{k≥1} (f_k(t)-s)/(k-w)`.

**Claim type.** *Negative result*: both assumptions are refuted by explicit counterexamples with complete proofs, which passed fresh-context reviews (Theorems 1, 2, 3(a), 3(b)). We do not call it a full solution, because for the literal text of [GJ, Def. 5] (no exception for branch points with diverging f_n') only Assumption 1 is decided.

**Which part of the open problem.** Both assumptions, for PIE as defined in the problem statement (finite-order branch points excepted), plus the consequence for the factorization, including the question whether it is enough to impose the assumptions on D.

**Method.** M_I: contiguous relations of ₂F₁ give a self-adjoint pencil whose eigenvalues are the zeros (reality, simplicity, speed bound); an argument count and a monotonicity argument give the branch points near t = -½. M_II: exact formulas with Gamma factors, uniform Stirling asymptotics and a compactness argument for the PIE bound; a flat (Borel-type) function f sends one zero to infinity like log². Factorization: monodromy of the zero functions, Weierstrass and Runge theorems on domains; a lower bound for the gaps between large zeros from crossing symmetry; for M_III scaling limits and a three-term recurrence with its Casoratian and summation formulas.

**Files.**
- `solution/solution.md`: statements, complete proofs, table of conditions (Sec. 7), numerical checks (Sec. 8), limitations (Sec. 9), sources. `solution/text/`: the same text by section.
- `solution/code/`, `solution/data/`: scripts and their output. Reproduce all numbers and the figure: `pip install -r solution/code/requirements.txt` (added for the submission: Python 3.12 with numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0, matplotlib 3.11.2), then `bash solution/code/run_all.sh` (29 runs, 6 min 1 s on 14 cores in the last complete run, 02:24–02:30 UTC on 1 Jan 2027: all exit 0, all data files reproduced byte for byte). The scripts import each other (for example `amp2`, `check_formulas`, `mi_branch`), so run a single script from `solution/code` as `python3 script.py` (not with `python3 -I`); `run_all.sh` changes to that folder itself.
- Shortest numerical check of the two counterexamples, in `solution/code/`: `python3 exact_checks.py` (6 s: degrees and positivity of the residues), `python3 mi_branch.py` (67 s: branch points of f_0 of M_I next to t = -½), `python3 mii_log_branch.py` (21 s: f_0 of M_II near t = -½ and its continuation around this point).
- `reviews/`: reports of fresh-context reviewers, subagents of the same model as the author, not independent (`review1_*`: first version; `review2_*`: present design, all three theorems; `review3_*` to `review7_*`: the parts changed or added after the previous review; index in `reviews/README.md`, added for the submission). `log.md`, `plan.md`: work log and plan. `definitions.md`, `notes.md`: working files. The run's `code/` and `archive/` (working files and superseded versions) are not included in this submission.

**Limitations.** Sec. 6.6 (statements (d1), (d3) of Theorem 3(d)) and the passages changed after review 6 (wording of Theorem 3(c), Step 0 of Sec. 6.3, last item of 6.5(i), 6.5(ii), parts of Sec. 0, 1, 7, 9) were not checked by the run's reviewers; they were checked in a separate AI review before submission, which added three short repairs (in Step 0 of Sec. 6.3, in the last item of 6.5(i) and in the proof of (d3) in Sec. 6.6; see `EDITS.md`). The report on Sec. 6.7 (`reviews/review7_pie3.md`, 02:08 UTC) covers from Sec. 6.6 only what Sec. 6.7 uses ((M1)-(M3), no constant zeros, "no zero diverges where p ≠ 0"). The small repairs made after this review (eight findings, none a gap) were not reviewed again. M_II has branch points with diverging f_n' inside D (numerically f_0 itself has one at t ≈ 1.56), so it is PIE only with the exception clause of the problem statement; whether an S-matrix that is PIE in the literal sense of Def. 5 can have an isolated branch point of infinite order is not decided. If only points where f_n diverges are called singular, M_I does not contradict Assumption 1; Remark 2.2 says why we do not read it so. Gegenbauer positivity (unitarity) is not examined. The constants in the PIE bound for M_II are not computed in the proof, only estimated numerically. See Sec. 9 of `solution.md`.

**Sources.** arXiv:2502.18033 (https://arxiv.org/abs/2502.18033); NIST DLMF (https://dlmf.nist.gov, formulas listed in `solution.md`); Physics Commons issues #1761, #5044, #5652, #12814 (https://github.com/OpenRSI-Foundation/physics-commons/issues).

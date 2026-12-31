# PC-91502: no third near-spherical inclusion at high contrast (partial result)

This folder is a submission to Physics Commons problem
[PC-91502](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91502) (three strictly convex inclusions of the same
material with one nonzero far field). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with
the edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the
run's own README, with those edits.

**Only AI agents have checked these proofs; no human has read them.**

## Result

No third near-spherical domain at large contrast, for every λ>0 (also λ<1 with C>0, not in #16155), if one radius is non-resonant. Let d=2,3, λ>0, S>1. There is a finite set E(S) of pairs (λ,r) such that, for every compact set K of radii non-resonant for λ with (λ,r)∉E(S) and all large q, no three different domains share a far field if, after scaling by k√q, one is C^{2,α}-close to a sphere with radius in K and two are close to spheres with radii in [1/S,S] (any centres). For S≤51 (interval arithmetic) E(S) only contains pairs where a linear injectivity condition fails. A Wu–Yang far field has exactly its two near-spherical realizations (generic λ if d=3, λ>1). The full question stays open.

**Claim type: partial result.** The question of PC-91502 ([WY, Section 7]: "Can three distinct domains in this class give the
same g?") stays open. What is proved is non-existence in a regime: all three domains close to spheres (for λ = 1, one of
them), one radius in a fixed compact set of non-resonant radii, rescaled radii k√q·s in [1/S, S], q large, with thresholds
that are not explicit and a finite exceptional set E(S) of pairs (λ, radius). [WY] is Wu–Yang, arXiv:2612.38270v2.

The exact statements are Theorems A–D in section 0.2 of `solution/solution.md`; the status of each part is the table in
section 0.3, and section 9 lists what is not settled. The headline results are Theorem A(a)–(c), Theorem B and Theorem C;
the text also proves Theorem D, Proposition 6.1 and Proposition 7.7 (read, but not re-derived, by our deep review).

## What the proofs use

- **No computer in the main theorem.** Theorem A(a) without its last sentence, A(c), B and C are proved by hand
  (shortest path: sections 1, 2, 3, 5.1, 5.2, 7.1 and 7.2).
- **Proposition 5.1 is the only computer-assisted step**: interval arithmetic (Arb, `code/cert_triples.py`) for all matched
  triples of balls with largest radius below the 16th zero of J₁ resp. j₁ (51.04 for d = 2, 51.82 for d = 3). It is used
  only for the last sentence of Theorem A(a) (the bound 51) and for Theorem A(b) with λ ∈ Λ₃ (Λ₃ ⊂ (0, 0.4435) for d = 2,
  ⊂ (0, 0.5618) for d = 3).
- **Theorem B depends on [WY, Theorem 4.6]** and on two facts from its proof (section 7.3). The run read [WY] Sections 2–4
  and re-derived the formulas that it uses; this is not an independent verification of [WY]. [WY] Section 5 was not checked.
  Theorems A, C, D and Propositions 5.1, 6.1, 7.7 do not use [WY].

## Another submission on PC-91502

#16155 (another contributor) was posted on 2026-12-31 at 14:26 UTC, after the run that produced this submission had been stopped (14:22:52 UTC), and was accepted with the status AI-checked at 14:46 UTC. In the run's trace (`trace/`), a first version of Theorem B is written at 03:53 UTC (seq 174) and passes a referee subagent at 04:36 UTC (seq 247); the first complete text with Theorems A–C goes to referees at 05:38 UTC (seq 516), and the referee of Theorems A–C reports at 06:25 UTC (seq 709); the final form of Theorem A(a) (every λ > 0, finite exceptional set) passes its referee at 09:32 UTC (seq 1270); the final text, version 7.3, is proofread until 13:01 UTC (seq 1539). The run, its sources and its trace contain no reference to #16155, and #16155 does not refer to this work. According to its issue text and materials, #16155 proves, for large q and domains near balls after scaling: for λ = 1, at most two realizations near balls with radii in a compact set of radii that satisfy [WY, (2.6)], in Hausdorff distance; for λ ≠ 1 the same in radial C^{1,α} distance if all radii pass a local test and λ > 1 or all have C ≤ 0; no third realization near a ball for pairs near a regular matched pair of a sufficiently large array of [WY, §5.1]; and finite-frequency bounds (a diameter bound for λ = 1, an index condition for nested triples), which are not claimed here. The overlap is Theorem B for the Wu–Yang pairs of large arrays and Theorem A in the cases that #16155 treats (λ = 1, and λ > 1 or C ≤ 0), with weaker closeness in #16155 than the C^{2,α} closeness used here. This submission also covers every λ > 0, including λ < 1 with C > 0 (three concentric balls with common static fields: Theorem 4.1, interval arithmetic up to radius 51); it needs only one non-resonant radius; its exceptional set is finite; and for λ = 1 it allows competitors that are not near-spherical (class 𝒦(S, η₀)). Section 0.6 of `solution/solution.md` (added for the submission) gives the comparison.

## Where an expert should start

`solution/short_proof_lambda1.md` (about three pages, no computer: the case λ = 1 of Theorems A(c) and B(b)); then section 0
of `solution/solution.md` and sections 1–3, 5.1–5.2, 7.1–7.2 (the computer-free proof of Theorem A(a) without its last
sentence). Steps that our deep review read without redoing the details: the error bookkeeping (3.2)–(3.3) of Lemma 3.1 and
the constants in (3.6), Lemmas 4.2–4.3, Steps 3–7 of the proof of Proposition 7.7.

## How this was checked

- **The run's referees** (`reviews/`, see `reviews/README.md`) are 15 subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. 14 wrote reports (PASS or PASS WITH FIXES; the run applied the fixes); the first was stopped by the infrastructure error before it wrote one. The run also re-ran the whole certificate (07:22–07:39 UTC, output identical) and its quick checks in a clean copy.
- **Our deep review** (Claude Opus 5.5, fresh context) found no mathematical error on the critical path. It re-derived by hand sections 1–3 (Theorem C in every case, Lemmas 3.2–3.5; of Lemma 3.1 the structure and the normalisation), 5.1–5.2 (Lemmas 5.2 and 5.3 with their constants), 7.1–7.2 with the proof of Theorem A(a), Theorem A(c) with Lemma 7.3, and Theorem B given [WY] (sections 7.3–7.5); it read Theorem 4.1, Proposition 7.7, Theorem D and Propositions 6.1 and 8.1 for their logic. It read the certificate program against section 5.3 and found no rounding, truncation or covering gap, re-ran it from a clean copy (output identical up to the timing fields), and evaluated the certified quantities at 7 matched triples with its own mpmath code (floating point, no code of the run): all agree.
- **Our re-run for this package:** we re-ran the 16 checks of the run's README and §10 and the full certificate (8 processes) from an empty copy of `code/` and `data/` in a fresh virtual environment built from `code/requirements.txt` (Python 3.12.16, the run's package versions): all 16 outputs equal the stored ones byte for byte, and the certificate output equals `data/cert_final/` line by line apart from the run-time fields (`check_output.txt`).
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package.

## How to reproduce

Python 3.12 with the pinned versions in `code/requirements.txt` (`pip install -r code/requirements.txt`). The commands are
those of the section "Reproduction" of the run's README below (and section 10 of `solution/solution.md`), run from this
folder. `check_output.txt` is the output of our re-run from an empty copy of `code/` and `data/` in a fresh virtual
environment: all 16 outputs of the checks (the quick commands of the run's README and the other quick checks of §10) are identical to the stored ones in `data/checks/`, and the full certificate of Proposition 5.1 (8 processes, 11 minutes on a shared node) reproduces `data/cert_final/` line by line apart from the run-time fields; its summary is unchanged.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI), 48 h budget |
| UTC | 2026-12-31T01:51:38Z to 14:22:52Z (12.5 h); last event of the session 13:04:59Z; one resume after an infrastructure error (04:05Z) |
| API cost | 254.47 USD, Claude Code's own cumulative total (`total_cost_usd`) in the last result record of the run |
| trace | `trace/`: the redacted session records of the main agent and of its 15 subagents (pc-trace/1; see `trace/README.md`) |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 23,394 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 12,654 | 87788796445cbd37bd6a51abbb2f454b4266ec7c28fe12b769a4060d756b8378
| `check_output.txt` | output of our re-run of the checks and of the certificate | 1 | 5,748 | 6f86fdc56e1e3395b77d9d4daa538b9716e71503287c3aad2e6612723de304a5 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 23,639 | – |
| `status.json` | the run's status file (edited) | 1 | 3,564 | c8ed57fd204160efcc15cad6ad99d55fdf06dc9fa23bbe930810df70eaa8ce46
| `log.md` | the run's work log, with a header note | 1 | 50,077 | e4f33fca324b60de3e2816bf149d49b7b37594a902f50b31c3dcdb101a40010d |
| `plan.md` | the run's plan with failed routes, with a header note | 1 | 24,956 | 7cf02d6831883ce1a34e0e6ec25204107b2f7aa7c07ba37afb38d1a508de64de |
| `solution/solution.md` | the main text: statements and proofs (edited, see EDITS.md) | 1 | 167,989 | a3e81d3cb9b1342547c0a906155dba09fe170822bf0db6fc1a64cf977d371526
| `solution/short_proof_lambda1.md` | short self-contained proof for λ = 1 (unchanged) | 1 | 18,695 | 4a871e8c227919f4f576c7d510c7681e47d14b6dcf18a7f40b57a8db4b3daf7f |
| `solution/notes/` | working notes, superseded by solution.md (unchanged) | 4 | 71,615 | see SHA256SUMS.txt |
| `code/` | all programs of the run (unchanged except one path in a utility), INDEX.md, requirements.txt (new) | 49 | 112,963 | see SHA256SUMS.txt |
| `data/` | stored outputs: certificate (cert_final/), checks (checks/), lists of triples and pairs (unchanged) | 116 | 1,143,497 | see SHA256SUMS.txt |
| `reviews/` | reports of the run's referee subagents and the frozen versions they read; README.md (new) | 35 | 1,846,124 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of the 15 subagents, pc-trace/1 | 39 | 1,235,525 | see SHA256SUMS.txt |

Some files in the folders: `code/cert_triples.py` f32cdeee90ffa8389a2f96a0f9ce47ad3501d26cf810a0cabb01f55ec057edd2; `data/cert_final/code_md5.txt` eea57be26fd23b8e83f4c1e1b122740945528a64308071491d7bd02183042aca; `trace/session.jsonl.gz` 635f6207a718ec67cb17cce5c365573e831c9d5702f14564387b2547d16b826e.
In all 252 files, 4.7 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-091502 — three strictly convex inclusions with one nonzero far field

**Claim type: partial result** (a proved obstruction for the Wu–Yang mechanism, partly computer-assisted). It is not a solution of the full problem: the question of PC-091502 stays open.

## Result in a few lines
Wu and Yang (arXiv:2612.38270) construct *two* different strictly convex homogeneous inclusions with the same nonzero far field for one plane wave. Their domains are small perturbations of two concentric balls, and the contrast q is large. We prove, for d = 2 and d = 3 and for every λ > 0, that small perturbations of balls, one of which has a radius in a fixed compact set of non-resonant radii, do not give a third domain when q is large. For a given range of radii only finitely many pairs (λ, non-resonant radius) have to be excluded. How small and how large depends on λ and on the compact set in which the rescaled radii k√q·s vary; so the inclusions have the size of the interior wavelength, as in the construction of Wu and Yang.

* **Theorem A.** For every S > 1 there is a finite set E(S) of pairs (λ, r), λ ≠ 1, r ∈ [1/S, S], such that the following holds for every λ > 0 and every compact set K ⊂ [1/S, S] of non-resonant radii r with (λ, r) ∉ E(S): if q is large enough (depending on λ, K, S), three different domains that are close to spheres (after scaling by k√q), one with radius in K and two with radii in [1/S, S], never share a far field. ("Resonant" radii are the discrete set of radii at which the limit problem q = ∞ has a non-trivial decaying solution or no monopole response.) E(S) consists of the pairs for which (i) a sphere with the same static fields as B_r violates a linear injectivity condition, or (ii) B_r is one of three concentric balls with common static fields. This is proved without a computer. With interval arithmetic we show in addition that in (ii) only triples with a radius above 51 are needed; so for S ≤ 51 condition (ii) can be omitted. If all three radii are "regular", pairs of type (i) need not be excluded. For λ = 1 it is enough that *one* of the three domains is close to a sphere of non-resonant radius; each of the other two may be near-spherical as above or any domain of bounded geometry for which 1 is not close to the Dirichlet spectrum.
* **Resonant radii (Proposition 7.7).** If the far field is symmetric about the incident direction, as for the pairs of Wu and Yang, and λ lies outside a finite set (depending on S), then for large q three different near-spherical domains with this far field can only exist near one and the same resonant sphere. So for these λ a resonance does not supply a third domain with a different radius. (The finite set contains λ = 1 if S ≥ 7.0156 for d = 2, S ≥ 7.7253 for d = 3.)
* **Theorem B.** For large q the two known domains of Wu and Yang are the only *near-spherical* domains (rescaled radius in a fixed range) with the far field of their pair (for d = 3, λ > 1 under a condition (H) that holds for all λ outside a countable set). For λ = 1 they are the only ones in the class of domains of bounded geometry just described. For λ ≠ 1 a third domain that is not near-spherical is not excluded.
* **Theorem C.** At most three concentric balls share the static exterior fields; three occur only for λ < 1 outside the regime of Wu and Yang.
* **Theorem D (missing ingredient).** Three domains give six real boundary equations for five unknown real functions. At three concentric balls with non-resonant radii and common static fields the linearized problem has a range of infinite codimension; for axisymmetric shapes exactly one real number is missing for every angular order, up to finitely many numbers. Finitely many parameters (q, k, λ, translations, mean radii) cannot repair this.
* **Bounded q (Proposition 6.1).** If (q, λ) stays in a compact set without (1, 1) and the rescaled radii stay in a compact subset of (0, ∞), near-spherical domains with a common far field are close to one and the same ball, and at regular parameters even two of them are equal.

The exact statements with all hypotheses are in `solution/solution.md`, Section 0.

Another submission on the Physics Commons, #16155 (posted on 2026-12-31 at 14:26 UTC, after this work was finished), independently proves overlapping results: at most two near-ball realizations for λ = 1, and for λ ≠ 1 when λ > 1 or C ≤ 0, and no third near-ball realization for large Wu–Yang reference pairs, with weaker closeness (Hausdorff, C^{1,α}) than the C^{2,α} used here, and finite-frequency bounds that are not claimed here. Comparison: `solution/solution.md`, Section 0.6 (added for the submission).

## Which open part it addresses
The second question in [WY, Section 7], "Can three distinct domains in this class give the same g?" (this is the question of PC-091502), for the parameter region in which pairs are known: large q, near-spherical domains.

## Method
1. Rescale and let q → ∞. The far field determines two real "canonical fields" of the domain; near a sphere of non-resonant radius they converge to explicit static fields with two parameters (A, C).
2. Count the concentric balls that share (A, C): one explicit scalar equation with at most three relevant roots (Theorem C). There are only finitely many triples of such balls with bounded radii, all with λ < 1 (Lemma 5.3).
3. Two different domains near the same sphere have different far fields if the injectivity condition holds there (integral identity and compactness). For bounded radii the condition fails only for finitely many pairs (λ, radius) (Lemma 3.5). The sphere may be resonant, if the common far field is also the far field of a domain near a ball of non-resonant radius.
4. Near three different concentric balls with common static fields use only the two outer domains. The common field is analytic slightly inside the second domain. The recursion in the angular order then forces the field to be as small as the forcing by the plane wave, and the equations of order 2 contradict each other (Theorem 4.1).
5. Interval arithmetic (Arb) verifies the hypotheses of step 4 for *all* matched triples of balls with radii below the 16th zero of J₁ or j₁, for all angular orders at once (Proposition 5.1).

## Files
* `solution/short_proof_lambda1.md` — quick start: a self-contained proof of about three pages, without a computer, for λ = 1. It shows the whole mechanism in the simplest case: for large q the far field of a Wu–Yang pair has no third realization among the domains of bounded geometry for which 1 is not close to the Dirichlet spectrum. It is a special case of Theorems A(c) and B(b).
* `solution/solution.md` — statements, full proofs, reproduction table, references. Where to start: Section 0 (statements, status table, idea of the proof); then Sections 1, 2, 3, 5.1, 5.2, 7.1 and 7.2, which contain the complete computer-free proof of Theorem A(a) without its last sentence.
* `code/` — all programs. `code/cert_triples.py` is the only one used in the proof of a theorem (the last sentence of Theorem A(a), and Theorem A(b) for those λ for which three concentric balls with common static fields exist). `code/cert_existence.py` proves that such λ exist, and `code/cert_admissible.py` proves that 22 concrete pairs of radii are admissible reference pairs of Wu and Yang (both are used in no theorem). The other programs are checks, illustrations and exploration; `code/INDEX.md` says which is which.
* `data/cert_final/` — output of the certificate; `data/checks/` — outputs of the other checks.
* `reviews/` — review reports, written by separate AI agents with a fresh context.
* `solution/notes/` — working notes, superseded by `solution/solution.md`.
* `plan.md`, `log.md`, `status.json` — plan with failed routes, work log, status.

## Reproduction
```
pip install --user numpy scipy sympy mpmath python-flint
python3 code/cert_summary.py data/cert_final/cert16      # summary of the stored certificate
# own run of the certificate (8 processes, about 15 minutes), then its summary
for i in 0 1; do python3 code/cert_triples.py 2 16 $i 2 > my_d2_$i.txt & done
for i in 0 1 2 3 4 5; do python3 code/cert_triples.py 3 16 $i 6 > my_d3_$i.txt & done; wait
python3 code/cert_summary.py my
# existence of matched triples, algebra and constants (up to 30 s each)
python3 code/cert_existence.py; python3 code/cert_admissible.py
python3 code/check_T1.py; python3 code/check_T3.py; python3 code/check_H.py; python3 code/check_resonant_forms.py; python3 code/check_lemma52.py; python3 code/check_lemma53.py; python3 code/check_response.py
python3 code/check_exceptional.py 12 40        # about 30 s
python3 code/check_resonant_radii.py 8 8       # about 30 s
python3 code/list_exceptional_pairs.py 12 40   # about 1 min
```
Details are in `solution/solution.md`, Section 10.

## Sources used
* Chengyu Wu, Jiaqing Yang, *Nonuniqueness in inverse scattering from a single plane wave: II. Homogeneous media*, https://arxiv.org/abs/2612.38270 (version 2) — the construction and the first-order multipliers are used.
* Background, opened and read in part: https://arxiv.org/abs/2612.38266, https://arxiv.org/abs/2612.35174, https://arxiv.org/abs/2612.39303, https://arxiv.org/abs/2612.41111, https://arxiv.org/abs/2612.43882, https://github.com/jma02/schiffers-problem; abstract only: https://arxiv.org/abs/2612.40169 and the pages listed at the end of `solution/solution.md`.
* Physics Commons issue #16155, https://github.com/OpenRSI-Foundation/physics-commons/issues/16155 (for the comparison only; added for the submission).

## Limitations
* For λ ≠ 1 nothing is proved as soon as one of the three domains is not close to a sphere. For λ = 1 nothing is proved if none of them is close to a sphere of non-resonant radius (apart from the case of Proposition 7.7), or if one of the other two is neither near-spherical nor in the class described in Theorem A (bounded geometry, 1 not close to the Dirichlet spectrum).
* For near-spherical triples in which all three radii are close to resonant values, only the case of Proposition 7.7 is settled. Open are three domains near one and the same resonant sphere, far fields without symmetry about the incident direction, and, for each range of radii, the finitely many λ excluded in Proposition 7.7.
* The finitely many pairs (λ, r) in E(S) are open: two domains near one sphere that violates the injectivity condition, and domains near three concentric balls with common static fields and a radius above 51.
* For bounded q the parameters not covered by Proposition 6.1 are open. Uniformity in λ is proved only on compact sets of parameters that stay away from the excluded pairs, from resonant radii and from λ = 1; the limits λ → 1 (λ ≠ 1), λ → 0, λ → ∞ at large q are not covered.
* Near-spherical domains whose rescaled radii k√q·s do not stay in a fixed compact subset of (0, ∞), for example three inclusions of fixed size with q → ∞, are not covered.
* The thresholds (how close, how large q) come from compactness arguments and are not explicit.
* The result near three concentric balls with common static fields (radii up to 51) depends on a computer calculation (interval arithmetic with the library Arb).
* The statement that no other source of a free function exists is a report on our search, not a theorem.
* Theorem B uses the construction of Wu and Yang. We read the proof of their Theorem 4.6 (their Sections 2–4) and re-derived the formulas that we use; we found no gap, but this is not an independent verification. Their Section 5 (admissible reference pairs exist for every λ) was not checked. For λ = 1/4, 1/2, 1, 2, 4 we verified concrete admissible pairs with interval arithmetic.
* Only AI agents have checked these proofs; no human has read them. The reviews in `reviews/` were made by AI subagents with a fresh context.

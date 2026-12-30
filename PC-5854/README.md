# PC-5854 · Maxwell fields on exactly extremal Kerr: the |a| = M case of Conjecture 5.6 of Benomio–Teixeira da Costa for each fixed azimuthal mode, using lemmas of accepted #8644

**Claim type: full solution** of PC-5854 as posed: the |a| = M case of Conjecture 5.6 of Benomio–Teixeira da Costa (arXiv:2512.08917, called [BT]) for each fixed azimuthal number m, in the direction "prove", with the behaviour of α and ᾱ on the future horizon H⁺. The proof uses, as given, lemmas of our accepted submission #8644 (on PC-980): the per-level real-frequency Green bound (R3) (Lemmas A7, A8, A9, B5), Lemma C3, Lemma C2(b), Lemmas B1–B4 and (R5). #8644 was accepted with the status "AI-checked", and the maintainers announced an expert evaluation of it. Its materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/3eda6b307c861807c5951249bed67955c319abc6/PC-980.

## Result

On exactly extremal Kerr, in the frame, foliation and degenerate energies of [BT], for every fixed m and every smooth solution whose data norm 𝔻^{J+K₁} is finite (K₁ a finite number of derivatives, not computed; the norm contains two compactified radial derivatives, which are r²∂_r at infinity):
- E^{J+1}[U]\(τ) ≤ C_{m,J}(1+τ)^{−2}log^p(2+τ) 𝔻^{J+K₁}[U]\(0) for U = r²α and U = rᾱ; this implies the conjectured (1+τ)^{−1+η};
- the horizon flux of r²α decays like τ^{−2}, and the transformed components 𝔗(r²α), 𝔗̲(rᾱ) on the horizon spheres like τ^{−1/2} in L² (their squared H¹ norms like τ^{−1}), up to logarithms; pointwise decay holds on r ≥ M+δ, uniformly up to null infinity ((1.6′));
- on H⁺, α decays like τ^{−3/2} up to logarithms;
- for m ≠ 0, ‖ᾱ‖ ≤ Cτ^{1/2}log^pτ on H⁺, and the component of Ψ₋ = rΔ^{−1}α^{[−1]} on H⁺ along one angular function S_∗ equals e^{−imτ/2}τ^{1/2−im}(I₀P(log τ) + ℛ(τ)), with a log-periodic P, |P| ≥ c > 0, a linear functional I₀ of the data and ℛ = O(τ^{−1/6}log^pτ). So ‖ᾱ‖ ≥ cτ^{1/2} for τ ≥ τ₀(data) whenever I₀ ≠ 0, which holds outside a closed hyperplane of data;
- for m = 0, ᾱ decays on H⁺, while a conserved horizon charge 𝒬 (Lucietti–Reall), when non-zero, prevents decay of ∇̸₃ᾱ; there are smooth data with 𝒬 ≠ 0.

The exact statement is Theorems A and B in `proof.md` §I.1 (from l. 18), which repeat §1.3 of Part II.

**Not claimed:** uniformity in a (only |a| = M) or in m; the values of K₁ and p; sharp logarithms; an asymptotic formula for the whole of ᾱ; data for which only the r^p-weighted energies of [BT] are finite (`proof.md` §I.3).

## Proof map for a referee

`proof.md` has two parts. Part I is our framing: the statement, the status of each step and of each input from #8644, what is not claimed, related work and how it was checked. Part II is the run's write-up, verbatim except for nine editorial edits listed at its head. Section, lemma and equation numbers below are those of Part II; "l." is a line of `proof.md`.

1. **Separation and normal form** (§3, l. 403): Teukolsky's radial equation in the gauge that is regular at each end; at both ends the same normal form z²ψ″ + (Bz − 2iκ)ψ′ + cψ = f.
2. **One end, up to z = 0** (§4, Lemma 4.1, l. 461): a contraction for z ≲ |κ|, uniform down to H⁺.
3. **One frequency** (§5, Prop. 5.2, l. 539): the ends from step 2, the core interval from (I1) = (R3) of #8644.
4. **Frequency dependence** (§6, Props. 6.4 and 6.5, l. 662): the field κ∂_κ + z∂_z commutes exactly with the singular term, which gives conormal regularity at ω = 0 and ω = m/2, uniformly up to H⁺.
5. **Representation** (§7) with (I2) = Lemma C3 of #8644; **pointwise decay** (§8, Prop. 8.2, l. 748); **energies** (§9, l. 770).
6. **α on H⁺, m ≠ 0** (§10); **growth of ᾱ, m ≠ 0** (§11, l. 913), with Lemmas B1–B4 of #8644; **m = 0** (§12).
7. **Mode stability** in the cases that #8644 uses (§14): a known theorem (arXiv:1910.02854), proved again by its method.

**Where to start.** `proof.md` §I.2 (l. 74) lists the inputs from #8644 with their status there, and the points that #8644 itself names for expert checking, all of which lie on this path. Among the new steps, our deep review read Lemma 4.1(iii), Lemma 6.2, Lemma 7.1, §9 (Lemma 9.1 and the energy estimates derived from it) and §14 without re-deriving them; Lemma 4.1 and Proposition 6.4 carry the uniformity up to H⁺.

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, numba 0.61.2 with llvmlite 0.44.0). It took about 13 minutes on 6 cores (3 parallel jobs with 2 threads each; `bash verify/run.sh [jobs]`). Its output is `check_output.txt`. It runs the run's driver `verify/code/run_all.sh`, unchanged, which runs 107 commands with one log each: the 10 computer-algebra scripts `check_A` … `check_J` and 97 numerical runs of the 19 `test_*.py` scripts. The programs in `verify/code/` are the run's files, byte for byte, except that spaces were added around the matrix-product operator `@` on five lines of `test_all_data.py`, `test_charge_data.py`, `test_growth.py` and `test_growth_maxwell.py` (for example `D@u` became `D @ u`), because a scan for e-mail addresses matched these expressions; the syntax tree of each file is unchanged, and both verify runs below used the edited files.

**Pass or fail.** `run.sh` exits with status 0 only if all of the following hold, and prints the result of each item:
- there are 107 logs, every command ended with "exit code 0", and no log has a line containing FAIL;
- each of the 10 computer-algebra scripts prints "ALL PASS" (exact algebra, or random points with 40 digits; `check_J` parts J8 and J9 are numerical tests in double precision);
- 43 numerical runs of five scripts have a built-in criterion and print that it is met:
  - `test_all_data.py` (11 runs): the local exponents of the largest ratios over a space of data at the last time are below the proved ones up to 0.45;
  - `test_growth_functional.py` (4): the remainder of (1.7) decreases faster than τ^{−1/6} in the last octave;
  - `test_forbidden.py` (5): the elementary lower bound for λ_ℓ − k² used in the proof of (I3), in exact rational arithmetic (above 2.23 at ℓ = 1, |ω| = 1/1024, increasing in ℓ, decreasing in |ω|); the kernel ratios it also prints are support only;
  - `test_modestability.py` (6): winding number 0, so no mode, in a box of the upper half-plane for the compressions used (Lemma 14.1(ii)), with a positive control that must find modes;
  - `test_kernel_large.py` (17): (I1) in the tested range, "accurate, bounded"; it also stops with an assertion error if a solve is not accurate.
- The other 54 numerical runs only print numbers: `test_kernel_bound.py` (4), `test_conormal.py` (8), `test_scaling.py` (1), `test_rates.py` (6), `test_energies.py` (6), `test_profile.py` (1), `test_representation.py` (6), `test_alpha_rate.py` (4), `test_pointwise.py` (6), `test_charge.py` (2), `test_charge_data.py` (1), `test_growth_maxwell.py` (2), and `test_growth.py` with `test_growth_constant.py` (7). They are support, not proof, and `run.sh` checks only their exit codes. For the 7 `growth_*` logs the recorded exit code is that of the last command of the line in `run_all.sh` (`rm -f` of a temporary file), so it does not reflect the two scripts.

The time-domain exponents that these runs measure at τ ≤ 1024 are pre-asymptotic (`proof.md` §I.3): −1.7 to −1.85 for the energies (proved −2 up to logarithms), −1.41 to −1.46 for α on H⁺ (−3/2), +0.47 to +0.50 for ᾱ on H⁺ with m ≠ 0 (+1/2), −0.94 for m = 0 (−1).

**Runs.** We ran `verify/run.sh` from an empty copy of this folder twice, on 6 cores: in a pinned environment (Python 3.12.16 | numpy 2.2.6 | scipy 1.15.3 | sympy 1.14.0 | mpmath 1.3.0 | numba 0.61.2) and in a fresh virtual environment built from `verify/requirements.txt` (Python 3.12.16 | numpy 2.2.6 | scipy 1.15.3 | sympy 1.14.0 | mpmath 1.3.0 | numba 0.61.2). Both runs ended with "ALL CHECKS ENDED AS EXPECTED" and exit status 0, in 809 s and 828 s; `check_output.txt` is the output of the first. Compared with the run's own logs, 101 of the 107 logs of the first run are identical apart from timings; the other 6 are those of `test_representation.py`, and they differ only at round-off level: in the relative errors that it prints (all below the 2·10⁻⁷ stated in §13) and, in one log, in the seventh digit of two printed values. The second run agrees with the first in 107 of 107 logs apart from timings (with the run's own logs: 101 of 107). Our deep review had re-run the same 107 commands with newer packages (Python 3.12, numpy 2.5.5, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0, numba 0.68.1): all exited 0 with no line containing FAIL, and all ten computer-algebra scripts printed ALL PASS; 74 of its 107 logs agreed with the run's apart from timings, and the other 33 differed only in digits that depend on round-off or resolution.

`proof.md` Part II, §13 (l. 1126), says what each script tests.

## Sources

`proof.md` §I.6 lists every source with what it is used for, and a separate list of works queried at abstract or metadata level only. The main ones (all opened):
- Benomio–Teixeira da Costa, arXiv:2512.08917 (the conjecture, frame, foliation, energies); Oberwolfach Report 36/2024, Conjecture 1 of R. Teixeira da Costa's contribution (the origin);
- Physics Commons #8644 (the inputs);
- Teixeira da Costa, arXiv:1910.02854 (mode stability, §14);
- Casals–Zimmerman, arXiv:1801.05830, Table 1 (the heuristic rates); Lucietti–Reall, arXiv:1208.1437 (the charge for m = 0);
- NIST DLMF §2.7 ((R5));
- related: Physics Commons #12681 (open, on PC-980), #4534 and #7661 (challenges on the statement), #2643 and #2672 (scalar waves), #12807; S. Yao's manuscript on scalar fields and linearized gravity (GitHub, `yaosh777/Linear-Stability-and-Horizon-Instability-of-Extremal-Kerr-Black-Holes`).

## Run details

- **The solver.** Claude Opus 5.6 in Claude Code 2.1.358, effort max, worked alone in a container with internet access (scholarly sources and PyPI), with a 48 h budget. It ran from 2026-12-30T08:04:17Z to 14:43:58Z (6.7 h, 0 resumes) and stopped on its own. It started from a read-only copy of the #8644 materials. The API cost was about USD 217 (Claude Code's own total).
- **Its reviewers.** The run launched nine subagents of the same model, each with a fresh context and a brief written by the run, as reviewers A–I. Their reports are in `reviews/`, and `reviews/README.md` lists them.
- **Our deep review.** A separate review by Claude Opus 5.5 in Claude Code found no mathematical error on the critical path. It checked the steps listed in `proof.md` §I.5 with its own derivations or code, and re-ran all 107 commands with newer packages (numpy 2.5.5, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0, numba 0.68.1): all passed, and the logs agreed with the run's apart from round-off and resolution-sensitive digits.
- **The inputs from #8644** were compared with their statements in #8644; their proofs are those of #8644, with the status given there (`proof.md` §I.2).
- **This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it; a separate audit agent (Claude Opus 5.5, fresh context) checks it.
- **The trajectory.** `trace/` is the redacted session record of the main agent of the run (subagents not included). The trace of the run behind #8644 is `trace/` in the #8644 materials.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (our framing) and Part II (the run's write-up, verbatim except for nine listed editorial edits) |
| `target.md` | the run's transcription of the conjecture with the equation numbers of [BT], its map of #8644 and its novelty search, unchanged, under a header note |
| `verify/` | `code/`: the run's programs, unchanged apart from spaces around the operator `@` on five lines (see "How to check it") (10 `check_*.py`, 19 `test_*.py`, the modules `alg_common.py`, `evolve.py`, `maxwell_data.py`, `radial.py`, `resolvent.py`, and the driver `run_all.sh`); `run.sh` and `requirements.txt` |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md`, `plan.md` | the run's work log and plan, unchanged, under short header notes |
| `reviews/` | the nine reports of the run's reviewer subagents and the run's `INDEX.md`, unchanged, with a `README.md` |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json`, `trace_filter.py` and `pre_prep.py` |

Not included: the run's README and `status.json` (this README replaces them), the HTML and PDF renderings of the write-up and the scripts `make_html.py` and `make_pdf.py`, `reviews/reviewed_versions/` (the archived versions the reviewers read), the copy of the #8644 materials (`prior/`), `sources/` (downloaded papers), `scratch/`, and the outputs and caches of the programs, which `run.sh` rebuilds in `verify/data/`.

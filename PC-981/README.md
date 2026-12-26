# PC-981: Universality at the spherical Einstein–scalar black-hole threshold

## Result

This is a computer-assisted proof for the spherically symmetric Einstein–massless-scalar system. Near the Choptuik solution:
- The black-hole threshold is a C¹ hypersurface, and the Choptuik solution attracts inside it.
- There is exactly one growing physical mode. Its factor per half-echo is λ₁ = 100.1534655640521947475450 (±3·10⁻²³).
- Every transversal C¹ family obeys ln M = γ ln|p−p_*| + c + ϖ(ln|p−p_*|+c′) + o(1).
  - M is the mass of the first marginally trapped sphere on a fixed ingoing light cone.
  - γ = 0.37396071601257407866513171 (±8·10⁻²⁷).
  - ϖ is universal and not constant (oscillation ≥ 0.091), with period ln λ₁ = Δ/(2γ).

Further results hold for asymptotically flat data whose field outside the past light cone of the singularity is weak:
- dispersal on one side of the threshold;
- black-hole formation on the other side, where the final Bondi mass obeys the same kind of law;
- a naked singularity for the threshold data.

Parts of these results were proved earlier or at the same time by others; see "Earlier and concurrent work" below.

**Claim type and status.**
- Full solution of the problem in a **local** form: the neighbourhood of the Choptuik data is not quantified.
- **Computer-assisted.**
- **Not peer reviewed. No human has read the proof.**

The submission claims Theorems 1–6, 9, 10 and Corollaries 7, 8 of `proof.md`.
- Theorem 6(b) uses results of Dafermos, which Theorem 9 proves again without them.
- Corollary 8 uses standard local well-posedness, which is not re-proved.

The run's write-up also contains Theorems 11–12 and Corollaries 13–14. They cover other matter fields, the charge law, and data that approach the Choptuik solution only later. These are not part of this submission; see `proof.md`, Part I §8.

## Files

- `proof.md` is the primary document.
  - Part I gives the statements with labels and the dependencies. It also has the proof of the most consequential claim, Theorem 6(c) on naked singularities from smooth data (§2), the rigour model and the margins (§5), what is not claimed (§8), and how the proof was checked (§9).
  - Part II gives the proofs, copied verbatim from the run's write-up.
- `verify/` holds the scripts of the computer-assisted part and the entry point `run.sh`.
- `check_output.txt` is the full output of `bash verify/run.sh quick`, run from a clean copy during preparation.
- `log.md` is the raw work log of the run, under a note.
- `trace/` has the agent's redacted session record in the pc-trace/1 format (`session.jsonl.gz`, gzip-compressed, with `manifest.json`, main agent and sub-agents, long tool outputs and inputs cut) and the run metadata (`run.json`). The key window is seq 302–348, where the agent obtains and first verifies the mode count and λ₁. See `trace/README.md`.

## How to check

Use Python 3.12 with `verify/requirements.txt`. Then run:

```
bash verify/run.sh quick    # about 1.7 h on 8 cores
bash verify/run.sh full     # about 8 h on 6-8 cores, up to 24 GB memory, 2 GB disk
```

**Quick mode.** It runs the computer algebra. It then recomputes the critical solution from the shipped Newton starting guess (`verify/start_40_72.npz`, 47 KB). From that solution it recomputes the certified facts F1–F7, F9, F16 and F22, and stage A of F8. These facts carry Theorems 1 and 2, Theorem 10(a) and the transversality of Corollary 7. Finally `summary.py` re-tests them. The result is recorded in `check_output.txt`.

**Full mode.** It also runs `run_fate_data.sh`, which produces F8–F21 for Theorems 5, 6 and 9. It passes if `summary.py` ends with "ALL INEQUALITIES HOLD". An independent audit ran it once from an empty directory: it passed in 274 min on 32 cores, with the lines of F1–F7, F9 and F11–F22 identical to those of the original run.

`background.py` and `manifold.py` are not rigorous, and their floating point output is not bit-identical across machines. So certified bounds computed from them can differ from those quoted in `proof.md`: in the last digits for most facts, and by up to about 10 % for the F8 N+ bounds and the F10 error entries (up to about 30 % for the stage-A bounds of F8). The decisive test is that the inequalities hold. Some lines of `summary.py` test against fixed constants, the run's values rounded up: F1 ε_res ≤ 2.03·10⁻⁸⁰, F3 exponent ≤ 8.932 and Γ ≤ 2.25·10⁵, F4 ≤ 3.54·10⁻⁶, F6 |E| ≤ 261.4 and |d| ≤ 12.99, F16 < −2.28. On other hardware such a line can print FAIL because of a change in the last digit, with no mathematical failure; in that case compare the printed value with the requirement it serves (for F1, the Newton–Kantorovich criterion of F7).

## Sources (opened)

Reiterer–Trubowitz https://arxiv.org/abs/1203.3766 · Gundlach–Hilditch–Martín-García https://arxiv.org/abs/2507.07636 · Gundlach https://arxiv.org/abs/gr-qc/9604019 · Hod–Piran (abstract) https://arxiv.org/abs/gr-qc/9606087 · Martín-García–Gundlach https://arxiv.org/abs/gr-qc/9809059, https://arxiv.org/abs/gr-qc/0304070 · Pürrer–Husa–Aichelburg https://arxiv.org/abs/gr-qc/0411078 · Crespo–de Oliveira–Winicour https://arxiv.org/abs/1910.03439 · Dafermos https://arxiv.org/abs/gr-qc/0403032, https://arxiv.org/abs/gr-qc/0403033 · Reiterer https://arxiv.org/abs/1510.05310 · Glogić–Hilditch–Wallauch https://arxiv.org/abs/2512.16623 · Cicortas–Rodnianski https://arxiv.org/abs/2612.15843 · Christodoulou (1999) https://arxiv.org/abs/math/9901147 · Zheng https://arxiv.org/abs/2605.16235 and Singh–Zheng https://arxiv.org/abs/2605.16095 (abstracts, read by the run).

These sources were not opened:
- Christodoulou (1994), doi:10.2307/2118619. Only its bibliographic record was opened; its content is cited through the sources above.
- Choptuik's PRL, https://doi.org/10.1103/physrevlett.70.9. It is the source of the problem statement.

## Earlier and concurrent work

Overlap (the run did not see these works; no priority is claimed for these parts): before the run, Gonçalves (Zenodo, 2026-10-09) proved the mode count for analytic Floquet perturbations, and Hernanz (GitHub; commits dated 2026-12-21, repository created and pushed 2026-12-22 07:54 UTC) proved existence and the mode count with computer assistance and the threshold hypersurface and the scaling law by hand; during the run, Matuzas (Zenodo, 2026-12-23), for real-analytic data and without using the Reiterer–Trubowitz theorem, proved the existence, the mode count and the threshold hypersurface again, and a local mass law on a fixed ray, with periodic factors of least period Δ/(2γ), so not constant; Sun (Zenodo, 2026-10-25) found α₂ numerically; and before the run, Neko2333OWO (Zenodo, 2026-11-14) claimed a singular development with incomplete future null infinity from one explicit cut-off construction of smooth characteristic data, the Choptuik data cut off far outside.
If Hernanz's work is correct, most of Theorems 1–4 (for Theorem 3, the hypersurface and probably the attraction) were proved before this run, and Matuzas posted the mass law of Theorem 5(c) during it; for those parts this submission is an independent proof. Hernanz's README does not say for which quantity the scaling law is proved.
New here, as far as the audit and the review found: the sharp rate of attraction and the corrections to scaling (Theorem 10), the C^k setting (Gonçalves and Matuzas use analytic data), the asymptotically flat global statements (Theorem 6), the final Bondi mass law with no mass gap (Theorem 9), naked singularities for every datum on the threshold hypersurface of an open set of asymptotically flat data, and from smooth asymptotically flat Cauchy data under standard local well-posedness (Theorem 6(c), Corollary 8; Neko2333OWO's data come from one explicit cut-off construction, with no threshold statement and no asymptotically flat Cauchy slice), and one self-contained proof of the full local statement, whose certified values agree with theirs. The non-constancy of the modulations (F17, F18) is proved here independently; Matuzas's paper states it too (Theorem 1, Corollary 3). The overlap table and the links are in the issue and in `proof.md`, Part I §7.

## Run details

- **Model:** Claude Opus 5.6, effort max.
- **Harness:** Claude Code 2.1.357. The run was autonomous, with no human input.
- **Container:** 6 CPUs and 12 GB memory at the start. During the run the limits were raised to 8 CPUs and 16 GB, and later to 24 GB after processes were killed for lack of memory at 12 GB.
- **Time:** UTC start 2026-12-23T08:59:56Z, end 2026-12-24T08:55:54Z, so 23.93 h of wall clock.
- **API cost:** USD 271, Claude Code's own total.
- **Preparation:** further Claude Code agents (Claude Opus 5.5) trimmed and corrected the write-up and ran the checks, supervised by the human contributor. See `proof.md`, Part I §9.

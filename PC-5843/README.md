# PC-5843 · Smooth supersymmetric AdS₅ black holes with spherical CCLP/KLR near-horizon data inherit the horizon rotation on their whole exterior, and at fixed electric peak are CCLP/KLR off a countable set of areas

**Claim type: partial result.** The proofs are AI-generated and have not been refereed. No human has read them.

**This is not a classification.** It deduces one exterior rotation, and a second one at irrational horizon direction, for
every black hole of the spherical class (Claim A), and identifies the exterior as CCLP/KLR at all but countably many areas
of each fixed-peak slice (Claim B). Still open: rational horizon directions, the exceptional data, non-spherical cuts.

## Result

**Setting** (`proof.md` §I.1). Minimal 5D gauged supergravity, or the U(1)³ STU model with Xⁱ > 0. A smooth (C^∞)
supersymmetric black hole with a smooth future horizon and compact connected cut, marked by its supersymmetric Killing
vector V, whose near-horizon data on the spherical cover are the regular CCLP (minimal) or KLR (STU) solution. In minimal
theory this is Grover–Gutowski–Sabra's classification; in STU it **assumes Kayani's horizon theorem** (arXiv:2608.22509,
unrefereed) together with the run's exclusion of the trivial canonical branch (`proof.md` Part II, SD §1). For A2 and B the
exterior is a connected, globally hyperbolic domain of outer communications whose conformal boundary is the round
global-AdS₅ Einstein cylinder, with source-free fields and vacuum-limit scalars (the hypotheses of the run's Theorem 25).

**Claim A** (the run's Theorem 82). Let k be the rotation of the AdS₂ fibration of the near-horizon solution and T_k the
closure of its flow.
- **A0.** All transverse jets of the metric, gauge fields and scalars at the horizon are T_k-invariant, in the
  Gaussian-null chart fixed by one order-one recut. No analyticity and no Diophantine condition is assumed.
  *Status: proved (AI-written, unrefereed proof; re-derived by a review agent, except the STU gauge and constraint
  bookkeeping, step A-v of `proof.md` §I.2, which it followed by reading).*
- **A1.** T_k preserves all fields on an outer collar.
  *Status: detailed proof, checked only by AI. It rests on Theorem 21 and its new resolvent estimate (103).*
- **A2.** Under the global hypotheses, T_k acts on the whole exterior: one rotation always, two when the components of k in
  primitive angles are rationally independent.
  *Status: detailed proof, checked only by AI. It rests on A1 and on Theorem 80 with §28 (Killing fields continue through
  interior null points of V). If V is assumed timelike on the exterior, analytic continuation in the timelike region (the
  run's §§6–7 and the end of §28) replaces Theorem 80 (A2′).*

**Claim B** (the run's Corollary of Theorems 171 and 198). Fix the peak electric strength e and the peak scalars, with
e > 4u − h² (h = ΣXⁱ, u = Σ1/Xⁱ), and let T = V/√e, where V = g³|𝓗|/π² is the run's physical area of the horizon cut 𝓗.
**On this slice, off a countable, possibly dense, exceptional set of T**, the exterior is CCLP or KLR: exactly one for
T < T_h = 16/(e + h² − 4u)² and exactly two for T_h < T < T_max. Example: at e = 27 with unit scalars, one below T = 1/36
and two above.
*Status: argued (AI-written, unrefereed). It uses A0 and Theorems 21, 25 and 26, not Theorem 80; in STU it is conditional on
Kayani. The count of model exteriors is exact algebra, re-checked at e = 27 by a review agent.*

## Scope

- **Not claimed:**
  - rational directions of k, where only one rotation is obtained (the run exhibits smooth one-rotation collars there);
  - the exceptional sets, and the area T = T_h itself;
  - non-spherical cuts, including Theorem 84's extension of Claim A, which rests on unchecked material (§77);
  - the run's prime-denominator area arithmetic (its §§199–203) and its former headline;
  - the run's other results.

  See `proof.md` §§I.0 and I.6. Theorem 82's remark that no "analytic extension across an interior zero" is needed holds only
  given Theorem 80 (`proof.md` §I.0).
- **Overlap.** #6450 (the accepted submission on this problem) has a formal rigidity result near Gutowski–Reall at fixed J₀
  that A0 and B extend, and the same null-branch exclusion as the run's Theorem 25. #2502 (vacuum, analytic) uses the same
  order-one idea as A0 with a different all-order mechanism. #7104 and #6431 are toric uniqueness results. See `proof.md`
  §I.7.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the statements with their hypotheses, the proof maps of Claims A and B with the status of each step, the
    points for expert checking (first: the estimate (103) behind Theorem 21; then Theorem 80 with §28), what survives without
    them, related work and how this was checked.
  - Part II is the run's write-up, verbatim, restricted to the critical path. It was built by a script from the run's files
    (now in `writeup/`); every excerpt is tagged with its source lines, and references to omitted material are tagged.
- **The complete write-up** (revision 1). `writeup/` is the run's `solution/` folder, unchanged:
  `supporting_derivations.md`, `solution.md`, the run's 203 programs and its other files.
  - Every item that Part II tags "[not included]" is there, except 12 of the run's saved arXiv searches. `proof.md`
    §I.9 gives the place of each and says which of them carry steps of the proofs of A1, A2 and B.
  - The added sections are the run's text, and we did not audit them. Only Claims A and B are submitted.
  - Of the run's 203 programs, `verify/run.sh` runs only the 24 in `verify/solution/`, which are byte-identical to
    their namesakes in `writeup/`. The run's own driver `writeup/verify.py` needs the run's `work/` folder, which is
    not in the package.
- **The programs.** Run `bash verify/run.sh`. It needs Python 3.12 with `verify/requirements.txt` and takes about 1 minute on one
  core.
  - It runs, unchanged, the run's 24 programs behind Claims A and B from `verify/solution/`.
  - It runs the review agent's exact count at e = 27 from `verify/review/`.
  - `verify/check.py` then tests the exit codes and printed values against the stated numbers and exits 1 if any test fails.
    The full output is `check_output.txt`.
  - Two of the programs and the sampled margins of a third are floating-point illustrations, not proofs (`proof.md` §I.5).
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of
  the whole run (every completed item; long outputs cut), in pc-trace/1 format, with 15,681 events, gzipped. Codex's session
  file records these inputs of the agent, none of which is in the stream: the task prompt, the 5 automated Stop-hook prompts,
  the 68 summaries that Codex fed back to the agent at context compactions, Codex's 2 environment-context messages, and other
  inputs that Codex adds by itself, among them its built-in system instructions, 3 developer messages at the start and 1,250
  status notes on background command sessions. Nor does the stream contain the code of the agent's 4,722 code-mode cells or
  their 678 write_stdin polls, 2 image views and 5 wait calls. Its README points by seq to the key events.

## Sources

- Posing paper: J. B. Gutowski, H. S. Reall, *Supersymmetric AdS₅ black holes*, JHEP 02 (2004) 006, Sec. 5.
  https://arxiv.org/abs/hep-th/0401042
- Progress sources: Lucietti–Ntokos–Ovchinnikov, *All separable supersymmetric AdS₅ black holes* (arXiv:2311.06124); Kayani,
  *A second rotational Killing field on gauged D = 5 vector-multiplet horizons* (arXiv:2608.22509, unrefereed).
- Restated as open: Gutowski–Saelim–Wolf, *Classification of Killing horizons in D = 11 supergravity* (arXiv:2606.27843).
- Used in the proof: Grover–Gutowski–Sabra (arXiv:1306.0017), Kunduri–Lucietti–Reall (arXiv:0708.3695), Kayani
  (arXiv:1801.08833), Wong–Yu (arXiv:0904.0465).
- Related work: Hollands–Ishibashi (arXiv:0809.2659), Colling (arXiv:2512.10200), Li–Lucietti (arXiv:1509.03469),
  Durkee–Reall (arXiv:1012.4805), Fontanella–Gutowski (arXiv:1610.09949), Kolanowski (arXiv:2111.00806), Yin–Zhang–Zhang
  (arXiv:2610.09721), Ovchinnikov (arXiv:2612.21238), and Physics Commons #6450, #2502, #7104 and #6431. Details in
  `proof.md` §I.7. Hollands–Ishibashi, Colling, Fontanella–Gutowski and Kolanowski were read only as INSPIRE records
  (abstracts).

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no
  human input during the run.
- Time: 2026-12-24T09:05:03Z to 2026-12-25T09:04:49Z (24.00 h wall clock).
- Cost: about $794 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit;
  - revision 1 (`writeup/`, `proof.md` §I.9), at the maintainer's request, and its audit.

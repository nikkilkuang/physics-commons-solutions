# PC-4539: materials of this submission (partial result)

**Claim: partial result.** Only AI agents have checked these proofs; no human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** Scalar elastoplastic model of arXiv:2305.00219, histories weighted by e^{−sK} (t→∞, then N→∞). Proved: at every T > 0 there is a finite s*(T), continuous in T, above which the model is exactly frozen (ψ = −e^{−1/T}, k = 0) and below which k > 0; so active and inactive histories cannot be joined around an end point. Kernel constants are evaluated in floating point, not interval arithmetic. Tensorial model: the same at every finite N. Numerically (t = ∞ event chain, L ≤ 48–64 scalar, ≤ 24 tensorial) k jumps at s*(T) at every T studied, with no decrease with L beyond ~10 % errors: no finite-T critical point is found. For N→∞ the jump is proved only in a mean-field version.

**Setting and scope.**
- The models are the undriven scalar and tensorial thermal elastoplastic models of arXiv:2305.00219 on periodic L×L
  lattices (N = L²), with continuous orientations of the Eshelby kernel; histories get the weight e^{−sK}, K = number of
  rearrangements; ψ is the scaled cumulant generating function and k = −∂ψ/∂s; r₀ = e^{−1/T}. Limits: t → ∞ first, then
  N → ∞ (`solution/solution.md` §1, §2). The on-site element of the scalar kernel is ambiguous in the sources; the run
  uses the reading (a) that reproduces the published relaxation times (§1.1), and all statements about "the scalar
  model" refer to it.
- *Proved* (Theorem 1 and Corollary 2, §3.1, Appendix A): for every T ∈ (0, ∞) there is s*(T) with
  max(r₀, log T) ≤ s*(T) ≤ 1/T + log T + c₀, c₀ < ∞ (computed value 5.33 for
  L = 6–256, 384 and 512, not a bound for all L); for s > s*(T) the scalar model is exactly frozen (ψ = −e^{−1/T}, k = 0),
  for s < s*(T) k > 0; s*(T) is locally Lipschitz in T, and s*(T) − log T has a limit in [0, c₀] as T → ∞ (numerically
  s* − log T → 0.679(1)). So active and inactive histories cannot be joined without crossing this line. T = ∞ itself
  enters only as this limit and in the numerics.
- *Kernel constants in floating point.* The N-uniformity rests on Lemma K (§3.1, Appendix A.1): finite sums evaluated in
  double precision for L = 6–256, 384 and 512, and error bounds for L ≥ 257 whose box maxima are sampled, with a 5 %
  allowance. This is not interval arithmetic (the margins are large: for L ≥ 257 the bounds give κ ≥ 0.345, where κ > 0
  is needed). The same holds for the tensorial kernel (Appendix D.1).
- *Model features the theorem needs* (§3.4): the cusp of the nearer-threshold rate at zero stress, continuous
  orientations (the simulations use 64; for a finite set of orientations exact freezing fails, by an excess activity of
  order e^{−2000} for 64, Appendix A.3, so the numerics do not test exact freezing itself), and the kernel reading above.
  If both yield directions contribute to the rate, the first-order line ends at a critical point (T_c between 0.27 and
  0.28 in the mean-field version, between T = 0.3 and 0.4 on a lattice with L = 16; §5.10).
- *Tensorial model:* exact freezing above a finite s*_N(T) at every finite N (Proposition 3′, §6.2a); uniformly in N
  only with a cap on the overstress released per event (Theorem 3, §6.2).
- *Mean-field version* (Theorem 5, §5.9 and Appendix C; discrete time, bounded stress, independent Gaussian kicks, N → ∞
  before t → ∞): the transition at s*(T) is first order at every T ∈ (0, ∞); two inequalities of the proof
  (κ_loc < 0.0210, γ < S₀) are certified with interval arithmetic (python-flint, `code/mf_certify.py`).
- *Numerical* (§4.1, §5.1, §6.3): in the event-chain representation (t = ∞ exactly), with guided population dynamics, k
  jumps at s*(T) at every T studied (scalar: T = 0.05–10 and T → ∞, largest L = 16 for T ≤ 0.13, 24 at T = 0.15, 32 or
  48 above, 64 at T = 0.2 and 0.3; tensorial: T = 0.1–2 and T → ∞, largest L = 24, 32 at T = 0.3, 16 for T ≤ 0.15). The
  jump does not decrease with L beyond a systematic error of k of about 10 %. This error depends on the guide and grows
  with N/M: at L = 48 neighbouring guide exponents change k by 1–34 % (Appendix E.5), so the slight growth of k with L
  is not evidence. The runs at L = 48 and 64 are 10–16 events per site long. For N → ∞ the first-order character is open
  in two dimensions; that rare bursts or dilute active droplets do not close the jump rests on scaling arguments (§5.5).
  At T = 0.015 and 0.02 the scalar s* = r₀/k(0) are upper values (k(0) still grows from L = 32 to 64; §5.1).
- *Tensorial values at T ≥ 0.5* were corrected in the last hour of the run (a guide that was too strong; §6.3) and were
  not reviewed again after the final wording; the evidence for the tensorial model is weaker than for the scalar one.
- *Not claimed:* the critical point of the ensemble at fixed observation time (§5.3) is not a critical point of the phase
  diagram asked for, in which t → ∞; Theorem 6 (the jump at fixed L for T below an astronomically small T₀(L), §3.5) says
  nothing about N → ∞; the statement "first order at every T, no other singularity" is a conjecture (§0).

**What is new here.** arXiv:2305.00219 poses the question; arXiv:1003.3161 and 1210.1614 show the finite-temperature end
point in softened kinetically constrained models that this result contrasts with. We found no study of activity-biased
ensembles of elastoplastic models (the run's searches: arXiv and the Semantic Scholar citers of arXiv:2305.00219,
1003.3161 and 2209.08861; our deep review's: the Physics Commons issues and status file, and arXiv queries after the
task's literature date; see the issue). New: exact freezing at every T for these models (Theorem 1, Corollary 2;
Theorem 3 and Proposition 3′ for the tensorial model) and the resulting topology of the phase diagram; s*(T) and the jump
for both models, numerically; a mean-field theorem for the first-order character at every T; controls showing that the
cusp of the rate is what matters.

**Where to start.** `solution/solution.md`: §0 (summary, status table, the line in numbers), §2 (what has to be
decided), §3.1 with Appendix A (the freezing theorem and its proof), §4.1 (event chain), §5.1 (the line and the jump),
§5.5 (what could close the jump), §5.9 with Appendix C (mean-field theorem), §6.3 (tensorial model), §8 (what is proved,
what is numerical, what is open). Appendix F lists program and data for every table and figure.

**How to check.** In a folder that holds a copy of `solution/` (Python 3.12 and internet access for the packages; about
3 min on 8 cores with the installation):
```
cd solution/code
python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
export PATH=$PWD/venv/bin:$PATH
bash build.sh
python3 quick_check.py
bash all_tables.sh
python3 mf_certify.py
```
`build.sh` compiles the C programs with the C compiler of the PyPI package `ziglang`. AVX-512 is optional; `independent/`
needs it (without it `build.sh` skips that folder; its program produced the runs of
`data/independent_tensor_large.json` used in §6.3, and none of the commands above needs it). `quick_check.py`
recomputes s*(T) at L = 8 for T = 0.3, 0.5, 1 and ∞ with small populations, and the gap to the localised state;
`all_tables.sh` prints, from the stored data, the tables of `solution.md` and those behind numbers that the text quotes
(a re-print, not a recomputation);
`mf_certify.py` is the interval-arithmetic part of Theorem 5. Our re-run of exactly these commands
(`check_output.txt`): all four commands ran without error (3 min with the installation); `build.sh` built all 13 libraries (AVX-512 present); `quick_check.py` gave s* = 0.1215, 0.3661 and 0.8640 at T = 0.3, 0.5 and 1 and log ρ̃ = 0.6888 at T = ∞ (solution.md: 0.1216, 0.3669, 0.8658, 0.6925; the small populations bias the values downwards); `all_tables.sh` printed all 71 table blocks; `mf_certify.py` certified all six inequalities. The long campaigns (population dynamics at L ≥ 12, the kernel constants for all L,
the finite-time runs) are listed in the run's README below and in Appendix F of `solution/solution.md` and were not
re-run.

**Left out of these materials.** The run's working folder (`work/`), its internal review reports (`reviews/`, written by
fresh-context AI agents of the same model), its downloaded sources (`refs/`), `task.md`, `status.json`, `log.md` and
`plan.md`, and the 12 prebuilt `.so` libraries (`build.sh` rebuilds them). Files of the run that name these refer to the
run's folder; what the run wrote to them is in `trace/`. The folder `solution/code/independent/` and the data files
`independent_tensor*.json` keep the run's names: the program in that folder was written by an internal AI reviewer of
the same model (reviewer 15b), not by an independent party.

**How this was checked.** Only by AI agents:
- The run's reviewers: 19 fresh-context subagents of the same model as the author (Claude Opus 5.6), reviewers 1–18 and
  15b, not independent. Between them they checked the proofs of the theorems, recomputed the kernel constants with own
  code (reviewer 11: L = 6–256 directly and the error bounds), checked the mean-field certificate with a separately
  written one (reviewer 10), and computed s*_N and k with own programs for the scalar model (reviewers 3 and 6) and,
  blind, for the tensorial model (reviewer 15b). Their reports are not included.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) rebuilt the scalar kernel from the text (equal to
  the run's tabulated kernel to 6 digits), wrote its own event-chain population dynamics, which reproduced s*_N (or
  log ρ̃) within 0.002 and T k(s*⁻)/r₀ within about 10 % at L = 6–16 (about 0.22 at T = ∞, 0.38 at T = 1 and 1.55 at
  T = 0.3) and showed no drift in a run of 120 events per site at L = 12; a cheap run at L = 24 (T = ∞) was not converged
  and erred, as the run describes, towards a larger jump. It recomputed the Lemma K constants at L = 6, 8 and 16 and the
  inputs of Theorem 5, re-derived (F1), (F2), Steps 1, 2, 3 and 5 of Theorem 1 and Corollary 2, checked the logic of
  Step 4 of Theorem 1 but not every constant, re-ran the four commands above from a clean copy (in its own environment),
  and searched for earlier work. It read the proofs of Theorem 3 and Proposition 3′ for their structure only, skimmed
  Theorem 6, and did not repeat the runs at L ≥ 32, the finite-time runs or the controls.
- Our re-run of the commands above from an empty copy (`check_output.txt`).
- Our audit: a further Claude Code agent (Claude Opus 5.5, fresh context) re-derived (F1), (F2), Steps 1, 2 and 5 of the
  proof of Theorem 1 (the freezing theorem) and Corollary 2, checked the logic of Steps 3 and 4 and of the mean-field
  certificate, recomputed kernel constants of Lemma K at L = 6, 8 and 16 with a kernel program of its own, re-ran the
  four commands above from an empty copy in a fresh environment (the same output as `check_output.txt`, including the
  certificate) and checked the numbers of the title, the Result and the README against the stored data.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
reviewer subagents of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h
budget, from 2026-12-31T11:49:14Z to 2027-01-01T11:44:15Z, when it ended by itself (23 h 55 min; no resumes). API cost
$432.95, as recorded by Claude Code in the session's cost record; tokens: 143,725 input, 9,225,400 output (of them 6,163,074 thinking), 678,197,327 cache-read and 22,446,480 cache-write tokens. These materials are made from a copy
of the run's files taken after its end. Software: Python 3.12 with numpy 2.2.6, scipy 1.15.3, numba 0.61.2 and
matplotlib 3.11.2; C programs compiled with `python3 -m ziglang cc` (ziglang 0.17.1); python-flint 0.9.0 for the interval
arithmetic.

**Files.** `solution/solution.md` (statements, proofs, numerical results, appendices), `solution/figures/` (7 figures),
`solution/data/` (the stored results behind every table), `solution/code/` (programs; `requirements.txt` added by us),
`EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/` (the redacted session
records; `trace/README.md`), `SHA256SUMS.txt`. 260 files in all; 11.8 MB without this README and SHA256SUMS.txt (trace/: 47 files, 2.7 MB).

---

# PC-004539 — A finite-temperature trajectory critical point in thermal elastoplastic glass models?

**Claim type: partial result.** We find no critical point at finite temperature; the evidence is that the line of transitions continues to all T. A part of this is proved, a part is numerical.

## Result in a few lines
Undriven thermal elastoplastic models of arXiv:2305.00219. Histories get the weight e^{−sK}, K = number of rearrangements; ψ = scaled cumulant generating function, k = −∂ψ/∂s, r₀ = e^{−1/T} = smallest yield rate.

1. **Proved (kernel constants evaluated in double precision; error bounds for L ≥ 257 from sampled maxima): a singularity at every temperature.** For every T > 0 there is a finite s*(T). For s > s*(T) the scalar model is exactly frozen (k = 0, ψ = −r₀), for s < s*(T) it is active (k > 0). (Order of the limits: t_obs → ∞, then N → ∞.) s*(T) is continuous in T. So no path in the (T,s) plane leads from active to inactive histories without crossing this line. (Tensorial model: proved at every finite N; for N → ∞ only with a cap on the stress released in one event.)
2. **Numerical: k jumps at s*(T)**, at every temperature studied (scalar model: T = 0.05–10 and T → ∞; tensorial model: T = 0.1–2 and T → ∞). The observation time is infinite by construction of the method. Largest sizes: scalar L = 16 for T ≤ 0.13, 24 for T = 0.15, 48 for T = 0.2–1, 2, 5, ∞ (64 at T = 0.2 and 0.3), 32 otherwise; tensorial L = 24 (32 at T = 0.3), 16 for T ≤ 0.15. Scalar model: no decrease of the jump with L is seen within ~10 % (guide-dependent at L ≥ 32). Tensorial model: no decrease beyond the errors (about 5 %) between L = 8 and 16; L = 24 is less accurate. A slow decrease is not excluded. The jump is *proved* in two limiting cases only: in a mean-field version (discrete time, bounded stress) at every T, and for the two-dimensional scalar model at fixed L for T → 0.
3. **Not excluded by proof:** in two dimensions, for N → ∞, the jump at s*(T) could disappear above some temperature. The singularity would continue, but the first-order line would end, either on s*(T) or at a critical point inside the active phase. We state the contrary (first order at every T, no other singularity) as a conjecture.
4. **The answer depends on the cusp of the yield rate at zero stress,** which comes from the rule that only the nearer yield threshold counts. If both yield directions contribute to the rate, the first-order line does end at a critical point, as in softened kinetically constrained models (arXiv:1003.3161): at T_c between 0.27 and 0.28 in the mean-field version, between T = 0.3 and 0.4 on a lattice with L = 16. The result is about the models as posed, not about every elastoplastic model.

Location of the line (T ≥ 0.2: extrapolated to N → ∞; T = 0.05: r₀/k(0) at L = 64; T = 0.1: L = 16; k: mean of the two largest sizes; tensorial model at T ≥ 0.5: s* and k are means of L = 12 and 16; details and errors in `solution/solution.md`, §0, §5.1 and §6.3):

| T | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 | 1 | 2 | 5 | → ∞ |
|---|---|---|---|---|---|---|---|---|---|
| scalar: s*(T) | 8.3·10⁻⁸ | 4.2·10⁻⁴ | 0.0274(1) | 0.1164(2) | 0.3588(1) | 0.8557(2) | 1.4572(3) | 2.3213(4) | log T+0.679(1) |
| scalar: T k(s*⁻)/r₀ |  | 229 | 6.16 | 1.58 | 0.64 | 0.38 | 0.29 | 0.26 | 0.24 |
| tensorial: s*(T) | 8.8·10⁻⁶ | 0.0023(1) (L = 16) | 0.0533(2) | 0.1651(9) | 0.4167(16) | 0.9077(14) | 1.4983(26) |  | log T+0.707(2) |
| tensorial: T k(s*⁻)/r₀ |  | 40 | 2.59 | 1.1 | 0.63 | 0.42 | 0.36 |  | 0.30 |

Observation times matter: at fixed t_obs the distribution of K in the biased ensemble has two peaks (active and inactive histories), and they merge at some temperature (seen at L = 6 and 8), so there one expects a line of coexistence that ends at a critical point. This temperature moves up when r₀t_obs grows (data up to T = 5; that it has no upper limit is a scaling argument; `solution/solution.md`, §5.3).

## Which part of the question
All four parts are addressed: existence of a line of singularities (proved), its first-order character and its location (numerical), its end (none found; not excluded by proof for the first-order property), and the tensorial model (same behaviour in the data, weaker theorem). Open points: `solution/solution.md`, §8.

## Method
* Proofs: quadratic-form estimate for single events (Theorem 1), uniformly local norms (tensorial model), interpolation between function spaces (low T), variational analysis with interval arithmetic (mean field).
* Numerics: the biased process is rewritten as a chain of events at prescribed ψ, so that t_obs = ∞ is exact and the transition is the point ψ → −r₀; guided population dynamics with importance sampling; extrapolation in population and size; finite observation times by guided cloning in real time.
* Checks: τ_α(T) of the source over more than four decades in time (scalar model) and nine decades (tensorial model); brute-force reweighting; transition-path sampling; a mean-field version with known solution; three variants of the model in which the first-order line does end, which our methods detect (§5.10); programs written separately by the internal AI reviewers (fresh-context sessions of the same model as the author, not independent).

## Files
* `solution/solution.md`: summary (§0), models, theorems, numerical results, list of proved / numerical / open statements (§8), proofs (Appendices A–D), table → program → data (Appendix F).
* `solution/code/`, `solution/data/`, `solution/figures/`.
* Not included in these materials: the internal reviews by AI agents of the same model with a fresh context, the work log, the plan and the downloaded sources (see the header above).

## Reproduction
Python 3.12 with numpy, scipy, matplotlib, numba; `pip install --user ziglang python-flint` (C compiler; interval arithmetic). In `solution/code`:
```
export OMP_NUM_THREADS=1
bash build.sh                       # compiles the C programs (uses AVX-512 if available, plain C otherwise)
python3 quick_check.py              # about 30 s: s*(T) at L = 8 for T = .3, .5, 1, inf, and the localised state
python3 validate_s0.py out.json 64 20   # tau_alpha of the scalar model (12 s on 16 cores)
bash all_tables.sh                  # all tables of solution.md from the data (20 s); all_tables.sh 5.3: only those of section 5.3
python3 summary_table.py            # the line in numbers (table of section 0)
python3 make_tables.py sstar        # single tables, commands in Appendix F
python3 extrapolate.py scalar       # N -> infinity; also: tensor
python3 finite_law_tables.py main ../data/finite_law_hist.json      # finite observation time
python3 meanfield.py                # mean-field version, saddle point (5 min)
python3 mf_certify.py               # interval-arithmetic part of Theorem 5
python3 kernel_all_L.py ../data/kernel_all_L.json                   # kernel constants of Theorem 1 (10 min)
python3 figures.py
```
Appendix F of `solution/solution.md` lists program and data for every table and figure (the run's work log, which also lists the runs, is not included).

## Sources used
arXiv:2305.00219 (models, question), 2209.08861 (scalar model, kernel, τ_α), 1003.3161 and 1210.1614 (softened KCMs), cond-mat/0701757 and 0810.5298 (hard KCMs), 1603.06892 (atomistic model), cond-mat/0511248, cond-mat/0612561, 1601.06648, 1708.00459, 1708.09482 (cloning), 1611.08239 and 1912.02465 (finite-size scaling of dynamical transitions), 1311.1031 (fixed number of events; abstract), all at https://arxiv.org/abs/<number>. Full list with titles: `solution/solution.md`, References. Novelty search (arXiv, citers of 2305.00219, 1003.3161 and 2209.08861; repeated on 2027-01-01): no study of activity-biased ensembles of elastoplastic models found.

## Limitations
* The first-order character, the absence of further transitions and the values of s* are numerical. The error of k(s*⁻), the activity just below s*, i.e. the height of the jump, is about 10 %. It can have either sign: too small a population makes k too large, i.e. errs in favour of a jump; too strong a guide makes it too small. Phase separation in space is not reached at these sizes; that rare bursts or isolated active droplets do not close the jump for N → ∞ rests on scaling arguments, not on data.
* Finite observation time (§5.3): at 28 of the 30 points where the distribution of K has two peaks, a single run carries more than half of the weight of one side, because the weights of freezing histories have heavy tails. So the depth of the minimum is known only as a range or upper value. The statements about t_obs = ∞ do not use these data.
* The theorems use kernel constants evaluated in double precision, with error bounds for L ≥ 257 whose box maxima are sampled, not interval arithmetic (the margins are large).
* The on-site part of the scalar kernel is ambiguous in the sources; we use the reading that reproduces the published relaxation times. The tensorial kernel is fixed in the same way.
* The tensorial model has fewer sizes, larger errors, and finite-time data only for L = 6 and one point at L = 8. At T ≥ 0.5 its values of s* and k come from L = 8–16 only: our first importance function turned out to be too strong there (k too small by about 10 %), which a comparison with a program written separately by an internal AI reviewer (same model) showed; the values above are the corrected ones, obtained in the last hour of the run and not reviewed again after the final wording (`solution/solution.md` §6.3).

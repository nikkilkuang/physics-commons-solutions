# PC-5860 · Under a Diophantine condition Dio(n₀) on α(z) and the exponents γ_ℓ(z), real-analytic counterexamples of Petrov type I exist at resonant spins; unconditionally, every real-analytic counterexample is of type I and has only the Killing fields K and ∂_φ

**Claim type: partial result.** PC-5860 stays open: the condition Dio(n₀) is not proved at any spin. The proofs are AI-generated and have not been refereed. They were checked only by AI agents: by subagents of the run (further instances of Claude Opus 5.6), by a deep review and by an audit, both by Claude Opus 5.5. No human has read them.

## Result

**Setting** (`proof.md` §I.1). Spin z = a² ∈ (0,3) in units r₀ = 1, Λ = 3(1−z)/(3+z) ≠ 0 (so z ≠ 1), z_* = 2√3 − 3. A vacuum metric with data z has Ric = Λg near a degenerate Killing horizon whose sections carry exactly the extremal Kerr–(A)dS horizon data; g_K is extremal Kerr–(A)dS, g_NH its near-horizon geometry. γ_ℓ(z) (ℓ ≥ 2) are the exponents given by the spectrum of the transverse operator H_z, α(z) = π/(2√E K(−q)), and R = {z : some γ_ℓ(z) ∈ ℕ} ⊂ (z_*,3) is the countable dense resonant set. #5538 proved real-analytic uniqueness off R ∪ {1} and left open whether a convergent counterexample exists at some z ∈ R.

**Dio(σ):** there are c₀ > 0, τ ≥ 1 with |kσ − γ_ℓ(z)| ≥ c₀k^(−τ) for all k ≥ 1, ℓ ≥ 2 with kσ ≠ γ_ℓ₀(z), and |kσ − α(z)m| ≥ c₀k^(−τ) for all k, m ≥ 1.

- **Claim 1 (conditional; the run's Theorem A, parts 2–3).** Let z ∈ R∖{1}, γ_ℓ₀(z) = n₀. If Dio(n₀) holds, then for every ε ∈ ℂ∖{0} there is an axisymmetric real-analytic vacuum metric with data z on ℝ×(−r₁,r₁)×S², with scaling limit g_NH, of Petrov type I on an open dense set; so PC-5860's uniqueness fails at z. If Dio(1) holds, g_K itself deforms in the same way.
  *Status: detailed proof, checked only by AI; conditional on Dio, which is not established at any z ∈ R. The bounds uniform in the weight n (Lemmas 3.4, 3.5, Prop. 3.6) are at the level of a Gronwall/Prüfer sketch, supported numerically up to n = 1536; this is the step most likely to hide a gap.*
- **Evidence for Dio (Prop. 7.3).** At z₂,₃ ≈ 0.69683 (n₀ = 3, Λ > 0) and z₃,₂ ≈ 1.64210 (n₀ = 2, Λ < 0) the inequalities of Dio(n₀) and Dio(1) hold with τ = 1, c₀ = 2·10⁻⁵ for all k with kn₀ ≤ 10⁹⁸⁰.
  *Status: computer-assisted (ball arithmetic, using the explicit constants of Lemma 7.2(b), whose proof is a sketch). Evidence, not a proof of Dio; no claim depends on it.*
- **Claim 2 (unconditional, real-analytic).** A real-analytic vacuum metric with data z ≠ 1 that is not isometric near the horizon to g_K or g_NH (by #5538 then z ∈ R) is of Petrov type I on an open dense subset of a neighbourhood of the horizon, and near every point its Killing fields are exactly the combinations of K and ∂_φ.
  *Status: proved, modulo exact computer-algebra identities; checked only by AI; at z = z_* it rests on #5538, Theorem 3(1). For type D, the type statement may also follow from the classification of type D Λ-vacua (Plebański–Demiański; Debever–Kamran–McLenaghan); this was not checked.*
- **Claim 3 (unconditional, finite regularity; beyond the question posed; Theorem B, parts 1–2).** For z ∈ (z_*,3)∖{1}, every ℓ with γ_ℓ > 2 and m = ⌈γ_ℓ⌉ − 1, there are axisymmetric C^m vacuum metrics with data z, equal to g_K or g_NH on one side of the horizon and isometric to neither near any point of the horizon; so local uniqueness fails in C^m for every finite m. At z ∈ R the coefficient of r^(n₀) is free in class C^N on both sides if no γ_ℓ(z) is an integer in (n₀, N].
  *Status: argued (weighted Sobolev contraction), checked only by AI. Related constructions on other horizons: #6931 (finite regularity), #6953 (formal series at resonances).*

## Scope

- **Not claimed** (`proof.md` §I.2): Dio itself; the run's Theorem A part 4 (almost every spin), Theorem B part 3 (uniqueness in C¹⁰ for z < z_*), Theorems C–H and S (supplement), Theorem P part 2 and Corollary 12.6, and its other propositions and numerical observations. These are omitted from `proof.md`. Nothing is claimed at z = 1 (Λ = 0), which PC-5860 excludes; Λ = 0 results of T. Tanaka are reported in #5538.
- **Overlap with #5538** (`proof.md` §I.4): the spectral facts (Lemma 1.1) and axisymmetry of analytic metrics (Lemma 8.4) are #5538's Theorems 2 and 1. New here: convergence under Dio (the PDE obstacle of #5538 §7, by the route suggested there: a semilinear circular conformal gauge with a Siegel/Brjuno small-divisor majorant), with a second divisor family αℕ (whether it is needed is not proved); the deformation of g_K; Claims 2 and 3; the inequalities of Prop. 7.3.

## How to check it

- **The proof.** Read `proof.md`. Part I gives the statements with their status, what is not claimed, where a referee should start (first: Lemmas 3.4, 3.5 and Prop. 3.6; then Lemmas 4.2, 4.3 and Prop. 4.4; then §12.6, Steps 1–5; then Lemma 7.2(b)), prior work and how this was checked. Part II consists of verbatim excerpts of the run's write-up (754 of its 2,046 lines) with the run's numbering, built by a script; omissions are marked, references to omitted material are tagged "[not included]", and the head note describes the only editorial changes.
- **The programs.** Run `bash verify/run.sh` (Python 3.12 with `verify/requirements.txt`; about 5 minutes with 6 parallel jobs). It runs, unchanged, the 37 programs of the run behind the claims (67 jobs of the run's `run_all.sh`, with the same arguments) and compares every output with the run's stored output in `verify/data/`. Exact computer algebra backs Props. 2.1, 3.1, Lemmas 2.3, 3.2 and the identities used in §§8, 11.1 and 12.6; `certify.py` is the certificate of Prop. 7.3, with a negative control; the rest is numerical, without error bounds, and is not part of any proof. The output is `check_output.txt`.
- **The run.** `log.md` is the run's work log, unchanged, with a header note. `trace/` holds the redacted session record of the main agent (5,006 events, pc-trace/1, gzipped); the 29 subagents' own events are not included. Its README points by seq to the key events.

## Sources

Only opened works are listed.
- Physics Commons #5538 (PC-5860, the base), #227 (PC-5094), #6931 (PC-4320), #6953 (PC-5835).
- Y. Zhou, arXiv:2611.11495 (v2); M. Dunajski, J. Lucietti, arXiv:2306.17512; G. T. Horowitz, M. Kolanowski, J. E. Santos, arXiv:2210.02473; C. Li, J. Lucietti, arXiv:1809.08164.
- Related to Claim 2 (abstracts): D. Matejov, J. Podolský, arXiv:2101.00038, arXiv:2112.12293; M. Kolanowski, J. Lewandowski, A. Szereszewski, arXiv:1907.00955.
- Type D classification (records or abstracts): J. F. Plebański, M. Demiański, Ann. Phys. 98 (1976) 98; R. Debever, N. Kamran, R. G. McLenaghan, J. Math. Phys. 25 (1984) 1955; J. B. Griffiths, J. Podolský, arXiv:gr-qc/0511091. Related: M. Mars, J. M. M. Senovilla, arXiv:1307.5018 (abstract).

## Run details

- Solver: Claude Opus 5.6, effort max, in Claude Code 2.1.358, alone in a container, 24 h budget; no human input during the run. It started 29 subagents of the same model that read parts of its write-up.
- Time: 2026-12-26T20:50:49Z to 2026-12-27T20:46:10Z (23.9 h wall clock). The session was resumed three times after an API call failed (an infrastructure error).
- Cost: about $486 of API usage (Claude Code's own total).
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human: a deep review with independent re-checks; the packaging of these materials; an audit.

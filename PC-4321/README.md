# PC-4321: refuted for locally AdS5 asymptotics at zero Chern–Simons coupling; rings in global AdS5 open (negative result)

This folder is a submission to Physics Commons problem
[PC-4321](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4321) (nonexistence of biaxially symmetric extreme
charged AdS5 black rings in Einstein–Maxwell–Λ theories). It contains the output of an autonomous AI run (Claude Opus 5.6
in Claude Code), with the edits listed in `EDITS.md`. This header was written for the submission; below the line "The
run's README" follows the run's own README, with those edits.

**Only AI agents have checked these proofs; no human has read them.**

## Result

Refuted for locally AdS5 asymptotics at zero Chern–Simons coupling (λ=0); rings in global AdS5 remain open. In Einstein–Maxwell–Λ theory with λ=0, for every Λ<0 and every S² radius there is a static, non-supersymmetric dyonic black hole with an analytic degenerate horizon S¹×S², a regular exterior, symmetry ℝ×U(1)×SO(3) and conformal boundary ℝ×S¹×S²: a wrapped black string whose throat AdS2×S²×S¹ was known locally. For λ≠0, minimal gauged supergravity included, no such solution with SO(3)×U(1) symmetry exists. For rings in global AdS5 with the standard boundary, no closed timelike curves and a power-rate approach to a near-horizon geometry, static rings, rings with F∧F=0 and rings that do not rotate along the S² are excluded for every λ.

**Claim type: negative result.** The conjecture (arXiv:1808.02727, last paragraph) is refuted in the reading in which
locally AdS5 asymptotics are admitted, for λ = 0 (λ: the Chern–Simons coupling; |λ| = 1 is minimal gauged
supergravity). The problem statement defines stationary anti-de Sitter black rings as "black hole solutions whose event
horizon admits compact spatial cross-sections of ring topology S^1 x S^2" and does not fix the asymptotics; the vacuum
theorem that the conjecture generalises "is valid for both asymptotically AdS and locally AdS spacetimes" (footnote in
arXiv:1808.02727); and spacetimes with the boundary ℝ×S²×S¹ are called "locally asymptotically AdS₅" in arXiv:0708.2402
(introduction). In the narrower reading, rings asymptotic to global AdS5, the conjecture remains open; only the classes
named in the Result (and, as supplementary results, those below) are excluded. The counterexample is a black string wrapped
on a circle, with a conformal boundary ℝ×S¹×S² that is not conformally flat, and it needs λ = 0; it does not address
minimal gauged supergravity.

## What is claimed, and the checker path

The exact statements are in section 0 of `solution/solution.md` (its first paragraph, added for the submission, gives the
scope and the checker path); the proofs are the parts A–N of the same file.

- **Theorem A** (part A, self-contained; λ = 0, every Λ < 0, every S² radius a > 0 and every length of the S¹): a static,
  ℝ×U(1)×SO(3)-invariant dyonic solution with an analytic degenerate Killing horizon S¹×S² that is the future event
  horizon of a regular static exterior; asymptotically locally AdS5 (conformally compact, boundary ℝ×S¹×S² with a product
  metric); not supersymmetric. Its near-horizon geometry AdS2×S²×S¹ was known as a local solution (arXiv:1308.6461). The
  field equations are checked by computer algebra (`solution/code/thmA_cas.py`); `thmA_flow.py` integrates the solution
  numerically (an illustration, not part of the proof).
- **Theorem E and Corollary E2** (part E; every λ ≠ 0, minimal gauged supergravity included): no such solution with
  SO(3)×U(1) symmetry, if g ∈ C² and F ∈ C¹ at the horizon.
- **Theorems K and L** (parts K and L): no extremal ring in global AdS5 (definition F.6; standard conformal boundary
  ℝ×S³, no closed timelike curves, and a near-horizon geometry that the ring approaches like a power of the distance,
  condition (R1′)) that is static, or has F∧F = 0, or does not rotate along its S², for any λ; for λ ≠ 0 none that does
  not rotate along its S¹ (Theorem L, part 2, which is a statement about the near-horizon geometry). Theorem K uses part D,
  the list of homogeneous throats in C.1, the definition and Lemma F6 in F.6, Lemma F4 and Step 3 of the proof of
  Proposition F2; Theorem L uses Theorem K. Lemmas F4, F6 and Proposition F2 adapt published four-dimensional or
  asymptotically flat arguments (Tod, arXiv:0704.2508; Chruściel, arXiv:0812.3424; Chruściel–Costa, arXiv:0806.0016);
  they were checked only by AI reviewers.
- **Near-horizon level** (parts B and D): zero-dipole S¹×S² near-horizon geometries with Λ < 0 exist for |λ| < 1
  (Theorem B) and |λ| = 1 (Theorem B2, computer-assisted with Arb ball arithmetic), so no proof at the level of the
  near-horizon geometry alone is possible; zero dipole charge forces a non-zero rotation vector along the S² (Theorem D).
  Part 1 of Theorem D and its converse for λ ≠ 0 coincide with Results 1–2 of #16581 and are not claimed as new (below).
- **Supplementary, not needed for the statements above:** parts C (except C.1), F (except F.6, Lemma F4 and Step 3 of
  the proof of Proposition F2), G, H, J, M and N. Among them: Theorem F and Corollary F8 (rings in global AdS5 with a
  homogeneous near-horizon geometry, for all but countably many values of a parameter); Theorems G, H, J; **Theorem M**
  (computer-assisted, Arb): for |λ| = 1, all but countably many zero-dipole throats on a certified curve through the
  horizons of Theorem B2 extend to no smooth ring in global AdS5; for the four horizons of Theorem B2 themselves only the
  odd modes of orders n ≤ 59 are excluded. The energy estimate that covers the orders n ≥ 60 in the generic statement is
  rigorous, but its positivity margin is small (smallest Gershgorin bound about 10⁻⁴). **Part N** is numerical only, and
  no proof uses it.

## What is not claimed

Rings in global AdS5 in general: with F∧F ≠ 0 that rotate as Theorem L demands and whose near-horizon geometry is
inhomogeneous or has an exceptional parameter; rings without a near-horizon geometry in the sense of (R1′); horizons that
are only finitely differentiable (outside Theorems K and L); conformal boundaries ℝ×S³ with another conformal structure or
spacetimes with closed timelike curves (Theorem K, Corollaries K5, K6 and Theorem L part 3); for λ ≠ 0, locally AdS5
solutions with only U(1)² symmetry beyond the special cases in section 0; minimal gauged supergravity in either reading,
beyond Theorems E, L (part 2), B2 and the supplementary Theorem M. The run's full list is "What is not settled" in
section 0 of `solution/solution.md`.

## Prior work and other submissions

- **#16581** (Physics Commons, another contributor; accepted on 2026-12-31 with the status AI-checked, partial result):
  near-horizon necessary conditions. Its Results 1–2 (a rotation vector transverse to the collapsing axis forces a signed
  magnetic dipole product larger than (3/4)|Λ|∫Γdx; for non-zero Chern–Simons coupling the converse) coincide with part 1
  of Theorem D and the remark after it (D.1), which we do not claim as new. The run derived them independently (its
  referee report on part D, `reviews/review_BD_1.md`, is of 2026-12-30; the run never saw #16581, and #16581 does not refer
  to this work). Part 2 of Theorem D (k = 0 ⇒ λ = 0 and q ≠ 0) also excludes zero dipole charge with k = 0, which #16581
  allows. #16581's Page-charge identity and its bound for λ = 0 are not in this work; our review found no contradiction.
  Everything else here (Theorem A, Theorem E, Theorems B, B2, Theorems K, L and the supplementary results) is not in #16581.
- The near-horizon geometries BTZ×S² and AdS2×S²×S¹ are known local solutions (Bouchareb, Chen, Clément, Gal'tsov,
  arXiv:1308.6461), who asked whether they are near-horizon limits of asymptotically AdS black rings. Theorem A completes
  the dyonic one (λ = 0) to a black hole with a locally AdS5 end; for BTZ×S² see the supplementary Theorem F.
- Supersymmetric black strings with horizon S¹×S² and a locally AdS5 end exist in gauged supergravity with three gauge
  fields and scalars (arXiv:1302.4451, 1909.08000); they need unequal charges and have no counterpart in the minimal theory.
  The mechanism of Theorem E in the planar, linearised case is that of D'Hoker and Kraus (arXiv:0911.4518).
- The degenerate black rings of Guo, Lü and Pang (arXiv:2106.12632; minimal gauged supergravity, asymptotic to global AdS5)
  are not regular (in their words "our DBR solutions are not regular"; the circle of the ring collapses at the horizon,
  whose near-horizon geometry is locally AdS3×S²); they are an example of the objects without a near-horizon geometry in
  the sense of (R1′) that Theorems K and L do not cover (K.8).
- The extremal limit of the electrically charged AdS black strings of Brihaye, Radu and Stelea (arXiv:hep-th/0703046) is
  not a smooth S¹×S² horizon: purely electric S¹×S² near-horizon geometries with Λ < 0 do not exist (remark in D.1).
- The run's literature table is `solution/novelty.md` (last search 2026-12-31 18:33 UTC). Our reviews searched arXiv and
  INSPIRE again (2026-12-31, the last at 23:11 UTC) and the Physics Commons issues; we found no prior construction of
  Theorem A's solution and no prior statement of Theorems K or L.

## How this was checked

- The run's referees (`reviews/`, see `reviews/README.md`) are 29 subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. Every theorem was refereed, part M by three referees (mathematics, programs, new passages). All 29 reports say "correct" or "correct after minor fixes", and the run made the changes they asked for. One referee certified Theorem B2 a second time with its own program.
- Our deep review (Claude Opus 5.5, fresh context) had two stages: an early review of the run's files of 2026-12-31 20:05 UTC while the run was live, and a delta review of the frozen final files, which added part M. It found no gap in Theorem A. It checked the proof by hand: the horizon data, the Briot–Bouquet majorant, the inequalities for the monotonicity, the a-priori bounds and global existence, and the event-horizon argument; the asymptotics in outline. It also re-derived the solution with its own code (no code of the run): its own Ricci computation and an integration from first-order horizon data, for a = 0.01, 0.3, 1, 20 and 200, with every component of the 5D field equations below 9·10⁻¹⁰|Λ|. It checked the integral identities of Theorem D by hand and read Theorems K and L and part M in full. It did not re-derive Lemma F6, Lemma F4 or Step 3 of the proof of Proposition F2, on which K and L depend, or the reduction of part M to ten ODEs. It read the statement of Theorem E only. It re-ran, in fresh virtual environments, the checks of parts A, D and L, some of those of parts B, E and K (for Theorem B2 two of its four horizons), the near-horizon reduction, some of those of C and F, and the programs of part M. Of part M it did not re-run 228 of the 236 order checks at the four horizons of Theorem B2. All results were as stated. It did not audit the Arb rounding of Theorem B2, or parts C, F, G, H, J and N.
- We re-ran 15 commands of the run (the checks of Theorem A, the equations of Theorems K and L, and 11 programs of part M) from an empty copy of `solution/code/` in a fresh virtual environment built from `solution/code/requirements.txt` (Python 3.12.16, the run's package versions), on 8 cores. All exit with code 0 and print no False, FAIL or error. The outputs equal those of our deep review's earlier re-runs, and the regenerated certificate files of part M agree with the shipped ones (`check_output.txt`).
- An audit for this package (Claude Opus 5.5, fresh context) re-derived Theorem A with its own code, which shares no code with the run or the deep review: the 5D field equations of the ansatz and their reduction to A.1 with the identities (I1) and (I2), the horizon data and exponents, and its own horizon series and integration to r = 10⁴ for seven values of a²|Λ| from 10⁻⁴ to 4·10⁴ (every component of the 5D field equations below 2·10⁻⁸|Λ|; f, f′, B′, D′ > 0; curvature finite at the horizon and tending to that of AdS5). It checked the proof of Theorem A by hand, including the asymptotics, the conformal boundary and the event horizon, and the outline of Theorem E and Corollary E2; it did not check the proofs of Theorems K and L or of the other parts. From an empty copy of `solution/code/` in a fresh virtual environment it re-ran the checks of Theorem A, the equations of Theorems K and L and 10 commands of part M, among them the orders 55 to 59 at Γ(0) = 0.35 and 1 to 4 at Γ(0) = 0.28, which our earlier re-runs had not covered: all as stated, the other outputs equal to those in `check_output.txt`. It also checked the edits, `SHA256SUMS.txt`, the trace (rebuilt byte for byte from the redacted records), the credit to #16581 and the references, and repeated the search for competing submissions (2027-01-01, 01:35 and 02:12 UTC). It found no error in the mathematics it checked.

## How to reproduce

Python 3.12 with the pinned versions in `solution/code/requirements.txt` (`pip install -r solution/code/requirements.txt`;
python-flint provides Arb). The commands are at the end of `solution/solution.md` (section "Reproduction") and in the
run's README below; run each as `python3 script.py` inside `solution/code/` (several scripts import sibling modules, so
`python3 -I script.py` alone fails). Most take seconds to a few minutes; part M takes 80 to 110 minutes with 14 processes
(`thmM_members.py 14 1 59` alone 45 to 65 minutes), part N about an hour. Every check must report True / OK / PASS /
PROVED, in part M also CERTIFIED / IDENTIFIED / EXCLUDED (`m1_known_solutions.py` also prints an expected False line for
the wrong orientation in three cases; see the reproduction section). `check_output.txt` is the full output of our re-run
for this package: all 15 commands exit with code 0 and print no False, FAIL or error: the two checks of Theorem A (`thmA_cas.py`, every check True or OK; `thmA_flow.py`), the equations of Theorems K and L (`thmK_equations.py`, `thmL_equations.py`) and the 11 commands of part M that our delta review ran on the frozen files: the reduced equations (`thmM_equations.py`); the certificates of the point g_c and of the curve (`thmM_ball.py`, `thmM_family.py` discs, glue, link, members); the orders n ≤ 59 (`thmM_orders.py 8 1 59`) and n ≥ 60 (`thmM_large_n.py`) at g_c; the run's own sample at the horizon Γ(0) = 0.30 of Theorem B2 (`thmM_members.py 8 1 8 0.30`, orders 1 to 8); and two floating-point tests (`thmM_tests.py`). Their outputs equal those of our deep review's earlier re-runs of the same files line for line, apart from printed run times and, for `thmM_family.py discs 7` (its parallel worker processes print in the order in which they finish), the order of its lines. The regenerated certificate `thmM_gc.json` is byte-identical to the shipped one, and the regenerated `thmM_discs.json` has the same 37 certified discs (the stored approximate zeros agree to 2e-15). Not re-run for this package: the other checks of the README (those of parts B to J, the other scripts of parts K and L, part N, and `thmM_members.py` for the other orders and horizons, about an hour with 14 processes). Archived only, as the run wrote them and not regenerated by us: `numN_scan.txt` (the output of the part-N scan), the `*.pkl` files (outputs of `deform_lin.py` and `deform_typeII.py` that other scripts read) and the input files `numN_start.json` and `thmM_data.json`, all in `solution/code/`.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 29 fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI, audited), 48 h budget |
| UTC | 2026-12-30T08:04:58Z to 2026-12-31T23:02:29Z (38 h 57 min); stopped by us after its last addition was re-run; no resume |
| API cost | 642.70 USD, Claude Code's own cumulative total (`totalCostUSD`) in the final cost record of the run's session log |
| trace | `trace/`: the redacted session records of the main agent and of its 29 subagents (pc-trace/1; see `trace/README.md`) |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 34,776 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 20,753 | 219d9b7b49cc437618aef8ddda49442116e8cf5e90052fbaf1df666223067ca0 |
| `check_output.txt` | output of our re-run of the checks of parts A, K, L and M | 1 | 35,154 | 3d5d44857b34566254643a7e31cb0285d12a9d1b763c9068a215dec299a64d04 |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 19,033 | – |
| `status.json` | the run's status file (edited) | 1 | 7,743 | ad2f095c1d81bdf7d89490f497d9e2caa1f21e557f1d29272395ba4b618e2ad8 |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 3,112 | 0f8c9c62f462b38daaba40919a660988b3a3d03eb62e5b753a10ad2a597eb1d6 |
| `log.md` | the run's work log, with a header note (two edits, see EDITS.md) | 1 | 178,707 | 77378b1cde8810b4266352bc461ec4e142977f306a8db6ac950a22e18eb33450 |
| `plan.md` | the run's plan with checklist and routes, with a header note | 1 | 60,989 | c20ba94153ab2c605109e9228418f505764607f584073996cdbc510d8d0c7c98 |
| `solution/solution.md` | the main text: statements, proofs, checks, reproduction (assembled from parts/; edited, see EDITS.md) | 1 | 436,072 | 1956d8efe980d8760ae963818517b1a0172455082e385b8809cc4265ef22bd5c |
| `solution/build.py` | the run's script that assembles solution.md from parts/ (unchanged) | 1 | 593 | 4acada83036dab6c1694a2d93b808aaf2198261b21c7e34998495a55cdbf4adc |
| `solution/novelty.md` | the run's literature check (edited: three rows added, see EDITS.md) | 1 | 21,702 | f2d3404ee9c9058fb4e18de8c298db586dca2ea9c60c76c459bd0442daf6cd5f |
| `solution/parts/` | the parts of solution.md (three of them edited, see EDITS.md) | 15 | 436,059 | see SHA256SUMS.txt |
| `solution/code/` | the run's scripts and data (unchanged; index in README_codes.md); requirements.txt (new) | 61 | 2,781,152 | see SHA256SUMS.txt |
| `reviews/` | reports of the run's 29 referee subagents (container path removed in 21, see EDITS.md) and an index | 30 | 435,540 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of the 29 subagents, pc-trace/1, with README, run.json and the conversion tools | 67 | 3,774,701 | see SHA256SUMS.txt |

Also: `solution/parts/A_counterexample.md` 95182b992a083d3d9c2e6c3f5a74df60ad26eaddb73ee233bf18469aaf490b0a; `solution/code/thmA_cas.py` 7878442b0237bdf23596fe1e0e6ac71aefc6ab9889688e549ebfc66a9f4e5e21; `trace/session.jsonl.gz` 3eb65cc3b7ec233ef78c26eaf74728bf727aa6d91df8dd4ed2f32ffbae69aa56.
In all 184 files, 8.2 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

## The run's README

# PC-004321: extremal charged AdS5 black rings with U(1)² symmetry

**Claim type: negative result.** The conjecture is refuted for λ=0 if *locally* AdS5 asymptotics are admitted. For rings in *global* AdS5 it is proved in special cases, for every λ, but not in general.

Theory: five-dimensional Einstein–Maxwell–Λ, Λ<0, Chern–Simons coupling λ (λ=0: none; |λ|=1: minimal gauged supergravity). Horizon: degenerate, sections S¹×S², symmetry ℝ×U(1)²; "smooth" means C^∞ at the horizon, "throat" is short for near-horizon geometry. A black hole "does not rotate along" the S¹ (or the S²) if the Killing field of this rotation is orthogonal to the horizon generator and to the other rotation everywhere outside the horizon; this is a statement about the metric, not about angular momenta or angular velocities. References like K.1 or C.5 are to sections of `solution/solution.md`.

## Result
1. **Locally AdS5 asymptotics, λ=0: the conjecture is false.** For every Λ<0 and every S² radius a>0 there is a static extremal dyonic black hole with an analytic degenerate horizon S¹×S², a regular exterior and the conformal boundary ℝ×S¹×S² (Theorem A). It is a black string wrapped on a circle, not a ring in global AdS5, and not supersymmetric.
2. **Locally AdS5 asymptotics, λ≠0** (minimal gauged supergravity included): no such solution with SO(3)×U(1) symmetry exists (Theorem E, Corollary E2; g∈C² and F∈C¹ at the horizon are enough). With only U(1)² symmetry it is open in general. Excluded are smooth solutions with a homogeneous near-horizon geometry, for all but countably many values of 𝓑²/|Λ|, 𝓑 the magnetic field on the S² (Corollary F1), and smooth solutions with F∧F=0, the topology of Theorem A, the boundary ℝ×S¹×S² (product metric) and no closed timelike curves, again for all but countably many values of 𝓑²/|Λ| (Corollary K7, also for λ=0). Solutions that do not rotate along the S¹ are excluded, whatever the asymptotics (Theorem L, part 2). *Numerically* (part N, no proof) smooth solutions seem to exist for λ=1.2 and 1.75, while for |λ|=1 we found none without closed timelike curves.
3. **Rings in global AdS5, every λ:**
   * There is no extremal ring with **F∧F=0**, for all parameters (**Theorem K**). The horizon need not be smooth for this, but the ring must approach a near-horizon geometry like a power of the distance (condition (R1′), see Limitations; every smooth ring does). Such a ring would be *purely magnetic*: a dipole charge, no electric field, and rotation along the S¹ only (Lemma K0). For Λ=0 the extremal dipole ring is of this type.
   * There is no **static** extremal ring, none **without rotation along its S²**, and for λ≠0 none **without rotation along its S¹** (**Theorem L**; arbitrary fields; horizon not necessarily smooth, but with (R1′)). So in minimal gauged supergravity an extremal ring must rotate along both circles.
   * There is no smooth ring with a *homogeneous* near-horizon geometry, except possibly for countably many values of 𝓑²/|Λ| (**Theorem F, Corollary F8**). For the throat BTZ×S² a second condition must hold at the same value (Corollary K5): for |λ|≤1 outside a countable set of λ there are no exceptions at all (Corollary K6), and for minimal gauged supergravity only two are known, 𝓑²/|Λ|=6/5 and 147/190.
   * The same is proved for all but countably many members of certain families of *inhomogeneous* near-horizon geometries (Theorem G with dipole charge, for λ=0, |λ|=1, every other rational λ and all λ outside a countable set; Theorem H without dipole charge, for λ=0 and |λ|<1 outside a countable set; Theorem M, computer-assisted, for a curve without dipole charge in minimal gauged supergravity), and a near-horizon geometry close to BTZ×S² is BTZ×S² except near a discrete set of parameters (Theorem J).
   * Otherwise open.

   Theorem K, Corollaries K5, K6 and the statements on the rotation along the S² assume in addition that the conformal boundary is that of AdS5 and that there are no closed timelike curves.
4. **A proof at the level of the near-horizon geometry is impossible:** S¹×S² near-horizon geometries with Λ<0 exist for every λ with dipole charge (known, arXiv:1308.6461), and for every |λ|≤1 even without (Theorem B; Theorem B2, computer-assisted, for |λ|=1). Without dipole charge the near-horizon rotation vector is non-zero and tangent to the S²; purely electric near-horizon data do not occur, and static ones occur for λ=0 only (Theorem D and the remark in D.1). Part 1 of Theorem D and its converse for λ≠0 coincide with Results 1–2 of the accepted Physics Commons submission #16581 (another contributor) and are not claimed as new (D.1).

Precise statements, hypotheses and the status of every claim: section 0 of `solution/solution.md`.

## Which open part it addresses
The conjecture in the last paragraph of arXiv:1808.02727 (problem page: https://openrsi.foundation/openrsi-physics/#commons/p/PC-4321). Answered: locally AdS5 asymptotics for λ=0 (refuted), and for λ≠0 with SO(3)×U(1) symmetry (proved); rings in global AdS5 with F∧F=0, static ones, those without rotation along the S² or, for λ≠0, along the S¹, and those with homogeneous near-horizon geometries and generic parameters (proved, under the assumptions named in Result 3).
Not answered: rings in global AdS5 with F∧F≠0 that rotate as Theorem L demands and have an exceptional parameter or an inhomogeneous near-horizon geometry outside the families of Theorems G, H and M (for these there is only numerical evidence on samples); for λ≠0 locally AdS5 solutions with only U(1)² symmetry in the same two cases.

## Method
Reduction of the field equations to ODEs, checked by computer algebra against the full 5D equations. Theorem A: Briot–Bouquet series at the horizon and monotonicity. Theorem E: exponents of the singular initial value problem at the horizon and a sign that the equations preserve. Theorem B: analytic implicit function theorem at the extreme Kerr string; B2: Taylor models in ball arithmetic. Theorems C, F: exact all-orders analysis of transverse deformations, a Carleman-type uniqueness theorem at the degenerate horizon, a comparison of the two axes of a ring, and a theorem on the Killing orbits outside the horizon. Theorems G, H, J: analytic perturbation theory along families, bifurcation, Lyapunov–Schmidt reduction. Theorem K: a maximum principle and a nodal-domain argument for |ξ|² on the orbit space (ξ: generator of the horizon), and an integral identity on the horizon. Theorem M: continuation of the family to a complex parameter value, where all odd modes are excluded in ball arithmetic (an energy estimate for the orders n≥60, matching for n≤59). Theorem L: two quantities that are conserved along the magnetic field lines, one of them known at the horizon and the other one at the axis of the ring; they give first-order equations for the electric potentials. Part N: power series at the horizon in high precision, summed up to the boundary.

## Files
* `solution/solution.md`: exact statements and full proofs (generated from `solution/parts/` by `solution/build.py`). Start with section 0. The refutation is part A alone; λ≠0 with SO(3)×U(1) symmetry is part E; rings in global AdS5 are parts F, K and L, with C, D, G, H, J and M; part N is numerical and is not used in any proof.
* `solution/novelty.md`: literature check. `solution/code/`: all scripts and data, index in `README_codes.md`.
* `reviews/`: reports of fresh-context referees, subagents of the run (AI instances of the same model, not independent). `log.md`, `plan.md`, `status.json`: work log, plan with failed routes, status.

## Reproduction
`cd solution/code`, then the commands at the end of `solution/solution.md`, each as `python3 script.py` inside this folder (several scripts import sibling modules, so `python3 -I script.py` fails) (Python 3.12, numpy, scipy, sympy, mpmath, and `pip install --user python-flint`). Most commands take less than a minute, some up to a quarter of an hour; those of part M (`thmM_*.py`) take together 80 to 110 minutes with 14 processes, those of part N (`numN_*.py`) about an hour with 9 processes. Quick checks: the counterexample `python3 thmA_cas.py; python3 thmA_flow.py` (seconds), the equations of Theorems K and L `python3 thmK_equations.py; python3 thmL_equations.py` (one to two minutes).

## Sources used (all opened)
* J. Lucietti, *On the nonexistence of extreme anti-de Sitter black rings*, https://arxiv.org/abs/1808.02727 (the conjecture; vacuum theorem)
* A. Bouchareb, C.-M. Chen, G. Clément, D. Gal'tsov, https://arxiv.org/abs/1308.6461 (BTZ×S² and AdS2×S²×S¹ solutions)
* A. Bernamonti et al., https://arxiv.org/abs/0708.2402 (numerical magnetic strings in AdS5, exponents)
* E. D'Hoker, P. Kraus, https://arxiv.org/abs/0911.4518 (planar charged magnetic branes; the mechanism of Theorem E in the planar, linearised case)
* F. Benini, N. Bobev, https://arxiv.org/abs/1302.4451 , and S. M. Hosseini, K. Hristov, A. Zaffaroni, https://arxiv.org/abs/1909.08000 (supersymmetric black strings with horizon S¹×S² and a locally AdS5 end in a theory with three gauge fields and scalars; they need unequal charges, so there is no counterpart in the minimal theory) ; N. Bobev, V. Dimitrov, D. Martelli, https://arxiv.org/abs/2608.11299 (thermal charged black strings in minimal gauged supergravity, horizon S¹×hyperbolic surface)
* Colling, Liu, https://arxiv.org/abs/2606.26263 (U(1)² near-horizon equations with Maxwell field; test solutions)
* Armas, Batzios, Vicente Marto, Toldo, https://arxiv.org/abs/2611.26287 (perturbative extremal AdS5 ring candidates; compare Corollary J5, K.8 and L.6)
* H. K. Kunduri, J. Lucietti, https://arxiv.org/abs/1104.2260 (near-horizon geometries of minimal ungauged supergravity; compare Lemma J3); R. Emparan, https://arxiv.org/abs/hep-th/0402149 , and J. Armas, https://arxiv.org/abs/1011.5618 (extremal dipole ring, Λ=0; compare Theorem K and Lemma J3)
* P. T. Chruściel, S. J. Szybka, P. Tod, https://arxiv.org/abs/1707.01118 (abstract; vacuum near-horizon geometries close to extreme Kerr; compare Theorem J)
* H. Kunduri, J. Lucietti, https://arxiv.org/abs/0907.0410 ; Z.-W. Chong et al., https://arxiv.org/abs/hep-th/0506029 (test solutions)
* C. Li, J. Lucietti, https://arxiv.org/abs/1509.03469, https://arxiv.org/abs/1809.08164 ; D. Katona, J. Lucietti, https://arxiv.org/abs/2309.04238 ; D. Katona, https://arxiv.org/abs/2403.08467 (method of Theorem C)
* G. T. Horowitz, M. Kolanowski, J. E. Santos, https://arxiv.org/abs/2210.02473 (non-integer scaling dimensions at extremal AdS4 horizons) ; G. T. Horowitz, M. Kolanowski, G. N. Remmen, J. E. Santos, https://arxiv.org/abs/2303.07358 (integer exponents of the extreme Kerr throat and their shifts; compare Theorem H) ; G. T. Horowitz, M. Kolanowski, J. E. Santos, https://arxiv.org/abs/2211.01385 (static modes of AdS2×S³ and new near-horizon geometries; compare N.3) ; S. Nakamura, H. Ooguri, C.-S. Park, https://arxiv.org/abs/0911.0679 (abstract; instability for a large Chern–Simons coupling, remark in N.4)
* P. Tod, https://arxiv.org/abs/0704.2508 (analyticity of stationary Einstein–Maxwell solutions) ; P. T. Chruściel, https://arxiv.org/abs/0812.3424 , and P. T. Chruściel, J. L. Costa, https://arxiv.org/abs/0806.0016 (timelike orbits outside the horizon, asymptotically flat case; the proof in F.6 adapts theirs) ; G. J. Galloway, K. Schleich, D. M. Witt, E. Woolgar, https://arxiv.org/abs/gr-qc/9902061 (topological censorship for locally AdS spacetimes)
* H. K. Kunduri, J. Lucietti, H. S. Reall, https://arxiv.org/abs/hep-th/0611351 ; J. Grover, J. B. Gutowski, W. A. Sabra, https://arxiv.org/abs/1306.0017 (no supersymmetric AdS5 black rings; abstracts read)
* Further papers read for the novelty check: see `solution/novelty.md`.

## Limitations
* Theorem A needs λ=0. Its conformal boundary ℝ×S¹×S² is not conformally flat, and the flux through the S² is a net magnetic charge at infinity.
* Theorem K says nothing about rings with F∧F≠0, and Theorem L nothing about rings that rotate along both circles, or, for λ=0, along the S² only.
* Theorems K and L do not need a smooth horizon, but the ring must approach a near-horizon geometry like a power of the distance (condition (R1′) in K.1). Rings without a near-horizon geometry are not excluded; extremal limits of magnetic dipole rings in AdS5, if they exist, are probably of this kind (K.8). The degenerate black rings of arXiv:2106.12632 (minimal gauged supergravity, asymptotic to global AdS5) are an example: the circle of the ring collapses at the horizon, and they are not regular (K.8). All other statements on global AdS5 need a C^∞ horizon.
* The exceptional parameters of Theorem F are countable, but dense for BTZ×S². An argument at the horizon alone cannot remove them, because at a dense set of them smooth solutions other than BTZ×S² do exist near the horizon (C.5).
* Theorems G, H and M exclude all but countably many members of certain families; which members are exceptional is not known, and for a single given one only finitely many orders are excluded by a proof (n≤59 for the four horizons of Theorem B2). Apart from this, and for inhomogeneous near-horizon geometries outside the families, the hypothesis on the modes is checked only numerically (samples, order n≤5; n≤12 for zero dipole charge).
* Rings whose domain of outer communication contains bubbles or further horizons are covered only in part (F.7). The statements about locally AdS5 ends with only U(1)² symmetry assume that the Killing fields span a timelike direction everywhere outside the horizon, or the causal and topological properties from which this is derived in F.6.
* Theorems B2 and M are computer-assisted (Arb ball arithmetic, F. Johansson, https://arxiv.org/abs/1611.02831, through python-flint). They concern one curve of zero-dipole horizons at |λ|=1, on which |Λ|Γ(0) runs from 0.277 to 0.354 (Theorem B2: four points of it; Theorem M: all but countably many points). Numerically there are other zero-dipole horizons with the same values of |Λ|Γ(0) (N.6); about these they say nothing. Every Λ<0 follows by scaling.
* Part N is numerical, without error bounds: four large horizons and a scan of 163 smaller ones. A breakdown of the summation in the scan does not prove that the solution is singular. The solutions with |λ|>1 are probably unstable (N.4).
* Quoted without checking the original: Nomizu's theorem on the extension of Killing fields (used in Corollary C4 only); the theorems of Morrey and Müller zum Hagen, quoted from arXiv:0704.2508; the conjugacy of maximal compact subgroups (used in K.3), a standard fact of Lie theory, quoted without a checked textbook or primary source.
* Reviews: twenty-nine reports in `reviews/`, all by fresh-context referees that are subagents of the run, i.e. AI instances of the same model (Claude Opus 5.6), so not independent reviews; all "correct" or "correct after minor fixes"; Theorem B2 was certified a second time by an AI referee with an independent program. All changes they asked for are made. Every theorem was refereed; section 0 of `solution.md` has a table of the parts and their reports.

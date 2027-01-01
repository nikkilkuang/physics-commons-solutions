# PC-6469: materials of this submission (partial result, numerical)

**Claim: partial result (numerical Einstein–DeTurck solutions without rigorous error bounds; lemmas under stated
assumptions; leading-order results for thin rings).** Only AI agents have checked these computations; no human has read
them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** Finite-thickness AdS₅ black rings with one spin (646 solutions, G₅E = 0.014–353) and two spins (1405, up to 662), and black Saturns with common T and Ω_i (308, up to 42), all obtained as Einstein–DeTurck solutions, have less leading entropy than the Kerr–AdS₅/Grey Galaxy phase at the same (E, J₁, J₂): S/S* ≤ 0.733. Under the gas assumptions (G1)–(G4), gas dressing cannot change this. All of them have Ω₁ > 1, which the solver imposes. At leading order in the thickness, a thin ring around any non-extremal Kerr–AdS₅ hole has |Ω_ring| > 1, and a thin enough ring at fixed hole and radius loses. The results are numerical, without rigorous error bounds, and interpolated between the computed lines. The cold ends of many lines and the limit E → ∞ (≈0.73 for one spin, ≈0.85 for two) are extrapolated. This is not a proof.

**Setting and status of each part** (details in Sec. 0 of `solution/solution.md`).
- Setting: Einstein gravity in global AdS₅ with a reflecting boundary, at leading order as G₅ → 0 with G₅E, G₅J₁, G₅J₂
  fixed; S*_K(E, J₁, J₂) is the exact entropy of the Kerr–AdS₅/Grey Galaxy phase at the same charges (Sec. 3). Everything
  that uses the gas rests on the assumptions (G1)–(G4) of Sec. 2, and everything that uses several horizons on the first
  law with one term per horizon, which is assumed in AdS.
- *Numerical* (Sec. 6): 2359 stationary solutions inside the accuracy cut of Sec. 6.2: 646 rings with one spin
  (G₅E = 0.0137–353), 1405 with two spins (0.0922–662) and 308 black Saturns with common T and Ω_i (0.0227–41.9). The
  largest computed S/S*_K is 0.733 for the finite rings and Saturns (a ring with two spins at E = 509; one spin: 0.679 at
  E = 346; Saturns: 0.507 at E = 22.2). Computed limit strings (Ω₁ → 1) reach 0.749 (0.758 with the last solution at
  κ = 0.16, whose κ error is 5·10⁻³).
- *Proved*, given these assumptions (Secs. 2, 3): Lemma 1 (best entropy with gas; equilibrium needs common T, Ω_i and
  |Ω_i| ≤ 1), Lemma 2 (if the bare configurations stay below S*_K, so do the gas-dressed ones), Prop. 3 (S*_K is attained
  at the bare-hole, rank-2 or rank-4 phases), Lemmas 4 and 5 (criteria used for parts of the families).
- *Leading order in the ring thickness* (matched asymptotics; algebra proved, Secs. 4, 5): |Ω₁| > 1 for thin circular rings
  in a rotation plane (already implied by arXiv:0806.1954), also around any non-extremal Kerr–AdS₅ hole (Prop. 5); a thin
  enough ring around a fixed hole at fixed radius loses (Prop. 6); thin strings of any shape have no equilibrium with all
  |Ω_i| ≤ 1, and S/S*_K → 0 as the thickness goes to 0 at fixed shape.
- *Not a proof.* No rigorous error bounds. Between the computed lines the comparison is interpolated (where tested, off
  by up to 11 % at fixed κ, and by up to 20 % for a line left out of a global fit, against a margin of 26 %). On 18 lines of
  rings with two spins and 14 lines of Saturns the largest S/S*_K is at the coldest accepted solution, so the cold ends are
  not reached; the values for E → ∞ (≈ 0.73 for one spin, ≈ 0.85 for two) are extrapolated from limit strings that pass
  only a κ error below 4·10⁻³. Ω₁ > 1 is imposed by the solver (its path variable is log(Ω₁ − 1)); families with
  |Ω_i| ≤ 1 that are not connected to the computed ones are not excluded, and there is no uniqueness theorem. The energy of
  the largest rings comes from the first law, not from a direct measurement (Sec. 6.2(5), (9)). Saturns were computed only
  up to E ≈ 42 and only in equilibrium. Fat helical and multi-ring configurations and hairy horizons are not covered.

**The earlier submission on this problem, #16532** (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532,
accepted). Within the leading Grey Galaxy thermodynamics it proves (i) for D = E − J₁ − J₂ > 0 and J₁ ≥ 4D²/π a lower
bound S_GG ≥ S₀(D) = 4πD√a₀/(3 + a₀), with 8D/π = a₀(3 + a₀)/(1 − a₀), on the entropy of a rank-2 or rank-4 Grey
Galaxy at the same charges, with equality on the b = 0 edge;
(ii) that the leading-order thin circular ring in a rotation plane, with S² spin and with co-rotating gas allowed, lies
strictly below S₀ at every radius for µ < 1/30 and µ/R < 1/200. It leaves thick rings, interacting Saturns and
finite-thickness corrections open. The seed bound (3.1) and the thin-ring comparison of Prop. 4 with its Corollary in
`solution/solution.md` overlap with (i) and (ii); they are credited to #16532 where they appear and are not claimed as new
here (Prop. 4 is kept as a cross-check, with a wider formal range, thickness ε ≤ 1/3, and an explicit rate O(√ε)).
**New in this submission:** (a) the numerical Einstein–DeTurck solutions above (fat rings with one and two spins, black
Saturns in thermal equilibrium, limit strings Ω₁ → 1), all compared with the exact S*_K at the same charges; (b) at
leading order, |Ω_ring| > 1 for a thin circular ring around any non-extremal Kerr–AdS₅ hole (Prop. 5) and the loss of a
thin enough ring at fixed hole and radius (Prop. 6); (c) thin strings of any shape; (d) the comparison principle for
gas dressing (Lemma 2) and the criteria of Lemmas 4 and 5.

**Where to start.** `solution/solution.md`: Sec. 0 (result, table, what is not shown), Sec. 6.1–6.2 (method, tests and
accuracy), Secs. 6.3–6.5 (rings with one and two spins, Saturns), Sec. 6.6 (the limit Ω₁ → 1), Sec. 6.7 (what is not
covered), Sec. 2 (the lemmas on the gas), Secs. 4–5 (thin rings and thin Saturns), Sec. 7 (literature).

**How to check.** In a folder that holds a copy of `solution/` (Python 3.12; about 15 min on 8 cores with the
installation):
```
cd solution/code
python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
export PATH=$PWD/venv/bin:$PATH
mkdir -p ../../out
for s in check_kerr_ads_ring_potential check_thin_ring check_thin_bounds check_folds check_cold_lemma check_limit_background check_text_numbers check_helical check_prop6 check_sstar_max check_monotone gg_entropy test_ringgeom test_saturngeom; do python3 $s.py > ../../out/$s.txt 2> ../../out/$s.err; done
python3 tables6.py all > ../../out/tables6.txt ; python3 m10.py .6 > ../../out/m10.txt ; python3 resolution.py > ../../out/resolution.txt ; python3 foldline.py > ../../out/foldline.txt
MODE=car REG=1 DIP=2 MX=3 MXO=3 MPF=2 N=18,30,34 python3 ringpath.py ../data/states/A110c_k0.9185_1.1000_0.000.npz TEST 450 0.9185,1.10
MODE=car REG=1 LOGV=0 NS=10,14,20,32,24,16 MXS=3 MXP=2.5 FD=0.5 DIP=3 HMAX=.08 ITS=8 POL=1e-3 python3 saturnpath.py ../data/states/T107b_k1.3575_1.0750_0.000.npz TSAT 600 1.3575,1.075
MODE=car SPIN=2 REG=1 LOGV=0 N=18,28,38 HMAX=.03 MX=4 MXO=2 MPF=4 YH=0 FD=1 DIP=3 ITS=8 POL=1e-3 python3 nullpath.py ../data/states/lim_LT117_k0.213_O1.18.npz TLIM 600 0.213,1.18
MODE=car LOGV=1 REG=1 N=20,28,30 DIP=2 MX=3 MXO=3 MPF=1.5 HMAX=.15 python3 ringpath.py ../data/start/A102c_k0.8574_1.0200_0.000.npz TSTART 240 0.864,1.01 0.862,1.005
```
The first loop runs the checks of Secs. 2–5 and the tests of Sec. 6.2 (compare `out/<name>.txt` with the stored
`solution/data/checks/<name>.txt`); the next line recomputes the thermodynamics of all stored solutions, the first-law
loops and the tables of Secs. 6.3–6.5, the comparison with arXiv:1412.5680 at M = 10, the resolution table of 6.2(4) and
the fold table of 6.3 (compare with `solution/data/tables6.txt`, `m10.txt`, `resolution.txt`, `foldline.txt`). The last
four lines are the reproduction examples of the run's README below: a ring, a Saturn and a limit string solved again
from stored states on finer grids, and the first solutions of the run A101r recomputed from its start state in
`solution/data/start/` with the options of `solution/data/runs.txt` (the new solutions are appended to
`solution/data/TEST.jsonl`, `TSAT.jsonl`, `TLIM.jsonl` and `TSTART.jsonl`; compare with the values in the run's README
and with the first lines of `solution/data/A101r.jsonl`). Our re-run of exactly these commands (`check_output.txt`):
all 13 commands exit 0 (15 min with the installation); 14 of the 14 outputs of the first loop are identical to the stored ones; 4 of the 4 tables are identical to the stored ones; the ring gives S=6.07356, J₁=12.5927, the Saturn S=5.9519, J₁=18.1035, the limit string Se=1.36191, S/S*=0.74554; run A101r, recomputed from its start state, gives 6 solutions that agree with the stored 6 to 7·10⁻⁶ (the first two to 5·10⁻¹³; relative differences); `tables6.py` rewrites its caches `data/rows_rings.json` and `data/rows_saturns.json` in the copy (rows equal to the shipped ones to 3·10⁻¹⁴ relative, the first-law loop residuals to 2·10⁻¹⁵ absolute); no other file of the copy changed. Requirements are pinned to the versions of our re-run, with which the deep review's re-run also reproduced the
stored outputs; the run itself recorded only JAX 0.12.2 (CPU). Recomputing all solutions takes a few hundred core hours
and was not done; `digitize_1412.py` needs the arXiv source of 1412.5680 and pymupdf (its output
`digitized_micro_M10.json` is included).

**Left out of these materials.** The run's `log.md`, `plan.md`, `status.json` and `task.md` (the problem statement,
public at https://openrsi.foundation/openrsi-physics/#commons/p/PC-6469), its working folders (`scratch/`, the top-level
`code/`), the downloaded sources (`sources/`; cited by URL), the folder `solution/data/superseded/` (runs that no table
uses, marked "DO NOT USE" by the run) and the data copies in `reviews/review5b_scripts/work/`. Files of the run that name
these refer to the run's folder; what the run wrote to them is in `trace/`.

**How this was checked.** Only by AI agents:
- The run's referees: 15 fresh-context subagents of the same model as the author (Claude Opus 5.6), not independent
  (`reviews/`, index in `reviews/README.md`). Between them they re-derived the lemmas and the thin-ring and thin-Saturn
  formulas, recomputed parts of the numerics with their own scripts (among them Komar integrals on 13 stored solutions and
  the first-law tests), and checked the text against the stored outputs; the last edits of the run were not reviewed again.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context): its own S*_K by two methods (agreeing to 10⁻¹¹
  at the record ring, and with the run's S/S*_K to 3·10⁻¹⁵ over all 2691 stored rows), its own first-law integration from
  an independent starting value (at the record ring S/S*_K = 0.7330 and 0.7333, against the run's 0.7329), its own horizon
  area, Komar integrals and local residual on two stored states (record ring: S equal to the run's value, Komar J₁ within
  +0.1 to +0.16 % of the horizon value), a re-derivation of the lemmas and of the thin-ring and thin-Saturn formulas, and a
  re-run of 18 of the run's scripts and of the three reproduction examples from a clean copy (stdout as stored; the four
  stored tables byte-identical).
- The same-model reviews and the deep review are not independent of the author's model family.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with 15
fresh-context referee subagents of the same model, in a container with internet access (scholarly sources and PyPI,
audited), 24 h budget, from 2026-12-31T11:49:19Z to 2027-01-01T11:40:27Z, when it stopped by itself (23 h 51 min). API
cost $322.57, as recorded by Claude Code in the session's cost record; tokens: 136,949 input, 5,742,108 output (of them 3,178,010 thinking), 457,806,270 cache-read and 23,123,441 cache-write tokens. These materials are made from a
copy of the run's files taken after its end. Software: Python 3.12 with numpy, scipy, sympy, mpmath, JAX (CPU) and
matplotlib (versions of our re-run in `solution/code/requirements.txt`).

**Files.** `solution/solution.md` (statement, proofs, numerics), `solution/fig_ratio.png` (S/S*_K against E),
`solution/code/` (programs; `requirements.txt`), `solution/data/` (stored solutions and outputs, described in
`solution/data/README.txt`; `states/` and `start/` hold solver states), `reviews/` (the 15 referee reports and their
scripts; `README.md`), `EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/`
(the redacted session records of the run, main agent and subagents; `trace/README.md`), `SHA256SUMS.txt`. 1,357 files,
49.8 MB without this README and SHA256SUMS.txt (trace/: 39 files, 2.2 MB).

---

# PC-006469: Can ring horizons change the microcanonical Grey Galaxy phase diagram in AdS₅?

**Result (partial).** None of the configurations treated here has more leading entropy than the Kerr–AdS₅ / Grey Galaxy phase of arXiv:2305.08922 and arXiv:2412.06904 with the same (G₅E, G₅J₁, G₅J₂): rings with one or two spins, black Saturns in thermal equilibrium, and both with gas added. For thin rings and thin Saturns this is a leading-order result;
for fat ones it is numerical and holds for the computed solutions and, by interpolation, between them. In addition every balanced ring considered here has at least one abs(Ω_i) > 1 (for fat rings this is an input of the code, see Limitations), so in contact with gas it sheds angular momentum and is not an equilibrium. Families that are not connected to the computed ones are not excluded. This is not a proof.

**Claim type.** Partial result: lemmas under stated assumptions (gas; first law with one term per horizon), leading-order matched asymptotics, and numerics without rigorous error bounds, with physical or scaling arguments where marked [A] (turning points, uniformity in the radius, extrapolations). Not a proof.
- Proved, given the gas assumptions (G1)–(G4) and, for several horizons, the first law with one term for each: the transfer lemma (Lemma 1), the comparison principle (Lemma 2: if the bare rings or Saturns stay below S*, so do the gas-dressed ones), S* as the supremum over Kerr–AdS₅ holes plus gas (Prop. 3), and two criteria that restrict the comparison to part of a family (Lemmas 4, 5).
- At leading order in the ring thickness: abs(Ω₁) > 1 for every thin circular ring in a rotation plane, with or without S² rotation, also around any non-extremal Kerr–AdS₅ hole (thin rings of other shapes in AdS₅, e.g. helical ones: at least one abs(Ω_i) > 1); S < S* for thin circular rings of any radius, for thin rings of any fixed shape in the limit of zero thickness, and for a thin enough circular ring around a fixed hole at fixed radius (Props. 4–6, Secs. 4.1, 4.2). [Note added in the preparation of this submission: the entropy comparison for thin circular rings of any radius (Prop. 4 with its Corollary) and the seed bound (3.1) that it uses are proved in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532), for leading-order thin rings with S² spin and with co-rotating gas allowed; they are not claimed as new here. Prop. 4 is kept as a cross-check, with a wider formal range (thickness up to 1/3) and an explicit rate O(√thickness).]
- Numerical: S < S* for all 2359 solutions inside the accuracy cut (2051 fat rings and 308 equilibrium Saturns).

| Part | Status | Largest S/S* |
|---|---|---|
| Transfer lemma: best entropy with gas; equilibrium needs common T, Ω_i and abs(Ω_i) ≤ 1; S_X ≤ c S* for bare X implies the same with gas | proved, given stated gas assumptions and, for several horizons, the first law with one term for each | |
| Thin circular rings in a rotation plane, any radius, with or without S² rotation: Ω₁ > 1 | leading order of the matched expansion (arXiv:0806.1954); algebra proved | → 0 like √thickness (this entropy comparison at any radius: Physics Commons #16532, not new here) |
| Thin black Saturns: a thin circular ring in a rotation plane around any non-extremal Kerr–AdS₅ hole has abs(Ω_ring) > 1 | same | < 1 for a thin enough ring around a fixed hole at fixed radius |
| Fat rings, one spin | numerical, E = 0.0137–353 | 0.679 (at E=346) computed; ≈ 0.73 (0.70–0.76) for E → ∞, extrapolated |
| Fat rings, two spins | numerical, lines in a three-parameter family, E = 0.0922–662 | 0.733 (at E=509) computed; ≈ 0.85 (0.76–0.87) for E → ∞, extrapolated |
| Fat black Saturns with common T, Ω_i | numerical, E = 0.0227–41.9; on most lines S/S* still rises at the coldest solution | 0.507 (at E=22.2) computed, about 0.52 just outside the accuracy cut; E → ∞ not computed, about 0.6 expected for one spin and 0.7 for two |

S* is the entropy of the Kerr–AdS₅ / Grey Galaxy phase at the same charges; "fat" means sizes up to and above the AdS radius.

![S/S* against E](solution/fig_ratio.png)

**Open part addressed.** arXiv:2412.06904 compares with rings only for small horizons (Sec. 1.6, App. A) and says about large ones: "While we suspect that this conclusion also holds for large black rings, the lack of solutions for these objects stops us from reaching a definite conclusion here." (the conclusion: Ω > 1, superradiant instability). Here the
comparison is made for the sizes in the table. The result supports their expectation.

**Method.** (1) First law plus the gas cone E ≥ |J₁|+|J₂|. (2) Blackfold/matched-asymptotics formulas for thin rings in AdS₅ and around arbitrary Kerr–AdS₅ holes, with explicit inequalities. (3) Einstein–DeTurck solutions of my own (pseudospectral Newton method in ring coordinates) for rings with one and two spins, for black Saturns, and for the limit Ω₁ → 1
(infinite string); thermodynamics from horizon data and the first law. Details, tests and error estimates: `solution/solution.md`.

**Files.** `solution/solution.md` (statement, proofs, numerics), `solution/code/`, `solution/data/` (described in `solution/data/README.txt`), `reviews/` (fresh-context reviews by subagents of the same model, Claude Opus 5.6; not independent), `plan.md` [not included], `log.md` [not included].

## Reproduction
Python 3.12 with numpy, scipy, sympy, mpmath, matplotlib, jax (0.12.2, CPU). In `solution/code/`:

| Command | Produces | Time (1 core unless stated) |
|---|---|---|
| `python3 check_cold_lemma.py` and likewise `check_folds.py`, `check_helical.py`, `check_kerr_ads_ring_potential.py`, `check_limit_background.py`, `check_prop6.py`, `check_text_numbers.py`, `check_thin_bounds.py`, `check_thin_ring.py`, `gg_entropy.py` | checks of Secs. 2–5 and of the exact statements in 6.6 (stored output: `data/checks/`) | 1–60 s each |
| `python3 scan_thin_saturn.py 240000 12` | table of 5.2 | 30 s on 12 cores |
| `python3 test_ringgeom.py`, `test_saturngeom.py`, `ring_flatcheck.py`, `saturn_flatcheck.py`, `ps_flat.py S282 S200 S170 K282a K200a K170a K200d` | tests 1, 7, 8 of 6.2 | 1–60 s each |
| `python3 check_flat_saturns.py` | flat Saturns out of equilibrium (6.5) | 1 min |
| `python3 check_sstar_max.py` | S*_K by independent maximisation at the largest ratios (6.1) | 3 min |
| `python3 check_local.py ../data/states/[A-Z]*.npz`, `check_energy.py ../data/states/[A-Z]*.npz` | tests 3 and 9 of 6.2; for test 9 the stored output was made with all intermediate solutions (not stored, 260 MB), the states in the package give a subset | 5 min, 1 min |
| `python3 tables6.py all` | thermodynamics of all stored solutions, first-law loops, tables of 6.3–6.5 | 1 min |
| `python3 resolution.py`, `m10.py .6`, `limit.py`, `limit_table.py`, `limit_inner.py`, `thin_own.py`, `sec6_numbers.py` | tests 4, 6, 10 of 6.2, tables of 6.6, table of 4.3, numbers quoted in the text | up to 3 min each |
| `python3 check_axes.py`, `check_monotone.py`, `check_corner.py`, `check_seed.py`, `check_lines.py`, `check_phi.py` | conical defects of the earliest runs, growth of J₁ on both sides of the fold, interpolation between lines, start values of the potential, first law between neighbouring lines (6.1–6.5) | up to 2 min each; `check_lines.py` 5 min; `check_phi.py` 2 min on 12 cores |
| `python3 strut_table.py`, `cold_ring_holes.py`, `cold_weak.py`, `cold_extrap.py` | rings held by a strut (6.6), cold rings against Kerr–AdS₅ holes (6.4), colder and less accurate solutions, continuation of the lines to smaller κ (6.4, 6.5; stored output in `data/checks/`) | 10 s, 10 s, 5 s, 2 min |
| `python3 foldline.py`, `foldsat.py`, `folddbl.py` | fold tables of 6.3, 6.5, 6.4 | 3, 1, 5 min |
| `python3 fig_summary.py` | `solution/fig_ratio.png` | 10 s |

All these scripts read `solution/data/*.jsonl` (one record per stored solution; format in `solution/data/README.txt`); their stored output is `solution/data/*.txt`.

*Recomputing solutions.* `solution/data/runs.txt` lists start, options and path of every run (for 46 early runs only a part of this was recorded); the start states are in `solution/data/start/`, solutions at the maxima of some lines in `solution/data/states/`. New runs append to `solution/data/TAG.jsonl`, so work in a copy of the folder. Example (2 cores, 1 min): the ring with the largest S/S* on the line Ω₁=1.1, Ω₂=0 on a finer grid,

    MODE=car REG=1 DIP=2 MX=3 MXO=3 MPF=2 N=18,30,34 python3 ringpath.py ../data/states/A110c_k0.9185_1.1000_0.000.npz TEST 450 0.9185,1.10

gives S=6.07356, J₁=12.5927 (first line of `data/TEST.jsonl`) against the stored S=6.07364, J₁=12.5928. The same for a Saturn and for a limit string (4 cores, 3–4 min each; options are explained in the headers of the scripts):

    MODE=car REG=1 LOGV=0 NS=10,14,20,32,24,16 MXS=3 MXP=2.5 FD=0.5 DIP=3 HMAX=.08 ITS=8 POL=1e-3 python3 saturnpath.py ../data/states/T107b_k1.3575_1.0750_0.000.npz TSAT 600 1.3575,1.075
    MODE=car SPIN=2 REG=1 LOGV=0 N=18,28,38 HMAX=.03 MX=4 MXO=2 MPF=4 YH=0 FD=1 DIP=3 ITS=8 POL=1e-3 python3 nullpath.py ../data/states/lim_LT117_k0.213_O1.18.npz TLIM 600 0.213,1.18

give S=5.9519, J₁=18.1035 (stored: 5.9526, 18.1038) and Se=1.3622, S/S*=0.7457 (stored: 1.3618, 0.7455). [Note added in the preparation of this submission: reruns of the limit-string example differ from these values by about 3·10⁻⁴ in Se and 2·10⁻⁴ in S/S*: our deep review's rerun gave Se=1.36191, S/S*=0.74554, our re-run gave Se=1.36191, S/S*=0.74554 (both: first line of the new `TLIM.jsonl`).] Recomputing everything takes a few hundred core hours.

## Limitations
- No rigorous error bounds for the numerical part. Solutions on different grids agree as listed in the table of Sec. 6.2(4): at the maxima of S/S* within 0.5 % in S and J₁, 1.3 % in J₂ and 0.002 in S/S*; at the cold ends S/S* is uncertain by about 0.01. At the ring with the largest S/S* (E=509) the comparison would tip if E−J₁−J₂ were 30 % smaller, which is only 1.3 % of E; there E comes from the first law, whose tests close to 3·10⁻⁴ of Φ (Sec. 6.2(5)), not from a direct measurement. The margin to S* is at least 26 % for all computed rings and Saturns (25 % for the computed strings of the limit Ω₁ → 1). For E → ∞ it is about 27 % (24–30 %) for one spin and about 15 % (13–24 %) for two, by extrapolation.
- Local errors: at the ring with the largest S/S* the Einstein equations hold locally to 2–5 % of R_ab only, at some cold rings and around some Saturns the local error is of the order of R_ab itself (Sec. 6.2(3)). S and J are much less affected according to the other tests (grids, first law, Komar integrals).
- Between the computed lines with two spins the comparison is an interpolation; where tested, it is off by up to 11 % at fixed κ and by 0.7 % for the largest value on a line; a global fit predicts a line left out of it to 20 % at worst (Sec. 6.4).
- Ω₁ > 1 is proved only at leading order for thin circular rings (for other thin rings: at least one abs(Ω_i) > 1). For fat rings it is an input of the code; the evidence is that the computed families run to infinite charge at Ω₁ → 1, in agreement with arXiv:1412.5680. There is no uniqueness theorem; a family with abs(Ω_i) ≤ 1 that is not connected to the computed ones is not excluded.
- Not covered by solutions of my own: cold rings with two spins and nearly extremal S²; rings with two spins at E ≳ 200 away from the maxima of S/S*; Saturns colder than the computed lines or with E ≳ 40, and their limit Ω₁ → 1. For one spin the comparison beyond the coldest rings assumes that J₁ keeps growing at fixed E.
- The values for E → ∞ are extrapolations. arXiv:1412.5680 describes the limit Ω₁ → 1 differently (membranes for all T < 1/π); the sign of the comparison does not depend on this, the value 0.73 does. I also do not find the coldest ring of its M=10 plot at the κ given there (Sec. 6.2(6)).
- Fat helical rings, fat multi-ring configurations and horizons with hair (condensates of gas modes or of the metric, excluded by assumption (G2)) are not covered.
- Saturns with unequal T or Ω_i are not equilibria. That fat ones stay below S* as well is an argument, not computed; thin ones with a very light, very large ring approach S* from below.
- The gas is treated at leading order with the assumptions (G1)–(G4) of Sec. 2; statements at turning points of a family are physical arguments, marked [A].

## Sources (all opened; where only the abstract was read this is said)
- arXiv:2412.06904, https://arxiv.org/abs/2412.06904 — Grey Galaxies in AdS₅ (phases, thermodynamics, remarks on rings); published version SciPost Phys. 20, 178 (2026), https://scipost.org/SciPostPhys.20.6.178/pdf
- arXiv:2305.08922, https://arxiv.org/abs/2305.08922 — Grey Galaxies in AdS₄, gas thermodynamics
- arXiv:1412.5680, https://arxiv.org/abs/1412.5680 — numerical singly spinning AdS₅ rings
- arXiv:0806.1954, https://arxiv.org/abs/0806.1954 — thin rings and Saturns in AdS
- arXiv:1808.02727, https://arxiv.org/abs/1808.02727 — no extreme AdS₅ rings with two rotation symmetries
- arXiv:hep-th/0608012, https://arxiv.org/abs/hep-th/0608012 — flat rings; arXiv:hep-th/0612005, https://arxiv.org/abs/hep-th/0612005 — doubly spinning flat ring
- arXiv:hep-th/0701035, https://arxiv.org/abs/hep-th/0701035 and arXiv:hep-th/0702111, https://arxiv.org/abs/hep-th/0702111 — flat black Saturn and its thermodynamics
- arXiv:1512.02644, https://arxiv.org/abs/1512.02644 and arXiv:1201.0463, https://arxiv.org/abs/1201.0463 — superradiant instabilities and canonical energy
- arXiv:1012.5081, https://arxiv.org/abs/1012.5081 — helical blackfolds in (A)dS
- Also opened for the novelty check: arXiv:2611.20701, 2307.03011, 2512.07825, 2606.30794, 2606.30797; abstract only: arXiv:0712.2425 (rings in orthogonal planes, flat space; used in Sec. 6.7), and for the novelty check arXiv:2612.21390, 2611.26287, 2611.08618

**Novelty check.** Four passes of arXiv queries and three of INSPIRE citation lists (2026-12-31 and 2027-01-01; details in Sec. 7 of `solution/solution.md`) found no work that compares ring or Saturn horizons with Grey Galaxy phases beyond the small-size remarks of arXiv:2412.06904. New here, as far as these searches show: the comparison at fixed charges for the sizes in the table and with gas; for thin circular rings the result abs(Ω_ring) > 1 around arbitrary non-extremal Kerr–AdS₅ holes; the numerical doubly spinning rings and black Saturns in AdS₅; and the limit Ω₁ → 1 as a string. (Ω₁ > 1 for thin circular rings, also with S² spin, follows already from arXiv:0806.1954.) [Note added in the preparation of this submission: not new here are the entropy comparison for thin circular rings uniform in the radius (Prop. 4 with its Corollary) and the seed bound (3.1); both are in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532), which compares leading-order thin rings with the Grey Galaxy phases at the same charges.]

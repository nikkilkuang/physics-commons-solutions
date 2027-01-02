> *Note added for this submission:* Recommendations addressed to the packaging team are removed, and "independent"
> where it describes this check is replaced by "separate" or "separately written" (also in the docstrings of
> `code/` and `stationary/scripts/` and in `stationary/NOTES.txt`); the checks and results are unchanged.
>
> This is our reviewer's report (Claude Opus 5.5). Apart from these changes, three references to our folders and compute
> allocation were generalized. Paths in it are relative to the reviewer's folder; `README.md` of this folder lists what
> is included. `box_final` is the reviewer's hash-checked copy of the run's folder. §3.5: with the run's compiler (Zig
> 0.14.1) the record discussed there replays byte for byte (`../../check_output/zig_record/`).

# PC-3690-astra: separate rigorous re-check of a sample of the computer-assisted certificates

Date: 2027-01-02. Scope: the two marked-plane branch-and-bound forests (Ê₃: 14,963,727 terminal boxes;
Wilson E_(1,0): 19,232,879), the 15 reflection charts, and the stationary-centre bands. Authoritative copy: a hash-checked copy of the run's folder (`box_final` below). All my code, data and outputs are in this directory (`code/`, `data/`,
`out/`, `stationary/`). I treated the run's materials as untrusted data. I compiled and ran its frozen sources only
from copies under `build/` and `rbuild/`, never with the working directory inside `box_final`.

## 0. Bottom line

**No problem was found in any certificate I checked.**

- **Arithmetic (rigorous, complete for the sample).** I re-evaluated every final trace inequality of every sampled terminal
  in Arb ball arithmetic, with exact PSD checks. That is 1,289 inequalities in 887 terminal boxes: 767 of the 799 uniform
  boxes and all 120 targeted boxes, the rest being code-2 contraction leaves.
  - All hold.
  - In every one the guarded binary64 margin is below the true margin, by 2·10⁻¹⁰ to 2·10⁻⁸.
  - This includes the smallest recorded margin in the 6.7 M replayed terminals: 7.2·10⁻¹¹ float, 3.4·10⁻⁹ rigorous.
- **Separate re-derivation (rigorous where conclusive).** My own Arb checker uses my own energy lower bound, the "omitted
  charges ≥ 0" tail, and my own geometry. It does not use the parity-quota or bank rows. Results:
  - 210/210 reflection-chart boxes PASS;
  - 549/799 uniform marked boxes PASS (256/400 Ê₃, 293/399 W);
  - 95/120 targeted boxes PASS, including all 40 nearest the D5/D5* orbits and 55 of the 80 smallest-margin boxes;
  - none contradicted. The rest are INCONCLUSIVE because my tools are weaker (no parity-quota rows, bisection only), not
    because a contradiction was found (§3.3).
- **Guards.** On the trace-test path (mixture, direct and grouped vertex tests) they are valid upper bounds on the rounding
  error, with 2–3 orders of magnitude to spare (§4).
- **Bug fixes.** Both were fixed at every effective site, and all affected outputs were regenerated before the files that
  depend on them. Some theoretical-only weak spots remain (§5).
- **Stationary bands.** The final arithmetic and the spectral certificate are rigorous, giving a margin of 2.0016·10⁻⁵.
  The e_k shell bounds and the R reconstruction were not redone (§6).
- **A claim to correct.** Byte-for-byte replay is not universal: 1 of 805 marked records gives a different but also complete
  tree (§3.5).

## 1. What one certificate claims (reconstructed from solution.md, marked_domain.md, marked_arithmetic.md, marked_energy_supports.md and the code)

**Energy formulas at s = 5/2.** H is the physical metric and G = H⁻¹. Vector sums run over v ≠ 0 up to sign,
including non-primitive vectors. Plane sums run over all rank-2 sublattices, i.e. saturated planes P with multiplicity σ₁(j)
at area j·A(P). The formulas are:

- ξ(5)ξ(4) Ê₃ = Σ_v [J₁(πH[v]) − J_{3/2}(πH[v])/4] + Σ_v [J_{3/2}(πG[v]) − J₁(πG[v])/4] + Σ_{L⊂(Z⁵,G)} (2/A) J₄(2πA) + Σ_{L⊂(Z⁵,H)} (2/A) J₋₁(2πA) − 5/8 − ξ(2)(1/5 + c) − ξ′(2).
- ξ(5) Ê₁ = Σ_v [J_{5/2}(πH[v]) + J₀(πG[v])] − 1/5 − c.
- W = ζ(5)(Ê₁ + (π/15)Ê₃), with c = (γ − log 4π)/2 and J_u(x) = x^{−u}Γ(u,x).

I re-derived these and reproduced the anchors to about 4·10⁻¹⁰ with truncated sums (`code/anchors_check.py`, `out/anchors_own.json`).

**Truncation and tail bound.** The run and my checker use the same one. Every kernel that occurs is positive, decreasing and
convex where a competitor can have its charges (vectors q ≥ 79/64 > 2/π, planes A > 0). So the sum over any finite set of
charges is a lower bound for F, and tangent lines K(q) ≥ α − βq give linear lower bounds in G. The run's tables round α down
and β up at unit 2⁻²⁵ ("Dropping positive omitted charges is valid", marked_energy_supports.md). My checker keeps vectors with
q ≤ 8 and planes with A ≤ 3.2 on both sides. Dropping the rest loses 1.6·10⁻⁵ (Ê₃) and 3.5·10⁻⁶ (W) at D5*
(`code/tail_probe.py`). No analytic tail estimate is needed, because the omitted terms are ≥ 0.

**Marked-tree box.** The coordinates are x = (p₀..p₄, N₀₁..N₃₄), with G = Nᵀ diag(p) N, N unit upper triangular, and det G = 1.

- Root: p₀∈[1.21875,1.512], p₁∈[.91,1.405], p₂∈[1,1.196], p₃∈[.75,.98], p₄∈[.5625,.8205]. Shears are in [−½,½], with N₀₁,N₁₂,N₂₃,N₃₄ ≥ 0.
- Each box carries "need" bits for the live objective/orientation pairs: H = G (side 0) or H = G⁻¹ (side 1). The Ê₃ forest uses bits 0,1 and the Wilson forest bits 2,3.

A terminal box certifies this: for every live bit, the box contains no metric that satisfies all competitor hypotheses and
F(H) ≤ v⁺. Here v⁺ = 68.831070127 (Ê₃) and 26.231529092 (W), each just above the D5*/D5 value. The hypotheses are:

- both systoles > 79/64 (Ê₃) or 159/128 (W), and > 4A⁴/9;
- least area A = √(p₀p₁) ∈ (151/128, 327/250), attained by e₀∧e₁, with no smaller plane on either side;
- p₁ ≥ ¾p₀, p₂ ≥ 1, p₃ ≥ ¾p₂, p₄ ≥ ¾p₃;
- paired trace tr(C⁻¹H) + tr(CH⁻¹) > 10.76 for all 13,877 integral D5/D5* centres C. I verified all of them as D-type in exact arithmetic;
- the mirror inequality H[u] + λ²H⁻¹[w] > 4λcosh(3/(10√2)) for primitive u,w with |u·w| = 2;
- the parity-space rank quotas of marked_domain.md.

Exit codes:

- 1: empty after contraction;
- 2: geometric contractions;
- 3: systole probe;
- 4: geometric certificate (D-centre, mirror, inherited);
- 5: all bits closed by inherited, bank or first supports;
- 6: LP mixture.

Every energy or mixture closure ends in one inequality (an "S line"):

  max over the box ∩ {det = 1} of tr(T₀G) + tr(T₁G⁻¹) + Σ_j a_j log p_j + Σ_k a_{5+k} N_k < c,

with T₀, T₁ PSD. The energy part is a tangent-table support with the same structure as above. The mixture part is a
nonnegative combination of necessary rows: length and area floors, D-centre traces, mirrors, and box-local affine rows
(type 3, e.g. the parity-space quotas).

**Reflection-chart box.** The chart coordinates (z,t) ∈ Z⁴×Z give a 10-dimensional box: 4 free log-pivots and shears 01,02,03,12,13,23.

- The box metric is G = Nᵀ diag(p) N.
- The physical lattice is the parity sublattice {t ≡ b·z mod 2}, with basis B = [e_i + b_i e₄ (i<4), 2e₄].
- The physical metric is H = 4^{−1/5} BᵀGB. I checked this convention: all 622 chart-0 centre tensors are integral D-type through my B.

A terminal box certifies that no midpoint P in it satisfies all of:

- F(P) ≤ v⁺ + M r₀⁴/24, with allowance 10773/80000 (Ê₃) and 4023/80000 (W);
- q_P ≥ 19/16 on both sides;
- A_P ≥ 19√3/32;
- J(P) ≥ 6 + (119/25)/cosh(r₀/√2) for every D centre, with r₀ = 3/10.

## 2. Method of my checker (separately written; Arb ball arithmetic, python-flint 0.9.0, 96-bit)

Code: `code/energy_arb.py`, `code/iv2.py`, `code/iv3.py` (the marked trees), `code/iv_chart.py` (the charts), `code/check_recorded.py`.

- **Own energy lower bound.** For each charge I take a tangent line at a proposal point on a 1.0005-ratio grid. I compute α
  rounded down and β rounded up in Arb from my own kernels. Planes enter by AM-GM, A ≤ tr(gQ)/(2√det Q). Together these give
  F − v⁺ ≥ C − tr(TG) − tr(SG⁻¹), with T,S PSD built as exact Gram products in Arb.
- **Own maximiser.** Each row of N and each column of N⁻¹ is affine in each single shear, and p, 1/p are convex in log p.
  So for PSD T,S (plus any linear term in log p and the shears) the maximum over the det-1 box is attained at one of the
  1024 shear corners times a vertex of the det-1 log-pivot polytope. I evaluate all of them in Arb and round up.
- **Geometric rows.** I use the same maximiser on necessary rows: vector floors, D-centre traces, mirror traces, and least
  area by the AM-GM upper form. I also contract the pivot box in Arb. Floats (numpy, scipy HiGHS) only propose tangent
  points and nonnegative LP weights, quantised to 2⁻²⁴. Acceptance is a fresh Arb evaluation.
- **Subdivision.** If a box is not closed, I bisect it, with budget 60 sub-boxes and depth 14. The result is PASS if every
  piece closes, INCONCLUSIVE otherwise. FAIL would mean a rigorous contradiction with the run's claim: a point shown in Arb
  to satisfy all hypotheses with F ≤ v⁺. My checker cannot produce FAIL. It can only fail to close a box, so a wrong claim
  by the run would show up as INCONCLUSIVE and be investigated. The falsification search in §3 covers that case.
- **Not implemented.** My checker does not implement the parity-space quota rows or the run's bank and inherited supports.
  It uses only the hypotheses listed above, minus the parity quotas.
- **Re-evaluation of the run's own final inequality (`check_recorded.py`).** My instrumented replay writes every S line.
  For each one I check T₀,T₁ PSD exactly (all 31 principal minors, rational arithmetic; 'pd' via Arb LDL) and re-evaluate
  the maximum in Arb on the recorded box. This tests the binary64 arithmetic and the a priori guards. It does not test the
  derivation of (T, c).
- **Instrumentation.** The patch is passive. It adds a hook before `return true` in Frame::direct and MarkedVertices::check,
  and a per-terminal line in visit(). Every replay I compared is byte-identical to the stored record except one (§3.5).

## 3. Results

### 3.1 Samples

- **Uniform sample, marked trees.** 400 terminal indices per forest drawn uniformly from the joined records' .tsv tallies
  with seed 20270102 (`code/sample_terminals.py`, `data/sample_uniform.json`). The tallies reproduce the run's totals:
  Wilson 19,232,879 and Ê₃ 14,963,727 terminals. The sample covers 715 records (361 Wilson, 354 Ê₃).
  - I replayed all 715 with the instrumented frozen builds (g++ 11.4, the archived flags). 714 are byte-identical in
    stdout summary, .tsv and frontier .bin. The exception is §3.5. I excluded its one sampled box, leaving 799 boxes: 400 Ê₃ and 399 W.
  - Those 715 records contain 6.74 M terminals (2.96 M Ê₃, 3.79 M W), each with its recorded float margin.
- **Targeted sample.** 60 boxes per forest, taken from the terminals of the 715 replayed records (`data/sample_targeted.json`):
  - the 40 smallest recorded positive margins;
  - the 20 energy-certified boxes with the smallest paired D-centre trace (closest to the D5/D5* orbits; trace 10.106 to 10.145; the competitor floor is 10.76);
  - the 10 boxes with the smallest trace overall. These coincided with the previous group.

  I replayed the 90 records involved with IV_WANT. All 90 are byte-identical.
- **Reflection charts.** One seeded record per chart (seed 20270102), replayed byte-identically (log, .txt, .bin, .samples).
  I took 14 seeded terminals per chart, 210 in total, by type: 152 energy (5), 23 geometric contraction (2), 17 D-centre (4), 16 systole (3), 2 empty (1).

### 3.2 Re-evaluation of the run's own final inequalities in Arb (all sampled boxes)

| sample | boxes | boxes with S lines | S lines | PASS | FAIL | smallest float margin → Arb margin | Arb − float margin |
|---|---|---|---|---|---|---|---|
| uniform | 799 | 767 | 1,115 | 1,115 | 0 | 3.54e-6 → 3.54e-6 | +2.2e-10 … +1.9e-8 |
| targeted | 120 | 120 | 174 | 174 | 0 | 7.17e-11 → 3.39e-9 | +4.7e-10 … +1.4e-8 |

- **PSD check.** T₀ and T₁ are positive definite in 1,285 S lines. In the other 4 they are exactly PSD of rank one: pure mirror
  rows u uᵀ and λ²w wᵀ. My first LDL test flagged those 4 as "not PD". The exact principal-minor test clears them (`out/recorded_recheck4.jsonl`).
- **Boxes without S lines.** The 32 uniform boxes without an S line are code 2 (geometric contraction). There is no trace inequality to re-evaluate in them.
- **Guards are conservative.** In every one of the 1,289 S lines, the rigorous margin exceeds the run's guarded binary64 margin.
  So no recorded floating-point decision is wrong. The tiniest recorded margin, 7.2e-11 (Ê₃ box 1670 of
  `third/continuation/parts/5a/5ae48e63…2cd5ed/part_0000024`), is 3.4e-9 in Arb. My separately written checker also closes that box.

### 3.3 Separate re-derivation (own energy bound, own geometry, Arb)

I ran checker v3 with a budget of 60 sub-boxes on the pre-contraction box. Pass 1 used fix (i) of §3.4. Its
INCONCLUSIVE boxes were rerun as pass 2 with fix (ii). Results per run exit code are PASS/total.

| forest | all | code 2 | code 4 | code 5 | code 6 |
|---|---|---|---|---|---|
| Ê₃ uniform | **256/400** | 11/15 | 63/81 | 71/102 | 111/202 |
| W uniform | **293/399** | 14/17 | 83/103 | 58/80 | 138/199 |
| Ê₃ targeted | 43/60 | – | 21/22 | 9/13 | 13/25 |
| W targeted | 52/60 | – | 26/29 | 8/9 | 18/22 |
| reflection charts | **210/210** (final code) | | | | |

- **No contradiction anywhere.** All non-PASS boxes are INCONCLUSIVE: 250 uniform and 25 targeted. My checker has no FAIL
  outcome (§2). The rigorous FAIL outcome exists only in §3.2, where it never occurred.
- **Near-orbit and small-margin boxes.** All 40 near-D energy boxes PASS. Of the 80 smallest-margin boxes, 55 PASS,
  including the 7.2·10⁻¹¹ box.
- **Per-box records.** Each box is listed with its run margin, the Arb margin of the run's inequality, my status and pass, my
  sub-box count and my rigorous top-level pure-energy lower bound of F − v⁺ in `out/per_box_uniform.tsv`,
  `out/per_box_targeted.tsv` and `out/check_charts_final.jsonl`.
- **Why INCONCLUSIVE is not evidence of an error.** Over the whole box, my rigorous pure-energy bound of F − v⁺ is positive in only
  24 of 799 uniform boxes. Almost every terminal box needs the geometric hypotheses. The INCONCLUSIVE boxes are larger
  (median level 28 against 30), and 84% of their run certificates carry an affine part, i.e. box-local rows of type 3 such as
  the parity-space quotas (69% for PASS). My checker does not implement the parity-space quota rows, and it can only prove
  unions of geometric exclusions by bisection in 15 dimensions.
- **Falsification search (`code/falsify.py`, not rigorous).** I drew 300 random det-1 points in each pass-1 INCONCLUSIVE pre-box
  (420 boxes, a superset of the final 275) and 300 in the sub-box where my checker stopped: 246,181 points. At each point I
  evaluated the checkable hypotheses (pivot order and least-area range, no smaller listed plane, systole > max(Qs, 4A⁴/9) on
  both sides, trace > 10.76 against all 13,877 centres) and, where they held, my truncated F.
  - **None of the points satisfies the hypotheses.** Rejections: systole 138,857, pivot/area range 93,237, least area 13,820, D trace 267.
  - **The search has low power, though.** The same search on 60 random PASS boxes (seed 20270104, 18,000 points) also accepted
    nothing. The set where all the geometric hypotheses hold is evidently very thin, if not empty. So the search shows
    only that the INCONCLUSIVE boxes look like the PASS boxes. It cannot find a thin counterexample region. The rigorous
    evidence for those boxes is §3.2.
- **Larger budget.** 36 random pass-1 INCONCLUSIVE uniform boxes were rerun with a budget of 240 (seed 20270103, before
  fix (ii)): 8 PASS, no FAIL. 6 of those 8 are still INCONCLUSIVE after pass 2, which would raise the uniform total to
  555/799. I do not count them in the table.
- **Checker versions.** Two variants with more LP rows and geometry-first bisection (v6/v7, `code/iv6.py`, `code/iv7.py`) closed
  1 of 6 trial boxes before fix (ii) and were not used.

### 3.4 Two bugs in my own checker, found and fixed

**(i) Soundness bug.** My Arb maximiser skipped NaN entries, and an all-NaN evaluation then read as an enormous slack.

- The NaN came from planes with zero tangent weight. Their area exceeds the 3.2 cut-off at a re-linearisation metric, and
  they gave 0/0 in the AM-GM Cholesky factor.
- On the first pass this wrongly accepted some sub-boxes: 17 marked PASS results carried absurd slacks, and one chart box
  (chart 7, terminal 4862) was affected without an outward sign.
- Fix: any non-finite entry now rejects (`code/iv2.py`, `code/iv_chart.py`).

**(ii) Lost power.** With (i) fixed, every re-linearised tangent row was rejected, so my checker lost power.

- Fix: zero-weight planes are now skipped (they contribute nothing), and the Schur factor is computed without cancellation (`code/iv3.py`).

**What was rerun.** I discarded every first-pass marked result (`out/check_uniform_before_nanfix.jsonl`) and recomputed all
of them with fix (i). The PASS results in §3.3 come from code with fix (i) and are sound. The INCONCLUSIVE boxes were then
rerun with fix (ii) as pass 2; the `my_pass` column of the per-box TSVs marks them. I reran all 210 chart boxes with the
final code (`out/check_charts_final.jsonl`). `check_recorded.py` uses arb max and never had this flaw, so §3.2 is unaffected.

### 3.5 Reproducibility: one record does not replay byte for byte

`marked_tree/continuation/parts/24/2487d637…5b3b/part_0000008.json` (Wilson, tag convex7, source first_sweep/part_000148.bin)
replays to a different tree.

- For root 13, the stored tally has 9,797 nodes; my instrumented and my uninstrumented build (g++ 11.4, archived flags) both give 9,861.
- The summary counters differ too: hull_calls 8,561 against 8,593, bank_pass 17 against 14.
- Both trees close all 6 roots with an empty frontier, and the stored files match their recorded digests.

My replay's tree is a separate, complete tree for the same source boxes, so the conclusion for that record still stands.
A likely cause is a last-bit difference in a libm `std::log` used only in proposal code (pivot_marked_hull.hpp:139–140,
pivot_marked_engine.hpp:100, pivot_mixed.hpp:117), not in the guarded tests. I did not confirm this, because I do not have
the run's zig/CPU environment.

Consequence: "every report and frontier reproduces byte for byte" is not true in general. Across this check it held for
804 of 805 replayed marked records and 15 of 15 reflection records. The earlier review had 202 of 202.

## 4. Audit of the a priori error analysis (marked_arithmetic.md) on the trace-test path

I followed one complete acceptance path against the archived code (convex7 build): building the mixture
(`pivot_marked_hull.hpp`, combine), the direct vertex test (`Frame::direct`, `pivot_cover.cpp`) and the grouped vertex
test (`MarkedVertices::check`, `pivot_marked_vertices.hpp`). I use u = 2⁻⁵³ and γ_n = nu/(1−nu) (Higham, Thm 3.1/3.4:
|fl(Σx_i) − Σx_i| ≤ γ_{n−1} Σ|x_i|, and similarly for dot products).

- **Row products and operation counts.** The grouped rows use 15,10,6,3,1 (N rows) and 1,3,6,10,15 (N⁻ᵀ rows) products,
  matching `ends[] = {0,15,25,31,34,35,36,39,45,55,70}`. Off-diagonal entries carry their factor 2 before multiplication,
  and each row value is a ≤ 15-term accumulation of products of two row entries and a tensor entry.
- **Row error against the guard.** Shears are ≤ ½ and triangular-inverse entries < 1.69, with error < 4·10⁻¹⁵ by the signed
  path estimate. The rounding error of a row value is then ≤ γ₁₇·2·mass ≈ 3.8·10⁻¹⁵·mass, plus ≈ 1.4·10⁻¹⁴·mass from the
  inverse entries. The additive row guard is 2⁻³⁷·mass (scalar) or 2⁻³⁶·mass (grouped), i.e. 7.3·10⁻¹²·mass or 1.5·10⁻¹¹·mass.
  It exceeds the bound by a factor of about 400 or more.
- **Pivot inflation.** The vertex pivots are inflated by the relative factor 2⁻⁴⁴ ≈ 5.7·10⁻¹⁴. That exceeds the ≈ 5u in the
  computed dependent pivot and the γ₁₀ of the final 10-term positive sum.
- **Affine part.** The guard 2⁻³⁵·(1+Σ|a|) covers the ≤ 8·10⁻¹⁴·Σ|a| error of the log terms. This error includes `marked_log`:
  a degree-41 atanh series with r = 51/149, truncation 2r⁴³/(43(1−r²)) ≈ 10⁻²¹ and rounding < 10⁻¹⁴, as stated.
- **Mixture.** There are < 280 rows, with weights quantised to exact multiples of 2⁻²⁴. Each product and entry sum has error
  ≤ γ₂₈₁ ≈ 3.1·10⁻¹⁴ times the gross mass M. The diagonal increment 2⁻³⁷M ≈ 7.3·10⁻¹²M exceeds 5γ₂₈₁M, so by the
  dimension-5 row-sum (Gershgorin) bound the computed tensor dominates the exact mixture in Loewner order. The cutoff
  diminution 2⁻³⁶(B+M) likewise covers the intercept and affine errors.
- **Verdict.** On this path the stated guards are valid upper bounds on the accumulated rounding error, by 2–3 orders of
  magnitude. That agrees with §3.2: on all 1,289 sampled S lines the guarded binary64 margin was below the Arb margin, by
  2·10⁻¹⁰ to 2·10⁻⁸.
- **Caveats.** PSD-ness of the computed tensors holds by construction, through the diagonal increment. It is never asserted
  at run time, though my exact test confirms it for every sampled S line. I did not audit line by line the guards for the
  lower-length quota rows (§"Lower-length quotas": 10⁻⁷ added against < 10⁻⁸), the affine trace contractor, or the
  short-vector enumeration padding. I read those derivations, and the stated margins are at least 10×, but I did not check them against the code. The
  outputs of those steps (affine rows and contracted boxes) enter my §3.2 re-evaluation as given, and are separately
  checked only where my own checker PASSes a box.

## 5. The two interval bugs fixed mid-run (log.md 14:34Z, 14:40Z)

These bugs are in the Python Arb proofs of the curvature and Hermitian-local lemmas, not in the C++ trees.

**Bug (a), log 14:34Z.** `val != 0` on an Arb ball is "certainly nonzero", so monomials whose enclosure contained 0 were
dropped. It was fixed to `not val.is_zero()`.

- Effective sites, all fixed: hermitian_local_jets.py:106 (fixed 14:33:59), and check_axis_functional.py:23,
  audit_reflection_quartic.py:100, audit_hessian_displacement.py:132 and paired_heat_verify.py:56 (all 14:35:39).
- polar_proof.py:66 still has the old pattern. It is harmless because its coefficients are exact rationals.

**Bug (b), log 14:40Z.** verify_spectral.scaled treated unspecified orders as −1, while the reflection chord uses orders up
to 6. The corrected dispatch is right: I checked orders 1, 4, 1.5, 2.5, 0 and −1 by hand. The log records that all 84
order/argument pairs were checked against direct Arb Γ(s,x).

**Regeneration.**

- The affected records were regenerated 14:35:58–14:36:44 and installed at 14:41:06.
- The downstream `hypotheses_{Wilson,E3}.json` date from 19:18, and all 20 of their antecedent hashes match the post-fix files.
- The pre-fix curvature bounds (199.0813468, 530.2145001, 148.0065692, 398.0511914) and the corrected ones (199.0813381,
  530.2144192, 148.0065691, 398.0511900) are both below the constants used downstream (200, 531, 149, 399). The two cubic
  checks still hold (132.5 < 133, 393.19 < 394).
- So no certificate that the final argument uses was left un-regenerated, and the fix changed no downstream decision.

**Residual, theoretical-only risks (none is known to bite).**

- check_convex_heat.py:50, audit_convex_heat.py:73 and verify_spectral.py:90 drop zero-straddling negative terms. An assert
  at verify_spectral.py:49 protects the last. audit_convex_heat.py has no assert of its own and feeds the convex7 table.
- `max(...).upper()` over overlapping balls at hermitian_local_jets.py:74 and critical_three_audit.py:121.
- check_conditional_centers.py:92 accepts `overlaps` as if it meant ≥.
- Some `bool(arb)` truthiness tests.

**Bookkeeping gaps.** Six heat scripts were edited at 15:23:49 with no log entry, and install_curvature_records.py was
modified at 14:47, after the install. Many pre-fix antecedents are re-covered only by audit_heat_filters.

## 6. Stationary-centre bands (~2·10⁻⁵ margin)

A separate fresh-context pass (`stationary/NOTES.txt`, `stationary/scripts/`, `stationary/out/summary.json`, about 40 core-minutes) covered all 32 band records.

**What one record claims.** On the band s = tr(X+X⁻¹) − 10 ∈ [s₀,s₁] around D5* (rev 0) or D5 (rev 1), under the
sublevel floors (lengths ≥ 1.0039, areas ≥ 1.00195 on both sides) and the two centre gates:

  Φ(X) = F(H) + τ·dF/dt ≥ L = B_lo + e + (R₀ − Σ|R_a|b_a) + d.

At a stationary point Φ = F, so F ≥ L > v⁺.

**Rigorously re-verified here.**

- The final sum L − v⁺, in exact rationals, with a separate moment-loss bound. My loss is ≤ the record's in every record.
- The spectral inequality h(X) ≥ d on every band, by a separate exact Bernstein certificate: 3,403,588 nodes, 0 open.
- The offset B, recomputed in Arb from the heat multipliers. My ball lies inside the record's interval in all 32.
- The inner-ball and distance arithmetic.

**Margins.** L − v⁺ lies between **2.0016·10⁻⁵** (Ê₃, rev 0, band [.039,.14]; record 2.001599·10⁻⁵) and 2.0925·10⁻⁵.
Next smallest is W, rev 1, [.44,.56] at 2.0017·10⁻⁵. This is a small but real margin: every arithmetic step I recomputed
is exact or outward-rounded, with errors ≤ 10⁻¹².

**Not re-verified.**

- The scalar shell bounds e_k and the unmarked sign certificates (an Arb branch-and-bound over (y, ẏ)).
- The conditioned rate envelope.
- The exact rational reconstruction of R: shell-mean tables, identity rows, Gram bases and centre-gate polynomials. These were checked only numerically; G(X) ≥ 0 held at 64 record/point pairs, with the marked slack ≈ 5·10⁻⁶ tight.
- External lemmas: the heat identities, sublevel floors, centre gates and radial positivity.

The ≈ 2·10⁻⁵ margin therefore rests on the e_k and R reconstruction, which I did not redo.

## 7. Compute, seeds, files

**Seeds.**

- Uniform terminals: 20270102.
- Reflection records and terminals: 20270102.
- Falsification points: 20270102, mixed with the ordinal.
- Budget-240 subset: 20270103.
- Shuffling only reorders the processing.

**Compute.** About 2.5 h wall-clock (01:07–03:35Z), all on one shared compute node, and about 29 core-hours in total:

| task | core-hours |
|---|---|
| marked replays (uniform) | 7.0 |
| marked replays (targeted) | 1.3 |
| separate marked checks, final (passes 1 and 2) | 8.8 |
| discarded pre-fix pass | 3.1 |
| chart replays and checks (three runs) | 0.3 |
| falsification | ≈1 |
| budget-240 run | 0.65 |
| stationary | 0.7 |
| smoke tests, variants and the recorded-inequality re-check | ≈2 |

From 02:20Z I capped myself at 12 single-threaded processes, at the operator's request.

**Files** (all under this directory):

- `code/`: all scripts, and `build/`, `rbuild/` (copied frozen sources, the instrumentation patch and compiled binaries).
- `data/`: the samples (`sample_uniform.json`, `sample_targeted.json`, `reflection` sample in `rclean/reflection_sample.json`), tangent tables, and the T lines of all replayed records (`all_T_lines.json`).
- `out/per_box_uniform.tsv`, `out/per_box_targeted.tsv`: one row per box.
- `out/check_*.jsonl`: full checker records.
- `out/recorded_*.jsonl`: Arb re-evaluation of every S line.
- `out/falsify_*.jsonl`.
- `out/replay_*.log`: byte-comparison records.
- `stationary/`: the band check.

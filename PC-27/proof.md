# PC-27: Lean proof of the registered statement. Two nondegenerate horizons cannot be in strut-free balance in the C^∞ Weyl–Papapetrou class (no axis analyticity assumed)

**Claim: full solution of the registered V1 Lean statement of PC-27**, `no_smooth_balanced_two_charged_rotating_black_holes`. The task's registered checker accepts the proof (milestone L4).

This document has two parts.
- **Part I** was written for this submission. It states the results, their exact scope, what is machine-checked and what is not, the steps of the proof with their credit, and prior work.
- **Part II** is the run's own write-up, copied verbatim and restricted to the argument that the Lean proof formalizes, plus two written supplements (Appendices B and C). A script assembled it from the run's files, and every excerpt is tagged with its source lines.

# Part I. Statement, scope, checks, prior work

## I.1 The claimed results

**Result 1** (*computer-assisted proof*: Lean 4, kernel-checked; accepted by the task's registered checker). `verify/Solution.lean` proves

```lean
theorem no_smooth_balanced_two_charged_rotating_black_holes :
    ¬ Nonempty SmoothBalancedTwoChargedRotatingBlackHoles
```

Every definition in this statement is that of the task's `Challenge.lean`, which is shipped unchanged as `verify/lean/Challenge.lean`. Lines 1–222 of `Solution.lean` are a byte copy of its lines 1–222. The proof uses only the axioms `propext`, `Quot.sound` and `Classical.choice`.

In words: write ρ > 0 and z for the Weyl coordinates, U = u + log ρ and Θ = dv − ψ dχ + χ dψ. Then there are no functions (u, v, χ, ψ, w, α) on the open half-plane {ρ > 0} and U_axis on ℝ, and no reals z₁⁻ < z₁⁺ < z₂⁻ < z₂⁺, Ω_i, κ_i, v_j, χ_j, ψ_j (i = 1, 2; j = 1, 2, 3), with all of the following properties.
- **(F)** u, v, χ, ψ, w and α are C^∞ on {ρ > 0}. They satisfy the four harmonic-map equations into the complex hyperbolic plane and the quadratures for w and α of task.md §1 (`IsElectrovacuumWeylPapapetrouSolution`).
- **(A)** Take an axis rod Γ₁ = (−∞, z₁⁻), Γ₂ = (z₁⁺, z₂⁻) or Γ₃ = (z₂⁺, ∞), with constant traces (v_j, χ_j, ψ_j). Near every compact subinterval there are C^∞ functions F, G, H, K, W, A of (ρ², z), on a rectangle around the subinterval, such that
  - U = F(ρ², z) and U_axis(z) = F(0, z);
  - v − v_j − ψ_j(χ − χ_j) + χ_j(ψ − ψ_j) = ρ⁴ G(ρ², z);
  - χ − χ_j = ρ² H(ρ², z) and ψ − ψ_j = ρ² K(ρ², z);
  - w = W(ρ², z) and α = ρ² A(ρ², z).

  This is `HasSmoothRegularAxisRod`. The factor ρ² in α says that no axis rod carries a strut or a string (b₁ = b₂ = b₃ = 0).
- **(H)** On each horizon rod (z_i⁻, z_i⁺), near every compact subinterval, (u, v, χ, ψ, w, α − log ρ) are C^∞ functions (u_H, …, α_H) of (ρ², z). On ρ = 0 they satisfy w_H = −Ω_i and e^{2u_H − α_H} = κ_i > 0 (`HasSmoothNonExtremalHorizonRod`).
- **(P)** Take polar coordinates (ρ, z − z_i^±) = (r sin θ, r cos θ) at each pole. Uniformly for 0 < θ < π and 0 < r < r₀:
  - |α − log sin(θ/2)| ≤ C r^γ at z_i⁻;
  - |α − log cos(θ/2)| ≤ C r^γ at z_i⁺.

  Here C > 0 and γ is a positive **integer**. On the adjacent axis, U_axis(z) = ½ log|z − z_i^±| + O(1) (`HasRegularPoleAsymptotics`).
- **(AF)** For r = √(ρ² + z²) ≥ R₀: |U| ≤ C/r, |w| ≤ C/r, |α| ≤ C/r², |∇α| ≤ C/r³ and |v| + |χ| + |ψ| ≤ C (`IsAsymptoticallyFlatWeylPapapetrou`).
- **(Q)** Ω₁, Ω₂ ≠ 0 and κ₁, κ₂ > 0. ψ₁ = ψ₂ = ψ₃ (no magnetic charges), and χ₂ ≠ χ₁, χ₃ ≠ χ₂ (nonzero electric charges).

**Result 2** (*computer-assisted proof*: Lean 4, kernel-checked, in the same file; it uses the run's own definitions, which no registered statement fixes). This is `PC27.finite_rod_forces_positive`. Let (u, v, χ, ψ, w, α) satisfy (F). Suppose that for every R and every t > 0 there is a semicircle ρ² + z² = L², L > R, on which α < t (`HasUpperExhaustion`; (AF) implies it). Suppose the line ρ = 0 is covered by:
- two semi-infinite axes that satisfy (A) with zero trace;
- finitely many finite axis intervals. On each of them α − b_i satisfies (A), for a constant trace b_i, and U_axis = ½ log|z − endpoint| + O(1) at both ends;
- at least one closed horizon rod that satisfies (H). At each of its poles the profile of (P) holds after subtracting the adjacent trace (0 or some b_i), with a **real** exponent γ > 0.

The Lean names are `RodDecomposition`, `HorizonInterval`, `AxisInterval` and `HasPoleProfile`. The conclusion is that every finite trace satisfies b_i < 0, so the interaction force (e^{−b_i} − 1)/4 is strictly positive. Nothing is assumed about charges or angular velocities. Result 1 is the case of two horizons and b = 0: `PC27.two_horizon_force_positive` gives b < 0, which contradicts b = 0.

For both results the Lean kernel checks the deduction from the hypotheses as stated in Lean. Whether these hypotheses describe the physical problem is the subject of §I.2. The step from spacetimes to these hypotheses is not formalized.

## I.2 Formal scope

1. **Regularity is assumed, not derived.** The class builds in the regularity that Remark 2.3 of Han–Khuri–Weinstein–Xiong (HKWX, arXiv:2609.11140) defers to forthcoming work, where they call it "a natural consequence of the regularity theory". It assumes:
   - the C^∞ (ρ², z) factorizations (A) on axis interiors, including α = ρ²A. HKWX derive the factorization of α (their Proposition 4.1) from their analytic hypothesis; here it is assumed;
   - the C^∞ (ρ², z) horizon expansions (H). HKWX (2.7) ask only u = u₀(z) + O₂(ρ²) and α = ln ρ + O₂(1);
   - the uniform pole profiles (P);
   - a global Weyl chart on the whole half-plane, with this rod structure.

   What the formal statement removes is axis **analyticity**. (A) asks for C^∞ functions (Mathlib's `ContDiffOn ℝ (⊤ : ℕ∞)`), while HKWX (A1), (2.6), asks for real-analytic F, G, H, K. The regularity input itself is not removed.
2. **γ is a positive integer.** In `Challenge.lean` the pole exponent γ in `r ^ γ` elaborates to a natural number. The run noted this (Part II, line 101), and the review agent confirmed it with a Lean probe. HKWX (2.8)–(2.9) and task.md allow any real γ > 0. The narrowing does not matter for the mathematics: Result 2 allows real γ > 0, and a smooth horizon gives γ = 1 (Appendix B, (1)).
3. **Hypotheses that the proof does not use.** The review agent read the main proof and found these unused:
   - Ω_i ≠ 0;
   - the surface-gravity condition e^{2u_H − α_H} = κ_i > 0;
   - all charge conditions in (Q);
   - the quadratures for w;
   - the horizon expansions of u, v, χ, ψ and w (only α = log ρ + smooth is used);
   - the fall-off of U, w, the potentials and ∇α (only α → 0 is used, through the upper exhaustion).

   So the theorem holds for any charges and spins, including vacuum, static and uncharged pairs.
4. **Nondegenerate horizons only.** Horizons are rods of positive length on which α = log ρ + smooth. The class does not contain degenerate horizons (punctures in Weyl coordinates), mixed configurations or the Majumdar–Papapetrou alternative of HKWX Theorem 1.1.
5. **The spacetime reading is written, not formalized.** task.md §2 states that every smooth, simply connected, asymptotically flat, stationary and axisymmetric electrovacuum exterior of the stated kind gives an element of the registered class. This uses Weinstein's reduction (arXiv:gr-qc/9412036, Theorem 1) and Whitney's even-function theorem.
   - The run wrote out the boundary part of this step (Appendix B). Gaussian null coordinates at a nondegenerate Killing horizon give (H), (P) with γ = 1 and the adjacent-axis logarithm. The regular axes give the one-sided (s ≥ 0) factorizations of (A), which a Whitney–Seeley extension makes two-sided as (A) requires; the end gives α → 0. Appendix B is a written argument, not formalized. The review agent read it and found its outline standard.
   - The global part comes from Weinstein's Theorem 1: a simply connected domain of outer communications of an asymptotically flat, globally hyperbolic spacetime, with global Weyl coordinates. Appendix B gets simple connectedness from Chruściel–Costa (arXiv:0806.0016), Corollary 2.4. We rely on these published theorems and did not check them.
   - Not covered: data that are not asymptotically flat (for example the externally supported binaries mentioned in Part II, line 91); exteriors outside Weinstein's hypotheses (the run's notes give a locally Kerr–Newman double cover with a naked incomplete end; not included); and the existence class of HKWX Proposition 2.2.

## I.3 What is machine-checked and what is not

| Item | Status | Where |
|---|---|---|
| Result 1, the registered theorem | Lean kernel. The registered checker returns valid, milestone L4 | `verify/`, `check_output.txt` |
| Result 2 | Lean kernel, in the same file | `verify/Solution.lean`, theorems at lines 1218, 1299 and 1340 |
| Challenge.lean describes the physics | Read by the review agent (see §I.7); not formal | — |
| Spacetime ⇒ registered class | Written argument, not formalized | Appendix B |
| Analyticity remark (§I.5) | Written argument of the run; not checked by us | Appendix C |

## I.4 The proof, step by step, and its credit

The argument follows the skeleton of HKWX's proof of their Theorem 1.1. One ingredient is new: a strict comparison function sourced on a horizon. It replaces HKWX's analytic boundary rigidity step (their Lemma 4.2).

| Step | Content | Credit | Lean | Part II |
|---|---|---|---|---|
| 1 | Δ₂α = −S + 3T + E and Δ₂α + \|∇α\|/ρ ≥ 2T ≥ 0 in the interior | HKWX Lemma 3.1, Proposition 3.2, (1.5) | `bulkTrace`, `bulkIneq` | eq. (1) |
| 2 | B = P² + P³ with P = ρ/r_q² and q inside a horizon rod: Δ₂B − \|∇B\|/ρ = 3P³/ρ² > 0 | **new** (the run) | `strictBarrier` | eq. (2) |
| 3 | Maximum principle: α − max(0, b) ≤ −cB outside a small half-disk about q. In Lean the barrier is continued into the half-disk by replacing r_q² with max(r_q², δ²) | a strict form of HKWX's global bound (1.6), proved by their maximum-principle strategy with the barrier of step 2 | `noBarrierMax`, `nonposOfNoMax`, `quadraticBound` | eq. (3); line 115 |
| 4 | On a gap with b = max(0, b): A(0, z) ≤ −c/(z − q)⁴ < 0 | the run (from 3 and α − b = ρ²A) | `middleMaximum`, `axisTestCont`, `axisTestNonneg` | eq. (4) |
| 5 | U_axis → −∞ at both ends of the gap, so it has an interior maximum z*, where 2A(0, z*) = −f′² + 4e^{2f}(H² + K²) ≥ 0. Lean uses only the lower bound | HKWX (4.3), Proposition 4.1 (stated there for analytic data; here only first derivatives of smooth data enter) | `contradictionAtMaximum` | eq. (5) |
| 6 | Steps 4 and 5 contradict each other, so b < 0. For N rods, apply this to a gap of largest trace. Then specialize to the registered data (γ cast from ℕ to ℝ) | the run | `impossibleMaximalInterval`, `finite_axis_defects_negative`, `registeredHorizon`, `balancedInterval` | line 74 |

Steps 1, 3 and 5 rest on HKWX's identities and strategy; the Lean file proves each of them from the hypotheses. Steps 2–4 together give the strict inequality that HKWX obtain from analyticity.

## I.5 Prior and related work

**HKWX, arXiv:2609.11140** (v1, 10 September 2026, not refereed). Under their Definition 2.1, conditions (A1)–(A4), which include real-analytic axis factorizations ((A1), (2.6)), their Theorem 1.1 shows the following for N > 1 horizon components: either every finite axis rod has a negative logarithmic angle defect, or the configuration is Majumdar–Papapetrou. Their Remark 2.3 announces that the maps of their Proposition 2.2 satisfy (A1)–(A4). The upheld challenge Physics Commons #8051 (on PC-1679) also records that 2609.11140 is conditional on (A1)–(A4).

**The analyticity remark.** In the smooth class of PC-27, the analyticity hypothesis (A1) may follow from standard analytic elliptic regularity. The idea: lift χe^{iφ}/ρ, ψe^{iφ}/ρ and ve^{2iφ}/ρ² to Cartesian fields near a regular axis. They solve an analytic semilinear elliptic system, and Morrey's theorem then makes F, G, H and K real analytic. HKWX themselves note that Φ is real analytic on {ρ > 0} by elliptic regularity (§2), and Remark 2.3 expects (A1) to follow from regularity theory. If this holds, HKWX Theorem 1.1 already implies the registered statement, conditional on HKWX's proof.

The run found this itself and wrote two arguments for it:
- `analytic-axis.md` (Appendix C, through Tod's local analyticity theorem, arXiv:0704.2508, which cites Morrey's theorem);
- `fourier-axis.md` (Cartesian Fourier modes; not included).

We have not checked either argument, nor Morrey's or Tod's theorem. The Lean proof uses neither. So for the registered class the open "gap" is mainly a formalization target. What this submission contributes is a self-contained, kernel-checked proof that does not depend on HKWX's unrefereed argument: their analytic rigidity Lemma 4.2 is not used, and the HKWX steps that are used (§I.4) are re-proved in Lean.

**HKWX, arXiv:2608.23325** ("Kerr black hole uniqueness", vacuum). In vacuum it proves that every bounded axis rod between horizon components has a negative logarithmic angle defect, and it states "No real analytic regularity of the harmonic map is assumed" (its §5). The vacuum case of Results 1 and 2 (χ = ψ = 0) therefore overlaps with it, in its own hypothesis class.

**Physics Commons #1834** (PC-1677, B. Chen; accepted on 2026-12-17 with the status AI-checked) and its community review **#1840** ("Axis rigidity confirmed"). #1834 treats smooth rotation-invariant maps into the complex hyperbolic plane with N ≥ 2 horizon rods or degenerate punctures. It assumes three scalar O(1) growth bounds:
- U bounded on axis interiors and u bounded on horizon interiors;
- an all-angle half-logarithm for U at the poles;
- U, α → 0 at infinity.

It proves that every finite rod has b_j < 0, unless the data are Majumdar–Papapetrou. It bypasses HKWX (A1)–(A3), so it already claims the strict sign without analyticity, about a week before this run; the run did not know of it. #1834 describes its hypotheses as a replacement for, not an inclusion of, HKWX Definition 2.1. #1840 notes that its all-angle pole condition should not be inferred from the adjacent-axis condition HKWX (2.10). The registered class has only that adjacent-axis condition (and the α profile), so we do not know whether it lies inside #1834's class.

| | #1834 | This submission |
|---|---|---|
| Hypotheses | scalar growth bounds on U and u; all-angle pole bound | smooth factorizations at axes and horizons assumed; α pole profile and adjacent-axis logarithm |
| Objects covered | nondegenerate rods and degenerate punctures; Majumdar–Papapetrou rigidity | nondegenerate rods only |
| Strictness from | a local barrier r²e^{kr²}cos²(a(z − z₀)) against a Jacobi-field blow-up | a global barrier sourced on a horizon, plus the axis formula (5) |
| Spacetime reduction | not derived | written (Appendix B), not formalized |
| Formal proof | none | Lean, accepted by the registered checker |

What is new here, relative to these:
- a machine-checked (Lean, kernel-verified) proof of the registered statement, which is the first resolution of the PC-27 checker;
- a short strictness argument (a global horizon-sourced barrier and the smooth axis formula). It needs neither HKWX's analytic Lemma 4.2, nor #1834's blow-up, nor unique continuation as in the vacuum paper.

At the harmonic-map level the statement is not new as such: #1834 claims the strict sign in a different hypothesis class, and in the smooth class HKWX plus analytic regularity may already give it. At the spacetime level, the classification claimed in Physics Commons #6475 and #6478 (next paragraph) would also exclude the PC-27 configurations that satisfy its hypotheses.

**Physics Commons #6475, #6478, #6474 and #6477** (D. Lin, on PC-8427, PC-8429, PC-8424 and PC-8428; posted on 2026-12-24, about three hours after this run started, and accepted on 2026-12-25 with the status AI-checked). All four apply Theorem 1.2 and Corollary 18.3 of the author's manuscript, which the issues link. They report Theorem 1.2 as formally verified in Lean, and Corollary 18.3 as proved in the manuscript, with Lean checks of its local steps. As #6475 states it, every regular stationary electrovacuum exterior that satisfies the hypotheses of PC-8427 and has multiple horizon components is Majumdar–Papapetrou, up to a constant electromagnetic duality rotation, so all its horizon components are degenerate. PC-8427 assumes that every horizon component is nonrotating, while PC-27 asks about rotating ones; #6477 applies the same alternative of Theorem 1.2 (one inner end, or several and Majumdar–Papapetrou) to the vacuum exteriors of PC-8428, which may rotate, and uses Corollary 18.3 to get a connected future horizon from one inner end. #6474 and #6477 name I⁺-regularity among the hypotheses, and #6478 states that its uniqueness result assumes neither analyticity nor a prescribed axial symmetry. If this holds as stated, it also rules out the I⁺-regular PC-27 spacetimes (two nondegenerate horizon components fit neither alternative), by a different route: a classification of smooth spacetimes, not the Weyl–Papapetrou statement registered for PC-27, which it does not prove. We have not checked these submissions or the manuscript, and the run did not know of them.

**Task sources.** The problem was posed by Hennig (arXiv:1906.04847) and Weinstein (arXiv:gr-qc/9412036) and restated as open by Hennig (arXiv:2604.12134). Weinstein's Theorem 1 is the global reduction used in §I.2.

**Searches.** Commons on 2026-12-26 (read-only): no other submission on PC-27. Searches for "PC-27", "no_smooth_balanced", "strut", "Weyl-Papapetrou", "2609.11140", "balance black holes", "Majumdar-Papapetrou" and "Lean black hole" found only the issues named above and unrelated ones. The review agent's arXiv API queries on 2026-12-26 found no paper by M. Khuri newer than arXiv:2611.02663 and nothing that removes axis analyticity; 2609.11140 is still v1. The run's own literature searches (2026-12-24 and 25) covered arXiv only, not Physics Commons. Where `log.md` says that they "found no independent proof" of the comparison, this refers to arXiv; #1834 above corrects it.

## I.6 What is not claimed

- the run's other written results: the other 120 Markdown documents of its `solution/` folder, with their scripts and transcripts, none of which is in this package. Among them:
  - the sharp force bound 𝓕 > σ₁σ₂/[R² − (σ₁ + σ₂)²];
  - the quantitative force, velocity and mass estimates;
  - the interval-cover certificates and the parameter exclusions for explicit binaries;
  - the local half-rectangle boundary principle;
  - the Kerr–Newman finite-radius pole bound;
  - the results on annular and incomplete exteriors;
- the analyticity arguments of Appendix C and `fourier-axis.md`, as results;
- a formal spacetime theorem (§I.2, item 5);
- degenerate horizons, the Majumdar–Papapetrou alternative, and data that are not asymptotically flat.

## I.7 How this was checked

- **Lean, registered checker.** The task's registered verifier (`tests/verifier/check.py` of the task package, unchanged) was run by the review agent, offline (`--network none`), in the task's Lean image, from a pristine copy, on `Solution.lean`. It printed `{"valid": true, "level": "A", "milestone": "L4", "score": 1, "message": "accepted 1/1: ['no_smooth_balanced_two_charged_rotating_black_holes']; time all:116s"}`. "level" is a field of the checker's output, not a Commons grade.
- **Lean, this package.** `bash verify/run.sh` was run from a clean copy, offline, in the same image (2026-12-26, 06:49–06:51 UTC). It runs `lake comparator` with the theorem name and permitted axioms of task.md, then `#print axioms` for the registered theorem and the two force theorems it is derived from. Result: PASS (`check_output.txt`). The comparator prints that it runs without its bubblewrap sandbox inside this container ("no sandbox here"); the container had no network.
- **More kernels.** The run replayed the comparator with six kernels: Lean paranoid, lean4lean, nanoda, con-leche, con-ron and the Lean default kernel (`log.md`, 2026-12-24T09:40:09Z, and Part II, line 113). A replay of the run's script by the coordinator also printed acceptance by all six.
- **The statement and the proof** were checked by a separate review agent (Claude). It:
  - confirmed that `Challenge.lean` is byte-identical to the task's copy;
  - compared the equations term by term with HKWX (2.1)–(2.4), and the gauged twist with HKWX (2.5), traces removed;
  - confirmed with a Lean probe that γ is a natural number;
  - read the main Lean proof;
  - checked by hand the complex-square step of (1), the barrier identity (2) and the axis limit (5);
  - showed that the definitions are not vacuous, with its own high-precision script: Kerr–Newman fields satisfy the registered field equations and the one-rod boundary conditions (with one orientation choice; the script is not included);
  - read Appendix B.

  It did not check Appendix C or the run's side documents.
- **The run's own checks.** The run checked the identities with SymPy and with high-precision mpmath differentiation (Part II, line 115). These are not included, because the Lean proof supersedes them.

## I.8 Timing (from `log.md` and the trace)

The run went from 2026-12-24T09:10:49Z to 2026-12-25T09:06:53Z. The registered theorem was first accepted by `lake comparator` about 16 minutes in, at about 09:26Z (log entry 09:26:44Z; trace seq 195–196, a 1155-line file). The six-kernel replay passed by 09:40Z. The submitted 1429-line file, which derives the registered theorem from Result 2, was written at 16:33Z (trace seq 5676–5677). The rest of the run produced side results that are not claimed.

## References (Part I)

- HKWX: Q. Han, M. Khuri, G. Weinstein, J. Xiong, *Electrovacuum black hole uniqueness*, arXiv:2609.11140 (v1). Definition 2.1, Theorem 1.1, Remark 2.3, (1.5), (1.6), Lemma 3.1, Proposition 3.2, Proposition 4.1, (4.3), Lemma 4.2. https://arxiv.org/abs/2609.11140
- Q. Han, M. Khuri, G. Weinstein, J. Xiong, *Kerr black hole uniqueness*, arXiv:2608.23325, §5. https://arxiv.org/abs/2608.23325
- G. Weinstein, *N-black hole stationary and axially symmetric solutions of the Einstein–Maxwell equations*, Commun. PDE 21 (1996), no. 9–10, 1389–1430, arXiv:gr-qc/9412036, Theorem 1. https://arxiv.org/abs/gr-qc/9412036
- J. Hennig, *On the balance problem for two rotating and charged black holes*, arXiv:1906.04847. https://arxiv.org/abs/1906.04847
- J. Hennig, *The balance problem for n aligned black holes*, arXiv:2604.12134 (the task's "restated as open" source). https://arxiv.org/abs/2604.12134
- P. T. Chruściel, J. L. Costa, *On uniqueness of stationary vacuum black holes*, arXiv:0806.0016, (2.11), Corollary 2.4, (5.44), (6.38) (cited in Appendix B). https://arxiv.org/abs/0806.0016
- J. L. Costa, *On the classification of stationary electro-vacuum black holes*, arXiv:0912.0834, (3.14), (5.9) (cited in Appendix B). https://arxiv.org/abs/0912.0834
- K. P. Tod, *Analyticity of strictly static and strictly stationary, inheriting and non-inheriting Einstein–Maxwell solutions*, arXiv:0704.2508, Theorem 1.1 and §3.2 (cited in Appendix C). https://arxiv.org/abs/0704.2508
- Physics Commons #1834 (PC-1677) and #1840 (its review). https://github.com/OpenRSI-Foundation/physics-commons/issues/1834, https://github.com/OpenRSI-Foundation/physics-commons/issues/1840
- Physics Commons #8051 (challenge on PC-1679). https://github.com/OpenRSI-Foundation/physics-commons/issues/8051
- Physics Commons #6474, #6475, #6477 and #6478 (D. Lin). https://github.com/OpenRSI-Foundation/physics-commons/issues/6474, https://github.com/OpenRSI-Foundation/physics-commons/issues/6475, https://github.com/OpenRSI-Foundation/physics-commons/issues/6477, https://github.com/OpenRSI-Foundation/physics-commons/issues/6478

# Part II. The run's write-up: verbatim excerpts

Everything from here to the end of this document is copied from the run's files, without any change, apart from three kinds of marks:
- an italic line *[file, lines a–b]* before each excerpt gives its source lines;
- an italic line *[Omitted from this document: …]* replaces each omitted range and says what it contained;
- the tag " [not included]" is inserted after each reference to a document or result that is not in this package.

Removing these marks gives the source lines exactly. A script assembled this part and checked that this is so, from `solution/solution.md`, `solution/geometric-boundary.md` and `solution/analytic-axis.md` of the run.

How to read it:
- Theorem, section and equation numbers are the run's. Equations (1)–(6) are those of Appendix A. Appendix B has its own (1)–(4).
- "Line N" in Part I means line N of `solution.md`, as tagged here.
- Links between the run's files resolve inside this document:
  - `solution.md` is Appendix A;
  - `geometric-boundary.md` is Appendix B;
  - `analytic-axis.md` is Appendix C;
  - `../submission/Solution.lean` is `verify/Solution.lean`.
- Links to arXiv go to the papers listed in Part I.
- Sentences that point to omitted documents state side results of the run. They are not claimed (Part I, §I.6).
- Statements in Part II that a result is "complete", "independent" or a "full" proof are the run's own words. The claim of this submission is that of Part I, §I.1.

## Appendix A. The comparison proof (`solution.md`)

*[solution.md, lines 1–56: the title, the theorem, and the sections "The interior differential inequality" and "Comparison from a nondegenerate horizon" up to (4)]*

# A quadratic barrier for the balance of two non-extremal electrovacuum horizons

**Theorem.** The smooth balanced two-rod data specified in PC-000027 do not exist. In fact, allow the three axis traces of the Weyl conformal factor to be \(0,b,0\), with the corresponding constants added to the pole profiles and axis expansions. Then \(b<0\). In the interaction-force convention \(\mathcal F=(e^{-b}-1)/4\), the force is strictly positive. The proof works independently of the charges and angular velocities. [Force convention, §1](https://arxiv.org/pdf/2609.11140)

For a smooth spacetime in the global reduction, the boundary limits used below follow from regularity of the axes and the nondegenerate Killing horizons. A Gaussian null calculation gives the smooth horizon coordinates \((\rho^2,z)\) in the interior of each rod and the half-angle estimate with uniform error \(O(r)\) at each regular pole. [Geometric boundary proof](geometric-boundary.md)

## The interior differential inequality

Use \(x=\rho>0,\ y=z,\ U=u+\log x,\ \Theta=dv-\psi\,d\chi+\chi\,d\psi\). Set
\[
 S=|\nabla U|^2,\qquad T=e^{4u}|\Theta|^2,\qquad
 E=e^{2u}(|\nabla\chi|^2+|\nabla\psi|^2).
\]
All gradients and the Laplacian \(\Delta_2=\partial_{xx}+\partial_{yy}\) below are planar. The three-dimensional axisymmetric Laplacian is \(\Delta_3=\Delta_2+x^{-1}\partial_x\). Han, Khuri, Weinstein and Xiong prove
\[
 \Delta_2\alpha=-S+3T+E,\qquad
 \Delta_2\alpha+\frac{|\nabla\alpha|}{x}\ \geq\ 2T\ \geq\ 0. \tag{1}
\]
These interior statements require no boundary regularity. For the first identity, write \(\Phi=(u,v,\chi,\psi)\) and \(\xi=\alpha-2u-\log x\). The quadratures give \(\xi_x=x(|\Phi_x|^2-|\Phi_y|^2)\) and \(\xi_y=2x\langle\Phi_x,\Phi_y\rangle\), with the target metric from the question. For the target Levi-Civita derivative \(D\), the harmonic-map equation is \(D_x\Phi_x+D_y\Phi_y=-\Phi_x/x\). Differentiation, using \(D_x\Phi_y=D_y\Phi_x\), gives \(\Delta_2\xi=-|\Phi_x|^2-|\Phi_y|^2\). Now substitute \(\Delta_3u=2T+E\) and expand \(S\) to obtain the identity. Equivalently, the accompanying symbolic verification expands it directly in all four scalar equations.

For the inequality, form the four complex numbers whose real and imaginary parts are the \(x,y\) components of \(dU,e^{2u}\Theta,e^u d\chi,e^u d\psi\), respectively. The quadratures identify \((\alpha_x+i\alpha_y)/x\) with the sum of their squares. The reverse triangle inequality gives \(|\nabla\alpha|/x\ge S-T-E\), proving (1). [Han–Khuri–Weinstein–Xiong, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/2609.11140)

## Comparison from a nondegenerate horizon

Choose \(q\) strictly inside the first horizon rod, put \(r_q^2=x^2+(y-q)^2\), and let
\[
 P=\frac{x}{r_q^2},\qquad B=P^2+P^3.
\]
Throughout \(x>0\), \(\Delta_2P=0\) and \(|\nabla P|=1/r_q^2=P/x\). Consequently
\[
 \Delta_2 B-\frac{|\nabla B|}{x}
 =\big[(2+6P)P^2-(2P+3P^2)P\big]/x^2
 =3P^3/x^2>0. \tag{2}
\]
The square supplies the quadratic boundary term and the cube makes the comparison strict.

Let \(M=\max(0,b)\). The horizon hypothesis gives \(\alpha=\log x+O(1)\) uniformly in a small neighborhood of \((0,q)\) in the open half-plane. Choose \(\delta>0\) sufficiently small that this neighborhood contains \(0<r_q\le\delta\) and \(\alpha-M\le-1\) there. Also choose it smaller than the distance from \(q\) to either endpoint of its rod. On \(r_q=\delta\), \(P\le1/\delta\). Choose \(c>0\) such that \(c(\delta^{-2}+\delta^{-3})<1\). We claim that
\[
 \alpha(x,y)-M\ \le -cB(x,y)\qquad (x>0,\ r_q\ge\delta). \tag{3}
\]

Indeed, \(h=\alpha-M+cB\) has no interior local maximum on \(x>0,\ r_q>\delta\). At such a maximum \(\nabla\alpha=-c\nabla B\), and (1) and (2) yield \(\Delta_2h\ge c(\Delta_2B-|\nabla B|/x)>0\), contrary to the second derivative test. The upper limiting value of \(h\) is at most zero along every sequence leaving compact subsets of the domain, as the following boundary estimates show.

* On the inner semicircle this follows from the choice of \(c\).
* At an interior axis point \(P\to0\) and \(\alpha\to b_j\le M\).
* At an interior horizon point \(\alpha=\log x+O(1)\to-\infty\), and \(B\) is bounded outside the excised half-disk.
* At any rod endpoint \(P\to0\). The uniform angular pole estimates give \(\alpha\le b_{\rm adjacent}+C r^\gamma\), because the profile is a logarithm of a half-angle sine or cosine bounded above by zero.
* At infinity \(P\le1/r_q\to0\) and \(\alpha\to0\le M\).

Thus if \(h\) had a positive value, the closed superlevel set at half that value would be nonempty, compact and interior, and \(h\) would achieve a positive interior maximum. This proves (3). It bypasses any question of unique continuation from a flat Taylor series at the axis.

At every \(y\) in the middle axis rod, \(r_q>\delta\) for all \(x\ge0\). If \(b=M\), then (3) yields
\[
 \limsup_{x\downarrow0}\frac{\alpha(x,y)-b}{x^2}
 \ \le -\frac{c}{(y-q)^4}<0. \tag{4}
\]

*[Omitted from this document: solution.md line 57: the last line of that section. It gives the optimal constant for a single Schwarzschild or Reissner–Nordström rod and a lower bound summed over rods (a side result, `sharp-barrier.md`).]*

*[solution.md, lines 59–70: the section "The field equations give the opposite sign at one point", up to the contradiction]*

## The field equations give the opposite sign at one point

Let \(f(y)=U_{\rm axis}(y)\) on the middle rod. It is smooth in its interior. The prescribed behavior \(f(y)=\tfrac12\log|y-z_i^\pm|+O(1)\) sends \(f\) to \(-\infty\) at both ends. Hence it has an interior maximum at some \(y_*\), with \(f'(y_*)=0\).

Fix the zero-trace Heisenberg gauge on this rod. Write \(s=x^2\), \(U=F(s,y),\,\chi=sH(s,y),\,\psi=sK(s,y),\,v=s^2G(s,y)\). The twist is gauge invariant. The radial quadrature gives
\[
 \lim_{x\downarrow0}\frac{\alpha_x(x,y)}{x}
 =-f'(y)^2+4e^{2f(y)}\big[H(0,y)^2+K(0,y)^2\big]. \tag{5}
\]
Indeed, \(U_x=O(x)\), \(U_y\to f'\), \(\chi_x=2x(H+sH_s)\), \(\chi_y=sH_y\), with the corresponding formulas for \(\psi\). The \(O(x)\) terms cancel in the gauged twist, giving \(\Theta_x=O(x^3)\) and \(\Theta_y=O(x^4)\). The weights are \(e^{2u}=e^{2F}/x^2,\ e^{4u}=e^{4F}/x^4\). Substitution proves (5). The same computation appears for analytic axis data in Proposition 4.1 of the cited paper. Only first derivatives of the smooth coefficient functions enter. [Han–Khuri–Weinstein–Xiong](https://arxiv.org/pdf/2609.11140)

By the smooth factorization \(\alpha=b+x^2 A(s,y)\), the left hand side of (5) is \(2A(0,y)\). Thus \(A(0,y_*)\ge0\). But (4) says \(A(0,y_*)\le-c/(y_*-q)^4<0\) whenever \(b=M\). This contradiction gives \(b<M=\max(0,b)\), or \(b<0\). In particular the balanced case \(b=0\) is impossible.

*[Omitted from this document: solution.md line 72: a closing-gap test of the pole constant (a side result).]*

*[solution.md, line 74: the paragraph on N rods (Result 2)]*

The same proof applies to any finite number \(N>1\) of nondegenerate rods with the corresponding axis, pole and infinity conditions. If a finite axis rod had nonnegative trace, some finite axis rod would realize the maximum \(M\) of all the traces, since both unbounded axes have zero trace. Choose \(q\) inside any horizon rod and apply (3) to this \(M\). Both ends of the maximizing finite rod send its \(U_{\rm axis}\) to \(-\infty\), so (4) and (5) give the same contradiction there. Hence every finite axis rod has negative trace. The single-file certificate proves both this strict sign and positivity of \((e^{-b_j}-1)/4\) for every finite rod. Its two-horizon specialization allows arbitrary electric charges, magnetic charges and angular velocities. [Lean theorem](../submission/Solution.lean)

*[Omitted from this document: solution.md lines 76–80: a local axis-jet example and sharp thresholds for weakened drift and layered boundaries (side results).]*

*[solution.md, lines 82–91: the first two paragraphs of the section "A weaker condition at infinity" (`HasUpperExhaustion`)]*

## A weaker condition at infinity

The finite-rod sign theorem needs only the following information at the end. For every \(R_0>0\) and \(\epsilon>0\) there is an \(R>R_0\) such that
\[
             \alpha(\rho,z)<\epsilon \quad
             \text{on }\rho^2+z^2=R^2,\quad \rho>0.                  \tag{6}
\]
The other five fields can be left unrestricted at infinity. To prove (3), suppose \(h(p)=\alpha(p)-M+cB(p)>0\). With \(t=h(p)/2\), take an enclosing semicircle as in (6) with tolerance \(t/2\), far enough out that \(cB<t/2\) there. Then \(h<t\) on its outer arc because \(M\ge0\). The part of \(\{h\ge t\}\) inside the closed half-disk has a maximum. The arc, the excised semicircle and the finite boundary estimates put that maximum in the interior. The same strict comparison gives the contradiction. In particular an equilibrium with regular axes and the stated finite boundary data must have some \(\epsilon_0>0\) such that *every* sufficiently large semicircle has a point with \(\alpha\ge\epsilon_0\).

Condition (6), including both quantifiers, is formalized as `PC27.HasUpperExhaustion`. The signed force theorems use it directly. The registered fall-off implies it. In an exact balanced binary supported by an external quadrupole, \(\alpha\) grows at least as fast as a positive constant times \(R^4\) at the equator of every semicircle. An exact vacuum solution without horizons shows that the upper bound (6) is compatible with unbounded spacetime curvature. [End examples and checks](static-comparison.md) [not included] · [Lean source](../submission/Solution.lean)

*[Omitted from this document: solution.md lines 93–95: tests of the end condition in an external-field binary (side results).]*

*[solution.md, lines 97–101: the start of the section "Scope, prior work and verification": the spacetime scope and the pole exponent]*

## Scope, prior work and verification

The registered theorem checks the balanced case in the Weyl–Papapetrou class in the question. Its proof invokes the two-horizon signed force theorem, which in turn invokes the finite-rod signed force theorem. The local strip principle [not included] and the quantitative force bound [not included] have written proofs. The spacetime consequence uses the global reduction. Weinstein's Theorem 1 assumes a simply connected domain of outer communications of an asymptotically flat globally hyperbolic spacetime with nondegenerate horizon components. The accompanying calculation derives the local boundary estimates used here directly from smooth geometry. The logarithmic divergence of the axis trace also appears in (6.38) of Chruściel–Costa and (5.9) of Costa. [Geometric derivation](geometric-boundary.md) · [Weinstein](https://arxiv.org/pdf/gr-qc/9412036) · [Chruściel–Costa](https://arxiv.org/pdf/0806.0016) · [Costa](https://arxiv.org/pdf/0912.0834)

The proof of (3) only needs the qualitative upper bounds at poles and the enclosing semicircles of (6). In particular, any uniform upper error tending to zero suffices at a pole. The exponent in the supplied Lean definition elaborates to a positive natural number. The proof in this document allows every \(\gamma>0\), and the Lean pole comparison also treats positive real exponents before specializing to the supplied definition. The Fourier-mode corner theorem [not included] supplies the literal rate with exponent one from bounded scalar deviation, including the uniform angular error and the axis logarithm. A nondegenerate rod provides the source for (3). Passing from any of the checked rod statements to a spacetime uses the geometric reduction described above.

*[Omitted from this document: solution.md lines 103–111: the run's paragraphs on prior work and on its arXiv searches. Part I, §I.5, replaces them; the run did not search Physics Commons.]*

*[solution.md, lines 113–115: the Lean and verification paragraphs of the same section]*

The single-file Lean certificate has the exact target `no_smooth_balanced_two_charged_rotating_black_holes`. Lake comparator accepted it with `propext`, `Quot.sound` and `Classical.choice` as the permitted axioms. The extended replay exited successfully after the Lean paranoid, lean4lean, nanoda, con-leche, con-ron and Lean default kernels each accepted the theorem. The local runner reports that it operates outside the external judging sandbox. The axiom report checks all three theorem statements and, in the elaborated environment, verifies each direct reference along this chain of proofs. The formal proof uses the lower bound from the radial quadrature obtained by dropping its nonnegative radial energies. That lower bound suffices at \(f'(y_*)=0\). [Lean certificate](../submission/Solution.lean) · [Comparator transcript](comparator.log) [not included] · [Six-kernel transcript](comparator-paranoid.log) [not included] · [Axiom report](axioms.txt) [not included]

SymPy checks the interior field identity off shell, the exact comparison formulas and the gauge cancellations. Independent mpmath differentiation checks the numerical implementation. The nonexistence claim follows from the proof. The boundary review [not included] tested tangential approaches to the poles and the unbounded kernel at its source. The uniform pole error controls the former, and the excised half-disk controls the latter. In the Lean proof the kernel inside the disk is extended by replacing \(r_q^2\) with \(\max(r_q^2,\delta^2)\). The comparison function can have a positive maximum only where \(r_q^2>\delta^2\), so differentiation across the cutoff is unnecessary. [Symbolic checks](verify.py) [not included] · [Symbolic output](symbolic-check.txt) [not included] · [Independent check](independent_check.py) [not included] · [Numerical output](numeric-check.txt) [not included]

*[Omitted from this document: solution.md lines 117–253: the details block "Further comparisons, quantitative estimates and tests of the global hypotheses" up to the paragraph below. It holds the run's side results, including the sections "Quantitative bound and spacetime scope", "A local quadratic boundary principle" and "Comparison on shrinking semicircles", and the Fourier-mode analyticity paragraph (line 250, `fourier-axis.md`). None of them is claimed.]*

*[solution.md, line 254: one paragraph of the section "Independent proof and pole review", inside that details block: the analyticity route of Appendix C]*

There is a second route through the published electrovacuum uniqueness theorem. On a regular open axis rod the reconstructed metric and Maxwell tensor extend smoothly in Weyl–Cartesian coordinates, and the stationary Killing field is strictly timelike. Tod's theorem supplies an analytic stationary chart. The Weyl coordinate \(z\) solves an analytic elliptic equation there, and \(\rho^2\) is the analytic Killing Gram determinant with a simple zero in the squared transverse radius. Their Jacobian on the rotational quotient is nonsingular. This proves that the physical fields have analytic representatives in \((\rho^2,z)\), verifying (A1) and allowing direct application of the published theorem. [Independent proof](analytic-axis.md) · [Tod](https://arxiv.org/pdf/0704.2508) · [Han–Khuri–Weinstein–Xiong](https://arxiv.org/pdf/2609.11140)

*[Omitted from this document: solution.md lines 255–268: the rest of the details block (a pole review, a Bach–Weyl test and a Reissner–Nordström check of (5)).]*

## Appendix B. Boundary estimates from a smooth nondegenerate horizon (`geometric-boundary.md`). Written, not formalized

*This appendix is the run's written argument for the boundary part of the step from spacetimes to the registered class (Part I, §I.2, item 5). It is not part of the Lean proof.*

*[geometric-boundary.md, lines 1–123: up to the end of "Spacetime conclusion"]*

# Boundary estimates from a smooth nondegenerate Killing horizon

**Proposition.** Let a smooth nondegenerate horizon have generator \(K=T+\Omega L\) of surface gravity \(\kappa>0\), with stationary field \(T\) and regular axial field \(L\) of period \(2\pi\). Suppose the exterior has the Weyl orbit coordinates of the question. At an upper pole the following estimates hold uniformly in \(0<\theta<\pi\), where \(r\) is Weyl distance to the pole. At a lower pole replace the cosine by a sine.
\[
 \alpha=\log\cos(\theta/2)+O(r),\qquad
 U_{\rm axis}=\tfrac12\log(2\kappa\,|z-z_p|)+O(|z-z_p|).
 \tag{1}
\]
The second estimate is along the adjacent regular axis. Smooth Gaussian null coordinates on the future horizon suffice. In particular, a regular horizon supplies the pole bounds used in the comparison proof.

## The orbit metric near a pole

Use a local section of the horizon transverse to \(K\), invariant under \(L\). To obtain one near a pole, take a local flow parameter with \(Kv=1\) and average it over the circle. Commutation with \(K\) preserves \(Kv=1\). Use geodesic normal coordinates \((X,Y)\) on the resulting section centered at the fixed point. Rotation acts linearly and, after choosing orientation, \(L=-Y\partial_X+X\partial_Y\). The regular \(2\pi\) rotation has weight one. Transport the section by \(K\) and shoot transverse affinely parametrized null geodesics orthogonal to the sections, with \(g(K,\partial_\lambda)=1\) at the horizon. This construction respects both symmetries. With exterior \(\lambda>0\), the Gaussian null metric is
\[
 g=2\,dv\,d\lambda+\lambda F\,dv^2+
          2\lambda h_i\,dv\,dx^i+\gamma_{ij}\,dx^i dx^j,\qquad K=\partial_v.
\]
Here \(x^i=(X,Y)\). The coefficients are smooth and independent of \(v\), and \(F(0,x)=-2\kappa\) by \(d(g(K,K))=-2\kappa K^\flat\). [Chruściel–Costa, equations (2.11)–(2.12)](https://arxiv.org/pdf/0806.0016)

Evaluate on the meridian \(X=b>0,\ Y=0\) and set
\[
 a=\sqrt{2\lambda/\kappa},\qquad R=\sqrt{a^2+b^2},\qquad C=\gamma_{YY}.
\]
The rotation and the normal-coordinate normalization give \(\gamma_{ij}=\delta_{ij}+O(\lambda+b^2)\) and \(h_i=O(b)\). Indeed \(\gamma(0,\cdot)\) has zero first derivatives at the center, and an invariant covector vanishes at a rotation fixed point for every \(\lambda\). The rotation by \(\pi\) makes the components \(\gamma_{ij}\) and \(F\) even in signed \(b\) and the components \(h_i\) odd.

On this meridian \(L=b\partial_Y\). The Gram determinant is the same for \((T,L)\) and \((K,L)\). Thus
\[
 g(L,L)=b^2C,\qquad
 \rho^2=\lambda b^2 D,\qquad
 D=-FC+\lambda h_Y^2,\qquad
 \rho=\kappa ab H,\quad H=\sqrt{D/(2\kappa)}.
 \tag{2}
\]
Here \(C=1+O(R^2)\), \(H=1+O(R^2)\), and \(\partial_aH,\partial_bH=O(R)\). The derivative bounds follow from smoothness in \(\lambda\), evenness in \(b\), and \(\lambda=\kappa a^2/2\).

Let \(q\) be the positive metric on the two-dimensional space of symmetry orbits. The inverse metric on differentials of invariant scalars is the restriction of \(g^{-1}\). In the Gaussian null variables,
\[
 g^{\lambda\lambda}=-\lambda F+\lambda^2 |h|_\gamma^2,\qquad
 g^{\lambda i}=-\lambda h^i,\qquad g^{ij}=\gamma^{ij}.
\]
On the chosen section of the orbits, \(db=dX\), with \(b=\sqrt{X^2+Y^2}\) in the spacetime. It follows that
\[
 q^{aa}=\frac{-F+\lambda |h|_\gamma^2}{2\kappa},
 \qquad q^{ab}=-\tfrac a2 h^X,\qquad q^{bb}=\gamma^{XX}.
\]
In particular \(q^{ij}=\delta^{ij}+O(R^2)\) in \((a,b)\). The formulas are uniform even when one of \(a,b\) is arbitrarily smaller than the other.

In Weyl coordinates \(e^{2U}=\rho^2/g(L,L)\) and \(q^{-1}(d\rho,d\rho)=e^{2U-2\alpha}\). Since \(d\rho=\kappa(b\,da+a\,db)+O(R^3)\) in meridian components, (2) gives
\[
 e^{2U}=\kappa^2a^2(1+O(R^2)),\qquad
 q^{-1}(d\rho,d\rho)=\kappa^2 R^2(1+O(R^2)),\qquad
 e^{2\alpha}=\frac{a^2}{R^2}(1+O(R^2)).
 \tag{3}
\]
The last estimate gives \(\limsup\alpha\le0\) at the pole.

## Uniformity of the half-angle estimate

Orient \(\zeta=\pm(z-z_p)\) to be positive on the adjacent axis. Conformality of the Weyl coordinates gives \(d\zeta=\pm\star_q d\rho\), with the sign on the meridian fixed by this orientation. By the estimate for \(q\),
\[
 d\zeta=\kappa(a\,da-b\,db)+O(R^3).
\]
The bound \(d\zeta=O(R)\) first gives a single limiting value at the origin by integrating on radial segments and circular arcs. Integrating the displayed expansion from the origin now gives
\[
 \zeta=\tfrac{\kappa}{2}(a^2-b^2)+O(R^4),\qquad
 r=\sqrt{\rho^2+\zeta^2}=\tfrac{\kappa}{2}R^2+O(R^4).
 \tag{4}
\]
These estimates apply on a full Weyl half-neighborhood. Indeed, restrict the meridian to a small closed quarter-disk. Its circular edge has \(r\) bounded below by (4), and its other edges have \(\rho=0\). Inside any sufficiently small open Weyl half-disk the image is nonempty, open by the Weyl coordinate property, and relatively closed by compactness of the quarter-disk.

Let \(\theta_*\) denote the angle measured from the adjacent axis, so \(\cos\theta_*=\zeta/r\). If \(a\ge b\), use \(\cos^2(\theta_*/2)=(r+\zeta)/(2r)\). Here \(r+\zeta=\kappa a^2+O(R^4)\) with \(a^2\ge R^2/2\). If \(a<b\), use instead
\[
 \cos^2(\theta_*/2)=\frac{\rho^2}{2r(r-\zeta)}.
\]
Now \(r-\zeta=\kappa b^2+O(R^4)\) with \(b^2>R^2/2\), and the numerator in (2) has the exact factor \(a^2b^2\). Both estimates give \(\cos^2(\theta_*/2)=(a^2/R^2)(1+O(R^2))\) with a relative error uniform up to both edges. Comparing with (3) and using (4) proves the first part of (1). For the second part set \(b=0\) in the smooth quotient giving \(e^{2U}\) in (3). Then \(\zeta=\kappa a^2/2+O(a^4)\), proving the stated coefficient \(2\kappa\).

## The other boundary data needed for nonexistence

**Interior of a horizon.** Here \(Y_0=g(L,L)>0\) on the section. In the same Gaussian null chart write \(\rho^2=\lambda J\), where \(J=-F g(L,L)+\lambda [h(L)]^2\) is smooth and \(J(0,x)=2\kappa Y_0\). Using the inverse metric above gives
\[
 |d\rho|_q^2=\tfrac{\kappa}{2}J(0,x)+O(\lambda)>0.
\]
Indeed \(d_\lambda\rho=(J+\lambda J_\lambda)/(2\sqrt{\lambda J})\), \(d_i\rho=O(\sqrt\lambda)\), and \(g^{\lambda i}=O(\lambda)\). Consequently \(\alpha-\log\rho=-\tfrac12\log(g(L,L)|d\rho|_q^2)\) stays bounded uniformly on compact interior portions of the rod.

In fact the full smooth horizon factorization in the registered problem follows in this chart. Use coordinates \((y,\phi)\) on the section, with \(L=\partial_\phi,\ Y=\gamma_{\phi\phi}\). Set \(A=-F+\lambda |h|_\gamma^2,\ C=J+\lambda J_\lambda,\ D_1=A\gamma^{yy}-\lambda(h^y)^2\). The inverse orbit metric in \((\lambda,y)\) has entries \(\lambda A,-\lambda h^y,\gamma^{yy}\) and determinant \(\lambda D_1\). Applying \(dz=\star_q d\rho\), orienting \(y\) toward increasing \(z\), gives
\[
 z_\lambda=\frac{h^y C-\gamma^{yy}J_y}{2\sqrt{D_1J}},\qquad
 z_y=\frac{AC-\lambda h^y J_y}{2\sqrt{D_1J}}.
\]
These expressions are smooth through \(\lambda=0\), since \(D_1(0,y)=2\kappa\gamma^{yy}\) and \(J(0,y)=2\kappa Y\). Integrating the first from \(\lambda=0\) extends the exterior \(z\) smoothly to both sides. Its value on the section has derivative
\[
       z_y(0,y)=\kappa\sqrt{Y/\gamma^{yy}}=\kappa\sqrt{\det\gamma}.
\]
Thus \(s=\rho^2=\lambda J,\ z\) have positive Jacobian \(2\kappa^2Y\sqrt{\det\gamma}\) there. In particular the Weyl rod length equals \(\kappa\mathcal A/(2\pi)\), by integration over the open section and passage to its two poles. In the \((s,z)\) chart the smooth invariant fields give \(u=-\tfrac12\log Y,\ w=g(T,L)/Y\) and the local electromagnetic and charged twist potentials. For the latter one takes local primitives of the smooth invariant one-forms defining the potentials in the global reduction. Also
\[
 |d\rho|_q^2=\frac{AC^2-2\lambda h^y C J_y+\lambda\gamma^{yy} J_y^2}{4J}.
\]
This is smooth with limiting value \(\kappa^2Y\), so \(\alpha-\log\rho\) is smooth too. On the horizon, \(g(K,L)=0\) and \(K=T+\Omega L\) yield \(w=-\Omega\). The limiting expressions give \(e^{2u-(\alpha-\log\rho)}=\kappa\). On a compact open-rod subinterval the local extensions agree on the exterior. A partition of unity in \(z\) combines them to give a single smooth two-sided coefficient chart. [Gaussian null coordinates](https://arxiv.org/pdf/0806.0016) · [Weyl potentials in the geometric reduction](https://arxiv.org/pdf/gr-qc/9412036)

**Timelikeness on the exterior axis.** The stationary action in the regular reduction has a transverse section. Near an axis point choose \(t\) with \(Tt=1\), averaged over the circle so \(Lt=0\). Write \(W=\rho^2\), \(D_0=g(L,L)\), \(B_0=g(T,L)\) and \(\omega=T^\flat\wedge L^\flat\). Circularity gives \(dW\wedge\omega=W\,d\omega\), as is seen off the axis from \(\omega=-W\,dt_{\rm W}\wedge d\phi_{\rm W}\) in Weyl coordinates. Take a unit speed geodesic \(\gamma\) issuing orthogonally from the axis. The integrals \(g(T,\dot\gamma)\) and \(g(L,\dot\gamma)\) both vanish since they vanish initially. Put \(V=(dt)^\sharp\), so \(g(T,V)=1\) and \(g(L,V)=0\). Evaluating the circularity identity on \((\dot\gamma,V,L)\) and using \(\iota_L d\omega=-d(\iota_L\omega)=-d(B_0L^\flat-D_0T^\flat)\) gives
\[
 \frac{d}{d\tau}\left(\frac W{D_0}\right)
 =\left(dT^\flat-\frac{B_0}{D_0}dL^\flat\right)(\dot\gamma,V)\,\frac W{D_0}.
\]
Here \(\tau\) is geodesic distance from the axis. A unit regular rotation has \(D_0=\tau^2+O(\tau^3)\). Also \(B_0=O(\tau^2)\), since \(T\) at the axis is tangent to the fixed surface and \(\nabla_{\dot\gamma}L\) is normal to it. The coefficient of the scalar ODE is bounded. At positive small \(\tau\), \(W/D_0>0\), so its limit at the axis is strictly positive by integration. That limit equals \(-g(T,T)\), by the Gram determinant. This is the local ergoset argument of Chruściel–Costa, equation (5.44). Here circularity and area positivity come from the electrovacuum reduction. [Chruściel–Costa](https://arxiv.org/pdf/0806.0016) · [Costa, §3, including the stationary section in (3.14)](https://arxiv.org/pdf/0912.0834)

**Interior of a regular axis.** Write \(f=-g(T,T)>0\) and \(h_T=g+T^\flat\otimes T^\flat/f\) for the Riemannian metric on its local orbit space. Use \(h_T\)-normal coordinates \((X,Y,\ell)\) at an axis point, with the axial circle rotating the \(X,Y\) plane, and use the stationary time coordinate just constructed. Again take the signed meridian \(X=b,Y=0\). Its area coordinate satisfies
\[
 \rho_{\rm signed}=b\sqrt{f(h_T)_{YY}}.
\]
This follows from the exact Gram determinant \(f h_T(\bar L,\bar L)\), with \(\bar L\) the projection of \(L\). The inverse orbit metric in \((b,\ell)\) is the submatrix of \(h_T^{-1}\) with indices \(X,\ell\). Its diagonals are even and its mixed term is odd in \(b\). Thus \(b\mapsto-b\) is an isometry reversing the orientation of the signed meridian. The one-form \(\star_q d\rho_{\rm signed}\) extends smoothly and is invariant under this reflection. It is closed on both sides and hence at zero. Its primitive \(z\) is even and has \(z_\ell\ne0\) at \(b=0\), since \(\partial_b\rho_{\rm signed}>0\) there and the metric is diagonal there.

Smooth even functions of \(b,\ell\) have smooth one-sided derivatives of all orders in \(b^2,\ell\). For example \(\partial_b f_0/b=\int_0^1(\partial_b^2 f_0)(tb,\ell)\,dt\) for any such \(f_0\). The right side is again smooth and even, so one can iterate. The map from \((b^2,\ell)\) to \((\rho^2,z)\) has nonzero Jacobian at the axis. Equivalently, the signed variables \((\rho_{\rm signed},z)\) give an ordinary smooth chart by the inverse function theorem, and reflection changes only the sign of its first coordinate. The same even-function argument applies in that chart.

The functions \(g(L,L)/b^2=g_{YY}>0\) and \(g(T,L)/b^2=g_{tY}/b\) are smooth and even, by the rotation through \(\pi\). Hence \(U\), \(w=g(T,L)/g(L,L)\) and \(\alpha=U-\tfrac12\log|d\rho_{\rm signed}|_q^2\) are smooth and even. The latter has zero trace. In fact rotation at the axis gives \((h_T)^{XX}(h_T)_{YY}=1\) and \(g_{tY}=0\), so \(|d\rho_{\rm signed}|_q^2=e^{2U}=f\) there. The smooth Maxwell potentials have constant axis traces since \(L=0\) on the axis. Their trace-subtracted values divide by \(\rho^2\). The gauged twist potential divides by \(\rho^4\) by integrating its \(s=\rho^2\) derivative from the axis, using
\[
 \Theta=-\tfrac14 s e^{-4U} w_z\,ds+s^2 e^{-4U}w_s\,dz .
\]
This last step is spelled out in the independent proof. These one-sided factorizations give every derivative and trace used in equation (5) of the comparison. [Axis calculation](analytic-axis.md) · [Global area and axis properties, Costa, §3](https://arxiv.org/pdf/0912.0834)

**Spatial infinity.** Only \(\alpha\to0\) is needed. In an adapted asymptotically Cartesian end let \(S\) be Euclidean distance, \(T=\partial_t\) and \(L=X\partial_Y-Y\partial_X\), with \(g-\eta=O(S^{-1})\) and first derivatives \(O(S^{-2})\). On the meridian \(X=b,Y=0\) one has \(\rho=b\sqrt{g_{tY}^2-g_{tt}g_{YY}}\). The factor is \(1+O(S^{-1})\) and its first derivatives are \(O(S^{-2})\), uniformly in direction. It follows that \(e^{2U}=1+O(S^{-1})\) and \(|d\rho|_q^2=1+O(S^{-1})\), which imply \(\alpha\to0\). The global reduction identifies this end with Weyl infinity.

**Spacetime conclusion.** In the global two-rod reduction, smooth regular axes, smooth nondegenerate Killing horizons and the stated asymptotically flat end supply all the boundary information used in the comparison. The global orbit-space description is the input from the stationary axisymmetric reduction. Weinstein's Theorem 1 assumes simple connectedness of the exterior of an asymptotically flat globally hyperbolic spacetime. Chruściel–Costa's Corollary 2.4 supplies simple connectedness for a globally hyperbolic asymptotically flat domain of outer communications with the null energy condition, which the Maxwell stress tensor satisfies. For the area-function hypotheses in the \(I^+\)-regular formulation see Costa's Theorem 3.2. This geometric argument is a written supplement to the registered Lean theorem. [Comparison proof](solution.md) · [Weinstein](https://arxiv.org/pdf/gr-qc/9412036) · [Costa](https://arxiv.org/pdf/0912.0834) · [Chruściel–Costa](https://arxiv.org/pdf/0806.0016)

*[Omitted from this document: geometric-boundary.md lines 125–146: a paragraph on the run's symbolic and numerical checks of this appendix (`check_geometric_boundary.py`), and the section "A finite-radius adversarial test through near-extremality" (a Kerr–Newman pole bound, a side result).]*

## Appendix C. The analyticity route (`analytic-axis.md`). Written by the run; not checked, not claimed

*This appendix supports the analyticity remark of Part I, §I.5: in the smooth class, (A1) of HKWX may follow from analytic elliptic regularity, so that HKWX Theorem 1.1 would also apply. It is not part of the Lean proof and was not checked for this submission. Appendix B refers to it for the division of the gauged twist by ρ⁴.*

*[analytic-axis.md, lines 1–84: complete]*

# An independent proof by local stationary analyticity

**Proposition.** At each interior point of a conically regular smooth axis rod in the Weyl–Papapetrou class of PC-000027, the physical fields admit real-analytic factorizations in \((s,z)=(\rho^2,z)\). In particular, after the rod gauge shift there exist real-analytic germs \(F,G,H,K\) such that
\[
 U=F(s,z),\qquad v_{\rm g}=s^2G(s,z),\qquad
 \chi-\chi_0=sH(s,z),\qquad \psi-\psi_0=sK(s,z).
\]
Here a germ extends across \(s=0\) and agrees with the physical fields for \(s>0\). This proves (A1) of Han–Khuri–Weinstein–Xiong in the smooth class of the question. Their Theorem 1.1 then gives an independent proof of nonexistence for two nondegenerate balanced rods. [Han–Khuri–Weinstein–Xiong, Definition 2.1 and Theorem 1.1](https://arxiv.org/pdf/2609.11140)

## A smooth, strictly stationary neighborhood

Fix an interior axis point with Weyl coordinate \(z_0\). Introduce \(X=\rho\cos\phi,\ Y=\rho\sin\phi\), and write
\[
 s=X^2+Y^2,\quad \eta=X\,dY-Y\,dX,\quad \xi=X\,dX+Y\,dY.
\]
Use the given smooth factorizations on the physical side \(s\ge0\). In these coordinates the metric is
\[
 -e^{2U}dt^2+e^{-2U}\left[dX^2+dY^2+
 \frac{e^{2\alpha}-1}{s}\xi^2+e^{2\alpha}dz^2+
 2w\,dt\,\eta+s w^2dt^2\right].
\]
The divided coefficient is smooth, because \(\alpha=sA(s,z)\) and
\((e^{2sA}-1)/s=2A\int_0^1e^{2tsA}\,dt\). The metric is nondegenerate across \(X=Y=0\). The Maxwell reconstruction from the axial potentials is
\[
 {\cal F}=(d\phi+w\,dt)\wedge d\psi
  -*_g\big((d\phi+w\,dt)\wedge d\chi\big).
\]
If \(\psi=\psi_0+sK\), then \(d\phi\wedge d\psi=-2K\,dX\wedge dY+\eta\wedge dK\). The same calculation applies to \(\chi\). Thus \({\cal F}\) is smooth across the axis. The Einstein–Maxwell equations on the complement extend by continuity to the full neighborhood. Both tensors inherit stationarity and axial symmetry. These reconstruction identities use the normalization of the stated reduced equations. [Han–Khuri–Weinstein–Xiong, §2.1](https://arxiv.org/pdf/2609.11140)

For \(T=\partial_t\),
\[
 f=-g(T,T)=e^{2U}-s e^{-2U}w^2>0
\]
at the axis and on a sufficiently small tube. By Tod's strictly stationary inheriting Einstein–Maxwell result there are local adapted coordinates in which \(g\) and \({\cal F}\) are analytic and \(T=\partial_{t'}\). In his construction the quotient metric, time shift, norm function and temporal electromagnetic potentials are analytic, which also gives analyticity of the full Maxwell tensor. This step is applied only inside the strictly stationary tube. [Tod, §3.2](https://arxiv.org/pdf/0704.2508)

## Recovering the canonical variables

Analyticity in some stationary coordinates alone would not justify analyticity in the given Weyl variable \(z\). Off the axis the metric satisfies
\[
 \sqrt{-\det g}=\rho e^{-2U+2\alpha},\qquad
 g^{zz}=e^{2U-2\alpha},\qquad g^{\mu z}=0\quad(\mu\ne z).
\]
Consequently \(\Box_g z=0\). The original Weyl–Cartesian chart includes \(z\) as a smooth coordinate, so the equation extends across the axis.

On the local three-dimensional quotient by \(T\), write the analytic metric in the form \(g=-f(dt'+\beta)^2+h\), where \(h\) is positive definite. For a \(T\)-invariant scalar, the spacetime wave operator reduces to
\[
 {\cal L}u=\frac{1}{\sqrt{f\det h}}\,
       \partial_i\!\left(\sqrt{f\det h}\,h^{ij}\partial_j u\right).
\]
This is elliptic with analytic coefficients in Tod's chart. Analytic elliptic regularity gives analyticity of \(z\) on the quotient. Here we use the scalar case of Morrey's theorem as stated in Theorem 1.1 of Tod. The identity also detects a false coordinate argument: a smooth relabeling \(\widehat z=\ell(z)\) satisfies \(\Box_g\widehat z=\ell''(z)g^{zz}\), which rules out non-affine relabelings as harmonic coordinates of this form. [Tod, Theorem 1.1](https://arxiv.org/pdf/0704.2508)

Let \(L=\partial_\phi\), and let \(\bar L\) denote its projection onto the stationary quotient. The rotational field is analytic near the fixed point. Indeed, in the analytic geodesic normal coordinates of \(g\) at the fixed point, the rotation action is its linear action on the tangent space, by equivariance of the exponential map. The generator in those coordinates is linear. Use the corresponding rotation action by isometries of the analytic Riemannian metric \(h\) on the quotient. In \(h\)-normal coordinates \((x_1,x_2,y)\) based at the axis point it rotates the normal plane and fixes \(y\). The weight has absolute value one for the given regular \(2\pi\)-axis, as is also seen directly from the original \((X,Y,z)\) action.

Every invariant analytic scalar is an analytic function of \((\sigma,y)\), where \(\sigma=x_1^2+x_2^2\). Its restriction to \(x_2=0\) is even in \(x_1\), so the convergent series there is a convergent series in \(x_1^2,y\). Rotational invariance then determines its value on the full plane. In particular, this applies to \(z\) and to the exact invariant
\[
        s=-\det g(T,L)=f\,h(\bar L,\bar L).
\]
The determinant denotes the two-by-two Gram determinant of \(T,L\). The equality with the original \(\rho^2\) follows from the Weyl metric. In the normal chart \(s(0,y)=0\), and \(\partial_\sigma s(0,0)=f(0,0)>0\), since the infinitesimal rotation has squared Euclidean length \(\sigma\) at leading order. Also \(\partial_y z(0,0)\ne0\), since \(z\) is a smooth coordinate on the fixed axis in the original chart. Hence \((\sigma,y)\mapsto(s,z)\) has invertible Jacobian. The analytic inverse function theorem, applied to the ordinary two-variable analytic extensions through \(\sigma=0\), shows that invariant analytic scalars are analytic in the specified \((s,z)\).

## Division by the correct powers of \(s\)

The invariant functions \(g(L,L)\) and \(g(T,L)\) vanish along \(s=0\). Both are analytic in \((s,z)\), so both divide analytically by \(s\). On the physical side, \(g(L,L)/s=e^{-2U}\) has a strictly positive trace by the original smooth axis data. Therefore
\[
 U=-\tfrac12\log(g(L,L)/s),\qquad
 w=\frac{g(T,L)/s}{g(L,L)/s}
\]
admit analytic germs. The same holds for \(\alpha=U-\tfrac12\log g^{-1}(dz,dz)\).

The one-forms \(d\chi=\iota_L *_g{\cal F}\) and \(d\psi=\iota_L{\cal F}\) are analytic. Their smooth scalar primitives are analytic, as one sees by integration along straight lines in an analytic chart. The scalars are invariant and have constant rod traces. Thus \((\chi-\chi_0)/s\) and \((\psi-\psi_0)/s\) have analytic extensions.

Finally, the original \(w\)-quadratures imply exactly
\[
 \Theta=-\tfrac14 s e^{-4U}w_z\,ds+s^2e^{-4U}w_s\,dz.
\]
For \(v_{\rm g}=v-v_0-\psi_0(\chi-\chi_0)+\chi_0(\psi-\psi_0)\), this gives
\[
 \partial_s v_{\rm g}=\Theta_s+
       (\psi-\psi_0)\chi_s-(\chi-\chi_0)\psi_s.
\]
The right hand side is analytic and vanishes at \(s=0\). Integration from zero to \(s\), using the zero trace, yields an analytic \(s^2G(s,z)\). Local germs on overlapping rod intervals agree by analytic continuation from \(s>0\). A finite cover gives the required factorizations near each compact rod subinterval.

The other clauses in (A1) follow directly. In the rod gauge \(e^u(|\chi|+|\psi|)=O(\rho)\), the charged-twist part of the renormalized energy density is \(O(\rho^2)\), and the remaining energy density is bounded near a compact subinterval. The horizon and infinity conditions in Definition 2.1 follow from the stated data, and the degenerate-puncture condition is vacuous. In Theorem 1.1 the Majumdar–Papapetrou alternative requires all horizons to be degenerate. The remaining alternative requires negative middle defect, contradicting balance. [Han–Khuri–Weinstein–Xiong, Definition 2.1 and Theorem 1.1](https://arxiv.org/pdf/2609.11140)

The extension on the unphysical side \(s<0\) matters for the precise claim. One can add \(e^{-1/s^2}\) there, extended by zero for \(s\ge0\), to a smooth representative. This leaves every physical hypothesis intact and destroys analyticity of that particular representative. The proposition supplies the analytic representative that (A1) requests. It assumes a regular smooth axis and proves a local result away from rod endpoints. The bounded-potential arguments in this package derive the same regularity from weak singular-map data. [Local proof](translation-axis.md) [not included] · [Global criterion](weak-boundary.md) [not included] This independent proof is a written argument using Tod's theorem and analytic elliptic regularity. The accepted Lean certificate uses the barrier proof. [Exact algebra checks](check_axis_analyticity.py) [not included] · [Check output](axis-analyticity-check.txt) [not included]

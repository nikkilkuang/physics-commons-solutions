# PC-1680: Reall's conjecture with a single axial symmetry. An exact zero-energy null orbit on balanced Pomeransky–Sen'kov rings at Ω_polar/Ω_ring = 2, and computer-assisted, conditional stationary linear zero modes that break the biaxial symmetry, for every N ≥ 4096

# Part I. Statements, proof map, limits, related work, checks

**Claim type: partial result.** Result A is proved by exact algebra and one short analytic identity (A6). Result B is a computer-assisted proof that is conditional on an analytic framework argued in condensed form (§I.1).

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. No human has read them.

**This submission does not answer Reall's question.** It does not claim that a black hole with isometry group exactly ℝ×U(1) exists. Results A and B concern the exact Pomeransky–Sen'kov (PS) black rings and linear perturbations of them. The run also argues that the zero modes of Result B continue to exact vacuum black holes with isometry group ℝ×U(1). That step is not claimed here and is left for expert review (§I.4).

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's write-up verbatim (see its header). The notation is the run's.

## I.0 Proof map (start here)

**Setting.** Take the balanced (conical-singularity-free) PS black ring [PS] in mostly-plus signature, with ring and polar angles φ, ψ and stationary time T. Write the shape as λ = u(1+t), ν = u²t with 0 < u, t < 1. Fix the ratio of the horizon angular velocities to Ω_polar/Ω_ring = 2. This fixes u = u(t) and leaves a one-parameter curve of nonextremal rings, parametrized by t (Part II, existence.md, "Two signs on the exact family"). Put Z = ∂_φ + 2∂_ψ, so the horizon generator is K = T + ΩZ, and put k = 2dφ − dψ. The function P = g⁻¹(k,k) on the free exterior is positive exactly where T and Z span a timelike plane. A zero of P at a critical point is a circular null geodesic with zero energy and momentum k: a *stationary zero-energy null orbit*. The character e^{iN(2φ−ψ)} is invariant under T and Z, but not under ∂_φ or ∂_ψ separately.

**Route.** Result A locates the first shape t_* at which P touches zero, and it computes the local data there. Result B puts a spin-two Gaussian packet of angular frequency N at that orbit, on rings slightly before t_* (N(t_*−t) between 0.54 and 0.57). It then shows that a real scalar characteristic d_N changes sign in between, which gives a kernel of the stationary Lichnerowicz operator. The steps are:

| # | Step | Where in Part II | Arithmetic | Status |
|---|---|---|---|---|
| A1 | Separation ΛP = V_x(x) + V_y(y) and the explicit potentials | II.2 §1, (1)–(2); II.1 "Two signs" | exact symbolic (`verify_ring_scalar.py`) | proved; checked by the review on the raw PS metric at 15 random points |
| A2 | ΛP > 1/20 (so P > 0) on the whole free exterior at t = 3/5, and P < 0 at one point at t = 104/105 | II.1 "Two nonextremal rings at velocity ratio two" | exact rational Bernstein bounds and Sturm counts (`verify_ring_sign_witnesses.py`) | proved; both witnesses recomputed by the review from the raw PS metric |
| A3 | At the first contact t_*, P has exactly one zero and a positive definite Hessian; P > 0 before t_*, including near the horizon, the axes and infinity | II.1 "Two signs"; II.2 §1 (all-ratio sign) and §11 (36) | exact Bernstein certificates (`verify_ring_contact.py`, `enclose_ring_all_ratios.py`, `enclose_ring_charges.py`) | proved; not re-implemented by the review |
| A4 | On the ratio-2 curve the contact shape is unique, and t_* is algebraic of degree 84 | II.3 | exact integer polynomials, Descartes counts, irreducibility mod 1811 (`verify_ring_contact_curve.py`) | proved; not re-implemented by the review |
| A5 | 0.94585054079704846320 < t_* < 0.94585054079704846321, and a 60-digit bracket | II.2 §8; II.3 "An independent determinant at d=2" | exact rational interval arithmetic (`enclose_ring_12.py`); integer root isolation (`enclose_ring_contact_graph.py`) | proved; t_* re-found by the review, which also proved t_* < 0.94585054079704846321 in mpmath.iv |
| A6 | Vacuum spin identity ω₁²+ω₂² = 2a², hence γ_* = 4a − (ω₁+ω₂) > 0; enclosure of σ_* = γ_*/b | II.1 "The tensor mode"; II.2 §2, §9 (20) | hand derivation; exact rational enclosure of σ_* (`enclose_ring_12.py`) | proved; re-derived by hand by the review and checked on the raw metric to 20 digits |
| B1 | Interior oscillator coercivity on the rectangle D: lifted first tensor harmonic > .04726, higher harmonics and covectors positive | II.4 "Interior"; II.5 uniform-harmonics (U1)–(U2), finite-wall (1)–(4) | **custom** long-double Taylor models and balls (`validated/series.py`, `validated/arrayball.py`) | computer-assisted; not re-implemented by the review |
| B2 | Exterior bound outside D: P̂ > 4.26·10⁻⁵ and relative loss < .966 in the Lorentzian form (A1), on 171 leaves, through the horizon, axes and flat end | II.4 "Physical exterior and transition"; II.5 adm-form (A1), physical-finite | (A1): analytic. Certificate: exact rational Bernstein nets evaluated in binary64 with outward rounding (`validated/exterior_bernstein.py`) | (A1) argued, re-derived by the review; certificate computer-assisted, not re-implemented |
| B3 | Joining the inner and outer forms; the bound \|l_c G E\| ≤ ‖E‖/.025 on packet sources | II.4 "Physical exterior and transition"; II.5 physical-finite "Joining the two forms" | J bounds: custom long-double balls. Joining polynomials: exact rational Bernstein, with a Sturm check (`check_ring_4096.py`) | computer-assisted; the four joining minima re-checked exactly by the review |
| B4 | W₂/N on the Wick-filled exterior is Fredholm of index zero on the stated energy spaces, so the lifted inverse G exists | II.2 §3, §9 (25), §10 "The two global inverses"; II.4 last paragraph of "Physical exterior and transition" | analytic | **argued in condensed form; this is the condition in Result B** |
| B5 | Trial packets at N(t_*−t) = .54 and .57: defects < .001214 and < .001257; the characteristic identity; numerator signs with margins > .00205 and > .00482 | II.4 "Signs and nonlinear conclusion"; II.1 "The inverse with horizon and infinity" | custom long-double arithmetic and exact Hermite transforms (`enclose_ring_physical_seed.py`) | computer-assisted; margin arithmetic re-checked by the review and in `verify/check.py` |
| B6 | The kernel is transverse-traceless and not pure gauge | II.5 physical-finite (trace and Bianchi paragraph); II.2 §3 "A kernel detects a physical metric variation" | analytic | argued; logic checked by the review |

**Points for expert checking.** Result A rests only on exact algebra and one short analytic identity (A6). For Result B, check first:
- the realization of the stationary operator on the Wick-filled exterior (B4), which the review calls "only sketched";
- identity (A1) and its horizon flux argument;
- the custom arithmetic of B1, B2, B3 and B5 (§I.3). The narrowest margins on the path are the defects .001214 and .001257 against sign margins .00205 and .00482.

## I.1 The claimed results

Notation as in §I.0. "Free exterior" means outside the horizon and off the axes. Its meridional coordinates are −1 < x < 1 and −1/u < y < −1.

**Result A (proved: exact algebra, exact rational and integer arithmetic, and one short analytic identity (A6)).** On the curve of balanced PS rings with Ω_polar/Ω_ring = 2:
1. There is a shape t_* with
   0.94585054079704846320 < t_* < 0.94585054079704846321
   such that P > 0 on the whole free exterior for 0 < t < t_*, and P < 0 at some point of the free exterior for t_* < t < 1. A 60-digit enclosure is .945850540797048463206139246797884698619391229235994424790573 < t_* < .945850540797048463206139246797884698619391229235994424790575.
2. At t = t_* the function P has exactly one zero in the free exterior. It is a critical point with positive definite meridional Hessian, so the ring carries a unique stationary zero-energy null orbit. The number t_* is algebraic of degree 84 over ℚ.
3. At that orbit write the Hessian eigenvalues as 2ω₁², 2ω₂² and let a be the rotation speed of the connection along k^♯ (II.1 "The tensor mode"). The vacuum equations give ω₁² + ω₂² = 2a². Hence γ_* = 4a − (ω₁+ω₂) > 0, and with b = −∂_t P at the orbit, σ_* = γ_*/b satisfies 0.552766742686 < σ_* < 0.552766742688.

**Result B (computer-assisted proof, conditional on the analytic framework of B4 and (A1)).** For every integer N ≥ 4096 there is a ring on the same curve with
   0.54 < N(t_* − t) < 0.57,
so a regular nonextremal ring strictly before the contact. On it the stationary Lichnerowicz equation W₂h = (−□ − 2 Riem)h = 0 has a nonzero solution h in the character e^{iN(2φ−ψ)}, that is, with L_{∂_φ}h = 2iN h and L_{∂_ψ}h = −iN h. Its real part is a real solution. In the run's harmonic (de Donder) formulation this solution has the following properties:
- it is smooth at the bifurcate horizon (through the regular filling by the co-rotating disk) and at the axes;
- it decays and has finite energy at the flat end;
- it is transverse and trace-free, so it solves the linearized vacuum Einstein equation;
- it is not a pure gauge mode L_v g.

Such an h is invariant under T and under Z = ∂_φ + 2∂_ψ, but not under ∂_φ or ∂_ψ separately. It is therefore a linearized stationary vacuum perturbation of a black ring that keeps only the symmetries T and Z. At N = 4096 one such ring has 0.94571138 < t < 0.94571871.

The conditions of Result B are these.
- *Computer assistance.* B1, B3 (the J bounds) and B5 use the run's own long-double Taylor-model and ball arithmetic. B2 uses exact rational Bernstein nets evaluated in binary64 with outward rounding. The same agent wrote and checked this code. None of it is a verified interval library (§I.3).
- *Analytic framework.* B4 and identity (A1) are argued in Part II in condensed form. They have not been checked by an expert.

**Quantifiers.** Result B covers every N ≥ 4096 only through the computer-assisted certificates.
- Without them, the run's argument in II.1 ("The inverse with horizon and infinity") gives a zero mode only for all *sufficiently large* N. That threshold is not effective.
- The run also has an effective version (`global-effective.md`, not included and not reviewed). It gives only N ≥ N_eff = D¹⁰⁰⁰ with D = 2^(2^(10³⁰)), and it uses interval certificates of its own (mpmath.iv).
- No explicit N is covered by a proof that uses no computer.

The least N with such a zero mode is not known. A linear zero mode has no amplitude, so nothing about amplitudes is claimed.

## I.2 What Part II contains

Part II reproduces 24 excerpts from eight of the run's documents. They are listed in its header and in the source line before each excerpt.
- Equation, section and theorem numbers are the run's own.
- References to material that is not reproduced are tagged " [not included]". Most tags mark links to the run's captured outputs in `../sources/` and to second-implementation scripts that are not in `verify/`. Others mark references to omitted sections and equations, for example (13)–(14) and (32) of the mean harmonic, (26)–(28), §5, §6, §7 and §15.
- The run's theorem statements at the top of `existence.md`, `harmonics-4096.md`, `uniform-harmonics.md`, `finite-wall.md` and `physical-finite.md` are omitted, because they assert nonlinear black holes or N = 32768-specific results. The claimed statements are those of §I.1.

Every script that Part II links to without a tag is a byte-identical copy in `verify/solution/`. The programs that certify A1–A6, B1–B3 and B5 are run by `verify/run.sh` (§I.6).

## I.3 The computer-assisted steps and their arithmetic

| Enclosure | Program (in `verify/solution/`) | Arithmetic | Comment |
|---|---|---|---|
| Sign witnesses (A2) | `verify_ring_sign_witnesses.py` (also `--cross-check`) | Python `Fraction`; Bernstein bounds; Sturm sequences; the CHT form of the metric [CHT] at 100 digits as a numerical cross-check | exact |
| Level polynomials, all-ratio sign, timelike region (A3) | `verify_ring_contact.py`, `enclose_ring_all_ratios.py`, `enclose_ring_charges.py`, `verify_ring_frame.py` | SymPy and `Fraction`; exact Bernstein subdivision | exact |
| Contact uniqueness and degree 84 (A4); 60-digit bracket (A5) | `verify_ring_contact_curve.py`, `enclose_ring_contact_graph.py` | python-flint integer polynomials (`fmpz`), Descartes counts, irreducibility mod 1811, integer root isolation | exact |
| 20-digit bracket of t_*, 2a/b and σ_* (A5, A6) | `enclose_ring_12.py` | rational interval arithmetic with 120 rational bisections for u | exact |
| Interior oscillator bounds (B1); J bounds (B3); trial residuals (B5) | `enclose_ring_4096.py`, which calls `enclose_ring_finite_wall.py`, `enclose_ring_uniform.py`, `enclose_ring_physical_seed.py` | `validated/series.py`: truncated power series in `numpy.longdouble` with an ℓ¹ coefficient error, per-operation allowances U = 2⁻⁶², round-to-nearest. `validated/arrayball.py`: midpoint-radius balls with a-posteriori radius bounds. No directed rounding. | **custom**, by the solving agent. `series.py` asserts a 64-bit significand, which x86-64 Linux provides, and stops elsewhere. |
| Exterior P̂ and relative loss (B2) | `enclose_ring_exterior.py` (called by `enclose_ring_4096.py`) | exact rational Bernstein nets converted to binary64 intervals, with `numpy.nextafter` outward after every operation; de Casteljau subdivision | **custom** outward-rounded binary64 |
| Joining polynomials (B3) | `enclose_ring_4096.py`; Sturm check in `check_ring_4096.py` | exact rationals | exact |

The deep review read the core of the three `validated/` modules and found the design sound. It found no rigor bug, but it did not re-implement these enclosures. Its fix 6, to port the custom enclosures to Arb or mpmath.iv, was not done for this submission. Other scripts of the run use Arb (python-flint `arb`) or mpmath.iv, but the certificates of Results A and B do not. Two helper modules in `verify/solution/` import mpmath.iv. A call profile of `enclose_ring_4096.py` found no interval computation in it; the only calls into mpmath.iv were made while mpmath itself was imported. The run's Arb enclosure nearest to this path is the 20-digit location of the N = 32768 crossing, which is not claimed.

The review's own scripts in `verify/review/` use mpmath at 40–60 digits for point evaluations, mpmath.iv at 60 digits at one point, and exact rationals (§I.6).

## I.4 What is not claimed

- Existence of regular stationary asymptotically flat vacuum black holes with isometry group exactly ℝ×U(1), for any weights. This includes:
  - the continuation of the zero modes of Result B to exact solutions (augmented equation, implicit function theorem, persistence of the endpoint signs);
  - the inverse in the mean (j = 0, biaxial) harmonic at fixed horizon data, which is in effect a new linearized uniqueness statement for doubly spinning rings;
  - the removal of the gauge term in the nonlinear problem;
  - the count of Killing fields (isometry group exactly ℝ×U(1));
  - the event horizon, analytic extension and maximal development.

  These steps are argued in the run's write-up (`existence.md` "Zero harmonic and nonlinear continuation", `solution.md` §§5–7 and §10, `global-effective.md`, `cauchy-bridge.md` and other notes). They are deferred to expert review and are not in this document.
- The version for every coprime pair p < q and the large-N versions of Result B.
- At N = 32768: the 20-digit location of the crossing, its uniqueness and its transversality (`physical-finite.md` (F4)–(F10), `shape-crossing.md`).
- The effective threshold N_eff (`global-effective.md`).
- The least harmonic, amplitude intervals, large-amplitude continuation and dynamical stability.
- The run's side results, for example:
  - the axial ball and flat-end constructions;
  - the prescribed central Weyl tensor;
  - the NUT and tidal tests;
  - trapped sections;
  - equal-charge partners inside the Myers–Perry spin bound;
  - curvature-invariant detection;
  - the N = 1 numerics.

## I.5 Limits

These points answer the limits the review expects a checker to raise.
1. *The step to exact black holes* is not claimed (§I.4). The headline is the linear statement B together with the exact statement A.
2. *Custom arithmetic.* The explicit harmonics in Result B rest on interval-style certificates written by the solving agent in long double and binary64 (§I.3). They were not ported to a verified library. The route that avoids these certificates gives only "sufficiently large N", or N ≥ D¹⁰⁰⁰ with D = 2^(2^(10³⁰)) (§I.1, Quantifiers). The code needs x86-64.
3. *No amplitude.* Result B is linear. The run's 20-digit enclosure at N = 32768 concerns the zero-amplitude crossing, and it is not claimed.
4. *Independence.* Where the run says "independent", it means a second implementation by the same agent. The review's re-checks were written by a different agent (§I.6), but it is also an AI.
5. *Open.* The least harmonic, large amplitude and stability are open.
6. *Side results* are not included, not claimed and were not reviewed.

There is also a structural limit. Result B is conditional on B4, the realization of W₂/N as an index-zero Fredholm operator on the Wick-filled stationary exterior. Part II gives this in condensed form (§3, §9 (25), §10).

## I.6 How this was checked

- **By the solver.** The run's replay record (`solution/checks.txt`, not included) has 194 program outputs. The run's "independent" checks are second implementations by the same agent. Examples are `check_ring_4096.py` and `--cross-check`, which evaluates the Chen–Hong–Teo form of the metric.
- **By a deep review.** A separate review agent wrote the review: Claude, of the same model family as the preparing agent and a different model from the solver. It used its own code, which imports nothing from the run. Its eight scripts are copied into `verify/review/` unchanged, except that five of them locate their sibling module by their own directory instead of a fixed path. The review:
  - recomputed the PS metric from [PS] Eqs. (1)–(3);
  - confirmed the angular-velocity ratio 2 and axis regularity;
  - reproduced the two witnesses of A2 (to 59 and 40 digits) and the separation of A1 at 15 random points (relative error 7·10⁻³⁷);
  - found t_* = 0.9458505407970484632061… by a Newton solve of P = dP = 0 on the raw metric, inside the run's bracket;
  - showed in mpmath.iv that P < 0 at a point of the ring t = 0.94585054079704846321. This is a rigorous upper bound on t_*.
  - re-derived the spin identity by hand (A6). On the raw metric it found ω₁² + ω₂² = 2a² = 11.893631941915391485, γ_* = 5.3435065990217164383 and σ_* = 0.55276674268634715764.
  - re-derived identity (A1);
  - re-checked exactly the four joining inequalities of B3 (minima 0.0076, 0.037, 0.0034 and 0.0041, no roots on [1/2, 1]) and the analogous N = 32768 joining.

  It did not re-run the all-ratio and degree-84 certificates (A3, A4); `verify/run.sh` runs these programs of the run. It did not re-implement B1, B2 or B5. It found no arithmetic or logical error in what it re-derived.
- **Replay.** A triage replay in a fresh container ran 14 commands with exit status 0. Its outputs reproduce the run's 194 check records byte for byte.
- **Reproduction for this submission.** `bash verify/run.sh` makes 13 runs of 12 of the run's programs. They are the programs behind A1–A6, B1–B3 and B5, plus two second implementations by the same agent, `check_ring_contact_curve.py` and `check_ring_4096.py`. It also runs the review's 8 scripts. `verify/check.py` then makes 77 tests on the printed values:
  - every program exits 0;
  - the printed brackets and witnesses equal the values in this document;
  - every certificate bound in II.4 is met.

  The tests compare exact fractions of printed decimals. Their margins are far above double-precision round-off: the smallest relative margin is about 6·10⁻⁷, against round-off of about 10⁻¹⁶.
- The script was run from an empty copy with the pinned Python 3.12.16 environment and again in a fresh virtual environment built from `verify/requirements.txt`. All 77 tests passed both times, and the program outputs were identical. A run takes about 2.5 minutes on one core. The output is in `check_output.txt`.
- **No human** has checked the proofs.

## I.7 Prior and related work

Searches made for this submission on 2026-12-26: Physics Commons issues for PC-1680, and arXiv and INSPIRE queries for single-axial-symmetry black holes, black rings and citations of [Reall] since 2026-11-30.

| Work | What it does | Overlap with this submission |
|---|---|---|
| Reall [Reall], §2.1 | Conjectures stationary asymptotically flat vacuum black holes with exactly two commuting Killing fields. Suggests looking for a stationary zero mode of a Myers–Perry black hole or black ring that breaks one rotational symmetry: "Finding such a mode would therefore be evidence in favour of the above conjecture." | This is the problem. Result B gives such stationary zero modes on doubly spinning PS rings. They break both ∂_φ and ∂_ψ and keep Z = ∂_φ + 2∂_ψ. The nonlinear solutions are not claimed. |
| Emparan–Harmark–Niarchos–Obers [EHNO], §3.3 (problem source, "progress"). Physics Commons #6733 corrected the source's title to this paper's. | Blackfold helical rings with a single spatial U(1) at leading order. | Heuristic and leading-order only, with no exact solutions. Our objects are exact PS rings and their exact linear perturbations. |
| Katona–Lucietti [KL] (problem source, "progress"); Physics Commons #6244 (PC-12994, accepted) | Supersymmetric black holes in 5D minimal supergravity with a single axial symmetry. #6244 gives smooth ones with a single non-triholomorphic axial symmetry and an L(3,1) horizon. | Supergravity, extremal and supersymmetric. Ours: vacuum, nonextremal, S¹×S², linear only. No overlap of results. |
| Dias–Horowitz–Santos [DHS]; Dias–Santos–Way [DSW] | [DHS] gives 5D asymptotically AdS black holes with scalar hair that are invariant under a single Killing field, the one tangent to the horizon generators. Some are related to the endpoint of a superradiant instability. [DSW] constructs, numerically, 4D asymptotically AdS black holes whose only Killing field is the horizon generator ("black resonators"). They branch from Kerr–AdS at the onset of the superradiant instability, where zero modes "mark the appearance of a new family"; the AdS boundary reflects the waves back. | A similar mechanism, here in asymptotically flat vacuum, as the deep review pointed out. The modes of Result B are invariant under the horizon generator K = T + ΩZ: they have ω = 0 and m·Ω_H = N(2Ω_ring − Ω_polar) = 0. The stationary zero-energy null orbit of Result A confines them, instead of the AdS boundary. |
| Durkee [Durkee], §3.3.2 | Separates the Hamilton–Jacobi equation for null zero-energy geodesics on doubly spinning rings. When one angular momentum (Φ) vanishes, the radial potential is monotone, so these geodesics have no fixed points. | Contrast: here both momenta are nonzero (k = 2dφ − dψ), and a fixed point exists exactly at t_*. |
| Santos–Way [SW] | Non-axisymmetric, time-dependent unstable modes of singly spinning Emparan–Reall rings, found numerically. | Different modes and family. The run uses only their Lichnerowicz conventions. |
| Hollands–Yazadjiev [HY] | Uniqueness of 5D asymptotically flat vacuum black holes with two axial Killing fields, by rod structure. | Background for the biaxial sector. Result B is in a nonzero character, where the biaxial uniqueness does not apply. |
| Physics Commons #2502 (PC-3475, accepted) | Symmetry enhancement for horizons with zero average surface gravity. | No conflict: our rings have κ > 0. |
| Physics Commons #6329 (PC-11026) and #3829 (PC-3461) | Biaxiality and rigidity results for near-horizon geometries. | Extremal near-horizon results only. No conflict. |
| arXiv:2612.14969, arXiv:2612.21390, arXiv:2612.32747 (December 2026) | Sakamoto–Tomizawa: monodromy matrices from rod data of 5D vacuum black holes, which are biaxial. Hong: black rings in a 5D magnetic Bertotti–Robinson universe, in Einstein–Maxwell theory. Alexakis: extension of symmetry and uniqueness of stationary black holes in 3+1 dimensions. | Found by the run's post-cutoff searches. None constructs a single-axis vacuum black hole or zero modes of this kind. |

No Physics Commons solution submission for PC-1680 exists. The only issue is #6733, an upheld challenge on the source title. Our searches found no construction of asymptotically flat vacuum black holes, or of their stationary linear zero modes, with a single axial symmetry.

**New here, if correct:**
- the exact stationary zero-energy null orbit at the first contact on the ratio-2 PS curve, with t_* algebraic of degree 84;
- the vacuum identity ω₁² + ω₂² = 2a², which puts the spin-two crossing strictly before the contact;
- explicit-N stationary linear zero modes that break the biaxial symmetry, for every N ≥ 4096 (computer-assisted with the solver's own interval code, and conditional on B4 and (A1); without these certificates only N ≥ D¹⁰⁰⁰).

## I.8 Timing and history (from `log.md`)

The run lasted from 2026-12-24T09:01:32Z to 2026-12-25T08:59:16Z. The log entries carry `date -u` stamps written by the agent.
- For about the first three hours the agent pursued exclusion and obstruction theorems, for example free Hopf actions and Schwarzschild exclusions. These are not part of this submission.
- From about 12:00Z it turned to synchronized modes on PS rings.
- The entry of 12:59:41Z records the first rational enclosure of t_* on the ratio-2 curve.
- The entry of 12:51:15Z records that the run's README and status were changed to "full solution". The agent's message after the replay of 13:12:25Z repeats that claim. In the entry of 13:18:25Z it found that its projected spin-two calculation had missed a longitudinal component. The later full-tensor treatment, with W₂ in Result B, fixes this. In `trace/`, the complete redacted Codex event stream, these steps are at seq 2517–2701.
- The N ≥ 4096 certificate is recorded at 19:25:28Z.
- The remaining hours went to the nonlinear and horizon arguments (§I.4) and to side results.
- Many log headings say "final" long before the end. The "resumed" entries follow automatic context compactions or the harness's automated Stop-hook prompts. The Stop hook refused 29 attempts to stop, from 09:21Z on 2026-12-24 to 03:15Z on 2026-12-25. Each time it sent a prompt giving the time remaining and asking for an adversarial review and a new attack on the main open part. Neither these prompts nor the task prompt are in the Codex stream, and so they are not in `trace/`.

## References (Part I)

- [Reall] H. S. Reall, Higher dimensional black holes and supersymmetry, Phys. Rev. D 68 (2003) 024024, arXiv:hep-th/0211290, §2.1.
- [PS] A. A. Pomeransky, R. A. Sen'kov, Black ring with two angular momenta, arXiv:hep-th/0612005, Eqs. (1)–(7).
- [CHT] Y. Chen, K. Hong, E. Teo, Unbalanced Pomeransky–Sen'kov black ring, arXiv:1108.1849.
- [Durkee] M. Durkee, Geodesics and symmetries of doubly-spinning black rings, arXiv:0812.0235, §3.3.2.
- [EHNO] R. Emparan, T. Harmark, V. Niarchos, N. A. Obers, New Horizons for Black Holes and Branes, arXiv:0912.2352, §3.3.
- [KL] D. Katona, J. Lucietti, Supersymmetric black holes with a single axial symmetry in five dimensions, Commun. Math. Phys. 405 (2024) 34, arXiv:2206.11782.
- [DHS] Ó. J. C. Dias, G. T. Horowitz, J. E. Santos, Black holes with only one Killing field, arXiv:1105.4167.
- [DSW] Ó. J. C. Dias, J. E. Santos, B. Way, Black holes with a single Killing vector field: black resonators, arXiv:1505.04793.
- [SW] J. E. Santos, B. Way, The black ring is unstable, arXiv:1503.00721.
- [HY] S. Hollands, S. Yazadjiev, Uniqueness theorem for 5-dimensional black holes with two axial Killing fields, arXiv:0707.2775.
- Physics Commons issues #6733, #6244, #2502, #6329, #3829 (github.com/OpenRSI-Foundation/physics-commons).

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up on which Results A and B depend (Part I, §I.0):*

- *II.1: `existence.md`, the run's short existence argument, up to and including the explicit sign test for every N ≥ 4096;*
- *II.2: the sections of the run's main manuscript `solution.md` that II.1 and II.4 use: §1 (the separated potential, the level polynomials and the all-ratio sign), §2 (the vacuum spin identity), §3 (the filled exterior, the energy space and the kernel test), §8 (the rational contact enclosure), §9 up to the localization estimate (25), the subsection of §10 on the two global inverses, and the timelike region (36) of §11;*
- *II.3: `contact-curve.md`, complete (the contact shape as an algebraic number, and its 60-digit enclosure);*
- *II.4: `harmonics-4096.md`, the certificate for every N ≥ 4096;*
- *II.5: the supporting notes that II.4 cites: `uniform-harmonics.md`, `finite-wall.md`, `physical-finite.md` and `adm-form.md` (identity (A1)).*

*Section, equation and theorem numbers are the run's own. Each note has its own equation numbers: (C…) in `contact-curve.md`, (U…) in `uniform-harmonics.md`, (F…) in `physical-finite.md`, (A…) in `adm-form.md`, and (1)–(5) in `finite-wall.md`. Plain numbers elsewhere, and "§n", refer to `solution.md`, also called "the main manuscript" or "the main proof".*

*Editorial changes are only these:*

- *Omitted ranges are marked "Omitted from this document".*
- *A reference to material that is not in this document, or a link to a file that is not in `verify/`, is followed by " [not included]".*
- *A line in square brackets before each excerpt gives its source file and line range.*

*Several excerpts mention nonlinear solutions, black holes, bifurcation or the mean (j = 0) harmonic in passing, for example in section titles, in the subsection of §10 (whose mean-harmonic paragraphs serve the nonlinear step) and in one sentence of §11. Those statements belong to the step from a zero mode to an exact black hole. That step is not claimed (Part I, §I.4). Statements specific to N = 32768 are also not claimed beyond what Result B gives.*

*Links to scripts (`verify_….py`, `enclose_….py`, `check_….py`) and data files (`ring_….txt`) name files of the run. Those without the tag are byte-identical copies in `verify/solution/`. Links to `../sources/…` point to the run's captured outputs and search records, which are not included. Where the run says "independent", it means a second implementation by the same agent. The run's mathematics is copied as written: `\( \)` and `$ $` both occur.*

*The rest of the run's write-up (67 Markdown documents in its `solution/` directory, about 2.1 MB) is not part of this submission. It is available on request.*

## II.1 The existence argument (`existence.md`, lines 1–147)

*[existence.md, lines 1–2 and 6–147]*

# Existence from the minimum of the angular potential


*[Omitted from this document: existence.md lines 3–5: the run's theorem (nonlinear black holes for every coprime pair p<q) and a paragraph of links. The theorem is not claimed in this submission; the claimed statements are Results A and B in Part I, §I.1.]*


## Two signs on the exact family

Use the balanced Pomeransky–Sen'kov solution in mostly-plus signature. The angles $\phi,\psi$ are ring and polar angles, $T$ is time translation, and $Z=p\partial_\phi+q\partial_\psi$. In the parametrization $\lambda=u(1+t)$, $\nu=u^2t$, the ratio $d=q/p$ and the horizon generator $K$ obey
$$
 d=\frac{\sqrt t(1+u^2)}{u(1+t)},\qquad
 K=T+\Omega Z,\qquad 0<u,t<1 .
$$
At each $t\in(0,1)$ take the root $0<u<1$. The synchronized angle and its covector are $\theta=q\phi-p\psi$ and $k=d\theta$. In the free exterior $P=g^{-1}(k,k)$ is positive exactly where $T,Z$ span a timelike plane. This follows by taking a cofactor of the Lorentzian time-angular Gram matrix. With $G(z)=(1-z^2)(1+uz)(1+utz)$ and positive meridional factor $\Lambda$, the exact inverse metric gives $\Lambda P=V_x(x)+V_y(y)$, where $-1<x<1,\ -1/u<y<-1$. The numerators of $V_x,V_y$, over $(1-\nu)^2G$, are given in (2) of the main manuscript. [Original metric, Eqs. (1)–(7)](https://arxiv.org/abs/hep-th/0612005) · [Separated inverse metric](https://arxiv.org/abs/0812.0235) · [Polynomials and conventions](solution.md#1-a-null-orbit-on-each-prescribed-rotation-curve)

Here is an elementary positive starting sign for every fixed $d$. Let $B_x,B_y$ denote the numerators of $V_x/p^2,V_y/p^2$, so their angular coefficients in (2) are $(-1,d)$. Put $\sqrt t=uw$, $s=-uy$. The relation $w(1+u^2)=d(1+u^2w^2)$ has the analytic small-$u$ solution $w(0)=d$. At bounded $x$ the angular numerator $B_x$ tends uniformly to $1$ and its denominator is positive and bounded above. Thus $V_x/p^2$ has a uniform strictly positive lower bound. For $B_y=\alpha+2d\gamma-d^2\beta$, substitution of $y=-s/u$ makes all its polynomial coefficients in $s$ analytic in $u$. In fact $\nu=u^4w^2$ and $\lambda=u(1+u^2w^2)$. At $u=0$ the three polynomials $(\alpha,\gamma,\beta)$ evaluated this way are $(d^2s^4,-ds^3,1-2s)$. Synchronization makes $B_y(-1/u)=0$ exactly. Division by $1-s$ thus gives a polynomial with the coefficientwise limit
$$
 D_u(s)=-\frac{B_y(-s/u)}{1-s}
 \ \longrightarrow\ d^2(1-s)^2(1+s).
$$
The normalized radial potential is
$$
 \frac{V_y}{p^2}
 =\frac{D_u(s)}{(1-\nu)^2(s^2/u^2-1)(1-ts)},\qquad u<s<1.
$$
It is positive on $u<s\le1/2$ for all sufficiently small $u$, by uniform convergence of the numerator. On $1/2\le s<1$ its numerator stays bounded and its positive denominator exceeds $c/u^2$ for some $c>0$. Thus $V_y/p^2\ge-Cu^2$ on that half. Combining the two estimates proves $P>0$ on the entire free exterior at every sufficiently small positive $t$ on this curve. The formula includes arbitrarily small distances to the radial axis and to the horizon. [Exact expansion and division](verify_ring_contact.py) · [Independent test from the Lorentzian metric](check_ring_frame.py)

At the opposite end of the curve introduce $j=-u(1+y)/(1-u)$. The cleared polynomial $f=-u^2(1+t)^2G(x)G(y)\Lambda P/[p^2(1+uy)]$ has the sign of $P$ in the interior. Direct substitution at $t=1,\ x=-u,\ j=2/3$ gives
$$
 f=\frac{(u-1)^6(u+1)^3}{27}(u^4-6u^2-12u-3)<0 .
$$
Here $u=d-\sqrt{d^2-1}\in(0,1)$, so a strictly negative interior point already occurs on a nonextremal seed. On a closed interval between the positive and negative seeds, any nonpositive points stay in a compact subset of the free rectangle in $x,j$. At infinity $T$ is timelike. In a small exterior collar of a regular nondegenerate horizon $K$ is timelike. On an open axis the surviving stationary-angular plane is Lorentzian and contains the nonzero surviving component of $Z$. At the joint fixed point $T$ is timelike. These facts persist in neighborhoods, uniformly on the compact nonextremal parameter interval. [Extremal substitution](verify_ring_frame.py) · [Global structure and regular charts of the exact ring](https://arxiv.org/abs/0911.0802)

Fix the overall scale on this nonextremal interval by setting the surface gravity to one. Take the first $t_*$ at which a nonpositive point occurs. On that seed $P\ge0$ and $P=0$ at a free point. The separation makes both coordinates global minimizers of their respective potentials. The numerator of $V_y-c$ loses the horizon factor for every constant $c$, leaving degree at most three. It is not identically zero because of the pole at $y=-1$. For the numerator of $V_x-c$ the degree is at most four. Its signs at $-1/u,-1$ are strictly negative and strictly positive, respectively, because $u<\sqrt t$ for $d>1$. The explicit factors are displayed in §1. One root is therefore outside the physical angular interval. At the minimum each physical level root has even multiplicity. These two degree bounds force multiplicity exactly two and uniqueness in each coordinate. Thus $P$ has exactly one zero and a positive definite meridional Hessian. [Level-polynomial evaluations](solution.md#1-a-null-orbit-on-each-prescribed-rotation-curve)

There is a separate algebraic proof that this critical zero is the only one on the entire fixed-ratio family and is transverse in shape. It eliminates the equal levels of the two separated potentials. The resulting polynomial has one Descartes sign change in \(r+r^{-1}-2d\), where \(r=\sqrt\nu\). For \(d=2\) the limiting shape has algebraic degree 84. [Exact equation and arithmetic certificate](contact-curve.md)

In a fixed meridional coordinate chart put $z(t)$ equal to the analytic critical point continuing that zero, and $m(t)=P(t,z(t))$. This defines a **local minimum in the compact chart**. Spatial infinity has its own vanishing scale for $P$. On the precontact side $m(t)>0$ and $m(t_*)=0$, so
$$
 m(t)=(t_*-t)^h C(t),\qquad h\ge1,\quad C(t_*)>0
$$
for an integer $h$ and an analytic $C$. In particular $m$ is invertible on a one-sided open neighborhood of $t_*$. For a large integer $N$ use $\gamma=Nm(t)>0$ in a fixed compact subinterval of $(0,\infty)$. The resulting seeds tend uniformly to the contact. The moving center $z(t)$ will be used at every $N$.

### Two nonextremal rings at velocity ratio two

On this one velocity-ratio curve the sign change has a short rational certificate. Use \(r=\sqrt\nu\), so \(t=r(2-r)/(1-2r)\) and \(u^2=r^2/t\). The two seeds \(r=1/5\) and \(r=4/15\) obey
\[
 \begin{array}{c|c|l}
 r&t&\Lambda P\\ \hline
 1/5&3/5&>1/20\quad\text{throughout the free exterior},\\
 4/15&104/105&-2775073/40303575<-1/20\quad\text{at }x=0,\ uy=-3/4 .
 \end{array}
\]
These bounds are in the separated units from (2). On the second ring at unit PS length scale, the physical inverse metric itself gives \(P=-7539873341/34570224960\). The two horizon roots are distinct on each seed because \(0<t<1\). [Separated inverse metric](https://arxiv.org/abs/0812.0235) · [Original five-metric](https://arxiv.org/abs/hep-th/0612005)

For the positive test put \(D(z)=(1-\nu)^2G(z)\), \(w=uz\) and \(c=13/16\). Denote the numerators of \(V_x,V_y\) in (2) by \(B_x,B_y\). Substitution of \(t=3/5,\ u^2=1/15\) gives
\[
 \begin{aligned}
 A(w)&=15625(B_x-cD)=7481+41768w+183960w^2+92328w^3-385281w^4,\\
 B(w)&=-15625(B_y+cD)/(1+w)=60089+131439w+52521w^2-50049w^3 .
 \end{aligned}
\]
The physical angular interval in \(w\) lies in \([-4/15,4/15]\), and the radial one in \([-1,-1/4]\). On these enclosing intervals the least of the five Bernstein coefficients of \(A\) and the least of the four coefficients of \(B\) are \(6593521/5625>1172\) and \(565/2\), respectively. Hence \(V_y>-c\), since \(D(y)<0\) and \(1+uy>0\). In the angular interval \(0<D(x)<(1-\nu)^2(1+4/15)(1+4t/15)<3/2\). Thus \(V_x-c>1172/(15625\cdot 3/2)>1/20\). On the negative test ring \(u^2=14/195\) places the specified radial point strictly between the horizon and the axis. Substitution in (2) gives the table entry.

At the positive seed this also gives a scalar wave estimate at every nonzero harmonic. Let \(f=e^{iN(2\phi-\psi)}a(x,y)\) have regular horizon and axis data and finite exterior energy, and let \(d\mu\) be the positive metric volume per unit stationary time. Integration by parts for the scalar wave gives
\[
 \operatorname{Re}\int\bar f(-\Box f)\,d\mu
 =\int\left(g^{ij}\partial_i\bar a\,\partial_j a+N^2P|a|^2\right)d\mu
 \ \ge\ \frac{N^2}{20}\int |a|^2\frac{d\mu}{\Lambda}.
\]
Here \(i,j\) range over the two meridional coordinates. The formula holds first for tests cut off on the flat end and extends to the energy form by density. In particular a regular decaying scalar zero mode in this character has zero amplitude on the \(t=3/5\) seed.

An independent exact calculation uses \(F(x,y)+4J(x,y)-4F(y,x)\) from the time-angular Gram determinant in the original PS metric. Clearing its common factors gives a polynomial of degree at most four in each of \(ux,uy\). Agreement with the separated numerator at five distinct rational nodes in each coordinate proves the polynomial identity on each of these two seeds. The standalone verification needs only the Python standard library. Durkee proved radial monotonicity in his §3.3.2 for vanishing polar momentum. Both momenta here are nonzero. [Exact check](verify_ring_sign_witnesses.py) · [Verification output](../sources/recheck_ring_sign_witnesses.out) [not included] · [Durkee, §3.3.2](https://arxiv.org/abs/0812.0235)

The optional `--cross-check` runs a second exact positivity test using Sturm sequences and evaluates the original Chen–Hong–Teo metric at 100-digit precision. It finds no zero of \(A-1172\) or \(B-282\) on their respective enclosing intervals. At the negative point both the physical and the separated values agree with the fractions above to absolute error below \(2\times10^{-99}\). The continuum bounds follow from the polynomial tests. [CHT metric, §3 and Appendix B.1](https://arxiv.org/abs/1108.1849) · [Independent output](../sources/recheck_ring_sign_witnesses_cht.out) [not included]

## The tensor mode

In normal meridional coordinates at the contact, diagonalize the Hessian of $P$ with eigenvalues $2\omega_i^2>0$. Let $L$ be the constant orbit Killing combination equal there to $k^\sharp$. Write $G_{IJ}$ for the three-dimensional orbit Gram matrix, take $S=Z/|Z|$ at the point extended as a constant combination, and set $A_i=\partial_iG(L,S)/2,\ a^2=\sum_i A_i^2$. Since $dP=0$, $\partial_iG(L,L)=0$. Twice differentiating $k^TG^{-1}k$ gives $\partial_{ij}P=-\partial_{ij}G(L,L)+8A_iA_j$. Indeed the covectors $\partial_iG(L,\cdot)$ annihilate $L$ and their pairings use only their $S$ components. The vacuum identity $\Box g(L,L)=2\nabla_\mu L_\nu\nabla^\mu L^\nu$ evaluates to $4a^2$ because the only derivatives have one meridional and one orbit index. Hence
$$
 \omega_1^2+\omega_2^2=2a^2,\qquad
 e=\omega_1+\omega_2\le2a,\qquad \gamma_*=4a-e>0 .
$$
[Connection and Hessian derivation](solution.md#2-the-vacuum-spin-identity)

On covectors let $W_1=-\Box$, and on symmetric covariant tensors let $W_2=-\Box-2\operatorname{Riem}$ with curvature action $R_{acbd}h^{cd}$. At the contact let $C_s$ be the connection action along $k^\sharp$ in an orbit-invariant frame on rank $s$, and $M_s=-2iC_s$. The null line of $L$ is fixed by $C_1$ since $\nabla_LL=0$. Lorentz skewness gives a filtration by that line and $L^\perp$. On the three-dimensional Euclidean quotient $L^\perp/L$ the connection rotates $S$ and the meridional direction of $A$, at speed $a$, and fixes their orthogonal line. The other two quotients have zero action. Thus $M_1$ has spectrum $0,\pm2a$ with each nonzero eigenvalue simple. On symmetric squares $M_2$ has a simple bottom eigenvalue $-4a$ and all remaining eigenvalues are at least $-2a$. This also follows by triangularizing $M_1$ and adding pairs of diagonal entries. Simultaneous reversal of time and both angles composed with conjugation is a real structure in one positive character. In compatible real bases these two matrices are real. [Full spin matrix and wave convention](solution.md#full-tensor-and-covector-equations)

Keep the Fourier harmonics $\ell=jN,\ j=1,2,\ldots$, and their conjugates. Impose simultaneous reversal on the real metrics to fix angular phase. In character $e^{i\ell\theta}$, put $\zeta=\sqrt\ell\,(z-z(t))$ in coordinates whose linear part is orthonormal and diagonal at contact. The model for $W_s/\ell$ is
$$
 H+M_s+j\gamma,\qquad H=-\Delta_\zeta+\omega_1^2\zeta_1^2+\omega_2^2\zeta_2^2 .
$$
Block orthogonality gives $\Box\theta=0$. Differentiating the carrier twice gives the potential $\ell P$ and spin $-2iC_s(t,z)$. All other first-order terms in the scaled variables are $O(\ell^{-1/2})$, and the remaining zeroth-order terms are $O(\ell^{-1})$. The ground eigenvalue of $H$ is $e$, the ground state is Gaussian, and the next gap is $2\min_i\omega_i$.

Set $\eta=\min(\gamma_*,2a,2\omega_1,2\omega_2)/16$, and take $|\gamma-\gamma_*|\le\eta$. In each rank choose a constant positive inner product in which distinct generalized eigenspaces of $M_s$ are orthogonal. Rescaling successive vectors in its real Jordan chains makes the norm of the nilpotent part less than $\eta$. Thus the real part on the complement of the tensor ground spin line is at least $-2a-\eta$, and the tensor ground spin line itself is an orthogonal reducing line. In rank one the real part is at least $-2a-\eta$. This construction permits Jordan blocks.

For tensors at $j=1$ add $\beta P_g$, where $\beta=4\eta$ and $P_g$ is the orthogonal projection onto the oscillator ground state times the ground spin line. The lifted ground has eigenvalue at least $3\eta$. On its spatial excitations the gap $2\min_i\omega_i$ suffices, and on the spin complement the gap is at least $2a-\eta$. For tensors with $j\ge2$ the lowest real part is at least $j\gamma-\gamma_*$. For covectors it is at least $e-2a-\eta+j\gamma$. All are positive throughout the interval. The mass lower bounds are uniform multiples of $1+j\gamma$, since they grow linearly for large $j$. Also $H$ is bounded in form by the model form plus a constant times the mass. Consequently the real part of the model form, with the sole lift just described, controls
$$
 c\left(\|\partial_\zeta v\|^2+\sum_i\|\omega_i\zeta_i v\|^2
                     +(1+j\gamma)\|v\|^2\right)
$$
with one $c>0$. All norms here use the chosen constant positive pairing.

The rescaled Lorentzian metric itself has a vacuum plane-wave limit. Solving its ungauged linearized Einstein equation gives the same simple first threshold, with an explicit tensor whose tidal curvature variation is nonzero. [Independent physical calculation](wave-limit.md) [not included]

## The inverse with horizon and infinity

In a ball of fixed small radius about $z(t)$, Taylor's theorem, $d_zP(t,z(t))=0$, and continuity of its Hessian give
$$
 \left|\ell P-j\gamma-\sum_i\omega_i^2\zeta_i^2\right|
 \le\varepsilon\sum_i\omega_i^2\zeta_i^2 .
$$
For any prescribed $\varepsilon>0$, choose a sufficiently small ball and then sufficiently large $N$. The bound holds throughout that ball for **all** $j$. The meridional principal matrix and the spin are within $\varepsilon$ of their contact values. Differentiating the principal coefficient in the form costs $O(\ell^{-1/2})$, absorbed by the model estimate. Take the Gaussian ground tensor at scale $N^{-1/2}$, cut it off in a smaller ball and normalize its constant-pairing norm to one. Denote it by $r_N$ and its dual row by $\ell_N$. Replacing the full-plane projection by $r_N\ell_N$ costs $o(1)$ in the inner form, by the Gaussian tail. The cutoff center and both the source and row depend continuously on the shape.

Use the regular filling of the horizon by the normal disk of the co-rotating imaginary time circle, with time generator $iK/\kappa$, and use stationary spatial coordinates at the flat end. Smooth disk tensors invariant under its circle, with Wick reality, are the horizon data. The symmetric seed and $Z$-invariant physical fields allow changes between constant co-rotating and stationary time slots on regular overlaps. Outside the inner ball, the real part of the compact principal form is positive on unit covectors annihilating $Z$. In the open chart this follows from the timelike $T,Z$ plane, the spacelike stationary section and the positive squared time covariable after the Wick change. At the normal disk it follows from regularity of the nondegenerate co-rotating horizon. The axial and common fixed-point charts in the first section supply the other boundary cases. Compactness gives a finite $C$ for which adding $-C\mathcal L_Z^2$ to an extension of the operator there makes the real principal form positive on every real covector. This added term vanishes identically on the fields. On the end the stationary spatial principal matrix tends to a positive constant matrix. [Disk and energy space](solution.md#the-filling-and-the-positive-coordinate-gauge) · [Pointwise principal matrix test](global-effective.md#the-axial-contribution-to-the-principal-symbol) [not included]

Specifically, integration by parts on the outer patches bounds $\operatorname{Re}(v,W_s v)$ below by $c_o\|\nabla v\|^2-C_o\|\sqrt wv\|^2$, where $w=1$ in the compact region and $w=(1+r^2)^{-1}$ on the flat end. The differentiated asymptotic falloff controls the first- and zeroth-order terms there. For $Y=\partial_\phi$ the identity $\mathcal L_Y v=iq\ell v$, together with $\sqrt w|Y|+|\nabla Y|\le C'$, gives $\ell^2\|\sqrt w v\|^2\le C''(\|\nabla v\|^2+\|\sqrt wv\|^2)$. For large $\ell$ the outer form of $W_s/\ell$ therefore controls both $\ell^{-1}\|\nabla v\|^2$ and $\ell\|\sqrt wv\|^2$. The constants are uniform while $t\to t_*$, since the outer set excludes a fixed neighborhood of the contact.

Combine the inner and outer pairings using invariant cutoffs whose squares sum to one. Their compact overlaps have bounded positive norm ratios. For a meridional cutoff $\chi$, the vector obtained by raising $d\chi$ is real and meridional. Integrating the first derivative of $v$ in the real cutoff commutator as a derivative of $|v|^2$ leaves a cost $O(1/\ell)$ times compact mass for $W_s/\ell$. Choose the outer cutoffs zero on the support of $r_N$. The resulting real form controls the weighted mass $m_X(v)^2$, defined by the sum of the three cutoff mass norms with weights $1,1,w$, with a positive constant independent of $j,N,\gamma$. It retains positive derivative control and, for each fixed $\ell$, is coercive on the completion in (5). Lax–Milgram gives a bounded inverse. In particular, for tensors at $j=1$, with $A=W_2/N$,
$$
 G_N=(A+\beta r_N\ell_N)^{-1},\qquad
 m_X(G_NF)\le C_1\|F\|_2
$$
for sources supported on the packet patch, uniformly in $N,\gamma$. The same coercivity without a lift excludes all covector kernels and all $j\ge2$ tensor kernels in those nonzero harmonics. This uses the energy condition on the physical end and smoothness at the bifurcate horizon. [Global form and cutoff argument](global-effective.md#coercivity-through-the-axes-the-horizon-and-the-end) [not included]

A second proof of the outer mass estimate works directly in the Lorentzian metric by reflecting the stationary slice normal. It gives the sign of the horizon acceleration square, uniform bounds through the axes and end, and an exact formula for the meridional cutoff error. [Physical exterior form (A1)–(A3)](adm-form.md)

The whole tensor equation in the selected nonzero harmonic is now measured by the real scalar $d_N=1-\beta\ell_N G_N r_N$. A zero gives a kernel element $G_N r_N$, and its line is the entire kernel. Write $\lambda_0=\gamma-\gamma_*$. On the packet,
$$
 E_N=(A-\lambda_0)r_N,\qquad \|E_N\|_2=o(1)
$$
uniformly on the parameter interval. On bounded $\zeta$-sets this follows from the moving-center expansion. Throughout the cutoff ball the quadratic Taylor bounds above dominate each residual term by a fixed polynomial times the Gaussian, and cutoff derivatives at a fixed unscaled distance have vanishing tails. Applying $G_N$ to $(A+\beta r_N\ell_N)r_N=(\beta+\lambda_0)r_N+E_N$ gives
$$
  (\beta+\lambda_0)d_N=\lambda_0+\beta\ell_N G_N E_N=\lambda_0+o(1).
$$
Reality follows from the reversal and the compatible real projection. Thus $d_N$ has opposite endpoint signs and all its zeros in the interval satisfy $Nm(t)=\gamma_*+o(1)$.

For $(p,q)=(1,2)$ the physical exterior estimates give an explicit instance of this sign test. With $\sigma=N(t_*-t)$ and $N\ge4096$, the lift is $.14$ and the inverse costs at most $1/.025$ on the packet source. At $\sigma=.54,.57$ the absolute trial coefficients exceed $.008852,.011860$ with negative and positive signs respectively. The corresponding defect norms are below $.001214,.001257$. In the characteristic identity the denominator exceeds $.128$, and the two numerators keep their signs by margins greater than
$$
 .008852-\frac{.14\cdot.001214}{.025}=.0020536,\qquad
 .011860-\frac{.14\cdot.001257}{.025}=.0048208 .
$$
In particular at $N=4096$ at least one balanced seed carrying the physical zero mode lies in $0.94571138<t<0.94571871$. This follows by subtracting $.57/4096$ and $.54/4096$ from the respective bounds on $t_*$. [Full-exterior estimates and characteristic identity](harmonics-4096.md#signs-and-nonlinear-conclusion) · [Rational contact enclosure](solution.md#rational-contact-enclosure) · [Independent arithmetic check](../sources/check_records.py) [not included]

### Testing whether a small residual can give a false crossing

Consider the real pencil \(A(\lambda)=\bigl(\begin{smallmatrix}\lambda&\varepsilon\\-\varepsilon&0\end{smallmatrix}\bigr)\) with \(\varepsilon>0\). It is self-adjoint for \(\operatorname{diag}(1,-1)\), as the physical wave operator is for its signed pairing. For \(r=(1,0)^T\), the trial value is \(\lambda\) and \(\|(A-\lambda)r\|=\varepsilon\) for every \(\lambda\). Yet \(\det A=\varepsilon^2\) everywhere. With \(G=(A+\beta rr^T)^{-1}\) one has \(r^TGr=0\) and \(r^TG(A-\lambda)r=1\). This example tests the need to control the inverse applied to the defect. On the ring the exterior mass estimate bounds precisely that term. At the two ratio-two endpoints the error in the numerator of the physical characteristic is strictly smaller than the absolute trial value, with the margins given above. [Symbolic test](verify_ring_bifurcation.py) [not included] · [Full-domain estimate and endpoint enclosures](harmonics-4096.md)


*[Omitted from this document: existence.md lines 148–204: the section "Zero harmonic and nonlinear continuation" (the j=0 inverse, the nonlinear continuation, the gauge removal, the isometry group and the event horizon). This is argued in the run and not claimed here; see Part I, §I.4.]*


## II.2 Sections of the main manuscript (`solution.md`) used above

*[solution.md, line 1 (title)]*

# Five-dimensional stationary vacuum black rings with one axial symmetry

*[Omitted from this document: solution.md lines 2–28: the run's summary theorem and overview. They state nonlinear results and side results that are not claimed in this submission.]*

*[solution.md, lines 29–126: §1 up to the end of its subsection "The sign of the whole angular potential along the balanced family"]*

## 1. A null orbit on each prescribed rotation curve

Use mostly-plus signature. For the exact PS metric let $T$ be the stationary translation and use its original ordering $(\phi,\psi)=(\text{ring},\text{polar})$, both of period $2\pi$. The surface gravity $\kappa>0$ sets the overall length scale. Write
$$
 \lambda=u(1+t),\quad \nu=u^2t,\quad 0<u,t<1,\qquad
 G(z)=(1-z^2)(1+uz)(1+ut z).
$$
The orbit rectangle is $-1<x<1,\ -1/u<y<-1$. The spatial section of stationary time is spacelike on the entire exterior. The future horizon generator is $K=T+B$, where $B=\Omega_{\rm ring}\partial_\phi+\Omega_{\rm polar}\partial_\psi$. The angular velocities give
$$
 d=\frac{\Omega_{\rm polar}}{\Omega_{\rm ring}}
 =\frac{\sqrt t(1+u^2)}{u(1+t)},\qquad
 u(t)=\frac{2\sqrt t}{d(1+t)+\sqrt{d^2(1+t)^2-4t}}.                 \tag{1}
$$
In what follows $d=q/p>1$, $Z=p\partial_\phi+q\partial_\psi$, $\theta=q\phi-p\psi$, and $B$ is a multiple of $Z$. In particular $\theta$ is invariant under both horizon flow and stationary time. [Exact metric, Eqs. (1)–(7)](https://arxiv.org/abs/hep-th/0612005) · [Horizon velocities and temperature](https://arxiv.org/abs/0712.2425) · [Spacelike stationary section](https://arxiv.org/abs/1010.0213) · [Global analytic exterior](https://arxiv.org/abs/0911.0802)

Let $k=d\theta$, $P_0=g^{-1}(k,k)$, and let $\Lambda>0$ denote the common meridional coefficient, so that the meridional inverse is $\Lambda^{-1}\operatorname{diag}(G(x),-G(y))$. The time-angular Gram block is orthogonal to these directions. Its determinant is negative in the free rectangle. The cofactor formula shows that $P_0>0$ precisely when the plane of $T,Z$ is timelike there. The following separated expression follows from the inverse metric. Put $a_0=-p,\ b_0=q$ and set
$$
\begin{aligned}
 \alpha(z)&=\nu(1-z^2)[-(1+\lambda^2)-\nu(1-\nu)+\lambda z(2-3\nu)-(1-\lambda^2)z^2],\\
 \beta(z)&=1+\lambda^2+\lambda z[1+(1-\nu)^2]-\nu z^2[2\lambda^2+\nu(1-\nu)]\\
 &\quad-\lambda\nu^2 z^3(3-2\nu)-\nu^2z^4[1-\lambda^2+\nu(1-\nu)],\\
 \gamma(z)&=\lambda\sqrt{\nu}(1-z^2)[\lambda-(1-\nu^2)z-\lambda\nu z^2].
\end{aligned}
$$
Then
$$
 \Lambda P_0=V_x(x)+V_y(y),\quad
 V_x=\frac{\beta a_0^2+2\gamma a_0b_0-\alpha b_0^2}{(1-\nu)^2G},
 \quad
 V_y=\frac{\alpha a_0^2-2\gamma a_0b_0-\beta b_0^2}{(1-\nu)^2G}.       \tag{2}
$$
Both angular labels have been converted from the ordering in the inverse-metric source. [Durkee, Eq. (4) and the separated geodesics](https://arxiv.org/abs/0812.0235) · [Independent polynomial verification](verify_ring_scalar.py)

Here is a finite exact sign test that includes every $d>1$. Write $j=-u(1+y)/(1-u)$, $A_0=u(1+t)$ and define
$$
 f=-\frac{A_0^2G(x)G(y)}{p^2(1+uy)}(V_x+V_y).
                                                                    \tag{3}
$$
This is the polynomial in $(u,t,x,j)$ obtained after substituting (1) for $b_0/(-a_0)$. Its sign is that of $P_0$ on the open rectangle. For clarity, (3) uses $a_0=-p,\ b_0=p\sqrt t(1+u^2)/[u(1+t)]$ before the substitution for $y$. On $t_0=1/4$ the polynomial $4^5f/(1-u)$ has degrees $(8,4,3)$ in $(u,x,j)$. On $[0,1]\times[-1,1]\times[0,1]$ its tensor Bernstein coefficients include 153 strictly positive entries and 27 zeros. Thus it is positive in the open box. This certificate uses only expansion of the explicit metric polynomials. In one variable after mapping the interval to $[0,1]$, the coefficient at $k$ is $\sum_{i\le k}c_i\binom{k}{i}/\binom{n}{i}$ for power coefficients $c_i$ and degree $n$. The basis functions are positive in the open interval. At the opposite endpoint direct substitution gives
$$
 f(u,1,-u,2/3)=\frac{(u-1)^6(u+1)^3}{27}(u^4-6u^2-12u-3)<0 .
$$
In (1), $u(1)=d-\sqrt{d^2-1}\in(0,1)$. Consequently a strictly negative point already occurs at a nonextremal shape $t<1$. [Initial sign certificate](verify_ring_contact.py) · [Polynomial construction and extremal substitution](verify_ring_frame.py)

At the particular velocity ratio two, both signs can be obtained at explicit nonextremal parameters. On the seed with $\sqrt\nu=1/5$ and $t=3/5$, a quartic and a cubic give $\Lambda P_0>1/20$ everywhere in the open exterior. At $\sqrt\nu=4/15$, $t=104/105$, $x=0$ and $uy=-3/4$, the exact value is $\Lambda P_0=-2775073/40303575<-1/20$. Both calculations also follow from the original unseparated time-angular Gram. [Nine Bernstein coefficients and the two seed metrics](existence.md#two-nonextremal-rings-at-velocity-ratio-two) · [Rational verification](verify_ring_sign_witnesses.py)

Nonpositive points stay in a compact subset of the free rectangle on the intervening closed **nonextremal** parameter interval. The co-rotating $K$ is timelike in a uniform exterior horizon collar and $T$ is timelike at large radius. On an open axis the surviving time and angle have Lorentzian Gram matrix. This follows by dividing the PS Gram determinant by the squared length of the collapsing circle, both with a simple zero in squared polar radius. The surviving component of $Z$ is nonzero. At the common fixed point the two spatial plane rotations leave a timelike line spanned by $T$. Local timelike combinations of $T,B$ therefore supply neighborhoods of all these strata. Their convex combinations with invariant cutoffs can be taken equal to $K$ near the horizon and $T$ near infinity. A covector annihilating a timelike vector has positive square. This argument handles the vanishing infimum of $P_0$ at spatial infinity. Compactness and continuity now give a first $t_*>t_0$ with an interior zero of $P_0$. Throughout $[t_0,t_*)$ the time and horizon rotation span a timelike direction at every exterior point.

At a first zero $(x_*,y_*)$, $V_y$ has an interior local minimum by (2). For $v=\sqrt t$ the numerator of $V_y$ at $y=-1/u$ equals
$$
 \frac{(1-u^2)(1-u^2v^4)}{u^2}
 [a_0v(1+u^2)+b_0u(1+v^2)]^2=0.
$$
Thus the numerator of $V_y-c$ for any constant $c$ loses a factor $1+uy$. Its remaining degree is at most three. It cannot vanish identically, since at $y=-1$ the original numerator is $-(1-\nu)^2(1-\lambda+\nu)^2 b_0^2\ne0$. The denominator is nonzero at the minimum. Taking $c=V_y(y_*)$, even multiplicity at a minimum forces multiplicity exactly two. It follows that $V_y''(y_*)>0$. Two different global radial minima at that level would require at least four roots counted with multiplicity, exceeding the reduced degree.

There is also a strict angular root count for every $d>1$. Let $A_c(z)$ be the numerator of $V_x-c$ over the denominator $(1-\nu)^2G(z)$ in (2). Its degree is at most four. At two roots of $G$ it satisfies
$$
 A_c(-1/u)=-\frac{p^2(1-u^2)(u^2-t)^2(1-u^2t)^2(1-u^2t^2)}{u^4(1+t)^2}<0,
 \qquad A_c(-1)=p^2(1-u)^2(1-u^2t)^2(1-ut)^2>0.
$$
Indeed $d-1=(\sqrt t-u)(1-u\sqrt t)/[u(1+t)]>0$. Hence every level polynomial has a root strictly between $-1/u$ and $-1$. At the global minimum of $V_x$ an interior zero has even multiplicity, with at most three roots left in the degree count. Its multiplicity is therefore two and there is only one such minimizer. At a first zero of (2), nonnegativity on the whole product rectangle forces each separated coordinate to realize its global minimum. Both are unique and quadratic. Since $\Lambda>0$ and the value and first derivatives vanish, $P_0$ has a unique zero in the meridional rectangle and its meridional Hessian is positive definite. [Exact polynomial identities](verify_ring_contact.py)

### An exact equation for the critical family

There is exactly one synchronized, zero-energy null geodesic with constant meridional coordinates on the free exterior of the entire fixed-ratio family, up to the seed isometries and affine rescaling. A second shape with a stationary zero of any meridional signature is excluded. Write \(r=\sqrt\nu,\ w=r+r^{-1}\). Its shape is \(t_*=r(d-r)/(1-dr)\), where \(w\) is the only root on \(w>2d\) of an integer polynomial \(Q(d,w)\) of degrees \((51,42)\). The separated critical levels give this polynomial by two one-variable discriminants and one resultant. After shifting \(w=2d+v,\ d=1+h\), every coefficient in the first two \(v\) rows is positive and all other nonzero coefficients are negative. This proves uniqueness and transversality for all real \(d>1\). At \(d=2\), \(t_*\) has algebraic degree 84. An independent double discriminant of the unseparated five-dimensional metric gives the same degree-84 factor in \(r\). [Proof and coefficients](contact-curve.md#elimination-of-the-meridional-coordinates) · [Original-metric verification](contact-curve.md#an-independent-determinant-at-d2)

The threshold is strictly convex in \(d\). As \(d\downarrow1\) it has expansion \(1-A\sqrt{d-1}+A^2(d-1)/2+O((d-1)^{3/2})\), with \(.09014848354886890649<A<.09014848354886890650\). A quartic in \(1-d^{-2}\) and two square roots approximate \(t_*(d)\) with absolute error below \(10^{-9}\sqrt{1-d^{-2}}\) on the entire velocity-ratio interval. [Derivation and exact error bound](contact-curve.md#a-uniform-approximation-and-strict-convexity)

### The sign of the whole angular potential along the balanced family

For every fixed angular-velocity ratio $d>1$, the first-contact shape $t_*(d)$ is the unique transition between strictly positive $P_0$ everywhere in the free exterior and strictly negative $P_0$ somewhere there. At the transition the zero is spatially nondegenerate and satisfies the following bounds.
$$
  \frac1{20}<\frac{1-t_*}{1-u(t_*)}<\frac1{10},
  \qquad b=-\frac{d}{dt}P_0(t,x_*,j_*)\big|_{t=t_*}>0 .
$$
The derivative follows the fixed-ratio curve at fixed meridional coordinates. Holding $u\in(0,1)$ fixed instead gives exactly one transition with the same bounds and negative $t$ derivative. These statements concern the exact balanced seed, and allow real, including irrational, angular-velocity ratios by taking $k=d\,d\phi-d\psi$ in the calculation.

To prove them, use the meridional coordinate $X=(x+u)/(1+ux)$ and shape variable $s=(1-t)/(1-u)$. Define the polynomial
$$
 F(u,s,X,j)=\frac{(1-uX)^4}{(1-u)^6}
 f\left(u,1-(1-u)s,\frac{X-u}{1-uX},j\right).
$$
The notation $f$ is (3), in which the factor $p^2$ has already been divided out. The transformations preserve its sign and send the physical angular interval to $-1<X<1$. Exact division after substitution gives integer coefficients and degrees $(11,5,4,3)$. Write $B=2t(1+t)(1+u)$ and $c=u(1+u^2)s$. Along a fixed ratio (1) gives $u'=c/B$ and $s'=(sc-B)/[(1-u)B]$. At a critical zero, varying $X$ or $j$ in this identification contributes zero to the slope. The sign of the negative $t$ derivative is therefore the sign of
$$
  S=(B-sc)F_s-(1-u)cF_u .
$$
When $u$ is fixed, this sign is that of $F_s$.

The following rational-polynomial inequalities hold on $0<u<1$, $-1<X<1$, $0<j<1$.

* $F>0$ throughout $1/10\le s\le1$.
* $F(u,s,0,2/3)<0$ throughout $0\le s\le1/20$.
* In $1/20\le s\le1/10$, at every solution of $F=F_X=F_j=0$ one has both $S>0$ and $F_s>0$.

Here are full specifications of the finite sign checks. Form the tensor Bernstein coefficients from the power coefficients by the formula following (3). If all are nonnegative, strict positivity on each physical relative face follows when at least one coefficient restricted to that face is positive. Bisections cycle through $(u,s,X,j)$ and use de Casteljau at $1/2$ with exact integer scaling. The positive first slab takes ten boxes with maximum depth four. For the second claim all coefficients of $-27F(u,s,0,2/3)$ on $[0,1]\times[0,1/20]$ are positive. On the intervening slab accept a box on the first applicable test from $F\ne0$, $S>0$, $F_X\ne0$, $F_j\ne0$, certifying a single strict sign for each nonvanishing test. These accept respectively 17, 13, 2 and 6 boxes, at depth at most seven. Replacing $S$ by $F_s$ gives the same counts. Shared subdivision faces are included. Only the original exterior endpoints of $u,X,j$ can be omitted from strict-face tests. The source polynomials, exact division, basis changes, subdivision and tests are in the certificate. A second program differentiates the two-by-two Gram determinant from the original metric and checks the chart transformation and slopes. [Exact all-ratio certificate](enclose_ring_all_ratios.py) · [Independent full-metric tests](check_ring_all_ratios.py) [not included]

If $s\ge1$, then $t\le u$ and $2\sqrt t\le 1+u$; the sufficient timelike inequality (36), proved directly from (3) in §11, applies. For a fixed ratio $d>1$, $s>1/10$ at $t=1/4$ and $s\to0$ as $t\to1$. Throughout the intervening slab $sc<B$, so $s$ decreases as $t$ increases. Any transition takes place at an interior zero with no negative point on that seed. Indeed on each closed nonextremal subinterval, the timelike collars of §1 confine all nonpositive points to a common compact free patch. At such a transition both separated functions have their unique nondegenerate minima by the preceding root counts. Thus the minimum of $P_0$ in the patch is locally the value at an analytic critical point. It changes from positive to negative as $t$ increases by the strict derivative just proved. A second boundary of the set of shapes admitting a negative point would require the reverse sign change. This proves uniqueness of the transition and the sign on either side. At fixed $u$, the same argument uses $s'= -1/(1-u)$ and $F_s>0$. There are no transitions with $d\le1$, since then $t\le u^2$ and (36) applies. Finally the Jacobian in $(t,X,j)$ of $(P_0,\partial_XP_0,\partial_jP_0)$ is invertible at every contact, by the nonzero slope and positive Hessian. The implicit function theorem and uniqueness show that $t_*(d)$ and the meridional contact are real analytic for all $1<d<\infty$.


*[Omitted from this document: solution.md lines 127–168: the subsections "The contact shape decreases strictly with the angular-velocity ratio" and "Expansion at large angular-velocity ratio" of §1. They concern ratios other than 2.]*

*[solution.md, lines 169–258: §2 and §3, complete]*

## 2. The vacuum spin identity

Use meridional normal coordinates $z=(z_1,z_2)$ at one such point. Let $G_{IJ}$ now denote the time-angular Gram matrix, with its two indices displayed or with a matrix argument to distinguish it from $G(z)$ above. Let $L$ be a **constant** combination of the orbit Killing fields equal at the point to $k^\sharp$. Let $S$ be the constant multiple of $Z$ of unit length there. The tangent space to the Killing orbit has a null frame $(L,\underline L,S)$ at the point, with $g(L,\underline L)=-1$. Define
$$
 A_i=\tfrac12\partial_i G(L,S),\qquad a=(A_1^2+A_2^2)^{1/2}.
$$
From $P_0=k^T G^{-1}k$ and $\partial_i P_0=0$ we obtain $\partial_iG(L,L)=0$. In differentiating the inverse twice the covectors $\partial_iG(L,\cdot)$ vanish on $L$. Their mutual inner products therefore use only their $S$ components. This gives
$$
 \partial_{ij}P_0=-\partial_{ij}G(L,L)+8A_iA_j .
$$
The vacuum Killing identity is $\Box g(L,L)=2\nabla_\mu L_\nu\nabla^\mu L^\nu$. The only nonzero derivatives have one meridional and one orbit index, with $\nabla_iL_I=\partial_iG(L,X_I)/2$ and the antisymmetric transpose. At the point the right side is $4a^2$ and the left side is the meridional Laplacian, because the gradient vanishes. Hence
$$
                    \Delta_{\rm mer} P_0=4a^2,\qquad a>0.                \tag{4}
$$

The three-dimensional Euclidean space of spatial vectors perpendicular to the spatial part of $k$ is spanned there by $S,\partial_1,\partial_2$. Projecting the covariant derivative along $L$ of orbit-invariant vectors onto this space gives a skew matrix with entries $(\nabla_L\partial_i,S)=A_i$ and their antisymmetric partners. Its eigenvalues are $0,\pm ia$. For a unit complex eigenvector $w$ of eigenvalue $-ia$, skewness gives $w\cdot w=0$ in the complex bilinear metric and $\bar w\cdot w=1$. Thus $e_*=w\otimes w$ is trace free, has Hermitian norm one, and has projected derivative $-2ia\,e_*$. [Ricci identity and connection eigenvalues from independent symbolic jets](verify_ring_spin_well.py) [not included]

## 3. A compact inverse for the stationary Einstein Hessian

### The filling and the positive coordinate gauge

Fix a compact interval of shapes from $t_0$ to $t_*$ and normalize $\kappa=1$ by scale. Identify the spatial exteriors by $(x,j)$ in the interior and regular polar charts at the axes and horizon. Use a common Cartesian rest chart on the end. These markings can be made analytic in $t$. For example near the end corner $x+1$ and $j$ must be multiplied by two positive $t$-dependent constants to fix the Cartesian scale and polar angle. Multiply each by $\exp(c_i(t)\zeta)$, with $\zeta$ equal to one in a smaller corner and zero outside a larger one. Choose the logarithmic derivatives of $\zeta$ small by using long cutoff intervals in the logarithms of the two corner coordinates. The log-coordinate determinant $1+\sum_i c_i\partial_{\log v_i}\zeta$ is then positive, with $v_1=x+1,\ v_2=j$. The map on the positive quadrant is proper of degree one. The pullback of the physical metric is analytic in $t$ including its differentiated end bounds. At the horizon the simple root $y_H=-1/u$ gives a smooth positive factor times $\sqrt{y-y_H}$ as normal radius. The regular co-rotating axes and horizon charts vary analytically in the parameters. The covariant angular metric across the ergosurface uses the removable-division formula in the global ring analysis. [Seed charts and coefficient cancellation, Eq. (3.4)](https://arxiv.org/abs/0911.0802)

Take a torus-invariant, smooth real $\alpha$, equal to $1$ near the horizon and $0$ at large radius, for which $T+\alpha B$ is timelike in the axis and horizon collars. A smooth family exists by the timelike choices in §1. It can be chosen analytic in $t$ by uniform parameter Bernstein approximation of a smooth family, preserving the two constant regions and the strict margins in compact collars. Use on the exterior the following encoding of any stationary $Z$-invariant covariant tensor. Evaluate its time slot on $i(T+\alpha B)$, its four spatial slots on the stationary section, and regard these as components independent of a $2\pi$-periodic time angle $\tau$. Near the horizon this is the constant co-rotating Wick rotation. Collapse the time circle on the inner boundary of the section. The result is a smooth filling with a normal disk there and a flat product end at infinity. If $Q$ is the encoded background, time reflection $R:\tau\mapsto-\tau$ satisfies $R^*\bar Q=Q$. The volume of $Q$ is the Lorentzian volume per unit stationary time with the time-circle integral normalized. On the collars $\operatorname{Re}Q$ and $\operatorname{Re}Q^{-1}$ are positive on real covectors or vectors as appropriate. Off the bolt this follows from the positive spatial section and timelike chosen frame. At the center of the disk the radial coefficient equals the limiting angular coefficient divided by the squared radius, since $\kappa=1$. Regularity of the metric there gives the same positivity in Cartesian disk coordinates.

Use a positive real auxiliary metric and density invariant under the time circle, reflection and seed torus, flat product at large radius and analytic at the bolt. For example use the positive real part of a fixed seed there, and interpolate on the compact exterior. A real physical variation is described by $R^*\bar h=h$. We complexify and work in one torus character $e^{il\theta}$, $l>0$, and later restore both conjugate characters. Complete smooth compactly supported variations on the filling in
$$
             \|h\|_X^2=\int\big(|\nabla h|^2+(1+r)^{-2}|h|^2\big)
                         d\mu_{\rm aux}.                                \tag{5}
$$
Here $r$ is the end radius smoothly extended into the core. Use $X_l$ for the character and $Y$ for the analogous covector space. Let $\mathcal E$ be the symmetric form obtained by pairing twice the linearized Einstein tensor, both indices raised with the physical metric and with its density, with the conjugate physical test variation. Let $Dv=2\nabla^g_{(\mu}v_{\nu)}$ on physical covectors, with input and output encoded as above. The dagger is the positive auxiliary $L^2$ adjoint. Put
$$
               A=\mathcal E+DD^\dagger:X_l\longrightarrow X_l^* .
                                                                         \tag{6}
$$
The physical term is symmetric by the Einstein–Hilbert variation on a vacuum solution. Near the bolt it is complex Ricci variation paired on the smooth disk with $R^*\bar h$ in the test slot. Hence integration by parts has no inner boundary. The gauge term is the square of $D^\dagger$. Both terms are bounded in (5), with operator-norm analytic dependence of $A$ on the seed shape. Covariance gives $\mathcal E D=0$.

### The interior symbol

Let $\hbar=1/l$. On a compact free-orbit patch use the covector $\xi=k+\eta_i dz_i$ with real meridional covariables $\eta$, and set $P=g^{-1}(\xi,\xi)$. Choose an orthonormal frame with $e_0$ the timelike slice normal, $e_1$ the spatial direction of $\xi$, and $e_A$ ($A=2,3,4$) the three remaining spatial vectors. Thus $\xi=(-w,L_s,0,0,0)$ and $P=L_s^2-w^2$. Here $L_s^2$ is uniformly comparable to $1+|\eta|^2$ on the compact patch. The coordinate symbol sends $v$ to $i(\xi_\mu v_\nu+\xi_\nu v_\mu)$. Modulo these five directions choose the unique representative with $h_{1\mu}=0$. Put $s=h_{00},\ v_A=h_{0A},\ h_{AB}=h^\circ_{AB}+\vartheta\delta_{AB}/3$, with trace-free $h^\circ$. The principal form of $\hbar^2\mathcal E$, suppressing the common positive density, is
$$
 P\big(|h^\circ|^2-\tfrac23|\vartheta|^2\big)
                 -2L_s^2|v|^2+2L_s^2\operatorname{Re}(\bar s\vartheta).
                                                                         \tag{7}
$$
Indeed the unreduced expression with $H=\operatorname{tr}_g h$ is
$P(|h|_g^2-|H|^2)-2|\xi^\mu h_{\mu\nu}|_g^2+
2\operatorname{Re}(\bar H\xi^\mu\xi^\nu h_{\mu\nu})$.
Substitution gives (7). The $s,\vartheta$ block has determinant $-L_s^4$. The three $v$ terms are negative. Only the five trace-free polarizations can become singular at $P=0$. The symbol of $DD^\dagger$ is positive on the coordinate image and zero on its auxiliary-orthogonal complement. Taking that complement and then passing to the displayed quotient representative leaves $h^\circ$ unchanged. [Symbol and pure-gauge check](verify_ring_gravity.py) [not included] · [Full-metric and collar checks](check_ring_gravity.py) [not included]

Let $\chi$ be a cutoff compactly supported in the free meridional chart, equal to one near all possible zeros of $P$ on the interval. It may depend smoothly on $t$ and vanish at $t_0$. These properties are compatible by the boundary collars and compactness in §1. Take $M>0$ so that $P+M^2\chi^2$ has a uniform positive lower bound times $1+|\eta|^2$ on the compact chart containing the cutoff. On this path $P\ge0$ and its only possible zeros are at the last shape. At high meridional frequency the bound follows from the positive meridional inverse. Let $\Pi(\xi)$ send $h$ to $h^\circ$, represented in a smooth four-dimensional spatial frame by extending it by zero along $e_1$. This projection is smooth in the covariables. Quantize the order-zero symbol $s_0=M\chi\sqrt\mu\,\Pi(\xi)$, where $\mu$ is the physical density relative to coordinate measure. Place compact cutoffs before and after quantization that are one on its spatial support. Call the result $S_l:X_l\to L^2$, using a fixed meridional output patch in a coordinate two-torus. Equivalent positive fiber-density factors can be absorbed in the local amplitudes. Define
$$
  \widetilde A_l=A_l+l^2 S_l^\dagger S_l,\qquad
  \mathcal B_l=l^2 S_l\widetilde A_l^{-1}S_l^\dagger .                  \tag{8}
$$
The first operator has invertible semiclassical interior symbol $\tilde a$. To see this add $M^2\chi^2|h^\circ|^2$ to (7). All other quotient blocks and all coordinate blocks are invertible. The inverse has order $-2$ in $\eta$. Moreover
$$
              s_0\tilde a^{-1}s_0^\dagger
       =\frac{M^2\chi^2}{P+M^2\chi^2}\,\pi_\circ ,                       \tag{9}
$$
where $\pi_\circ$ orthogonally projects the output onto the five trace-free components. Indeed a transverse output source pairs only with $h^\circ$ in the quotient, and the coordinate equation sets the positive gauge component to zero.

### Uniform inversion, including the axes, horizon and end

For all sufficiently large $l$, uniformly throughout the closed interval including $t_*$,
$$
                  \|h\|_{X_l}\le C\|\widetilde A_l h\|_{X_l^*}.          \tag{10}
$$
We give the estimates in some detail since the flat end has zero at the bottom of the ordinary $L^2$ continuum, and the full Einstein form has negative directions even before contact.

On a free compact patch the norm (5) is equivalent to $l\|h\|_{H^1_\hbar}$ for the meridional amplitude, by the nonzero angular character. Use left quantization on a coordinate two-torus, sending the Fourier mode $e^{ij\cdot z}$ to $a(z,\hbar j)e^{ij\cdot z}$. The spatial Fourier coefficients of a smooth order-$m$ symbol and its $\eta$ derivatives are bounded by $C_{J,\beta}\langle j\rangle^{-J}\langle\eta\rangle^{m-|\beta|}$ for each $J$. Weighted convolution with these coefficients gives bounds $H^s_\hbar\to H^{s-m}_\hbar$. In the product formula, subtracting the pointwise product gives a difference $a(z,\eta+\hbar j)-a(z,\eta)$. Integration of one frequency derivative on this segment and summation using arbitrary spatial Fourier decay give an $O(\hbar)$ remainder of order $m_1+m_2-1$. The adjoint rule has the corresponding order-one-lower remainder. With nested compact cutoffs, order-$-2$ quantization of $\tilde a^{-1}$ is therefore a left parametrix for $\hbar^2\widetilde A_l$ up to an $O(\hbar)$ error $H^1_\hbar\to H^1_\hbar$. All symbol bounds follow by differentiation on compact sets and uniform ellipticity at large $|\eta|$. In (5) units the interior error is $O(1/l)\|h\|_{X_l}$. This also describes the construction where the cutoff vanishes inside the free chart. [Semiclassical parametrix background](https://arxiv.org/abs/2201.10331)

On the remaining compact collars the time combination is timelike. In a constant frame, treat $(h,R^*h)$ as two unknowns so that the reflected pairing becomes local even at the disk center. The doubled Einstein symbol has off-diagonal blocks $E_{\bar Q}(\zeta),E_Q(\zeta)$ at a real covector $\zeta$. Each annihilates the coordinate image $\zeta\odot v$. It has exactly that kernel, since $\operatorname{Re}Q^{-1}(\zeta,\zeta)>0$ for $\zeta\ne0$. The complex Bianchi symbol $\zeta^a h_{ab}-\zeta_b\operatorname{tr}_Q h/2$ imposes a unique coordinate representative, on which the Einstein symbol is $Q^{-1}(\zeta,\zeta)$ times an invertible trace reversal with indices raised. The Bianchi identity places its image in the auxiliary-orthogonal complement of the coordinate symbol. The positive gauge blocks are diagonal in the doubled problem and invertible on their coordinate images. Testing against these images first proves invertibility of the full doubled symbol. Conjugating all input and output bundles by an invertible smooth change of frame, with the positive pairings transformed, preserves this argument. For a variable $\alpha$ freeze it at a point. On $T,B$ invariants the frozen expression is the constant co-rotating coordinate change and Wick rotation. A derivative on $\alpha$ contributes only lower order. Near the bolt $\alpha=1$ exactly. These extensions agree with the physical expression on the required invariants. Local invertible principal symbols give the ordinary compact $H^1$ estimate against $H^{-1}$ with an additional compact $L^2$ remainder. For instance localize a homogeneous order-$-2$ inverse at large frequencies, with order-one commutators into $H^{-1}$. All covering cutoffs needed for localization of the invariant fields may be taken invariant, or the full doubled estimate can be applied before projection. The elliptic inverse is used in the system sense, allowing both signs in the action.

On the flat end the constant stationary symbol is invertible with inverse bounded by $C|\zeta|^{-2}$ on spatial covectors. Formula (7) with $w=0$ proves this directly. Fourier transform in four spatial dimensions gives the homogeneous $\dot H^1$ estimate against $\dot H^{-1}$. Hardy's inequality $\|r^{-1}h\|_2\le\|\partial h\|_2$ follows by completing the square with $x/r^2$ in four dimensions. The end corrections $O(r^{-2})\partial^2+O(r^{-3})\partial+O(r^{-4})$ cost $O(R_0^{-2})$ in form norm on $r>R_0$ and can be absorbed. The cutoff commutator costs a compact $L^2$ norm. On any compact set the latter is bounded by $C l^{-1}\|h\|_{X_l}$ since $\mathcal L_{\partial_\phi}h=ilq\,h$ and that vector and its derivative are bounded there. Torus and time projections are contractions on the invariant auxiliary Sobolev spaces, so estimates of the dual norms extend to the indicated character. Summing the compact, interior and end estimates and absorbing for large $l$ gives (10). The constants are uniform by compactness of the parameter interval. After energy Riesz identification the augmented operator is self-adjoint. Estimate (10) gives closed range and trivial kernel, hence zero orthogonal cokernel. This proves the inverse in (8).

For fixed $l$ the localized $S_l$ is compact from $X_l$ into $L^2$ by local compact Sobolev embedding. Hence $\mathcal B_l$ is compact, self-adjoint and norm-continuous in $t$. Also $1$ is an eigenvalue of $\mathcal B_l$ exactly when $A_l$ has a kernel. The correspondence is $h=l^2\widetilde A_l^{-1}S_l^\dagger f$ when $\mathcal B_lf=f$, and $f=S_lh$ in the other direction. On a compact strictly precontact interval the same proof gives (10) **for $A_l$ itself** for sufficiently large $l$, since then (7) is nonsingular throughout the compact free patch. There the entire invariant operator, across all synchronized harmonics, is also elliptic up to the compact error. Indeed a local timelike combination can be chosen on every remaining exterior compact patch and the doubled argument applies on the invariants. Together with the end estimate and Rellich compactness this gives a self-adjoint Fredholm form on the full invariant energy space.

### A kernel detects a physical metric variation

For a fixed large nonzero character, ellipticity in the two meridional variables and in the doubled collars gives regularity of any $A_lh=0$. Testing against $Dv$ and using $\mathcal E D=0$ gives $D^\dagger D w=0$ for $w=D^\dagger h\in L^2$. The positive coordinate system is elliptic for this character. Testing with the square of an expanding cutoff times $w$ gives $\|\chi_R Dw\|_2\le C\||d\chi_R|w\|_2\to0$. Thus $Dw=0$. The exact seed has a common torus fixed point in the exterior. A Killing field is determined by its value and its skew first derivative there, whose torus representation has only bounded weights. Therefore $w=0$ at high character and $\mathcal E h=0$.

At infinity rescaled annular estimates from (5) give $r^i|\partial^ih|=o(r^{-1})$. For the cutoff field in the constant flat end operator $P_{\rm flat}$ this gives a source $F=O(r^{-5})$. The inverse Fourier transform of the homogeneous degree-$-2$ inverse symbol is a kernel $\Gamma$ smooth off the origin with $|\partial^i\Gamma|\le C_i r^{-2-i}$, by integration by parts on frequency annuli. Convolution first improves $h$ to $O(r^{-2})$ and then $F$ to $O(r^{-6})$. A polynomial homogeneous solution is excluded by decay. The integral of $F$ transforms as a constant Cartesian tensor, which cannot have high character. Subtracting $\Gamma(x)$ in the convolution and using the first moment of $F$ gives $h=O(r^{-3})$, with differentiated bounds.

If $h=Dv$ for a smooth physical gauge vector, lower its index and project to this character. Its time derivative is Killing, hence zero by the same fixed-point test. The covector is synchronized. It encodes smoothly at the bolt if it extends physically there, since boost-invariant normal components are the corresponding null coordinate times a smooth function of the product. On the end use inhomogeneous Killing transport, for $F_v=\nabla_{[\mu}v_{\nu]}$,
$$
              \nabla v=F_v+h/2,\qquad \nabla F_v=O({\rm Riem}\,v)+O(\nabla h).
$$
Radial integration using $r|{\rm Riem}|=O(r^{-3})$ and Grönwall gives $v=O(r)$ and $\partial v=O(1)$. Then $\partial^2v=O(r^{-3})$ and integration gives $v=C_1x+C_0+O(r^{-1})$, $\partial v=C_1+O(r^{-2})$. The limits are independent of angle by the derivative estimates along spheres. The affine terms have bounded torus weights, hence vanish. Integration against $D^\dagger h=0$ now gives $\|h\|_2^2=0$ if $h=Dv$, since the shell error with $v=O(r^{-1})$ and $h=O(r^{-3})$ is $O(R^{-1})$. Every nonzero kernel vector obtained this way is physical.


*[Omitted from this document: solution.md lines 259–497: §4 (a variational form of the spin-two crossing; the version used here is in existence.md, "The tensor mode"), §5 (the biaxial inverse at fixed horizon data), §6 (nonlinear bifurcation) and §7 (isometries and event horizon). §§5–7 are part of the step to exact black holes, which is not claimed.]*

*[solution.md, lines 498–513: the heading of §8 and its subsection "Rational contact enclosure"]*

## 8. Quantitative location for the weights (1,2)

### Rational contact enclosure

For $d=2$, certify positivity of (3) on $1/4\le t\le15/16$ using $0.2\le u\le0.269$. From $15/16$ through $0.94586$ use $0.26778\le u\le0.26784$, and exclude the local rectangle
$$
                   -0.300\le x\le-0.230,\qquad 0.60\le j\le0.67 .
$$
Equation (1) gives $u'>0$ and the bounds on $u$ follow by rational signs of $[2(1+t)u]^2-t(1+u^2)^2$ at the endpoints. Seventeen boxes suffice to certify the early slab and the complement of the rectangle in the later slab. Each is checked by exact Bernstein coefficients of $f/(1-u)$, bisecting by de Casteljau and requiring positivity on every physical relative face. Inside the local box the same rational bounds on derivatives give $\nabla^2_{x,j}f>I/2$, $f_t<-1$, $|f_u|<1$. Equation (1) gives
$$
       0<u'=\frac{u(1+u^2)(1-t)}{2t(1+t)(1-u^2)}<1
$$
there, so $f$ decreases strictly pointwise on this piece of the curve. At the rational center
$(x_c,j_c)=(-0.266270940680475234472,\,0.634977326662404954176)$ evaluate $f$ and its derivatives by interval arithmetic, enclosing $u$ with 120 rational bisections. At $L=0.94585054079704846320$ the result gives
$f(x_c,j_c)-|\nabla f(x_c,j_c)|^2>10^{-21}$. At $R=0.94585054079704846321$ it gives $f(x_c,j_c)<-10^{-21}$. Strong convexity and completion of the square give the former lower bound throughout the box. This proves $L<t_*<R$, uniqueness of the first interior orbit in the meridional rectangle, and transverse parameter crossing there. [Exact arithmetic for the full cover and derivative signs](enclose_ring_12.py)


*[Omitted from this document: solution.md lines 514–555: the rest of §8 (distance to the bifurcating shapes as N grows, and a numerical check).]*

*[solution.md, lines 556–629: §9 up to the end of its subsection "Localization on the whole exterior"]*

## 9. A simple bifurcation for the weights (1,2)

Use the isolated transverse minimum certified in §8. In this section $l$ is one positive integer harmonic, $\epsilon=1/l$ and $t=t_*-\epsilon\sigma$. Use meridional coordinates $z$ centered at the minimum, orthonormal there and diagonalizing the Hessian. If its eigenvalues are $2\omega_1^2,2\omega_2^2$, put
$$
 b=-\partial_tP_0(t_*,0)>0,\qquad
 \sigma_*=\frac{4a-\omega_1-\omega_2}{b}.                              \tag{20}
$$
Both $\omega_i$ are positive and (4) gives $\omega_1^2+\omega_2^2=2a^2$. The coefficient (20) is independent of the physical scale.

### Full tensor and covector equations

On the vacuum seed define $W_1v=-\Box v$ on covectors and $(W_2h)_{ab}=-\Box h_{ab}-2R_{acbd}h^{cd}$ on symmetric covariant tensors. Use the smooth encoding of §3 for both. Put $(\beta h)_b=\nabla^a h_{ab}-\frac12\nabla_b\operatorname{tr} h$. Varying the connection, commuting derivatives and using Ricci flatness gives
$$
 2\operatorname{Ric}'h=W_2h+D\beta h,\qquad
 \beta D=-W_1,\qquad \beta W_2=W_1\beta .                               \tag{21}
$$
The last identity follows by applying the contracted linearized Bianchi identity to the first. They extend to axis and disk charts by smoothness. [Ring perturbation operator, Eq. (7)](https://arxiv.org/abs/1503.00721) · [Direct comparison with the full Ricci variation](check_ring_wave_well.py) [not included]

Write $P_{\epsilon,s}=\epsilon^2 W_s$ in the character $e^{il\theta}$. In the free well chart let $H^{ij}$ be the inverse meridional metric and $\mu$ the physical volume density. In a smooth invariant frame the operator is
$$
 -\epsilon^2\mu^{-1}\partial_i(\mu H^{ij}\partial_j)
 +P_0(t,z)I-2i\epsilon C_s(t,z)
 +\epsilon^2(B^i_s\partial_i+B_s^0).                                   \tag{22}
$$
The $B^i_s,B_s^0$ are bounded there with derivatives. Here $C_s$ is the action of $\nabla_{k^\sharp}$ on constant frame components. Indeed $\Box\theta=0$ by block orthogonality and invariance of the Gram coefficients, so differentiating the phase gives the scalar potential and the displayed connection term.

At the center $C_1$ is Lorentz-skew and fixes $L$ since $\nabla_L L=-\frac12\nabla g(L,L)=0$. Identify vectors and covectors by the metric there. In a null frame $(L,\underline L,\text{screen})$, $g(L,\underline L)=-1$, the matrix on vectors is
$$
 C_1=\begin{pmatrix}0&0&v^T\\0&0&0\\0&v&C_{\rm scr}\end{pmatrix},
 \qquad C_{\rm scr}=\begin{pmatrix}0&-a&0\\a&0&0\\0&0&0\end{pmatrix}.
$$
This follows from skewness, its fixed null vector and the screen calculation in §2. With $w_{\rm scr}=(1,i,0)^T$, the full eigenvector of eigenvalue $-ia$ is $w=(i v^Tw_{\rm scr}/a,0,w_{\rm scr})$. The action on symmetric squares has characteristic polynomial $\lambda^7(\lambda^2+a^2)^3(\lambda^2+4a^2)$. In particular $-2ia$ is algebraically simple with eigenvector $w\otimes w$ after lowering. This calculation allows a Jordan block at zero. [Full null-frame algebra](verify_ring_wave_well.py) [not included]

Set $z=\sqrt\epsilon\,\zeta$ and divide (22) by $\epsilon$. The limiting operator is
$$
 \mathcal H_s(\sigma)=
 \left[-\Delta_\zeta+\omega_1^2\zeta_1^2+\omega_2^2\zeta_2^2+b\sigma\right]I
 -2iC_s(t_*,0).                                                         \tag{23}
$$
Its scalar oscillator eigenfunctions are Hermite polynomials times the Gaussian $\exp[-(\omega_1\zeta_1^2+\omega_2\zeta_2^2)/2]$, with eigenvalues before the shift $(2m_1+1)\omega_1+(2m_2+1)\omega_2$. For completeness, a function orthogonal to all Gaussian-weighted polynomials has an entire transform obtained by testing against the Gaussian times $\exp(\lambda\cdot\zeta)$. All its Taylor coefficients vanish, and restriction to imaginary $\lambda$ gives Fourier uniqueness. Each Hermite coefficient is acted on by the same constant spin matrix plus a scalar. The largest real $\sigma$ giving a tensor kernel is $\sigma_*$, a simple eigenline generated by the Gaussian times the lowered $w\otimes w$. Denote the normalized right state by $r$. The next tensor threshold is the larger of $\sigma_*-2\min(\omega_i)/b$ and $(2a-\omega_1-\omega_2)/b$. The latter is the largest covector threshold.

The interval data used in (19) [not included] give
$$
 \begin{aligned}
  0.552766742686&<\sigma_*<0.552766742688,\\
  0.31175&<\sigma_*-2\min(\omega_i)/b<0.31176,\\
  0.04823&<(2a-\omega_1-\omega_2)/b<0.04824 .
 \end{aligned}                                                          \tag{24}
$$
Specifically put $D_f=-A_0^2G(x)G(y)/(1+uy)$, $h_1=G(x)$, $h_2=-G(y)[u/(1-u)]^2$ and $s_f=-(f_t+u'f_u)$. Derivatives of $f$ below use $(x,j)$. The trace and determinant for the two numbers $\omega_i^2/b^2$ are $D_f(h_1 f_{xx}+h_2 f_{jj})/(2s_f^2)$ and $D_f^2 h_1h_2\det(f'')/(4s_f^4)$. These follow from $P_0=C_f f$ at a critical zero and the meridional inverse in §1. Taking outward rational square roots of the discriminant, and of $\operatorname{tr}+2\sqrt{\det}$ for $(\omega_1+\omega_2)/b$, proves (24). [Exact rational verification](enclose_ring_12.py)

### Localization on the whole exterior

In positive auxiliary bundle and volume norms let $m(u)=\|\langle r_{\rm end}\rangle^{-1}u\|_2$, taking the weight equal to one in the core and equivalent to $1/r_{\rm end}$ at infinity. Write $m^*(F)$ for the reciprocally weighted $L^2$ norm on sources. Choose a cutoff $\chi$ equal to one near the unique well and supported in the chart (22). Uniformly as $\epsilon\to0$ for $\sigma$ in any fixed bounded complex set,
$$
 \begin{aligned}
 &\epsilon^2\|\partial_z(\chi u)\|_2^2+\||z|\chi u\|_2^2
 +\epsilon^2\|\nabla[(1-\chi)u]\|_2^2+m((1-\chi)u)^2\\
 &\hspace{22mm}\le C\left(|\langle u,P_{\epsilon,s}u\rangle_{\rm aux}|
                              +\epsilon\|\chi u\|_2^2\right).
 \end{aligned}                                                          \tag{25}
$$
Here the well norms are of the meridional amplitude and the outer derivative is the full auxiliary derivative on the filling. In (22) the real part of $H^{ij}$ is uniformly positive and $\operatorname{Re}P_0\ge c|z|^2-C\epsilon$ by §8 and Taylor's formula. Testing against the positive auxiliary conjugate gives the first two terms. The connection phase term costs at most $C\epsilon\|u\|_2^2$. The meridional first derivatives, including differentiated volume and fiber metric, cost a small fraction of the kinetic energy plus $C\epsilon^2\|u\|_2^2$.

Off a smaller well, cover compact free patches and collars at $t_*$ by timelike frames from §1. Near the disk use the smooth co-rotating chart and at infinity use stationary Cartesian components. In these charts the wave principal term is scalar on the fiber, with positive real part on spatial covectors or, in the Wick filling, on all real covectors of the timelike-frame extension. On invariant fields one can use a local constant time combination $T+\alpha_0 B$, since $\mathcal L_B u=0$. Changing their bundle frame changes only lower derivative terms of the scalar principal expression. At the disk $\alpha_0=1$ exactly. Integration by parts gives control of $\epsilon^2\|\nabla u\|_2^2$ up to $C\epsilon^2\|u\|_2^2$ on compact patches. At infinity the lower terms cost a small fraction of the derivative energy plus $C\epsilon^2m(u)^2$, by the differentiated $O(r_{\rm end}^{-2})$ metric falloff. Complex changes of $t$ of size $O(\epsilon)$ preserve these real principal margins. For invariant cutoffs, $\mathcal L_{\partial_\phi}u=ilq\,u$ gives
$$
 l^2 m(u)^2\le C(\|\nabla u\|_2^2+m(u)^2)
$$
since $\partial_\phi=O(\langle r_{\rm end}\rangle)$ with bounded derivative. This absorbs the lower terms for large $l$ and supplies the outer mass in (25). Patch using invariant cutoffs whose squares sum to one. The quadratic-form localization errors are $O(\epsilon^2\|u\|_{L^2({\rm compact})}^2)$, by cancellation of first cutoff derivatives in the sum. The scalar potential at $t_*$ has a strictly positive lower bound in the free transition annulus. There the harmonic and meridional derivatives control the full derivative. These estimates give (25) by absorption and density. They give the same bound with $c(t_*-t)\|\chi u\|_2^2$ added on the left for real $t\le t_*$ close to $t_*$ and the same error $C\epsilon\|\chi u\|_2^2$. Indeed the transverse slope of §8 gives $P_0\ge c(|z|^2+t_*-t)$ after shrinking the well.

For each fixed sufficiently large $l$ the operators are Fredholm $X_l\to X_l^*$ of index zero. In the preceding calculation one retains $\operatorname{Re}\langle u,P_{\epsilon,s}u\rangle$ on the right before taking its absolute value. Adding a real compactly supported nonnegative scalar multiplier, sufficiently positive on the well, gives a coercive form in $\epsilon\|u\|_{X_l}$. The orbit part of this norm on the well is controlled by the added mass since $\epsilon l=1$. The complex Lax–Milgram theorem gives an inverse after the addition, and local compact embedding makes the multiplier compact as a map to $X_l^*$. Index zero persists after any further finite-rank addition. Holomorphy in $\sigma$ on these fixed spaces follows from the seed markings and analytic coefficients in §3, with the auxiliary pairing fixed.

Consider a sequence with $m(u)=1$ and $m^*(P_{\epsilon,s}u)=o(\epsilon)$. Estimate (25) gives $m((1-\chi)u)^2=O(\epsilon)$ and bounds on the rescaled amplitudes $\epsilon^{1/2}(\chi u)(\sqrt\epsilon\,\zeta)$ in $H^1(\mathbb R^2)$ and in $\||\zeta|\,\cdot\|_2$. The constant fiber and density factors at the center identify their limiting norm. Rellich compactness on balls and the second moment bound outside balls give strong $L^2$ convergence of a subsequence to a nonzero limit. Testing against smooth compactly supported rescaled amplitudes, dividing by $\epsilon$ and using (22) gives (23) with the limiting $\sigma$. Hence normalized exact kernels are impossible on compact parameter sets where (23) has no kernel. The compactness argument also works for sources of order $O(\epsilon)$ and for a bounded rank-one addition $\epsilon\eta r_\epsilon\ell_\epsilon$ concentrated at the well, retaining their limits in the rescaled equation.


*[Omitted from this document: solution.md lines 630–719: the rest of §9 (the large-N characteristic, gauge change and nonlinear branch) and the start of §10 (its introduction and the mean covector, (32)).]*

*[solution.md, lines 720–736: the subsection "The two global inverses needed for bifurcation" of §10]*

### The two global inverses needed for bifurcation

The filled scalar-principal operators admit a single smooth extension with all lower derivative terms included. Choose a variable axial speed making the stationary time slot timelike, constant at the horizon and at infinity. At a point freeze its value only after differentiating the slot-transformed metric and reference. Formula (C1) [not included] agrees with the physical Einstein and wave operators on invariants and has positive real principal symbol everywhere on the strictly precontact filling. A flat rotating test gives a nonzero scalar curvature for the ordinary variable-slot metric and zero physical Ricci for the extension. [Exact operator identity and axis tests](filled-operator.md) [not included]

At a fixed simple seed $t_N<t_*$, $T$ and $Z$ span a timelike direction everywhere on the open exterior. For the full invariant wave problem at that fixed seed the local estimates behind (25), now using strict timelike frames on all compact patches, give
$$
 c_N\|u\|_X^2\le \operatorname{Re}\langle u,W_s u\rangle_{\rm aux}
                         +C_N\|u\|^2_{L^2(K_0)}
$$
for a compact set $K_0$, with $s=1,2$. On the end the constant spatial Laplacian controls the derivative energy, Hardy controls the weight, and the differentiated $O(r^{-2})$ corrections are absorbed outside a large radius. On the filled collars the real part of the scalar principal matrix is strictly positive as in §9. Lower derivative terms cost a small fraction of the derivative energy and a compact mass. These estimates apply to real physical fields, using an auxiliary metric invariant under all the imposed symmetries. A sufficiently positive compact multiplier and Lax–Milgram give Fredholm index zero by compact embedding.

By (32) [not included] and the nonzero harmonic exclusions of §9, $W_1$ is injective, hence invertible on this **entire** symmetry space. In the mean tensor kernel, applying $\beta$ and then (21) yields $\beta h=0$ and $\operatorname{Ric}'h=0$. The linearized rod comparison (13)–(14) [not included] then gives $h=Dv$ since the cone angle, $K$, $\kappa$ and rest end are fixed. The last paragraph of §5 [not included] gives a regular stationary biaxial $v$ with its affine end terms removable. One may also average it under $\mathcal J$. From $\beta h=0$ we get $W_1v=0$. Initially $v=O(r^{-1})$ by the inhomogeneous transport estimate. From this borderline decay, scaled elliptic estimates give $\partial^i v=O(r^{-1-i})$, and the flat cutoff equation for $v$ then has $O(r^{-5})$ source. Convolution gives $v=O(r^{-2})$ and hence $v\in X$ with its derivative bounds. Equation (32) [not included] implies $v=0$. Thus the mean tensor kernel is zero. The only tensor kernel on the whole reversal-fixed space is the one real line in character pair $\pm N$ from (26)–(28) [not included].

There is a direct end calculation for this mean vector. In Cartesian components the harmonic-gauge tensor monopole satisfies \(h_{00}=c/r^2+o(r^{-2}),\ h_{ij}=c\delta_{ij}/(2r^2)+o(r^{-2})\), where the coefficient \(c\) may vanish. The mass coefficient cancels in the determinant defining \(\rho\) and in the meridional Hodge star defining \(dz\). Biaxial parity also eliminates the even components' dipoles. Uniformly to both axes, \(\dot\rho/(ab)=O(r^{-4}\log r)\) and \(\dot z=z_\infty+O(r^{-2}\log r)\), with \(a,b\) the two plane radii. Once the reduced perturbation is zero, simultaneous reversal makes its generator \(V=(D(\rho,z))^{-1}(\dot\rho,\dot z)^T\) purely meridional. The two singular values of the leading flat Jacobian are both \(r\). One obtains \(V=z_\infty(a,-b)/r^2+O(r^{-3}\log r)\). Applying a scalar \(r^{-3/2}\) barrier to the flat component equations of \(W_1V^\flat=0\) forces \(z_\infty=0\) and gives finite energy. This verifies the end condition independently of affine Killing transport. [Derivation and exact flat gauges](mean-rods.md#the-harmonic-gauge-monopole-cancels-from-the-weyl-coordinates) [not included]

Both operators have the same kernels and index on the weighted Hölder spaces of §6 [not included]. To see this also for the non-self-adjoint formulation, a source of weight $-7/2$ embeds into $X^*$. Impose its pairings against the finite kernel of the energy adjoint, solve on an energy complement, and apply the flat convolution and annular Schauder argument of §6 [not included] with $\delta=-3/2$. This gives the weighted complementary inverse. Smooth compact invariant sources realize all the finite cokernel coordinates, since any energy adjoint functional vanishing on those tests vanishes as a distribution. Thus the restricted weighted range has exactly those solvability conditions. This proof works as well with one fewer Hölder derivative.


*[Omitted from this document: solution.md lines 737–780: the rest of §10 (the nonlinear Ricci equation) and the introduction of §11 (equal conserved charges).]*

*[solution.md, lines 781–815: the subsection "A sufficient timelike region on all doubly spinning seeds" of §11]*

### A sufficient timelike region on all doubly spinning seeds

Use $j_i=\sqrt{27\pi/(32G_5M^3)}\,J_i$ for the positively oriented spin in each asymptotic plane, and write $A=j_{\rm ring}^2$, $B=j_{\rm polar}^2$. For a PS seed put $F_s=1+\lambda-6\nu+\lambda\nu+\nu^2$. Its ADM formulas give
$$
 A=\frac{F_s^2(1+\nu+\lambda)}{8\lambda(1-\nu)^4},\qquad
 B=\frac{\nu(1+\nu-\lambda)^2(1+\nu+\lambda)}{2\lambda(1-\nu)^4}.
                                                                         \tag{35}
$$
The mass is $M=3\pi k_{\rm PS}^2\lambda/[G_5(1+\nu-\lambda)]$. The original PS angles have the ring component first. The phase-diagram source interchanges the angle names. [Exact PS charges, Eq. (12)](https://arxiv.org/abs/hep-th/0612005) · [Phase diagram, §§4.1–4.2](https://arxiv.org/abs/0712.2425)

For $0<u,t<1$ the stationary time and horizon rotation span a timelike direction throughout the open exterior whenever
$$
                               2\sqrt t\le 1+u .                         \tag{36}
$$
To verify this substitute $t=(1+u)^2T/4$ into $f/(1-u)$ from (3), clear positive constant denominators, and evaluate the Bernstein coefficients on $(u,T,x,j)\in[0,1]^2\times[-1,1]\times[0,1]$. The degrees are $(16,5,4,3)$. The single unsubdivided box has 1636 positive coefficients and 404 zeros. The open box is strictly positive, and the face $T=1$ has a positive coefficient for each needed relative interior, checked by the same formula of §1. Axes, the end and the exterior horizon collar have the timelike choices of §1. This uses only the angular-velocity ratio of the seed, so the assertion also holds for irrational ratios. [Exact coefficient and face checks](enclose_ring_charges.py)

Set $r=\sqrt\nu=u\sqrt t$. Equation (35) implies
$$
 (j_{\rm ring}+j_{\rm polar})^2=
 \frac{(1+r^2+\lambda)(1+4r+r^2+\lambda)^2}{8\lambda(1+r)^4}.
                                                                         \tag{37}
$$
Subtracting one has the sign of
$$
 C=-\lambda^2-4\lambda(1+r)^2+r^4+8r^3+18r^2+8r+1 ,
$$
because the remaining numerator factor is $1+r^2-\lambda>0$. Also set $K_c=1+10\nu+\nu^2-(1+\nu)\lambda-2\lambda^2$. Whenever $2\sqrt t\ge1+u$, write $\sqrt t=1-h(1-u)$ with $0\le h\le1/2$. Substitute this and $\lambda=u(1+t)$ in $C/(1-u)^2$ and $K_c/(1-u)^2$. Both are polynomials of degrees $(6,4)$ in $(u,h)$, and all 35 Bernstein coefficients of each on $[0,1]\times[0,1/2]$ are strictly positive. Thus (37) exceeds one there and $K_c>0$. By contraposition every PS seed satisfying $j_{\rm ring}+j_{\rm polar}\le1$ satisfies (36). Orthogonality to a timelike vector makes every nonzero covector in the annihilator spacelike. This proves the null-covector obstruction. [Exact spin and cusp signs](enclose_ring_charges.py)

In particular every limiting null-contact seed of §1 satisfies $2\sqrt{t_*}>1+u(t_*)$, $j_{\rm ring}+j_{\rm polar}>1$ and $K_c>0$. Each fixed winding has a neighborhood of its first contact with the two strict charge inequalities. This includes all sufficiently late bifurcating seeds of §7 [not included]. The strict spin bound passes to nearby nonlinear solutions by the end estimates below. For the $(1,2)$ contact, direct rational bounds on (35) using the $u,t$ intervals of §8 give
$$
 0.81993089642838<j_{\rm ring}<0.81993089642839,\qquad
 0.20234988420628<j_{\rm polar}<0.20234988420629 .                      \tag{38}
$$
The program compares (35) with the squared endpoints and checks the values independently from the three unscaled charges. A five-dimensional Myers–Perry metric with mass parameter $\mu$ and spin parameters $a_i$ has $j_i=a_i/\sqrt\mu$ and a positive horizon root of $(r_H^2+a_1^2)(r_H^2+a_2^2)=\mu r_H^2$ only if $|j_1|+|j_2|\le1$. [Charge enclosure](enclose_ring_charges.py) · [Myers–Perry spin bound, Eq. (48)](https://arxiv.org/abs/0801.3471)


*[Omitted from this document: solution.md lines 816–1451: the rest of §11 and §§12–56, the literature section and the other supplements.]*


## II.3 The exact contact curve (`contact-curve.md`, complete)

*[contact-curve.md, lines 1–115, complete]*

# The exact curve of synchronized circular null orbits

Consider the regular, nonextremal, balanced Pomeransky–Sen'kov family. Use its ring and polar angles \(\phi,\psi\), its shape variables \(\lambda=u(1+t),\ \nu=u^2t,\ 0<u,t<1\), and \(d=\Omega_{\rm polar}/\Omega_{\rm ring}>1\). A synchronized zero-energy circular null geodesic has constant meridional coordinates, energy zero with respect to stationary time, and angular momentum covector proportional to \(k=d\,d\phi-d\psi\). We count free exterior orbits modulo the three seed Killing flows and a rescaling of the affine parameter. The differential form \(k\) on the free orbits is defined for irrational \(d\) as well. [Exact metric, (1)–(7)](https://arxiv.org/abs/hep-th/0612005) · [Zero-energy separation, §3.2](https://arxiv.org/abs/0812.0235)

**Theorem.** For each real \(d>1\) precisely one shape \(t=t_*(d)\) carries such a geodesic. Its meridional point is unique. At positive ratios \(d\le1\), the synchronized potential is strictly positive throughout the free exterior by the timelike bound (36) of the main manuscript, since \(d\le1\) implies \(\sqrt t\le u\). The function \(t_*(d)\) for \(d>1\) is strictly decreasing and **strictly convex**. Let \(r=\sqrt{\nu}\) and \(w=r+r^{-1}\). At contact \(w\) is the unique root on \(w>2d\) of the primitive integer polynomial \(Q(d,w)\) of bidegree \((51,42)\) specified below. At \(d=2\), both \(r\) and \(t_*(2)\) have algebraic degree 84 over \(\mathbb Q\). As \(d\downarrow1\),
\[
 t_*(d)=1-A\sqrt{d-1}+\tfrac12 A^2(d-1)+O((d-1)^{3/2}),\qquad
 .09014848354886890649<A<.09014848354886890650.                      \tag{C1}
\]
A quartic and two square roots give \(t_*(d)\) with absolute error below \(10^{-9}\sqrt{1-d^{-2}}\) on the entire interval. These results concern the exact biaxial seeds. In the vacuum bifurcation proof the finite-harmonic zero modes occur at different shapes that approach this curve. [Polynomial coefficients](ring_contact_curve.txt) · [Univariate certificate](verify_ring_contact_curve.py) · [Finite-harmonic construction](existence.md)

## Elimination of the meridional coordinates

Use the separated potentials \(V_x,V_y\) of (2) in the manuscript, with angular coefficients \((-1,d)\). We have \(\Lambda P=V_x(x)+V_y(y)\), where \(P=g^{-1}(k,k)\) and \(\Lambda>0\). The Hamilton geodesic equations at zero meridional momentum give precisely \(P=P_x=P_y=0\) for a constant-meridional null geodesic. In fact the meridional velocities vanish by block orthogonality, and the meridional accelerations are determined by the two derivatives of \(P\). Thus there is a level \(c\) with
\[
 V_x(x)=c,\quad V'_x(x)=0,\qquad
 V_y(y)=-c,\quad V'_y(y)=0.                                        \tag{C2}
\]
An exterior critical zero exists by the thin-ring positive sign, the strict negative interior value before extremality, and compactness away from the regular boundary collars. At *first* contact the two minima are unique and quadratic. Those conclusions use only the sign change and the degrees of the separated level polynomials. We will exclude every other stationary zero on the whole family, which also covers a possible saddle in the region where the angular square takes negative values. [Signs, compactness and level multiplicities](existence.md#two-signs-on-the-exact-family) · [Separated inverse metric](solution.md#1-a-null-orbit-on-each-prescribed-rotation-curve)

Write \(h=u/\sqrt t\). Then \(d=(1+rh)/(h+r)\) and hence
\[
 h=\frac{1-dr}{d-r},\quad
 t=\frac{r(d-r)}{1-dr},\quad
 \lambda^2=\frac{r(1-r^2)^2}{(d-r)(1-dr)},\qquad
 0<r<d-\sqrt{d^2-1}.                                                \tag{C3}
\]
Conversely these formulas parametrize the whole physical fixed-\(d\) curve. In particular \(dt/dr=[d(1+r^2)-2r]/(1-dr)^2>0\), and \(w=r+r^{-1}\) decreases from infinity to \(2d\).

Here is a determinant specification of \(Q\), independent of the coefficient table. Set \(n=r^2,\ E=1-n,\ A_0=rE^2,\ B_0=(d-r)(1-dr),\ L=A_0/B_0\). For each separated coordinate \(z\) put \(Y=\lambda z\). In the three polynomials \(\alpha,\beta,\gamma\) of (2) substitute \(\nu=n,\sqrt{\nu}=r,\lambda^2=L,z^2=Y^2/L,\lambda z=Y\). In \(\gamma\), first collect the outer \(\lambda\) into its three terms. Make the same substitutions in \(D=(1-\nu)^2(1-z^2)(1+\lambda z+\nu z^2)\). A bar denotes multiplication of the result by \(B_0^3 L^2\). These four barred polynomials have integer coefficients. Define
\[
 \begin{split}
 U(Y)&=\frac{\bar\beta-2d\bar\gamma-d^2\bar\alpha-c\bar D}{r(dr-1)},\\
 V(Y)&=\frac{\bar\alpha+2d\bar\gamma-d^2\bar\beta+c\bar D}
 {r(d-r)((1-dr)Y+E)} .
 \end{split}
\]
The displayed factors divide exactly. The \(Y\)-dependent factor vanishes at the synchronized horizon \(z=-1/u\), outside the free exterior. The degrees in \(Y\) of \(U,V\) are 4 and 3. Define the critical-value polynomials
\[
 A_x(c)=\frac{\operatorname{disc}_Y U}{r(dr-1)^2(d-r)^8(r^2-1)^{12}},
 \qquad
 A_y(c)=\frac{\operatorname{disc}_Y V}{r(d-r)^2(dr-1)^4(r^2-1)^6}.
\]
These divisions are exact. The degrees in \(c\) are 6 and 4. Every division by a parameter factor has nonzero denominator on (C3). A solution of (C2) gives a common zero of \(A_x,A_y\), including whenever an individual level polynomial specializes to lower degree.

Direct integer polynomial arithmetic gives
\[
 \begin{split}
 \operatorname{Res}_c(A_x,A_y)
 ={}&C\,r^{15}(r^2-1)^{104}(d^2-1)^6
       ((d-r)(1-dr))^{10}\\
 &{}\cdot[d(r^2+1)-2r]^3[r^4+1-d(r^3+r)]^6\,r^{42}Q(d,r+r^{-1}),  \tag{C4}
 \end{split}
\]
where \(C\) is a nonzero integer. A reproducible calculation takes two discriminants of degrees at most four and one \(10\times10\) Sylvester determinant. Divide the resultant by the explicit factors and take the primitive part. Its 85 coefficients in \(r\) agree with their reversal. For a reciprocal polynomial \(\sum_{i=0}^{84}a_i r^i\), divide by \(r^{42}\) and use \(T_0=2,T_1=w,T_{j+1}=wT_j-T_{j-1}\) to obtain \(a_{42}+\sum_{j=1}^{42}a_{42+j}T_j(w)\). Choose the sign so \(Q(2,4)>0\). The supplied file contains all 867 nonzero coefficients. In the physical domain the last quartic factor divided by \(r^2\) is \(w(w-d)-2>0\). All other explicit factors in (C4) are nonzero there. [Exact divisions, determinant and coefficient comparison](verify_ring_contact_curve.py) · [Output](../sources/recheck_ring_contact_curve_exact.out) [not included]

Substitute \(d=1+h_0,\ w=2(1+h_0)+v\) in \(Q\). Of the nonzero integer coefficients, 80 are positive and occur at \(v^0,v^1\). The remaining 1549 are negative and occur at \(v^2,\ldots,v^{42}\). Each of the 43 rows is nonempty. This sign check is just binomial expansion of the supplied two-variable polynomial. For every \(h_0>0\) the polynomial in \(v\) therefore has exactly one sign change and opposite signs at zero and at large positive \(v\). Descartes' rule gives **one simple positive root**, counting multiplicities. Since first contact exists, it must occur at that root. At first contact the separated minima are unique, hence (C2) has just one physical point. A second critical null orbit anywhere on the curve would again satisfy (C4), so its shape and its meridional point would be the same.

This proof supplies transversality without having to enclose a shape derivative. Near first contact continue the angular and radial critical levels \(c_x(r)=V_x(x(r))\) and \(c_y(r)=-V_y(y(r))\), using their nonzero second derivatives. Both levels are analytic in \(r\). The Sylvester adjugate gives a polynomial Bézout identity expressing the resultant as \(P_x(c)A_x(c)+P_y(c)A_y(c)\). Put \(c=c_x(r)\). Since \(c-c_y(r)\) divides \(A_y(c)\) over the analytic germs, \(c_x(r)-c_y(r)\) divides the resultant there. The right side of (C4) has a simple zero in \(r\), since \(dw/dr\ne0\). The difference of the critical levels therefore has a simple zero as well. Its derivative is negative as \(t\) increases from the side where the entire angular square is positive. At the critical zero division by \(\Lambda>0\) gives the same strict sign for the shape derivative of \(P\).

In fact the separation value and both scaled meridional coordinates lie in \(\mathbb Q(d,r)\) at the contact. The specialized Sylvester determinant has nonzero \(r\) derivative, so its matrix has rank nine. Otherwise every cofactor vanishes. A common finite root exists, and two independent evaluation vectors at different common roots would contradict this rank. A repeated common factor would likewise give an independent derivative evaluation vector. The monic common divisor over \(\mathbb Q(d,r)\) consequently has degree one. With that value of \(c\) inserted, \(V\) has one double root, and its degree is at most three. The angular level \(U\) has a double root and a further sign-changing root between the original coordinates \(-1/u\) and \(-1\), by the level tests in §1. With degree at most four it has only one multiple root. Each double root can thus be recovered by the linear gcd of its level polynomial and its derivative. These arguments are for the physical specialization.

## An independent determinant at \(d=2\)

At \(d=2\), reduce the primitive specialized \(r^{42}Q(2,r+r^{-1})\) modulo 1811. A direct modular test gives an irreducible polynomial of degree 84. For \(t\) take its integer resultant with \(r^2-2(1+t)r+t\) in \(r\). Its primitive part again has irreducible reduction of degree 84 at 1811. For each reduced polynomial \(F\), the check verifies \(X^{1811^{84}}=X\bmod F\) and \(\gcd(F,X^{1811^k}-X)=1\) at \(k=12,28,42\). These are the tests associated with the prime divisors \(7,3,2\) of 84, since \(X^{p^k}-X\) contains exactly the irreducibles over the prime field whose degrees divide \(k\), each with multiplicity one. Irreducibility over \(\mathbb Q\) follows by reduction of primitive integer polynomials. In particular \(w\) has degree 42, since \(r^2-wr+1=0\). Bisection in \(r\) followed by the increasing rational map in (C3) gives
\[
 .945850540797048463206139246797884698619391229235994424790573
 <t_*(2)<
 .945850540797048463206139246797884698619391229235994424790575 .
\]
[Exact root isolation](enclose_ring_contact_graph.py) · [Captured enclosure](../sources/recheck_ring_contact_graph_enclosed.out) [not included]

The polynomial \(Q\) is irreducible in \(\mathbb Q[d,w]\). The univariate gcd in \(d\) of its 43 coefficient polynomials in \(w\) is one. A factorization would therefore have two factors of positive \(w\)-degree. The leading \(w\)-coefficient stays nonzero at \(d=2\), so both factors would retain their degrees there, contradicting the established degree 42 for the physical \(w\). The same specialization argument gives degree 84 for \(r\) and \(t_*\) as algebraic functions over \(\mathbb Q(d)\). For \(r\) use the primitive part in \(r\) of \(r^{42}Q(d,r+r^{-1})\). For \(t\) eliminate \(r\) using \(r^2-d(1+t)r+t=0\), and take the primitive part in \(t\). The latter resultant has degree at most 84 in \(t\) since the second polynomial is linear in \(t\). Its specialization has degree 84 and is nonzero, so removal of parameter content retains this degree at \(d=2\).

A second calculation starts with the unseparated original line element. Its time one-form cancels from the two-by-two determinant, giving \(H(x,y)\det g|_{T,Z}=F(x,y)+2dJ(x,y)-d^2 F(y,x)\) in the original signature. Clear the denominator in (3) of Pomeransky–Sen'kov, set \(X=\lambda x,\ Y=\lambda y\), and remove the horizon factor. At \(d=2\) the free numerator has degrees \((19,4,3)\) in \((r,X,Y)\). Its \(Y\)-discriminant has a single factor depending on \(X\), of degrees \((52,16)\). Taking the \(X\)-discriminant of that factor recovers the same degree-84 polynomial, with multiplicity one and agreement in every coefficient up to sign. This computation uses neither separated critical-value polynomial. [Full-metric calculation](check_ring_contact_curve.py) · [Output](../sources/recheck_ring_contact_curve_metric.out) [not included] · [Original \(F,J\), Eq. (3)](https://arxiv.org/abs/hep-th/0612005)

## A uniform approximation and strict convexity

Let \(a=1-d^{-2},\ b=(w-2d)/(da)\). The polynomial
\[
 P_c(a,b)=\operatorname{prim}\!\left[d^{-68}a^{-29} Q(d,d(2+ab))\right]
\]
is understood after setting \(d^{-2}=1-a\), with positive content divided out. Indeed each \(d^i w^j\) has even \(i+j\le68\). Replacing it after the scaling by \((1-a)^{(68-i-j)/2}(2+ab)^j\) gives an integer sum divisible by \(a^{29}\). The result has degrees \((19,42)\) and 555 nonzero terms. Equation (C3) gives
\[
 B=\frac{1-t_*}{1+t_*}
   =\frac{w-2d}{\sqrt{w^2-4}}
   =\frac{\sqrt a\,b}{\sqrt{4+4b+ab^2}},\qquad
 t_*=\frac{1-B}{1+B}.                                                  \tag{C5}
\]
Set
\[
 b_4(a)=10^{-12}
  (65808660359+755544592a+27119307a^2+1401094a^3+107968a^4).
\]
For all \(0\le a\le1\), the physical graph extends analytically and satisfies
\[
 |b-b_4|<10^{-9},\quad .0007<b'<.0009,\quad .00004<b''<.00008 .       \tag{C6}
\]
Here primes in (C6) are derivatives in \(a\). In (C5), changing \(b\ge0\) by an amount \(\epsilon\) changes \(t_*\) by at most \(\sqrt a|\epsilon|\). Indeed \(\partial_b B=\sqrt a(4+2b)/(4+4b+ab^2)^{3/2}\le\sqrt a/2\) and \(|\partial_B t_*|\le2\). This proves the uniform approximation in the theorem.

For the certificate let \(T(a,v)\) be the positive multiple of \(P_c(a,b_4+10^{-9}(2v-1))\) formed by clearing the denominator. On \([0,1]^2\) use the Bernstein basis in both variables. The endpoint tests give \(T(a,0)>0,\ T(a,1)<0\) (186 coefficients each), and \(T_v<0\) (7644 coefficients). Thus the root extends through each endpoint by the implicit function theorem. At \(0<a<1\) the positive root gives \(w>2d\) and is precisely the one in (C4). The two polynomials \(T_a-50T_v,\ T_a+50T_v\) have strictly positive and strictly negative coefficients respectively (7955 each), proving \(|v'|<50\). For \(l,m\) the three pairs \((-50,-50),(-50,50),(50,50)\), put
\[
 U_{lm}=T_{aa}+(l+m)T_{av}+lmT_{vv}.
\]
All 7912 coefficients of \(U_{lm}-5000T_v\) are positive and all 7912 of \(U_{lm}+5000T_v\) negative, for each pair. These are the three degree-two Bernstein rows in a slope \(-50\le v'\le50\). Twice differentiating \(T(a,v(a))=0\) therefore gives \(|v''|<5000\). The coefficients of \(b'_4,b''_4\) are positive. Their endpoint values with errors \(2\cdot10^{-9}\,50\) and \(2\cdot10^{-9}\,5000\) give (C6). For a polynomial with power coefficients \(p_{ij}\) of degrees \(m,n\), the code tests the signs of the integer matrix \(D_m(p_{ij})D_n^T\), with \((D_m)_{ki}=\binom{k}{i}i!(m-i)!\) for \(i\le k\) and zero otherwise. These are \(m!n!\) times the usual Bernstein coefficients. [Integer certificate, including both derivative orders](enclose_ring_contact_graph.py)

For strict convexity set \(D=4+4b+ab^2,\ H=b/\sqrt D\), so \(B=\sqrt a H\). The bounds above give \(.065<b<.067\), \(H>.031,\ |H'|<.0005,\ |H''|<.00005\). The last two estimates follow directly by differentiation, using \(D\ge4\),
\[
 D'=(4+2ab)b'+b^2,\qquad D''=(4+2ab)b''+4bb'+2a(b')^2 .
\]
Thus \(2\sqrt a B'=H+2aH'>0\), and \(4a^{3/2}B''=-H+4aH'+4a^2H''<0\). Since \(a(d)=1-d^{-2}\) is strictly increasing and strictly concave, \(B(d)\) has positive first derivative and negative second derivative. Formula (C5) gives \(t_*'(d)<0,\ t_*''(d)>0\).

At \(a=0\) the specialized \(P_c(0,b)\) has degree 29. Its constant and linear coefficients are positive and all higher coefficients negative. Let \(b_0\) be its unique positive zero. Analyticity gives \(b(a)=b_0+O(a)\). Substituting \(a=2(d-1)+O((d-1)^2)\) in (C5) gives (C1) with \(A=\sqrt2\,b_0/\sqrt{1+b_0}\). The coefficient bound in (C1) uses rational bisection of \(P_c(0,b)\) and comparisons of squared endpoints. An independent solve of the three circular-orbit equations in the original metric tested six ratios from \(1+10^{-12}\) to 100. At \(d=2\) two centered differences of the resulting shapes give \(t_*''(2)\) of about 0.01488443. The uniform error and strict signs in the theorem come from the integer inequalities. [Metric tests](check_ring_contact_curve.py) · [Independent output](../sources/recheck_ring_contact_curve_metric.out) [not included]

The December 1–25 arXiv query for black rings with zero energy, null geodesics, trapping, bifurcation, critical orbits or a single axial symmetry returned zero records. Durkee gives the separated zero-energy geodesic equations. Grunau, Kagramanova and Kunz analyze doubly spinning ring geodesics and their orbit types. The polynomial above imposes synchronization with the horizon, eliminates both meridional coordinates, and isolates its unique physical shape on every fixed-ratio curve. [Post-cutoff query](../sources/search_ring_contact_algebraic_recent.url) [not included] · [Archived results](../sources/search_ring_contact_algebraic_recent.xml) [not included] · [Durkee](https://arxiv.org/abs/0812.0235) · [Grunau, Kagramanova and Kunz](https://arxiv.org/abs/1212.0416)

## II.4 The certificate for every N ≥ 4096 (`harmonics-4096.md`)

*[harmonics-4096.md, lines 1–2, 8–72, the first part of line 73, and lines 74–75]*

# A physical bifurcation for every integer harmonic from 4096


*[Omitted from this document: harmonics-4096.md lines 3–7: the run's theorem for N ≥ 4096, which asserts exact nonlinear black rings. The linear statement claimed here is Result B in Part I, §I.1.]*


## Interior of the exterior orbit rectangle

Use the constant frame and real tensor basis of the finite calculation, the exact contact center, \(N_0=4096,\ \sigma=N(t_*-t)\), \(\epsilon=\sqrt{N_0/N}\) and \(\tau=(\sigma/.57)\epsilon^2\). The rectangular half-widths are \(l=(.18,.30)\). Write \(X_i=z_i/l_i,\ s=\max_i|X_i|,\ D=\{s<1\}\). The oscillator frequencies are \(w=(.23284483,.08356263)\), and its two comparison coefficients are \(\alpha=(.78,.90)\). Let \(b=.69342720,\ s_0=.69971095,\ \gamma=.17,\ \eta=.14\). All displayed terminating decimals in the comparisons denote rationals. The operator \(W_s\) is the covector wave operator, or the Lichnerowicz operator on symmetric covariant tensors, as specified in the main proof. Below \(\ell=jN\), \(j\) a positive integer, and the normalized operator is \(A=W_s/\ell\). [Exact seed metric](https://arxiv.org/abs/hep-th/0612005) · [Coordinates, operator and oscillator](finite-wall.md)

Set \(V_\alpha=\sum_i\alpha_i w_i^2z_i^2,\ V=\sum_iw_i^2z_i^2\). On \(\tau=0\) the exact constant and both linear coefficients of the angular square \(P\) vanish. Charging its remaining Taylor coefficients to the two diagonal squares gives
\[
 P(0,X)-V_\alpha > .00012860\,X_1^2+.0000026710\,X_2^2,\qquad X\ne0.
\]
For \(P=P(0,X)+\tau Q(\tau,X)\) this implies
\[
 N(P-V_\alpha)-b\sigma
 \ \ge\ N_0(P(0,X)-V_\alpha)+\sigma\big((N_0/.57)Q-b\big).
\]
Use both endpoints in \(\sigma\) on the right for each allowed \(\tau\). This preserves the contact cancellation through every frequency. The analytic coefficient bounds and treatment of the three deleted Taylor coefficients follow (U1)–(U2). [Contact and coefficient remainder proof](uniform-harmonics.md#uniform-positive-estimates)

For the tensor form on \(H^1_0(D)\) let \(M_s\) denote the real spin matrix, \(Z_0\) its zeroth-order matrix, \(T=\operatorname{sym}M_s+s_0I-\gamma(I-e_0e_0^T)\), and \(C_i\) the first derivative matrix after one integration by parts. Retain kinetic coefficients \(\alpha_i\). In the comparison (3) use the lower of the smallest eigenvalues of \(T\) and \(T+\operatorname{sym}Z_0/N_0\). Every intermediate \(T+\operatorname{sym}Z_0/\ell\) is their convex combination. Subtract \(\sum_i\|C_i\|_{\rm op}^2/[4N_0(H_i-\alpha_i)]\) for the first derivatives. Here \(H_i=g^{ii}\) in the two constant meridional directions. In rank one use the symmetric covector spin matrix and the absolute norm bound on its zeroth-order term. For \(j\ge2\) one has at least one additional \(N(P-V_\alpha)\) in the constant mass. The full-plane anisotropic oscillator has ground energy \(\sum_i\alpha_i w_i\) and first gap \(2\min_i\alpha_iw_i\). Its Gaussian is unchanged because each \(\alpha_i\) multiplies both the derivative and the corresponding potential.

A subdivision into \(64^2\) spatial boxes with real \(0\le\tau\le1\) yields the following lower bounds. The lift adds \(\eta r(r,\cdot)\) on the full-plane Gaussian \(r=\varphi_N e_0\) in the first tensor harmonic only.

| Quantity | Lower bound |
|---|---:|
| First tensor harmonic with lift | .04726 |
| \(N(P-V_\alpha)\) | .36118 |
| Higher tensor harmonic, without lift | .26844 |
| All retained covector harmonics | .19637 |

Here and below each matrix eigenvalue bound verifies the proposed eigendecomposition. If \(S\) is the enclosed symmetric matrix, \(O,\Lambda\) are the binary eigenvectors and diagonal of proposals, set \(d=\|S-O\Lambda O^T\|_F\), \(e=\|O^TO-I\|_F<1\), both enclosed outwards. The eigenvalues lie between \(\lambda_{\min}-e|\lambda_{\min}|-d\) and \(\lambda_{\max}+e|\lambda_{\max}|+d\), by bounding the Rayleigh quotient of the congruence. The drift norm uses the smaller of the Frobenius bound and the square root of the largest absolute row sum of \(C_i^TC_i\). The rank-two zeroth-order matrix comes from the full Taylor series of the curvature and connection. The first derivative norms at both ranks are below \(2.61,5.06\) in the two directions. [Certificate, including matrix tests](enclose_ring_4096.py)

## Physical exterior and transition

On \(s\ge1\), the exterior certificate uses the exact parameter box \(t_*-.57/N_0\le t\le t_*\) enlarged by the contact enclosure. The spatial exclusion uses \(s\le .999999\) about the archived binary center. The displacement between centers is below \(10^{-8}\) of each half-width. The 171 exterior leaves give \(\widehat P>4.26\,10^{-5}\) and a relative loss below .966 in (A1). Thus a field supported there has a form bound by a strictly positive multiple of its \(\ell P\) mass, including at the horizon, axes and flat infinity. [Lorentzian form (A1)](adm-form.md) · [Exterior geometry and coordinate bounds](physical-finite.md#a-compact-interval-calculation-on-the-physical-exterior)

On \(D\), the reflected positive testing matrix \(J\) includes the physical density \(\mu\). Let \(Q=g^{-1}+2n\otimes n\), where \(n\) is the unit slice normal. On rank one \(J=\mu Q\). On the fifteen independent symmetric slots write \(G(Q)\) for their Hermitian Gram matrix. It includes a factor of two on each off-diagonal slot in the flat case. Mixed meridional-orbit components carry a common phase \(i\), and \(Q\) preserves the two original coordinate blocks, so these phases cancel in the pairing. If \(L\) is the constant real change of tensor components and \(D_m\) the diagonal of slot multiplicities, then
\[
 J=\mu L^TG(Q)L,\qquad
 J^{-1}=\mu^{-1}L^{-1}D_m^{-1}G(Q^{-1})D_m^{-1}L^{-T}.
\]
This follows by raising and lowering both slots before passing to their independent entries. Use the largest eigenvalue of \(J^{-1}\) to bound the smallest eigenvalue of \(J\). The two ranks separately give \(.37234I<J_1<1.879I,\ .04027I<J_2<16.355I\) throughout \(D\). Here \(H_1<1.18,\ H_2<1.01,\ K_0<.431\). Direct contraction of the metric jets and (A1) bounds the potential loss \(4r+(12K_0^2+2|{\rm Riem}|_+)/\ell\) by .976 in this rectangle.

Use \(\psi=(2s-1)^2,\ \chi=1-\psi\) on \(1/2\le s\le1\), extending with \(\psi=0,1\) on the two plateaus. Test with \(M=\chi^2I+1.1\psi^2J\). The cropped source \(r_c\) equals \(r\) through \(s=.48\), is zero from \(s=1/2\), and \(l_c(f)=(r_c,f)_D\). It obeys \(Mr_c=r_c,\ \|r_c\|\le1,\ \|r-r_c\|<.019\). Indeed its squared loss is at most \(\sum_i e^{-x_i}/\sqrt{\pi x_i}\) with \(x_i=N_0w_i(.48l_i)^2\) by the complementary Gaussian tail bound. The code uses \(\pi>3\) and the first hundred exponential-series terms. Multiplication of the ground-state lift by the crop costs at most \(2\eta(.019)\). Reserve \(\delta\ell V\), \(\delta=.045\), from the oscillator form. The remaining excitation gap \(2\min_i(\alpha_i-\delta)w_i\) still exceeds \(\eta\). The first tensor mass after reserving and cropping is therefore greater than
\[
 m=.04726-.045\sum_iw_i-2(.14)(.019)=.0277016643 .
\]
The other two bounds also exceed \(m\) after the reserve. [Test and weak cutoff identity](physical-finite.md#joining-the-two-forms)

Almost everywhere on each transition edge the only cutoff derivative points in the active direction \(i\) and has magnitude \(p/l_i\) for \(p=4(2s-1)\). Pair its cost with the lower bound \(v_i=N_0(w_i l_i s)^2\) for \(\ell V\) at that edge. Put \(h_i=(1.18,1.01)_i,\ d_i=(2.61,5.06)_i,\ q_i=(1.087,1.005)_i\), where \(q_i>\sqrt{h_i}\). With \(k_i=h_ip^2/(N_0l_i^2)\), upper bounds on the cutoff losses from the inner and outer tests give the lower polynomials
\[
 I_i=\chi^2(m+\delta v_i)-k_i-\frac{d_i p\chi}{N_0l_i},\qquad
 O_i=\psi^2(.36118+\alpha_i v_i-.976)-k_i-
             \frac{4(.431)q_i p\psi}{N_0l_i}.
\]
For each eigenvalue \(a\) of \(1.1J\) it remains to bound \(I_i+aO_i-.025(\chi^2+a\psi^2)^2\) from below. It is concave in \(a\), so the endpoints .044 and 18.15 suffice at both ranks. On 16 equal subintervals of \(1/2\le s\le1\) the least rational Bernstein coefficients for the four tests exceed .0074524, .0364195, .0033940, .0039353, respectively. An independent rational Sturm calculation subtracts .00339 and counts zero roots in the closed interval for each polynomial. This also tests the cutoff derivative at either type of active edge. [Exact Bernstein calculation](enclose_ring_4096.py) · [Sturm and direct metric tests](check_ring_4096.py)

Consequently the joined form on \(D\) controls \(.025\|Mf\|_{L^2(D)}^2\) and retains strictly positive mass on the complement. The weighted regular realization has index zero on each fixed precontact seed by the compact filling, the spatial flat end and the scalar principal part. Let \(G=(W_2/N+.14r_cl_c)^{-1}\). A source supported in \(\overline D\) then obeys \(|l_c GE|\le\|E\|_{L^2(D)}/.025\), by testing with \(MGE\) and using \(Mr_c=r_c\). The covectors and higher tensor harmonics are injective without a lift. [Boundary spaces, index and continuation](solution.md#the-two-global-inverses-needed-for-bifurcation)

## Signs and nonlinear conclusion

At each endpoint use the archived degree-three dyadic polynomial \(p_1(y)\), \(y_i=\sqrt{Nw_i}\,z_i\), in the interpolation \(p_\epsilon=e_0+\epsilon(p_1)_{\rm odd}+\epsilon^2((p_1)_{\rm even}-e_0)\). The scalar \(\lambda_\epsilon\) interpolates linearly in \(\epsilon^2\) from \(\sum_iw_i-s_0+b\sigma\) to the archived dyadic \(\lambda_1\). The trial \(u_\epsilon=\chi_D\varphi_Np_\epsilon\) uses the product of quintic cutoffs through \(.85l_i\). Relative to the preceding uniform calculation, retain the full matrix \(Z_0/N\) in the collected residual as \(\epsilon^2 Z_0/N_0\). Compute the Gaussian norm of each polynomial coefficient of \(\epsilon\) by transformation to orthonormal Hermite polynomials, then sum these norms. The analytic coefficient remainders use the same parabolic degrees as in (U1)–(U2). In particular the singular factor \(\epsilon^{-2}\) on \(P\) cancels at the exact contact. The cutoff tails use one-dimensional integration by parts, and replacing the tested row by its crop costs at most \(.019|\lambda_\epsilon|\). [Dyadic packets](ring_packets_4096.txt) · [Frequency scaling](uniform-harmonics.md#testing-both-endpoint-signs-throughout-the-frequency-interval) · [Hermite transform and tail moments](enclose_ring_physical_seed.py)

| \(\sigma\) | Polynomial norm sum | Taylor remainder | Cutoff error before row crop | Full defect \(\|E\|\) | Absolute sign margin |
|---|---:|---:|---:|---:|---:|
| .54 | \(<.000485\) | \(<.000448\) | \(<.000112\) | \(<.001214\) | \(>.00205\) |
| .57 | \(<.000473\) | \(<.000447\) | \(<.000111\) | \(<.001257\) | \(>.00482\) |

Specifically \(E=(W_2/N)u_\epsilon-\lambda_\epsilon r_c\), and \(l_cu_\epsilon>.9796\) at both endpoints. For \(d=1-.14 l_cG r_c\), \((\lambda_\epsilon+.14l_cu_\epsilon)d=\lambda_\epsilon+.14l_cGE\). The denominator is positive and the last column bounds the numerator away from zero with negative and positive signs. Every integer \(N\ge4096\) therefore gives a regular, decaying spin-two zero in the interval. Its positive-character kernel is a line.

*[Omitted from this document: the rest of harmonics-4096.md line 73: the passage from the zero mode to nonlinear solutions (augmented nonlinear equation, mean-mode and covector inverses, symmetry and event horizon), which is not claimed.]*


Separate tensor contractions of the original PS metric gave sampled eigenvalue ranges \((.70320,1.45855)\) and \((.04570,8.86592)\) to the displayed precision in ranks one and two. Both endpoint packets regenerated exactly in the supplied environment. Gaussian integrals computed directly on that metric, split at all four cutoff breaks, gave norms .0004540792 and .0004401125 at \(N=4096\) and quadrature order eight. Orders five and eight also tested \(N=4097,8191\). These sampled calculations check the coordinate model and error scale. The continuum of reciprocal frequencies is covered by the estimates above. [Independent implementation](check_ring_4096.py)

## II.5 Supporting notes cited by `harmonics-4096.md`

*[uniform-harmonics.md, lines 1–2, 8–73, the first part of line 74, and lines 75–76]*

# A physical bifurcation for every integer harmonic from 32768


*[Omitted from this document: uniform-harmonics.md lines 3–7: the run's theorem for N ≥ 32768, which asserts nonlinear solutions.]*


Write \(N_0=32768,\ \epsilon=\sqrt{N_0/N},\ \sigma=N(t_*-t),\ \sigma_h=.57,\ \tau=(\sigma/\sigma_h)\epsilon^2\). In the constant frame \(F\) and tensor basis \(L\) of the finite calculation, place the meridional origin exactly at \((x_*,j_*)\). Retain its fixed dyadic frame and half-widths \(l=(.23,.16)\). Set \(X_i=z_i/l_i,\ s=\max_i|X_i|\), and let \(D=\{s<1\}\). The shape in the metric is \(t_*-(\sigma_h/N_0)\tau\). The true contact and the two spatial coordinates of its minimum are enclosed by rational intervals in §8. A small error in centering an oscillator at fixed frequency becomes significant when its physical width tends to zero. The exact critical equations enter twice below. [Contact enclosure](enclose_ring_12.py) · [Metric and bases](finite-wall.md#differential-operator-and-test-space)

The anisotropic comparison below the original threshold now extends the existence interval to every integer harmonic from 4096. [Lower threshold and exact overlap tests](harmonics-4096.md)

## Uniform positive estimates

Use the finite-wall frequencies \(w=(.23284483,.08356263)\), let \(V(z)=\sum_iw_i^2z_i^2,\ \alpha=.78,\ b=.69342720\), and denote the exact angular square by \(P(\tau,X)\). Separate its analytic Taylor series as
\[
 P(\tau,X)=P_*(X)+\tau Q(\tau,X).
\]
The reduced polynomial at \(\tau=0\) has zero constant and zero linear coefficients, since \(P_*(0)=dP_*(0)=0\). Delete those entries in the polynomial approximation. For \(Q\), retain the terms of positive \(\tau\)-degree and lower that index by one. Each operation takes a subset of the coefficient errors, so the original certified sum of absolute coefficient errors bounds the error in each new series. The coefficients here come from the metric inverse, with the same polydisk Taylor arithmetic, spatial restriction and derivative bounds as in the finite-wall proof. [Arithmetic and remainder bounds](finite-wall.md#arithmetic-certificate) · [Uniform calculation](enclose_ring_uniform.py)

There is a pointwise quadratic surplus on the whole rectangle:
\[
 P_*(X)-\alpha V(z)>.0002909\,X_1^2+.0000302\,X_2^2
 \quad (X\ne0).                                                    \tag{U1}
\]
For its certificate retain the two diagonal quadratic coefficients. Charge every other monomial with first exponent at least two to \(X_1^2\), then those with second exponent at least two to \(X_2^2\), using absolute values. The mixed quadratic costs at most half its absolute coefficient in both columns. Each monomial of the remainder has degree at least two and costs at most \(X_1^2+X_2^2\) on this box. The resulting diagonal lower bounds exceed .00029097 and .00003028. It follows for all \(N\ge N_0\) that
\[
 N(P-\alpha V)-b\sigma\ge N_0(P_*-\alpha V)
                    +\sigma\big[(N_0/\sigma_h)Q-b\big].
 \tag{U2}
\]
Take the lower of the two endpoint values of the right side in \(\sigma\) for each fixed \(\tau,X\). The interval computation allows all \(|\tau|\le1\) for its coefficients. Taking real parts gives the required estimate on the real parameter interval. This procedure retains the cancellation of the shape shift at the center.

Apply (U2) in the lifted interior form of (3)–(4) of the finite-wall argument. The two real Young losses and the zeroth-order norm losses decrease when \(N\) increases. The model oscillator has the same energies after spatial rescaling. The lower correction is greater than \(-.011790\). The rank-one lifted tensor mass is greater than .0401 and \(N(P-\alpha V)>.373\). Hence in the other retained tensor harmonics \(\ell=jN,\ j\ge2\), removing the lift gives a lower bound .282. The unlifted covector form has lower bound .0209 for all \(\ell=jN,\ j\ge1\). These bounds include all 15 tensor or five covector slots. [Interior comparison and oscillator gap](finite-wall.md#uniform-lower-bound)

Use the exact physical exterior form (A1) on \(s\ge1/2\). Its one full parameter box now covers \(t_*-.57/N_0\le t\le t_*\). The original binary center differs from the true one by less than \(10^{-8}\) of each half-width, as verified against the rational contact box. The exterior subdivision includes every point of radius at least .499999 about the binary center. The 153 accepted exterior boxes give \(\widehat P>4.38\,10^{-6}\) and a relative loss below .657 at \(\ell=N_0\). At a fixed point and shape this loss decreases with \(\ell\). Thus the exterior mass bound is \(.34\ell P\) for every retained harmonic on every required seed. [Physical form](adm-form.md) · [Exterior coordinate and curvature estimates](physical-finite.md#a-compact-interval-calculation-on-the-physical-exterior)

Join the forms with the functions \(\chi,\psi\), testing matrix \(M=\chi^2 I+\psi^2 J/4\), and cropped Gaussian \(r_c\) from (F1)–(F2). The cutoff derivative costs decrease with \(N\), and the omitted Gaussian norm is below .00014 for all \(N\ge N_0\). The uniform overlap calculation gives \(.023 I<J<13 I\), meridional inverse entries below 1.16, first-derivative bounds below 4.81 for both ranks, and \(K_0<.41\). Reserve \(.018\,\ell V(z)\) from the oscillator comparison. The inner tensor mass remaining exceeds \(.0401-.018(\sum w_i+2\min w_i)-2(.14)(.00014)>.0313\). For covectors it exceeds \(.0209-.018\sum w_i>.015\). On the overlap \(NV\ge5.85s^2\). Substitution in (F1) with target constants .0313 and .015 gives strictly positive Bernstein coefficients on all sixteen subintervals, with least coefficient .00099721104. The fixed-shape Fredholm index is zero. In particular for \(G=(W_2/N+.14\,r_c l_c)^{-1}\) in the first harmonic and a source \(E\) supported in \(\overline D\),
\[
                   |l_c GE|\le\|E\|_{L^2(D)}/.0313.                  \tag{U3}
\]
The other nonzero harmonics and the covectors are injective without a lift. [Cutoffs, Fredholm argument and source normalization](physical-finite.md#joining-the-two-forms)

## Testing both endpoint signs throughout the frequency interval

Set \(y_i=\sqrt{Nw_i}\,z_i\), \(d_i=l_i\sqrt{N_0w_i}\), and write \(\varphi_N\) for the normalized scalar Gaussian. At each of \(\sigma=.54,.57\), let \(p(y)\) and \(\lambda_1\) be its respective degree-three dyadic polynomial vector and scalar from the finite-wall archive. Split \(p=p_{\rm even}+p_{\rm odd}\) under \(y\mapsto-y\). With \(e_0\) the first tensor basis vector, use the trial
\[
 p_\epsilon=e_0+\epsilon p_{\rm odd}+\epsilon^2(p_{\rm even}-e_0),
 \qquad u_\epsilon=\chi_D\,\varphi_N p_\epsilon ,
 \qquad
 \lambda_\epsilon=(1-\epsilon^2)\lambda_0+\epsilon^2\lambda_1,
 \quad \lambda_0=\sum_i w_i-.69971095+b\sigma .
\]
Here \(\chi_D\) is the product of the two quintic cutoffs equal to one through .85 of each half-width and zero at the wall, with first two derivatives zero there. This prescribed trial uses no eigenvector solve at any intermediate \(N\). [Dyadic coefficients](ring_finite_packets.txt) · [Cutoff and moment formulas](finite-wall.md)

For a coefficient monomial \(\tau^i X_1^j X_2^k\), substitute
\[
 (\sigma/\sigma_h)^i \epsilon^{2i+j+k}(y_1/d_1)^j(y_2/d_2)^k .
\]
The multiplication \(NP\) contributes an additional \(\epsilon^{-2}N_0\). Precisely the three coefficients with \(2i+j+k<2\) vanish. The spin and second-derivative terms contribute no additional power, and the meridional first derivatives carry one. The zeroth-order curvature and connection remainder is bounded by its uniform Frobenius norm divided by \(N_0\). In the polynomial part collect each power of \(\epsilon\) in the whole residual, including \(-\lambda_\epsilon e_0\). Sum the norms of those coefficients using \(\|y_1^j y_2^k\varphi_N\|=\sqrt{(2j-1)!!(2k-1)!!/2^{j+k}}\) in the normalized Gaussian measure. The coefficient of each power retains cancellation between kinetic, potential, spin and trial corrections.

For clarity, the full \(\ell^1\) error of the potential also admits division by \(\epsilon^2\) on the packet. A remainder monomial with \(i\ge1\) costs at most one after division on the physical support. At \(i=0\) its spatial degree is at least two, so it costs at most \((y_1/d_1)^2+(y_2/d_2)^2\) there. Multiply the complete coefficient error of \(N_0P\) by the sum of the three resulting Gaussian norms on each component of \(p_\epsilon\). For unscaled coefficients use their ordinary \(\ell^1\) error. Cutoff commutators and the overlap with the cropped row are bounded using the tails at \(N_0\), which contain the corresponding transition for every \(N\) in the \(y\) coordinates. The cropped overlap satisfies \(l_c u_\epsilon>.9998\). The complete bounds on \(E=(W_2/N)u_\epsilon-\lambda_\epsilon r_c\) are

| \(\sigma\) | Polynomial part | Analytic coefficient tails | Zeroth-order term | Complete \(\|E\|_{L^2(D)}\) |
|---|---|---|---|---|
| .54 | \(<.000424\) | \(<.00000471\) | \(<.000481\) | \(<.000910\) |
| .57 | \(<.000413\) | \(<.00000471\) | \(<.000481\) | \(<.000900\) |

At the two endpoints \(\lambda_\epsilon\) lies between \(-.008863\) and \(-.008852\), or between .011938 and .011951, respectively. For the exact scalar characteristic \(d=1-.14\,l_cG r_c\), identity (F3) is
\[
        (\lambda_\epsilon+.14\,l_cu_\epsilon)d
             =\lambda_\epsilon+.14\,l_cGE .
\]
The denominator is positive. The two numerators have the indicated signs with absolute margins greater than .00478 and .00791, by (U3). Thus each \(N\ge32768\) has a real physical stationary kernel in the stated interval. At each root the kernel in its positive character is the line through \(G r_c\). The full covector inverse removes gauge.

*[Omitted from this document: the rest of uniform-harmonics.md line 74: the nonlinear continuation, symmetry and horizon arguments, which are not claimed.]*


An independent implementation applied the original Lorentzian tensor operator to the interpolated packets at \(N=32768,32769,65537,1048576\). At \(65537\) the two Gauss–Hermite orders 14 and 20 both gave \(2.65885\,10^{-5}\) and \(2.58667\,10^{-5}\) at the two endpoints. To test the cancellation when inverse harmonic approaches zero, a 155-digit solve imposed \(P=dP=0\) using the original Gram inverse. At \(N=10^{80}\) it compared \(NP\) directly with the rescaled Hessian and shape derivative at three oscillator points. The largest discrepancy was below \(1.4\,10^{-40}\). These evaluations are independent numerical tests. The uniform bounds use (U1)–(U3) and the power-series certificate. [Uniform certificate](enclose_ring_uniform.py) · [Original-metric tests](check_ring_uniform.py) [not included] · [Original metric](https://arxiv.org/abs/hep-th/0612005)

*[finite-wall.md, lines 1–6, 8–61 and 77–90]*

# An interior Dirichlet zero at harmonic 32768

On the balanced Pomeransky–Sen'kov ring curve of velocity ratio two, set \(N=32768\), \(k=2\,d\phi-d\psi\), and \(\sigma=N(t_*-t)\). Use the scale \(k_{\rm PS}=1/u\) of §15 [not included], and the exact binary center and constant coordinate frame of its archive. Thus \(x=x_c+F_{33}z_1,\ j=j_c+F_{44}z_2\). Set
\[
 D=(-0.23,0.23)\times(-0.16,0.16).
\]

*[Omitted from this document: finite-wall.md line 7: the theorem on a Dirichlet zero at N=32768 inside a fixed rectangle, an intermediate result of the run that is not used here.]*


## Differential operator and test space

Restore a physical component with exactly one meridional slot by multiplying its real amplitude by \(i\). In this convention the positive-character equation has real coefficients. Order the independent covariant slots by the upper triangle of the five-by-five matrix, in the frame \(F\). Use amplitudes \(f\) relative to a further constant matrix \(L\), so the fifteen amplitudes in frame \(F\) equal \(Lf\). The entries of \(L\) are the supplied integers divided by \(10^9\). Test in the ordinary Euclidean Hermitian inner product on \(f\), with meridional measure \(dz\). In this basis
\[
 A=W_2/N=-N^{-1}\sum_i H_i\partial_i^2+
 N^{-1}\sum_i B_i\partial_i+NP\,I+M+Z_0/N.                    \tag{1}
\]
Here \(H_i=g^{3+i,3+i}\) for zero-based \(i=0,1\) in the five-slot frame, \(P=g^{-1}(k,k)\), and \(\partial_i\) on the amplitudes denotes the corresponding \(z\) derivative. To avoid index offsets in the following formulas, let \(i\) also denote the actual meridional frame slot associated to that derivative. Write \(\gamma^p_{ai}=\Gamma^p_{ai}\), \(V^c=g^{ab}\Gamma^c_{ab}\), \(D_a{}_i{}^p=-\gamma^p_{ai}\), and \(\mathcal D_a h=D_a h+hD_a^T\). Before the constant changes in amplitudes, \(B_i=V^i I-2H_i\mathcal D_i\), \(M=-2i\sum_a k^{\sharp a}\mathcal D_a\). For a constant tensor in the coordinate frame the order-zero term is
\[
 (Z_0h)_{ij}=\partial_i V^p\,h_{pj}+\partial_j V^p\,h_{ip}
 -2g^{ab}\gamma^p_{ai}\gamma^q_{bj}h_{pq}-2R_{ipjq}h^{pq}.
                                                                    \tag{2}
\]
Indeed \(\Box x^p=-V^p\) and on a Ricci-flat metric \(-\Box\,dx^p=dV^p\). Applying the product rule to \(dx^p\otimes dx^q\) gives both connection terms and the term with two Christoffels. The remaining curvature multiplication is the definition of \(W_2\). All coordinate-frame columns are constant before the tensor components are reconstructed, and the metric is block orthogonal in the meridional coordinates. [Covariant operator and convention](solution.md#full-tensor-and-covector-equations) · [Rational change of basis](ring_finite_basis.txt)

## Uniform lower bound

Use the following rational comparison constants, where \(w_i\) here are frequencies and \(l_i\) are the half-widths of \(D\).
\[
 \begin{gathered}
 (w_1,w_2)=(.23284483,.08356263),\quad b=.69342720,\quad s_0=.69971095,\\
 \alpha=.78,\quad \gamma=.17,\quad \eta=.14,\qquad (l_1,l_2)=(.23,.16).
 \end{gathered}
\]
Let \(e_0\) be the first standard tensor basis vector, \(Q=I-e_0e_0^T\), and \(r=\varphi e_0\), where
\[
 \varphi(z)=(N\sqrt{w_1w_2}/\pi)^{1/2}
          \exp[-N(w_1z_1^2+w_2z_2^2)/2].
\]
It has norm one on the plane. Restrict \(r\) to \(D\) as source and test functional \(\ell(f)=(r,f)_{L^2(D)}\), linear in \(f\). Introduce \(\widetilde A=A+\eta r\ell\). Extend a Dirichlet field by zero when applying the full-plane oscillator inequality.

Integrate the second derivatives in (1) by parts. The first-derivative form then contains \(C_i=B_i+(\partial_i H_i)I\). Keeping \(\alpha/N\) of each squared derivative, Young's inequality bounds the remaining cross terms below by \(-\sum_i\|C_i\|_F^2 |f|^2/[4N(H_i-\alpha)]\). Put \(T=(M+M^T)/2+s_0 I-\gamma Q\). For every point of the closed rectangle and every \(0.54\le\sigma\le0.57\) the following quantity exceeds \(-0.011492\):
\[
 N\!\left(P-\alpha\sum_iw_i^2z_i^2\right)-b\sigma+
 \min_a\!\left(T_{aa}-\sum_{j\ne a}|T_{aj}|\right)
 -\|Z_0\|_F/N-\sum_i\frac{\|C_i\|_F^2}{4N(H_i-\alpha)}.             \tag{3}
\]
The kinetic coefficients exceed \(0.8390,0.9816\), respectively. The order-zero norm is below \(15.354\) and the two \(C_i\) norms are below \(2.636,4.807\). The enclosure method is specified below.

The model that remains is
\[
 \alpha\sum_i(-N^{-1}\partial_i^2+Nw_i^2z_i^2)
                -s_0+b\sigma+\gamma Q+\eta r\ell .
\]
Its form on the extended field is bounded below by
\(\alpha\sum_iw_i-s_0+b(0.54)+\min(2\alpha\min_i w_i,\gamma,\eta)
=0.0518952596\). Indeed the full-plane ground line is lifted by \(\eta\), while every orthogonal tensor either changes polarization or excites at least one oscillator. Zero extension preserves its pairing with the full-plane Gaussian exactly. It follows that
\[
                 \operatorname{Re}(f,\widetilde A f)\ge c\|f\|^2,
                 \qquad c=0.0403 .                                    \tag{4}
\]
The coefficients are smooth on the closed rectangle and \(H_i\) are uniformly positive. Independently, integration by parts and Young's inequality give a positive multiple of \(\|\nabla f\|^2\) minus a finite multiple of \(\|f\|^2\). A convex combination with (4) gives coercivity on \(H^1_0\). The bounded coercive form has an inverse to the energy dual. In particular \(G=\widetilde A^{-1}\) has \(L^2\)-to-\(L^2\) norm at most \(1/c\) by (4). Smooth variation of the coefficients in the real shape gives a continuous inverse along the closed interval.


*[Omitted from this document: finite-wall.md lines 62–76: the endpoint signs for that Dirichlet problem at N=32768.]*

## Arithmetic certificate

Three power-series variables range over the unit polydisk. They are \(S=(\sigma-.555)/.015\) and two meridional displacements divided initially by \(5l_i/4\). A stored polynomial keeps degrees at most \((2,18,16)\). Its remainder bound encloses the sum of absolute Taylor coefficients on that polydisk. An addition uses the triangle inequality. A product retains its truncated convolution, includes the sum of absolute discarded coefficients, and uses \(e_p(\|q\|_1+e_q)+\|p\|_1e_q\) for the two input remainders. Given an approximate reciprocal \(b_p\) with \(\rho=\|1-pb_p\|_1<1\), the reciprocal error is at most \(\|b_p\|_1\rho/(1-\rho)\). Newton iteration only proposes that polynomial. The few square roots depending on shape use the cubic binomial polynomial and a geometric remainder.

The program substitutes these series into the original PS metric and multiplies by the archived frame. The contact shape is enclosed by \(0.945850540797048463205\pm5.1\,10^{-21}\), as follows from §8. Derivatives through second order are taken on the smaller physical polydisk of radii \(l_i\). For one derivative order \(m\), the coefficient bound after shrinking a radius from \(R\) to \(qR\) costs at most \(m!/[R(1-q)]^m\). This follows from \(\binom{k}{m}q^{k-m}(1-q)^m\le1\). The two directions commute. Gram inversion, the Christoffels, spin and meridional drifts use these enclosures. The finite basis matrix and its inverse are rational. Transforming the single-slot connection on symmetric tensors uses precomputed exact rational linear maps. [Power-series arithmetic](validated/series.py) · [Shape isolation](enclose_ring_12.py)

For (3) subtract the comparison oscillator potential as a polynomial before enclosure. Range each spatial monomial on a closed box. Even powers use zero as their minimum when the real variable crosses zero. The certificate includes the complex disk \(|S|\le1\). Every positive power of \(S\) is enclosed in the complex unit disk, and its product with a real spatial monomial has radius at most the largest absolute value of that monomial. Midpoint-radius operations with real centers use the triangle inequality for complex disks as well. For \(M\), bound the real symmetric part by the polynomial for \((M+M^T)/2\). The imaginary skew-symmetric part of the Hermitian form has norm at most the sum of the coefficient norms of all positive powers of \(S\) in \(M\), plus its model error, since the constant-in-\(S\) coefficients are real on the physical rectangle. Subtract this bound in (3), and use \(\operatorname{Re}H_i,\operatorname{Re}P,\operatorname{Re}\sigma\) for the scalar form when \(\sigma\) is complex. Evaluating the polynomials with these bounds on \(64^2\) equal spatial boxes gives the row sums and masses in (3). On an independent \(8^2\) subdivision use the full interval metric, inverse and first and second derivatives in (2) to bound \(\|Z_0\|_F\). In this calculation \(R_{ipjq}\) comes directly from second metric derivatives and products of first-kind and second-kind Christoffels. The series arithmetic requires a NumPy long double with at least 64 significand bits. Elementary coefficient sums and products use outward allowances with \(U=2^{-62}\). Each output of a direct convolution has at most the smaller input coefficient count of contributing products. Summing their absolute roundoff estimates over outputs costs that number times the product of the two coefficient norms. The binary64 polynomial evaluation adds \(10^{-11}(1+\sum|c_\alpha|)\) per result to cover fewer than 1000 terms and fewer than 40 real factors in each monomial. All reported strict inequalities have larger margins than the arithmetic guards.

To generate a test \(p\), project (1) with its \(Z_0/N\) term omitted on Hermite polynomials of total degree at most three, using a 12-node Gaussian rule per variable. Set the ground coefficient to one and solve the other 149 projected equations for zero complement forcing. Round the monomial coefficients to multiples of \(2^{-44}\) and the resulting scalar output to a multiple of \(2^{-40}\). The certificate reads the resulting integer arrays and checks their defects. The independent code regenerates the arrays. [Archived dyadic tests](ring_finite_packets.txt)

For its evaluation first omit the cutoff. Acting on a Gaussian replaces \(\partial_{z_i}\) by \(\sqrt{Nw_i}(\partial_{y_i}-y_i)\) on \(p\). Substitute \(S=\pm1\) and \(z_i/l_i=y_i/(l_i\sqrt{Nw_i})\) into all stored coefficient polynomials. Form the entire polynomial part of \((A-Z_0/N)(\varphi p)-\lambda r\) before estimating its norm. For a vector coefficient \(v_{mn}\) its monomial times the Gaussian has full-plane norm \(|v_{mn}|m_m m_n\), \(m_j=\sqrt{(2j-1)!!/2^j}\). The sum bounds its norm on the rectangle. For coefficient remainders multiply their uniform bounds by the corresponding Gaussian-polynomial norm. The term \(Z_0\) costs \(\sup\|Z_0\|_F\,\|p\varphi\|/N\). Each norm estimate involves a positive sum.

On \(|y_i|\ge L_i=(17/20)l_i\sqrt{Nw_i}\), the norm of a monomial of degree \(j\) in that variable has the additional upper factor \(2^{j+1}\exp(-3L_i^2/8)\). Indeed divide the squared Gaussian into \(e^{-3y_i^2/4}e^{-y_i^2/4}\) and integrate after dilation by two. The exponential is bounded above by \((1+3L_i^2/2048)^{-256}\). Use these bounds on \(\big[A,\chi\big]\,(\varphi p)\) and \((1-\chi)\lambda r\); the single cutoff derivatives have suprema at most \(2/[(3/20)l_i]\) and \(10/[(3/20)l_i]^2\). The uncut ground overlap is a rational Gaussian moment, and its omitted tail obeys the same estimate. At the lower endpoint the polynomial, series remainder, order-zero and cutoff contributions to \(\|E\|\) are below \(0.000420,\ 1.91\,10^{-7},\ 0.000480,\ 2.25\,10^{-8}\). Their direct outward sum is used for the table. [Endpoint test implementation](enclose_ring_finite_wall.py)


*[Omitted from this document: finite-wall.md lines 91–143: uniqueness and transversality at N=32768, other harmonics and a coordinate test.]*


*[physical-finite.md, lines 1–2 and 8–121]*

# Removing the interior wall at harmonic 32768


*[Omitted from this document: physical-finite.md lines 3–7: the run's theorem at N=32768 (20-digit seed, uniqueness, nonlinear family). It is not claimed; the linear zero mode at N=32768 is covered by Result B.]*


Consider the balanced Pomeransky–Sen'kov curve of velocity ratio two, the scale $k_{\rm PS}=1/u$, and shapes $t=t_*-\sigma/32768$ with $0.54\le\sigma\le0.57$. In the frozen coordinates of the interior certificate put $s_D=\max(|z_1|/.23,|z_2|/.16)$. For every $\ell\ge32768$, the positive Lorentzian form (A1) on a rank-one or rank-two field supported on $s_D\ge1/2$ is bounded below by $0.34\ell^2\int P|v|_+^2\,d\mu$. The bound includes the physical horizon, the axes and the flat end. [Interior coordinates](finite-wall.md) · [Lorentzian form](adm-form.md)

## A compact interval calculation on the physical exterior

Write $c=(1-u)/u$, $y=-1-cj$, $R=x-y$, $x=\cos\alpha$, $j=\sin^2\beta$, $a=1-x^2$, $s=\sin\alpha$, $v=\sin\beta$, $w=\cos\beta$, $d_0=\min(s,v)$. The spatial metric of the stationary slice and its lapse and angular shift are
\[
 \gamma=R^{-2}\big[A\,d\alpha^2+B\,d\beta^2
   +j F_1\,d\phi^2+2ja F_{12}\,d\phi\,d\psi+aF_2\,d\psi^2\big],
 \qquad L=wL_b,\qquad \omega^C=R^2 W_C=\Omega^C+w^2Y_C .
\]
Here the sign convention is $n=(T+\omega^C m_C)/L$. The regular coefficients are rational in $u,t,x,j$ after extracting parameter-only square roots. The code verifies exact polynomial cancellation at $H(y,x)=0$ and divides out $1-j$ in each $Y_C$. It constructs $L_b^2$ from the exact determinant of the Lorentzian orbit Gram. For the synchronized covector $k=2\,d\phi-d\psi$, $P=R^2 F_p/(aj)$ where $F_p$ is obtained independently from the separated phase polynomial of §1. [Exact polynomial construction](validated/adm_polynomials.py) · [Original PS metric](https://arxiv.org/abs/hep-th/0612005) · [Regular angular Gram coefficients and determinant, (3.4), (5.45)](https://arxiv.org/abs/0911.0802)

At each free point freeze $R,d_0$ and the four scale factors $\rho=(1,1,v,s)$ in the ordered coordinates $(\alpha,\beta,\phi,\psi)$. Pull the initial data back by affine displacements $d_0\,dz_i/\rho_i$ and scale the spacetime metric by $(R/d_0)^2$. Hats denote these scaled quantities at the base point. Thus $\widehat P,\widehat r,\widehat K_0^2,|\widehat{\mathrm{Riem}}|_+$ all equal their physical counterparts times $(d_0/R)^2$. The metric jets involve the ratios of each angular sine to its frozen value and of $R$ to its frozen value. Their scaled derivatives stay bounded right up to the singular coordinate faces. Indeed $d_0/s,d_0/v\le1$ and
\[
 R=1+x+cj\ge s^2/2+c v^2,\qquad
 d_0s/R\le1/\sqrt{2c},\quad d_0v/R,\ d_0^2/R\le1/c .
\]
The extrinsic curvature has only mixed entries. With meridional index $i$ and angular index $A$ in these coordinates,
\[
 \widehat K_{iA}=\tfrac12\widehat f_{AB}\rho_B\,
             \frac{\partial_{z_i}\omega^B}{R_{\rm base}L}.
\]
This follows from the tangential Lie derivative of the spatial metric along $T+\omega^C m_C$. On $j\ge1/2$ use $Y_C$ to cancel $w$ in $\partial_{z_i}\omega^C/L$. On $j<1/2$ use $R^2W_C$ and cancel the end factor. In the scaled metric the angular spatial components of the phase covector are $(2d_0/v,-d_0/s)$. Write $\widehat V=\widehat f^{-1}\widehat k_{\rm ang}$. The rotation block in (A1) is half the meridional-angular matrix with entries
\[
  (\partial_{z_i}\widehat f_{AB})\widehat V^B
                        +2\widehat k(\widehat n)\widehat K_{iA}.
\]
Indeed $k^\sharp=V^Am_A-k(n)n$ and $\partial_i G_{IA}\,n^I=-2K_{iA}$. Its Frobenius norm in an orthonormal spatial frame is $\widehat r$. At the end corner a lower bound for $\widehat P$ is $1/\operatorname{tr}\widehat f-\widehat k(\widehat n)^2$, since at least one frozen radius ratio is one. Elsewhere the separated expression $F_p/\max(a,j)$ supplies an additional lower bound.

For an inexpensive upper bound on spacetime curvature, make a constant Jacobian change to an orthonormal spatial basis at the base point. Write $D_1,D_2,K,K_1$ for the Frobenius norms of the first and second coordinate derivatives of $\widehat\gamma$, the tensor $\widehat K$, and its first coordinate derivative, all in this frozen orthonormal basis. Then the first-kind Christoffel norm is at most $G=3D_1/2$. The spatial projection of spacetime curvature has norm at most $S=2D_2+2G^2+2K^2$ by the coordinate curvature formula and the Gauss equation. The norm with one normal slot in the first position is bounded by $B_m=2(K_1+2G K)$ by Codazzi. In vacuum the two-normal block is the spatial trace $R_{nin j}=\sum_l R_{l i l j}$, of norm at most $2S$ in four spatial dimensions. Counting the positions of the normal gives
\[
              |\widehat{\mathrm{Riem}}|_+\le\sqrt{17 S^2+4 B_m^2}.
\]
In particular this estimate uses no division by the vanishing horizon lapse in the curvature calculation.

For each numerator and denominator form its exact tensor Bernstein coefficients on a rational box in $(u,t,x,j)$ enclosing the shape interval and spatial rectangle. Finite differences in the spatial directions give the first and second derivatives, with the interval lengths and factorial factors restored. Take extrema over the two parameter indices, elevate the spatial degrees with positive Bernstein weights and convert outward to binary64. Subsequent dyadic spatial subdivision uses directed de Casteljau averages. The interval calculation tests
\[
  \widehat P>0,\qquad
  \frac{4\widehat r+(12\widehat K_0^2+2|\widehat{\mathrm{Riem}}|_+)/32768}
       {32768\,\widehat P}<0.66
\]
on every box meeting $s_D>1/2$. Both losses relative to $\ell P$ decrease for larger $\ell$. The 125 accepted exterior leaves give $\widehat P>5.35\,10^{-6}$ and relative loss below $0.64954$. There are seven leaves wholly inside the excluded well, with maximal accepted depth 16. The lower bound extends to the interface by continuity. Also $R^2/d_0^2\ge cR$, so it controls flat-end weighted mass. Independent full Lorentzian metric jets at eleven points, including near each type of singular face and on both sides of $j=1/2$, check the scaled variables. [Bernstein arithmetic](validated/exterior_bernstein.py) · [Exterior certificate](enclose_ring_exterior.py) · [Independent metric check](check_ring_exterior.py) [not included]

Run the exterior certificate with the arguments `--start .5 --tol .66`. The following overlap estimate uses this half-width version of the bound.

## Joining the two forms

Throughout this calculation the inner norm uses the component basis and Lebesgue measure \(dz\) in the finite rectangle. Normalize the constant orbit volume of the exterior ADM pairing so its density in the frozen frame is \(\mu=\sqrt{-\det g_F}\). This is a single constant choice on each exterior. The angular columns of \(F\) are spatial, so its time-coordinate slices coincide with the original ones. Let \(J\) be the positive Hermitian matrix such that \((f,Jf)\,dz=|v|_+^2d\mu\) on the rectangle after restoring all slot factors. In rank two this includes the constant basis change and both occurrences of each off-diagonal tensor component. In rank one it uses the five frame components. At every point of the overlap, for real shapes in the whole stated interval,
\[
 .023 I < J <13 I,\qquad H_i<1.16,\qquad \|C_i\|_F<4.81,\qquad K_0<.41 .
\]
Indeed the reflected inverse metric is \(Q^{ab}=g^{ab}+2n^an^b\), with \(n^a=-g^{a0}/\sqrt{-g^{00}}\). The certificate bounds its extremal eigenvalues by Hermitian row sums and includes the density. For two slots the eigenvalue bounds are squared before including the density and the constant basis change. The latter Gram matrix with flat contraction has all eigenvalues between \(3/50\) and \(63/10\) by exact positive leading principal minors. The shape-series matrix enclosures of the finite-wall calculation give these bounds throughout \(D\). The covector drift uses \(C_i=V^i I+2 H_i(\Gamma^p_{ia})_{ap}+\partial_iH_i I\), and \(K_0\) uses the contraction (A1). A separate calculation diagonalizes the *actual* two mass matrices from the direct metric at sample points. [Overlap enclosure](enclose_ring_exterior_join.py) · [Direct-metric comparison](check_ring_exterior.py) [not included]

Let \(\chi=1,\ \psi=0\) for \(s_D\le1/2\), \(\chi=0,\ \psi=1\) for \(s_D\ge1\), and
\[
                 \chi=2(1-s_D),\qquad \psi=2s_D-1
\]
between them. These Lipschitz cutoffs can be used directly in the weak forms. Their derivatives almost everywhere are supported in the overlap and point along a single meridional coordinate of half-width \(l_i\). For the testing pairing take \(\chi^2\) times the inner pairing plus \(\psi^2/4\) times the ADM pairing. On \(D\) this is the positive matrix
\[
                       M=\chi^2 I+\psi^2 J/4 .
\]
On the support of a first-harmonic tensor augmentation the inner norm must be the actual testing norm. Multiply the plane Gaussian times \(e_0\) in the finite-wall proof by a smooth function between zero and one, equal to one at \(s_D\le .48\) and zero at \(s_D\ge1/2\). A product of two smooth one-dimensional cutoffs has these properties. Call the resulting source \(r_c\), set \(l_c(f)=(r_c,f)_{D}\), and keep \(\eta=.14\). Then \(Mr_c=r_c\), \(\|r_c\|\le1\) and \(\|r_c-r\|_{L^2(\mathbb R^2)}<.00014=\varepsilon\). Indeed the squared norm lost is at most \(\sum_i\operatorname{erfc}(\sqrt{a_i})\) with \(a_i=Nw_i(.48l_i)^2>16\). Each term is bounded by \(3e^{-a_i}/20\) by integrating the Gaussian tail, and the finite rational exponential bound in the code gives the stated norm. Replacing the lift \(\eta rl\) by \(\eta r_c l_c\) costs at most \(2\eta\varepsilon\) in the mass coefficient on the inner test \(\chi f\). The global lift tested on \(f\) equals that on \(\chi f\).

Write \(A=W_s/\ell\) and \(V=\sum_iw_i^2z_i^2\). For the joined form use \(\widetilde A=A+\eta r_c l_c\) for the first tensor harmonic and \(\widetilde A=A\) for each of the other nonzero harmonics. Reserve \(\delta\ell V\) of the inner potential with \(\delta=.018\). Reducing both kinetic and potential coefficients of the comparison oscillator by \(\delta\) costs at most \(\delta(\sum_iw_i+2\min_iw_i)\) in the lifted lower bound. This follows by taking the minimum of the lifted ground, the first spatial excitation and the complementary spin line in (4) of the finite-wall proof. For the unlifted higher harmonics and covectors the loss is only \(\delta\sum_iw_i\). Thus the inner form controls \((c_0+\delta\ell V)|\chi f|^2\) under the integral with
\[
 \begin{array}{ll}
 c_T=.0403-\delta(\sum_iw_i+2\min_iw_i)-2\eta\varepsilon=.03155721104,
       &s=2,\ \ell=N,\\
 c_2=.283-\delta\sum_iw_i>c_T,
       &s=2,\ \ell\ge2N,\\
 c_V=.0209-\delta\sum_iw_i=.01520466572,
       &s=1,\ \ell\ge N .
 \end{array}
\]
The outer form controls \(.34\ell P|\psi f|_+^2\). On the overlap \(\ell P>.373+.78NV\) and \(NV>5.85s_D^2\) by the finite-wall potential bound and the two values \(N(w_i l_i)^2\).

In the constant inner pairing, testing \(W_s f/\ell\) with \(\chi^2 f\) costs, relative to testing \(W_s(\chi f)/\ell\) with \(\chi f\), at most \((.00554+.00184\chi)|f|^2\) on the overlap. The two terms follow from \(H_i|\partial_i\chi|^2/\ell\) and \(\chi\|C_i\|_F|\partial_i\chi|/\ell\) by one weak integration by parts. On the ADM side (A3) gives the corresponding cost \((.00554+.00068\psi)(f,Jf)\) before applying the quarter weight. In fact \(4(1.16)/(N l_{\min}^2)<.00554\), \(2(4.81)/(N l_{\min})<.00184\) and \(8(.41)\sqrt{1.16}/(Nl_{\min})<.00068\). No derivative of a partition at a corner of the rectangle is taken twice in these weak identities. [ADM localization identity](adm-form.md#application-away-from-the-first-null-orbit)

For \(s=s_D\in[1/2,1]\) let \(a\) be an eigenvalue of \(J/4\), so \(.00575<a<3.25\). Take \((c_0,c)=(c_T,.0315)\) for tensors and \((c_V,.015)\) for covectors. The required pointwise estimate in that eigenline is
\[
\begin{aligned}
 &\chi^2(c_0+.018\cdot5.85s^2)-.00554-.00184\chi\\
 &\quad+a\big[.34\psi^2(.373+.78\cdot5.85s^2)-.00554-.00068\psi\big]
            -c(\chi^2+a\psi^2)^2>0 .
\end{aligned}                                                     \tag{F1}
\]
It suffices to test the endpoints of the interval for \(a\) by concavity. On each of sixteen equal subintervals in \(s\) the exact rational Bernstein coefficients of the four quartics are positive, with the least coefficient \(0.00099721104\). On the central half rectangle the same squared-matrix estimate follows from \(M=I\) and \(c_0>c\). Outside \(D\) the testing form retains \(.34\ell P/4\) times the ADM mass. Hence it is strictly positive on a field supported there. This proves injectivity on the entire physical exterior for each augmented first tensor harmonic, each unaugmented higher tensor harmonic and all retained nonzero covector harmonics. Indeed for a homogeneous field testing gives zero while (F1) gives at least \(c\|Mf\|_{L^2(D)}^2\) plus positive outer mass. A sequence of cutoff radii tending to infinity is admissible by (A3) and the weighted energy decay. The horizon flux was evaluated in (A1).

## The physical characteristic and nonlinear metrics

At each real shape in the interval the filled stationary operator is Fredholm of index zero by the fixed-shape elliptic and flat-end argument of §10. The character subspaces inherit this conclusion by restricting the compact-multiplier isomorphism and the compact error. The lift is finite rank. Thus the first tensor harmonic has augmented inverse \(G=\widetilde A^{-1}\). For a source \(E\) supported in \(\overline D\), testing the equation for \(f=GE\) now gives
\[
      c\|Mf\|_{L^2(D)}^2\le\operatorname{Re}(Mf,E)_{D},
      \qquad |l_c G E|\le \|E\|_{L^2(D)}/.0315 .                     \tag{F2}
\]
The squared testing matrix in (F1) is important here because the packet error can meet the transition annulus. On the support of the row \(l_c\), \(M=I\). The shapes are strictly before first null contact, so all the fixed-shape Fredholm and regularity arguments apply. [Fixed-shape Fredholm argument](solution.md#the-two-global-inverses-needed-for-bifurcation)

Define \(d=1-\eta l_c G r_c\). Each endpoint test \(u\) used on the interior rectangle extends by zero to the exterior. Its first two derivatives vanish at the wall, so the extended force \(Au\) has no boundary distribution. Its new defect \(E=Au-\lambda r_c\) has norm at most the old defect plus \(|\lambda|\varepsilon\). Also \(l_cu>.9998\) by the old row estimate and \(\|u\|<1.1\). Applying the augmented inverse gives exactly
\[
                (\lambda+\eta l_cu)d=\lambda+\eta l_cGE .             \tag{F3}
\]
The denominator is positive. With (F2) the negative and positive endpoint numerators have absolute margins respectively greater than \(.00486\) and \(.00798\). The characteristic is real by simultaneous time-angle reversal and conjugation in the positive character, and is continuous in shape by continuity of the fixed-domain operator and its inverse. It has an interior zero. At any zero the same identity for the central test, \(\lambda=\lambda_c+.69342720(\sigma-.555)\), gives
\[
 |\lambda|\le (.14/.0315)\big(.001111+(|\lambda_c|+.015\cdot .69342720)\varepsilon\big).
\]
The exact dyadic \(\lambda_c\) from the archived test gives \(.5456<\sigma<.5600\). At a root the entire kernel is spanned by \(G r_c\). [Exact numerical inequalities](enclose_ring_exterior_join.py) · [Independent reconstruction](check_ring_exterior.py) [not included] · [Packet archive](ring_finite_packets.txt)

The physical kernel tensor is transverse and trace-free. Metric compatibility and Ricci flatness give \(\operatorname{tr}_g W_2 h=-\Box_g\operatorname{tr}_g h\). Write the scalar trace as \(e^{iN\theta}f_0(z)\). Testing its homogeneous equation with its conjugate gives
\[
        \int \big(H^{ij}\partial_i\bar f_0\,\partial_j f_0
                     +N^2P|f_0|^2\big)d\mu=0 .
\]
The regular horizon, axes and end supply the same vanishing boundary flux as before. The meridional inverse is positive and \(P>0\) throughout the free exterior before contact, so \(f_0=0\). The commutator \(\beta_g W_2=W_1\beta_g\) and the covector kernel exclusion then give \(\nabla^a h_{ab}=0\). In particular \(2\operatorname{Ric}'h=0\) for this radial and angular boundary condition. [Wave and Bianchi conventions](solution.md#full-tensor-and-covector-equations)

*[Omitted from this document: physical-finite.md lines 122–274: the passage to nonlinear metrics, the analytic curves at the seed, and the 20-digit seed enclosure at N=32768 (F4)–(F10).]*


*[adm-form.md, lines 1–74]*

# A physical-space bound on the stationary wave operator

The following real Lorentzian form estimate gives the outer mass bound in the existence proof and a frequency exclusion test on any precontact seed. The time-slice normal can have unbounded acceleration at the bifurcation surface. Its contribution has a positive sign. [Existence proof](existence.md) · [Seed and horizon charts](https://arxiv.org/abs/0911.0802)

Use a regular nonextremal balanced Pomeransky–Sen'kov seed and its spacelike stationary section. Denote the lapse by $L$, the induced metric by $\gamma$, and the future unit normal by $n$. Take the synchronized covector $k=q\,d\phi-p\,d\psi$ and $P=g^{-1}(k,k)$. The meridional and orbit directions are block orthogonal. On a free patch choose an orbit-invariant orthonormal Lorentz frame consisting of $n$, two angular unit vectors $e_A$, and two meridional unit vectors $e_i$. Write
$$
   K_{iA}=g(\nabla_{e_i}n,e_A),\qquad K_0^2=\sum_{i,A}K_{iA}^2 .
$$
The other blocks of the second fundamental form vanish. Its full squared norm is $2K_0^2$. These facts follow from the angular shift, its independence of the orbit coordinates and the block orthogonality of the spatial section.

Equip covariant tensors with the positive Hermitian norm $|\cdot|_+$ determined by $g^{-1}+2n\otimes n$ on covectors. Write $C_X$ for the connection on constant components in the indicated frame, and $C_X^{\rm rot}$ for its spatial rotation part. When $X$ is tangent to a stationary-angular orbit, $C_X^{\rm rot}$ interchanges the meridional and spatial angular subspaces. The orbit–orbit Christoffel terms are meridional and the mixed orbit–meridional terms are tangent to the orbit. Define
$$
  r^2=\sum_{i,A}|g(\nabla_{k^\sharp}e_A,e_i)|^2 .
$$
This expression is independent of the choice of invariant orthonormal frames in the two spatial blocks. In the stationary coordinates, denote by $f$ the spatial angular Gram matrix, by $H^{ij}$ the meridional inverse metric, and by $G$ the Lorentzian orbit Gram matrix. Put $b_{iA}(v)=\partial_iG_{IA}\,v^I$. Then
$$
  r^2=\tfrac14 H^{ij} f^{AB} b_{iA}(k^\sharp)b_{jB}(k^\sharp),\qquad
  K_0^2=\tfrac14 H^{ij} f^{AB} b_{iA}(n)b_{jB}(n).
$$
The factors follow by lowering the meridional index of the orbit–orbit Christoffel symbol. The unit normal and both angular frame vectors commute since they have only orbit components, independent of the orbit coordinates.

**Form bound.** Let $v$ be a stationary covector ($s=1$) or symmetric covariant tensor ($s=2$) of character $e^{i\ell\theta}$, $d\theta=k$, $\ell>0$. Use the wave operators $W_s$ in (21) of the main proof. Integrals use the positive spacetime volume per unit stationary time, $d\mu=L\,d\mu_\gamma$. For a smooth field of compact spatial support, smooth in the regular filled horizon data,
$$
 \operatorname{Re}\int (v,W_s v)_+\,d\mu
 \ \ge\int \big[\ell^2P-2s\ell r-3s^2 K_0^2
             -2\mathbf1_{s=2}|\mathrm{Riem}|_+\big]|v|_+^2\,d\mu .
 \tag{A1}
$$
Here $|\mathrm{Riem}|_+$ uses all four covariant slots. For a field meeting an axis we take $\ell>s$, so it vanishes there and the displayed angular terms are locally integrable. On the open free set the bound holds in every character for tests with support in that set. For $s=2$ the resulting lower potential of $W_2/\ell$ is $\ell P-4r-(12K_0^2+2|\mathrm{Riem}|_+)/\ell$.

## Proof

Let $J$ be the reflection of the normal on every covariant slot in the frame $(n,e_A,e_i)$. If $[\cdot,\cdot]_g$ is Lorentzian Hermitian contraction, then $(u,v)_+=[Ju,v]_g$. Split the induced connection as $\nabla=D+B$, where $D$ is the spatial rotation connection and $B$ is the symmetric boost endomorphism. Thus $D$ is compatible with $(\cdot,\cdot)_+$, $DJ=0$, and $BJ=-JB$. On one covariant slot, with $a_X=\nabla_Xn$, the boost is $B_X=n^\flat\otimes a_X-a_X^\flat\otimes n$ as a map on covectors. Its norm is $|a_X|_+$. The sum over $s$ slots has norm at most $s|a_X|_+$.

Use Lorentzian integration by parts with test $Ju$. For the rough wave the integrand in the form on $u,v$ becomes
$$
       g^{ab}\big((D_a-B_a)u,(D_b+B_b)v\big)_+ .
$$
On the diagonal the cross terms cancel in the real part, by symmetry of $g^{ab}$. With signs $\epsilon_n=-1$, $\epsilon_A=\epsilon_i=1$, this gives exactly $\sum_a\epsilon_a(|D_av|_+^2-|B_av|_+^2)$. For the curvature action its real contraction is bounded in absolute value by $2|\mathrm{Riem}|_+|v|_+^2$, by Cauchy–Schwarz in the positive frame. Raising a slot with the Lorentz metric there changes component signs and preserves the positive norm.

The two meridional squares $|D_iv|_+^2$ and the square $|B_nv|_+^2$ are nonnegative. The sum of the losses $\sum_{b\ {\rm spatial}} |B_bv|_+^2$ is at most $2s^2K_0^2|v|_+^2$. For $a=n,A$ stationarity and the character give
$$
  D_av=i\ell k(e_a)v+C_a^{\rm rot}v .
$$
The leading squares with their Lorentz signs sum to $\ell^2P|v|_+^2$. Their combined cross term is $2\ell\operatorname{Re}(iv,C_{k^\sharp}^{\rm rot}v)_+$. On one slot a spatial rotation exchanging two orthogonal blocks is skew with off-diagonal block $M$. Its operator norm is the largest singular value of $M$, bounded above by its Frobenius norm. Consequently the cross term is bounded below by $-2s\ell r |v|_+^2$. The only negative remaining squared rotation is $-|C_n^{\rm rot}v|_+^2$. Its off-diagonal entries are $g(\nabla_n e_A,e_i)=g(\nabla_{e_A}n,e_i)=K_{iA}$, proving the last $s^2 K_0^2$ loss in (A1).

For the boundary integration, first use a finite stationary-time slab with the axes and horizon excised. The two time faces cancel by symmetry after pairing a character with its conjugate. On time zero the spatial section extends smoothly to the bifurcation surface and $n$ is its smooth unit normal there. Smooth disk data have bounded values and spatial covariant derivatives in this slice frame. This can also be seen in a smooth Cartesian disk chart at circle angle zero, where the continued unit time direction approaches the orthogonal normal direction. The lapse is $O(\rho)$ at proper distance $\rho$ from the horizon. The integrated boundary term consisting of $v$ times a spatial normal derivative therefore tends to zero. At an open axis the shrinking angular volume is $O(\rho_{\rm ax})$, with the same boundedness in regular frames. The two factors multiply at a joint axis–horizon corner. One may discard the nonnegative acceleration square before taking the excision limit. For smooth data the leading invariant value at the bolt is killed by the normal-plane boost, so its action divided by $\rho$ is bounded along the slice. The identity in a Rindler normal plane gives $+b^2/\rho^2$ for a component of boost weight $b$. [Exact normal-plane and full-metric checks](check_ring_adm.py) [not included]

## Application away from the first null orbit

On the complement of a fixed neighborhood of the contact, the ratios
$$
       \frac rP,\qquad \frac{K_0^2}P,\qquad
       \frac{|\mathrm{Riem}|_+}P                                      \tag{A2}
$$
are bounded uniformly for all sufficiently close precontact seeds, including the contact seed on this complement. Here the neighborhood includes the whole orbit over the chosen meridional neighborhood. Write $m_A=\partial_{\phi_A}$ for the two axial fields, $\omega^A$ for the shift with $n=L^{-1}(T+\omega^A m_A)$, and $V^A=f^{AB}k_B$. Then $k^\sharp=V^A m_A-k(n)n$. The angular-to-meridional rotation block of the first term is bounded by a dimension constant times $\sum_A |V^A||\nabla^\gamma m_A|_\gamma$. This follows by taking the meridional projection of $\nabla_{e_B}(V^A m_A)$ with the coefficients frozen at the evaluation point and by commutation along the orbits. The $n$ term costs at most $|k(n)|K_0$.

On compact free patches away from the contact and the horizon the positive $P$ has a strictly positive lower bound. At the horizon $\omega^A-\Omega^A=O(\rho^2)$, $L/\rho>c>0$, so synchronization gives $k(n)=O(\rho)$. The angular coefficients of the shift have this expansion also at an axial endpoint by smoothness in the squared polar radii. The stationary section, its extrinsic curvature and the spacetime curvature in its normal frame are smooth down to the bifurcation section. Near an axis let $d_A$ denote the shrinking plane radius of a collapsing angle and take $d_A=1$ for a noncollapsing angle on a compact patch. The angular Gram matrix in the ring basis is uniformly comparable to $\operatorname{diag}(d_A^2)$. The inverse has operator norm bounded by $C\sum d_A^{-2}$. The shift coefficients and $k(n)$ stay bounded. Each collapsing angle in the ring atlas has a nonzero $k_A$. Hence $P=f^{AB}k_Ak_B-k(n)^2\ge c\sum d_A^{-2}$ sufficiently close to a collapsing axis. The regular spatial Killing fields have bounded covariant derivatives. These estimates prove (A2) at compact rods and their intersections. All local constants can be taken uniform on a short closed nonextremal shape interval. [Regular PS charts and axial factors](https://arxiv.org/abs/0911.0802)

On the flat end let $d_1,d_2$ be the Cartesian rotation-plane radii and $R^2=d_1^2+d_2^2$. The Gram comparison holds uniformly up to the axes by the uniform Cartesian asymptotic metric. The shift vector has Cartesian norm $O(R^{-3})$ for the exact PS seeds, so $|k(n)|\le C R^{-3}(\sum d_A^{-2})^{1/2}$. Thus $P\ge c\sum d_A^{-2}\ge c'/R^2$. Spatial derivatives of the two rotations are bounded, $K_0=O(R^{-4})$, and $|\mathrm{Riem}|_+=O(R^{-4})$. Also $|k(n)|/P\le C R^{-3}/\sqrt{\sum d_A^{-2}}=O(R^{-2})$. This proves the end bounds, including arbitrarily unequal plane radii. [PS end expansion](https://arxiv.org/abs/hep-th/0612005)

For large $\ell$ the right side of (A1) thus controls $(\ell^2/2)\int P|v|_+^2d\mu$ on this outer region. The latter controls the weighted mass used in the existence proof since $P\gtrsim (1+R^2)^{-1}$. The positive fiber norm and density in (A1) are uniformly equivalent to the smooth auxiliary norms of that proof near the bifurcation section. For example use a smooth orthonormal frame on the spatial half-section and append $n$. At circle angle zero its continued unit time direction is a smooth bounded multiple of the unit Cartesian time-normal to the slice, plus a bounded spatial addition. The inverse change is bounded as well. Rotational invariance gives the comparison at all other angles. On the flat end the norm tends to the Euclidean rest-frame tensor norm.

For the combination with an inner estimate, an invariant meridional cutoff $\chi$ of compact transition support obeys the exact real-part identity
$$
 \begin{aligned}
 &\operatorname{Re}\int\big[(\chi v,W_s(\chi v))_+
                  -(\chi^2v,W_s v)_+\big]d\mu\\
 &\qquad=\int \left[|d\chi|_\gamma^2 |v|_+^2
       -2\chi\operatorname{Re}(v,B_{(d\chi)^\sharp}v)_+\right]d\mu .
 \end{aligned}                                                         \tag{A3}
$$
Expand the two-slot form above. The curvature multiplications cancel. This costs at most a constant times unweighted compact mass, hence $O(1/\ell)$ times that mass in the form of $W_s/\ell$. The constant inner-pairing cutoff has the corresponding ordinary integration-by-parts estimate. This supplies the outer mass estimate and cutoff bound in the short existence proof using physical tensors. At each fixed precontact seed Fredholm index zero still follows from ellipticity on the regular filling and flat end. The lifted mass lower bound gives injectivity there and bounds its inverse on the compact sources needed in the scalar characteristic. [Inner oscillator and nonlinear argument](existence.md)


*[Omitted from this document: adm-form.md lines 75–91: a frequency exclusion threshold (A4), not used here.]*


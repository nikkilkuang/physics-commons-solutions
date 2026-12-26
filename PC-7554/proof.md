# PC-7554: Negative Hollands–Wald canonical energy for every equal-angular-velocity five-dimensional Evslin–Krishnan black di-ring, at fixed individual horizon spins and areas

# Part I. Statements, proof map, hypotheses, limits, related work, checks

**Claim type: partial result.** It concerns part (i) of PC-7554 (does dynamical stability force the Myers–Perry family?) for one explicit two-parameter family (modulo scale) of five-dimensional black holes with disconnected horizons. It says nothing about part (ii), the bound α_D.

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. No human has read them.

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's write-up verbatim (see its header). The notation is the run's.

## I.0 What is claimed and what is not claimed

> **Claimed.**
>
> - **A.** Every regular, nondegenerate five-dimensional vacuum Evslin–Krishnan black di-ring (Iguchi–Mishima di-ring II) whose two concentric horizons have equal angular velocities has smooth biaxisymmetric linearized vacuum perturbations that keep each horizon's angular momentum and area fixed to first order and have strictly negative canonical energy.
> - **B.** The negative space is at least two-dimensional when (l+k)/g ≥ s_* = 3.1800490984…, the positive root of 3s³ − 6s² − 10s − 4. More precisely this holds above a transition curve s_c(f) < s_* (§I.2).
> - **C.** So every such di-ring fails the Hollands–Wald (HW) stability criterion.
>
> **Status.** The sign of the energy comes from Arb interval certificates over the whole two-parameter shape space. The passage from weak to smooth trial data is argued (sketch). So is the canonical-energy identity for a horizon with two components and possibly different surface gravities. The HW hypotheses that this family meets, and those it does not, are listed in §I.4.
>
> **Not claimed.** The run's theorem (Part II, II.1) says that every such di-ring "has a growing linear gravitational mode" and, for l+k ≥ s_*g, "at least two linearly independent growing modes". Other paragraphs of Part II, and the run's summaries, say that these di-rings are "linearly unstable". **None of this is claimed: no growing mode, no exponential growth and no linear instability.** The run's statement that both conclusions persist when the two angular velocities vary independently is not claimed either. The full list is in §I.6.

## I.1 Setting

Take the balanced, asymptotically flat five-dimensional vacuum di-rings of Evslin–Krishnan [EK], in the di-ring II representation of Iguchi–Mishima [IM, Appendix B]. In Weyl order the rods are φ, H_L, φ, H_R, φ, ψ, where an axis rod is labelled by the angle whose circle shrinks there. The outer horizon H_L has Weyl length l, the inner horizon H_R length k, and the two finite φ-axes have lengths g (between the horizons) and d. Both horizons are S¹×S², nondegenerate, and rotate in the ψ-plane only. The rods are strictly ordered (l, g, k, d > 0).

The family considered has **equal angular velocities**, Ω_L = Ω_R. Then both horizon components are Killing horizons of the same Killing field ∂_t + Ω∂_ψ. As in the run's charts (Part II, II.1, "In the common positive orientation"), the two soliton strengths have the same sign. That the branch with opposite signs has no balanced member with Ω_L = Ω_R is not proved here; an independent numerical search in the audit found none. The temperatures T_L, T_R are arbitrary. Write s = (l+k)/g and f = l/(l+k), and c₀ = π/(2G₅). The two balance (no-conical-singularity) conditions and Ω_L = Ω_R leave, modulo scale, the two shape parameters (s, f) ∈ (0,∞) × (0,1): an exact positive-root quadratic gives d at every shape (Part II, II.1, "An auxiliary-pole chart"). Each constant-time surface of the exterior is a Cauchy surface (Part II, II.4; argued, C8).

**Trial data.** The run starts from the six-parameter *unbalanced* stationary seeds, whose charges, entropies and conical excesses U_L, U_R on the two finite axes are explicit [IM, Appendix B]. It multiplies their two-dimensional orbit metric by e^{2w}, with w harmonic, w = U_L and U_R on the finite axes, w = 0 on the outer axes and Neumann data on the horizons. This removes the cones and gives weak (H¹) solutions of the vacuum constraints on the balanced slice. Their mass and areas are explicit (Part II, II.1 and II.2 (6)–(7)).

## I.2 The claimed results

All statements are at a fixed regular equal-Ω di-ring, for every shape (s, f), every scale and either orientation.

**Result A (negative canonical energy).** There is a nonzero smooth, U(1)²-invariant, t–ψ-reflection-even solution of the linearized vacuum constraints on the exterior slice, with:
- δJ_L = δJ_R = 0 and δA_L = δA_R = 0 (individual horizon angular momenta and bifurcation-cut areas), hence δJ = 0 and, by the first law, δM = 0; δP = 0 by symmetry;
- HW's gauge conditions on both cuts, and O(R⁻³) falloff;
- canonical energy E = δ²M − Ω Σ_i δ²J_i − Σ_i κ_i δ²A_i/(8πG₅) < 0, summed over the two horizon components.

*Status:* the sign at the weak level is proved, with one computer-assisted step (C1–C5 in §I.3). The step to smooth data (C6) and the identification of the smooth Hessian with the two-component canonical energy (C7) are argued.

**Result B (dimension of the negative space).**
- For every 0 < f < 1 there is a unique s_c(f) at which the fixed-spin quadratic form 𝓑 (§I.3) has a null direction. Its negative index is 3 for s < s_c(f) and 4 for s > s_c(f). The function s_c is analytic, tends to s_* at both ends f → 0, 1, and lies below s_* for 0 < f < 1. Its unique minimum satisfies 2.57236479282975110852 < min s_c < 2.57236479282975110854, at 0.54009674874421899765 < f_min < 0.54009674874421899767.
- Hence for s > s_c(f), and so for every s ≥ s_* at every f, the negative space of Result A is at least two-dimensional.
- Here 3.180049098411043 < s_* < 3.180049098411044. s_* is the least *uniform* threshold for index 4 of 𝓑: just below s_*, index 4 fails for horizon fractions near 0 and near 1.

*Status:* computer-assisted (Arb), with the same analytic steps C6–C7 as Result A. These index statements concern 𝓑, a quadratic form on a finite-dimensional trial space. They give no upper bound on the negative space of the canonical energy.

**Corollary C.** In HW's formulation the criterion reads: "Evaluate the canonical energy E of initial data for perturbations that (i) satisfy the constraints, (ii) have vanishing linearized ADM mass, momentum, and angular momentum at spatial infinity, and (iii) satisfy our gauge conditions at the horizon. If E ≥ 0 for all such perturbations, then the black hole/brane is stable; if not, then it is unstable" [HW, §1]. The data of Result A meet (i)–(iii), with the two-component form of the energy. So every regular equal-Ω EK di-ring fails the criterion. What this does and does not imply in D = 5 is in §I.4.

## I.3 Proof map

| # | Step | Where in Part II | Arithmetic | Status |
|---|---|---|---|---|
| C1 | Charges, entropies and conical excesses of the unbalanced seeds, and their off-balance first law d(M₀/c₀) = l dlog s_L + k dlog s_R + Σ ω_i dj_i − g dU_L − d dU_R | II.2 (3)–(5) and the paragraph after (3) on the Komar sign; II.1 "An index test" | exact symbolic (`verify_thermal_diring_algebra.py`) | from [IM, App. B], with one sign corrected (below); confirmed independently by the review |
| C2 | Trial data e^{2w} × (orbit metric), w harmonic; mass M* and entropies S_i* of the weak data | II.1 "An index test", 3rd paragraph; II.2 "Vacuum trial data" (6)–(7); II.3 §61.1 | analytic | proved (short); re-derived by the review |
| C3 | 𝓗/c₀ = 𝓑 + Σ_i (2 l̇_i b_i − l_i b_i² − l_i Var_i ẇ), with 𝓑 = ġU̇_L + ḋU̇_R − l̇ (log s_L)˙ − k̇ (log s_R)˙ on the fixed-spin tangent space; so 𝓗 ≤ 𝓑 on the kernel b_L = b_R = 0 of the two area variations | II.1 "An index test"; II.2 (7)–(8) | analytic | proved; re-derived by the review |
| C4 | Index of 𝓑: at least 3 for all s > 0, 0 < f < 1, and exactly 3 or 4 on either side of s_c(f) | II.1 "Directed checks", "Sharp uniform separation", "The complete fixed-spin mechanical index" | Arb ball arithmetic (python-flint 0.9.0) with first-order mean-value enclosures, midpoint-preconditioned solves and, for the sharp threshold and the phase diagram, bidisk Taylor models; exact face identities (`verify_diring_symmetric_charges.py`) | computer-assisted, rigorous; rerun by the review and here, byte-identical tables; chart formulas cross-checked by the review's own code |
| C5 | n negative directions of 𝓑 at fixed spins leave at least n − 2 with 𝓗 < 0 at δJ_i = δA_i = 0, and then δM = 0 | II.1 "An index test", 4th paragraph | linear algebra | proved |
| C6 | Weak → smooth: smoothing, scalar-constraint projection 6(−Δ+\|K\|²)φ = defect, continuity of the multiplier Hessian, horizon gauges on both cuts, removal of small area errors, O(R⁻³) falloff after δM = 0 | II.1 "An index test", 5th paragraph; II.2 "From the Hessian to smooth vacuum perturbations", first three paragraphs; II.3 §61.2 | analytic | **argued (sketch)** |
| C7 | The smooth Hessian is the canonical energy, for a bifurcation surface B_L ⊔ B_R with κ_L ≠ κ_R: E = δ²M − Ω Σ δ²J_i − Σ κ_i δ²A_i/(8πG₅) | II.3 §45.2 (first law (136) and its last two paragraphs), §61.2 ("For precision about the value of the energy") | analytic | **argued**: an extension of HW's identity, not in HW |
| C8 | Each constant-t surface is Cauchy in the exterior (g^{tt} < 0 off the horizons) | II.4 | symbolic and interval checks (`verify_diring_causality.py`) | argued; not re-checked by the review |

**How C4 works.** For s ≤ 4 the run eliminates the two rotation coordinates at fixed spins. It restricts to the 3-plane ḋ = −f ġ and shows that the three leading minors of the weighted, symmetric force matrix are positive. It uses a g = 1 chart for 9/16 ≤ s ≤ 4 and a thin chart in u = √s ≤ 3/4. The certificate has 29,189 accepted boxes, 1,156 of them testing an inward derivative at a disappearing horizon. For s ≥ 4 all four leading minors are positive on a compactified chart of both size orderings: 8,660 accepted boxes, 304 boxes excluded as lying outside s ≥ 4, and 222 face boxes. Together the two certificates give at least three negative directions at every shape. A separate direct test on extreme horizon fractions has 23,630 boxes. The sharp strip s_* ≤ s ≤ s_* + 7/8 has 1,062 rectangles, the phase diagram 11,426 boxes, and the minimum of s_c 28 boxes. A box is accepted only if every enclosure is finite and certainly positive; otherwise it is subdivided. Face boxes, where a horizon disappears, use an exact analytic zero of the last determinant on the face together with a strict inward derivative. At the two corners (s_*, 0), the zero curve of D/e leaves the face with slopes of magnitude 4.15369799597034 and 5.37005437749015.

**A sign in the source.** In [IM] Appendix B ("Physical variables of di-ring II"), the printed signed Komar angular momentum of the inner ring, J_{K,R}, has the opposite sign to J_ADM − J_{K,L} from the same appendix. With the printed sign, J_ADM ≠ J_{K,L} + J_{K,R}, and the first law fails. The run noticed this and works with the ADM and outer Komar expressions and the Komar addition law (Part II, II.2, the paragraph after (3)). The review recoded [IM] Appendix B with its own code. Its `verify/review/firstlaw2.py` finds the following in 12 cases (4 random unbalanced seeds × 3 orientations):
- as printed, |J_ADM − J_L − J_R| ≥ 12.3 and the first law fails at order one;
- with the sign reversed, |J_ADM − J_L − J_R| ≤ 8.55·10⁻⁵⁰, the coefficients of g dU_L and d dU_R are exactly 1, and the first-law residual is ≤ 2.37·10⁻³⁰.

This confirmation is the review's.

**Parts of §§44–45 used.** These sections of the run's supplement are written for black Saturns. The di-ring argument uses only: the individual Komar charges and their conservation (§44.1); the horizon structure and the minimal cuts (§44.2, §45.1); the two-cut first law (136); and the two-cut canonical-energy identity (§45.2, last two paragraphs). No black-Saturn statement is claimed.

**Points for expert checking.** The narrow points are:
- C7, the two-component canonical energy with κ_L ≠ κ_R and the per-component gauge δε = 0;
- C6, the smoothing near the axis–axis corner, where w has a step, and the removal of small area errors by constraint directions;
- the HW hypotheses that do not hold in D = 5 (§I.4).

## I.4 The Hollands–Wald hypotheses

HW [HW] work with vacuum, stationary, asymptotically flat black holes in D ≥ 4, and with perturbations that are axisymmetric in the planes of nonzero angular velocity. The equal-Ω EK di-rings and the biaxisymmetric data above meet these conditions. The points that need comment are the following.

- **Two horizon components and two surface gravities.** HW assume a bifurcate Killing horizon with one surface gravity κ. Their energy is E = δ²M − Σ_A Ω_A δ²J_A − (κ/8π) δ²A [HW, §2.3]. Here the horizon Killing field is common to both components because Ω_L = Ω_R. But the bifurcation surface is B_L ⊔ B_R, and κ_L ≠ κ_R unless T_L = T_R. Result A uses Σ_i κ_i δ²A_i/(8πG₅) instead of κ δ²A/(8π). HW's derivation is local at B, so this extension is plausible, but it is the run's (C7). HW do not state it. Even on the equal-temperature curve, where κ_L = κ_R, the bifurcation surface has two components.
- **Charge conditions.** HW require δM = δP = δJ_A = 0. Result A fixes more: each horizon's angular momentum and area. Axisymmetric vacuum evolution conserves each horizon's Komar angular momentum, because the Komar integral of an axial Killing field depends only on the homology class (Part II, §44.1). So the individual constraints are natural, and they imply HW's.
- **Gauge at the horizon.** HW require δϑ = 0 and δε = 0 on B [HW, §2.1]. Here δϑ = 0 follows from the t–ψ reflection. δε = 0 needs δA_i = 0 on each component, which holds, followed by a tangential gauge on each cut (argued, C6–C7).
- **Smoothness.** HW's class consists of smooth perturbations. The trial data are H¹, with a step of w at the axis–axis corner. The density argument C6 is a sketch.
- **Odd dimension.** HW's step from negative energy to instability uses the positivity of the canonical-energy flux through null infinity. In a footnote they write: "In order to make use of the machinery of null infinity, we must restrict consideration to even dimensional spacetimes, since I does not exist in odd dimensions. We do not believe that this is an essential restriction" [HW, §1]. Here D = 5.
- **Status of HW's instability conclusion.** Even in even D, HW write that "our argument for instability in case (b) has a status closer to that of a plausibility argument than a complete and rigorous proof" [HW, §1]. Case (b) is the case E < 0.
- **Exponential growth.** Prabhu–Wald [PW] prove that a perturbation of the form £_t δg with negative canonical energy grows exponentially. They also use HW's single-κ setting. The data of Result A are even under the t–ψ reflection and are not shown to be of the form £_t δg. Part II mentions in passing a growth argument from the run's supplement; that argument is not included and not claimed.

So Corollary C means exactly this: an admissible perturbation in HW's sense, with the two-component energy, has E < 0. In HW's terminology the di-ring is then "unstable" in the sense of their criterion. Neither HW nor this submission gives a proof of dynamical instability in D = 5.

## I.5 Limits

1. **Thin limit, s → 0** (both horizon rods short compared with the gap g). The negative sign of 𝓑 on the 3-plane holds at every s > 0, but its margin tends to zero. In the thin chart u = √s the certificate uses row weights ρ²(1−f), ρ²f, 1 and divides by w³f(1−f), where ρ = u/w and w = g/d. The weighted form −𝓑/[w³f(1−f)] has positive leading minors with finite limits at u = 0: 5/3, 25/9 and 35/9 for the three force minors (Part II, II.1). So the certificate proves a strict sign at each s > 0 but gives no bound on |E| that is uniform as s → 0; the review reports the same vanishing margin from a numerical scan. The run's original-spacing program `check_diring_shape_theorem.py` gives the minors 1.666644, 2.777741 and 3.888482 at s = 10⁻⁸, f = 10⁻¹⁴, within 2·10⁻⁴ of these limits. The review's code reproduces the run's thin-chart minors at 4 shapes (§I.8).
2. **Faces.** At f → 0 or 1 one horizon disappears. The faces are not di-rings and are not claimed. The certificate treats boxes on them by exact face identities and inward-derivative tests.
3. **Fat limit, s → ∞.** It is covered by the compactified chart of the s ≥ 4 certificate.
4. **Inputs.** C4 depends on the [IM] charge formulas (with the sign fix above), on the symbolic face identities, and on the hand-coded derivative columns of the certificate programs. The derivative columns are checked against independent differentiation at sample shapes (16 by the run at 145 digits, 9 by the review), not symbolically. The review describes C4 as rigorous, conditional on these inputs.
5. **Analytic glue.** C6–C8 are argued and not computer-checked. C6 is labelled a sketch.
6. **Equal Ω only.** For Ω_L ≠ Ω_R there is no common horizon Killing field, and HW's framework does not apply literally.
7. **Independence.** Where the run says "independent", it means a second implementation by the same agent. The review's re-checks were written by a different agent (§I.8), but it is also an AI.

## I.6 What is not claimed

The run's write-up contains the following, which is not part of this submission and is not claimed. Part II omits all of them except where noted.
- growing linear modes and their multiplicity (the run's theorem in II.1, its §112, and every consequence about modes);
- exponential growth of perturbations and linear instability (the Prabhu–Wald-type arguments of the run's §30.1 and §§46.1–46.2, and the growth paragraphs of its thermal and Saturn sections);
- the persistence of the conclusions when the two angular velocities differ (a sentence of the theorem in II.1);
- exact nonlinear vacuum initial data with the same four charges and lower mass (mentioned in II.2 and II.3 §61.2);
- "Removing the explicit metric assumption": the classification of regular exteriors with these rods as EK di-rings;
- the opposite-speed and counterrotating di-ring sections, including the "finite necessary ADM spin interval";
- the eight-dimensional Myers–Perry results and the other-dimension results;
- the replay of the run's 314 data tables;
- the run's supplement `detailed_proofs.md`, except §44, §§45.1–45.2 and §§61.1–61.2;
- all black-Saturn statements of §§44–45.

## I.7 Prior and related work

Searches for this submission on 2026-12-26 were the Physics Commons issues for PC-7554, and two arXiv API queries, for di-rings and for canonical energy or local Penrose inequalities with black rings or five dimensions, over submissions from 2026-12-05 to 2026-12-26. The review searched INSPIRE for every record with "di-ring" in the title and for all 88 papers citing [FMR] or [SW].

| Work | What it does | Relation to this submission |
|---|---|---|
| Hollands–Wald [HW] | Stability of stationary axisymmetric black holes and branes is equivalent to positivity of canonical energy on a space of perturbations with fixed charges; equivalence to a local Penrose inequality. | The criterion used here. Its hypotheses: §I.4. |
| Prabhu–Wald [PW] | Negative canonical energy of a perturbation £_t δg implies exponential growth. | Not used; growth is not claimed (§I.4). |
| Figueras–Murata–Reall [FMR] | Initial data from conformal rescaling of the unperturbed data that violate a local Penrose inequality. Abstract: "We show that 'fat' black rings are unstable. We find no evidence of any rotationally symmetric instability of 'thin' black rings." | The method here is of this type. It is applied to a family with two horizons, at fixed individual charges, with a computer-assisted sign over the whole family, thin configurations included. |
| Schiffrin–Wald [SW] | Turning-point instabilities; "dynamic instability of black rings in 5 spacetime dimensions in the region where c_J > 0". | Single rings only. |
| Elvang–Emparan–Virmani [EEV] | Fat black rings are radially unstable, thin ones radially stable; most thin rings likely Gregory–Laflamme unstable. | Single rings. The review describes the run's trial data as FMR/HW's method applied to EEV-type unbalanced seeds. |
| Santos–Way [SaW] | A non-axisymmetric unstable mode of singly spinning black rings, from the fat branch into the thin one. | Single rings, mode-level, numerical. No di-ring results. |
| Armas–Parisini [AP] | Very thin black rings are Gregory–Laflamme unstable (blackfold approach). | Single rings. |
| Iguchi–Mishima [IM], §IV "Thermodynamic stability (instability)" | Di-rings in thermal equilibrium (equal T and Ω): numerical Hessian of the area at fixed reduced total spin j², with both balance conditions. One eigenvalue is positive, so no local maximum of the entropy (not metastable). | Stationary and thermodynamic, at fixed *total* spin, on the equal-temperature curve only, and numerical. Here: a dynamical criterion at fixed *individual* spins and areas, on the whole equal-Ω family, with a computer-assisted sign. [IM] Appendix B supplies the charges (with the sign fix of §I.3). |
| Evslin–Krishnan [EK]; Iguchi–Mishima [IM07] | Construction of the concentric di-rings; equilibrium di-rings and infinite non-uniqueness. | The family studied. |
| Emparan–Figueras [EF] | Multi-ring configurations with equal temperatures and angular velocities, and the phase diagram. | Background only. |
| Problem sources: [BHIO], Bantilan et al. [BFKP], Santos [Sa26] | Proceedings posing the problem; end points of non-axisymmetric Myers–Perry instabilities (D = 5, 6, 7); separation of perturbations of singly spinning Myers–Perry black holes with instability onsets in d = 6, 7. | All on Myers–Perry black holes. No di-ring results. |
| Physics Commons #5518 (PC-3466, accepted) | Durkee–Reall instability for asymptotically flat extremal vacuum black holes in all D ≥ 4. | Extremal; these di-rings are nonextremal. No conflict. |

No Physics Commons issue for PC-7554 exists. The two arXiv queries returned three records, none about di-ring stability, and none about canonical energy of black rings. Neither the review's INSPIRE search nor these queries found a stability analysis of di-rings other than [IM, §IV].

**New here, if correct:**
- to our knowledge (searches above), the first statement that a whole family of asymptotically flat vacuum black holes with a disconnected horizon fails the HW stability criterion (with the two-component energy of §I.4);
- a computer-assisted sign over the complete two-parameter shape space, thin configurations included, at fixed individual horizon spins and areas;
- the exact fixed-spin index of the trial form, with the sharp uniform threshold s_* and the transition curve s_c(f);
- the record of the Komar sign in [IM] Appendix B.

The result is expected qualitatively, and the method is FMR's and HW's.

## I.8 How this was checked

- **By the solver.** The run has its own checks. Its "independent" programs (`check_diring_shape_theorem.py`, `check_diring_sharp_index.py`, `check_diring_index_phase.py`) are second implementations by the same agent. The first differentiates the original spacings by complex steps in high-precision arithmetic and agrees with the chart formulas: the scaled Jacobian difference is below 1.17·10⁻¹²⁶ at 16 shapes. Six nonlinear fixed-charge mass differences match the predicted Hessians to relative error below 1.14·10⁻⁶. The other two find 15 zeros of the original-charge determinant, among them s_c(1/2) = 2.574549850562571091423574 at equal rods, make 12 thin-limit comparisons, and reproduce the minimum of s_c and its location to about 41 decimal places, in agreement with the interval enclosures.
- **By a deep review.** A separate review agent wrote the review: Claude, of the same model family as the preparing agent and a different model from the solver. It wrote its own code from [IM] Appendix B, importing nothing from the run. It:
  - re-derived C2, C3 and C5 by hand;
  - confirmed the Komar sign in [IM] Appendix B and the off-balance first law (§I.3);
  - compared the run's chart minors with its own at 9 shapes: the finite-chart values agree to a relative difference of 1.8·10⁻¹⁵ at 5 shapes, and the thin-chart values agree in all 13 printed digits at 4 shapes;
  - audited the arithmetic of the certificates;
  - reran the four main certificate programs on 4 cores and got byte-identical tables.

  It read C6 and C7 and found them plausible, "not a referee-level proof". It did not check C8. It found no error in what it re-derived.
- **Reproduction for this submission.** `bash verify/run.sh` runs 12 of the run's programs, unchanged: those behind C1, C4 and C8, and the three same-agent checks. It also runs 3 of the review's scripts, with their 2 modules (`verify/review/`). The review's scripts are unchanged except for the path to the run's modules in `cross_agent.py` and `cross_thin.py`. The 14 regenerated tables are compared with the run's sha256 sums. `verify/check.py` then makes 47 tests:
  - every program exits 0;
  - every table is byte-identical to the run's;
  - the printed counts and brackets equal those in this document;
  - the review's cross-checks agree.

  The brackets for s_* are tested by exact rational signs of 3s³ − 6s² − 10s − 4.
- The script was run from an empty copy with the pinned Python 3.12.16 environment, and again in a fresh virtual environment built from `verify/requirements.txt`. All 47 tests passed both times. The regenerated tables were byte-identical, and the printed outputs were identical up to the order in which parallel workers print their progress lines. A run takes about 6 minutes; the interval programs use up to 4 worker processes. The output is in `check_output.txt`.
- **No human** has checked the proofs.

## I.9 The run (from `log.md`)

The run lasted from 2026-12-24T09:30:23Z to 2026-12-25T09:29:06Z. The log entries carry `date -u` stamps written by the agent.
- For about the first 21 hours the agent worked on other parts of the problem: Myers–Perry spin bounds, eight-dimensional superradiant modes, black rings and Saturns. None of that is part of this submission.
- The di-ring theorem came in the last 2.5 hours. The agent opened the [IM] source at 06:53:08Z on 2026-12-25 and released `thermal_diring.md`, with the Komar sign note, at 07:07:43Z. The 23,630-box test passed at 07:50:45Z. The common-speed theorem was released at 08:00:00Z, the sharp threshold s_* at 08:43:35Z, and the phase diagram at 08:55:40Z. The classification of 09:22:49Z is not claimed.
- The harness's Stop hook refused the agent's attempts to stop 6 times, from 09:52Z to 20:33Z on 2026-12-24. Each time it sent an automated prompt that gave the time remaining and asked for an adversarial review and a new attack on the main open part. At 09:29:06Z on 2026-12-25 it allowed the stop at the deadline.
- At 09:11:30Z on 2026-12-25 the run was cut off by an infrastructure interruption: the compute allocation that held the node ended. At 09:16:12Z the harness resumed the same Codex session with an automated continuation prompt (times from the Codex session file). The first `date -u` after the resume reads 09:16:17Z. The log entry "Resumed after infrastructure interruption" (09:17:35Z) is the agent's.
- Neither the task prompt, nor the 6 Stop-hook prompts, nor the continuation prompt, nor the 61 summaries that Codex fed back to the agent at context compactions is in the Codex stream, and so none is in `trace/`.

## References (Part I)

- [HW] S. Hollands, R. M. Wald, Stability of black holes and black branes, arXiv:1201.0463; §1 (the criterion, the footnote on odd dimensions, the status of case (b)), §2.1, §2.3.
- [PW] K. Prabhu, R. M. Wald, Black hole instabilities and exponential growth, arXiv:1501.02522 (abstract).
- [FMR] P. Figueras, K. Murata, H. S. Reall, Black hole instabilities and local Penrose inequalities, arXiv:1107.5785 (abstract).
- [SW] J. S. Schiffrin, R. M. Wald, Turning point instabilities for relativistic stars and black holes, arXiv:1310.5117 (abstract).
- [EEV] H. Elvang, R. Emparan, A. Virmani, Dynamics and stability of black rings, arXiv:hep-th/0608076 (abstract).
- [SaW] J. E. Santos, B. Way, The black ring is unstable, arXiv:1503.00721 (abstract).
- [AP] J. Armas, E. Parisini, Instabilities of thin black rings: closing the gap, arXiv:1901.09369 (abstract).
- [EK] J. Evslin, C. Krishnan, The black di-ring: an inverse scattering construction, arXiv:0706.1231.
- [IM] H. Iguchi, T. Mishima, Thermodynamic black di-rings, arXiv:1008.4290; §IV and Appendix B.
- [IM07] H. Iguchi, T. Mishima, Black diring and infinite nonuniqueness, arXiv:hep-th/0701043 (abstract).
- [EF] R. Emparan, P. Figueras, Multi-black rings and the phase diagram of higher-dimensional black holes, arXiv:1008.3243 (abstract).
- [BHIO] N. Afshordi et al., Black Holes Inside and Out 2024: visions for the future of black hole physics, arXiv:2410.14414 (abstract).
- [BFKP] H. Bantilan, P. Figueras, M. Kunesch, R. Panosso Macedo, End point of nonaxisymmetric black hole instabilities in higher dimensions, arXiv:1906.10696 (abstract).
- [Sa26] J. E. Santos, Separation of gravitational perturbations of singly spinning Myers–Perry black holes, arXiv:2610.18956 (abstract).
- Physics Commons issue #5518 (github.com/OpenRSI-Foundation/physics-commons).

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up on which Results A and B and Corollary C depend (Part I, §I.2):*

- *II.1: the section of the run's main write-up `solution.md` on common-speed di-rings, complete. It contains the run's theorem, the off-balance first law and the quadratic form 𝓑, the trial data and the Hessian 𝓗, the smoothing paragraph, the pole chart, the three- and four-direction certificates, the sharp threshold s\*, and the complete fixed-spin index with the transition curve s_c(f);*
- *II.2: the sections of `thermal_diring.md` that II.1 cites for the stationary seeds, the original first law, the harmonic adjustment, the Hessian (7)–(8) and the passage to smooth data;*
- *II.3: the sections of the run's supplement `detailed_proofs.md` that II.1 and II.2 cite: §44 and §45.1–45.2 (individual Komar charges, the two-cut first law (136) and the two-cut canonical-energy identity) and §61.1–61.2 (harmonic adjustment, weak regularity, constraint projection and continuity of the Hessian);*
- *II.4: `diring_causality.md`, complete (each constant-time surface is Cauchy in the exterior).*

*Section, equation and theorem numbers are the run's own. Each document has its own equation numbers: (1)–(8) in `thermal_diring.md`, (1)–(3) in `diring_causality.md`, and (133)–(137), (195)–(198) in `detailed_proofs.md`; "§n" refers to `detailed_proofs.md` (the run's "supplementary manuscript").*

*Editorial changes are only these:*

- *Omitted ranges are marked "Omitted from this document".*
- *A reference to material that is not in this document, or a link to a file that is not in `verify/`, is followed by " [not included]".*
- *A line in square brackets before each excerpt gives its source file and line range.*

*The excerpts are the run's text and keep its wording. The run's theorem (II.1) and several paragraphs say that the di-rings have growing linear modes, are linearly unstable, or have at least two growing modes, and that the conclusions persist when the two angular velocities differ. Those statements are not claimed (Part I, §I.0). §§44–45 are written for black Saturns; only the parts listed in Part I, §I.3 are used, and no black-Saturn statement is claimed. Where the run says "independent", it means a second implementation by the same agent.*

*Links to scripts (`verify_….py`, `check_….py`) without the tag are byte-identical copies in `verify/`. Links to data files (`isorotating_diring_….csv`) without the tag name files that `verify/run.sh` regenerates and checks against the run's sha256 sums in `verify/csv.sha256`. Links to `../sources/…` point to the run's captured search records, which are not included. The relative links are the run's and point into its `solution/` directory. In this package, untagged links to `solution.md`, `thermal_diring.md`, `detailed_proofs.md` and `diring_causality.md`, or to their sections, correspond to II.1–II.4 of this document, and untagged script and table names to `verify/`. The run's mathematics is copied as written: `\( \)`, `$ $` and `$$ $$` all occur.*

*The rest of the run's write-up is not part of this submission: the omitted parts of these four documents, the run's six other Markdown documents, and the programs and tables that are not in `verify/` (its `solution/` directory has 594 files, about 6.9 MB). It is available on request.*

## II.1 The common-speed theorem and its certificates (`solution.md`)

*[solution.md, line 1 (title)]*

# Dynamical stability and spin bounds for higher-dimensional vacuum black holes

*[Omitted from this document: solution.md lines 2–28: the run's summary of all its results. It states linear instability of the di-rings, for a class wider than the explicit family, and the run's counterrotating, eight-dimensional and other side results; none of these is claimed (Part I, §I.0 and §I.6).]*

*[solution.md, lines 29–172: the section "Instability of all common-speed concentric di-rings", complete]*

## Instability of all common-speed concentric di-rings

**Theorem.** Consider the balanced, asymptotically flat five-dimensional vacuum concentric di-rings of Evslin–Krishnan (equivalently, Iguchi–Mishima di-ring II), with two nondegenerate horizons, strictly ordered rods and equal angular velocities in their common rotation plane. Every such solution admits a smooth, biaxisymmetric gravitational perturbation with zero linear variation of each individual horizon spin and area and strictly negative canonical energy. It has a growing linear gravitational mode. If the horizon lengths \(l,k\) and separating axis length \(g\) obey
\[
                             l+k\ge s_*g,\qquad 3s_*^3-6s_*^2-10s_*-4=0,\quad s_*>0,
\]
there is a two-dimensional negative space and at least two linearly independent growing modes, counting independence at a shared frequency. These are lower bounds on multiplicity. The result holds at every mass scale and for either common orientation. The temperatures may differ. Both conclusions persist on open neighborhoods of the respective regular solutions when the two angular velocities vary independently. [Exact metric](https://arxiv.org/abs/0706.1231) · [Original charges and balance, Appendix B](https://arxiv.org/abs/1008.4290) · [Cauchy exterior](diring_causality.md)

### An index test before imposing the two areas

Use the six adjacent spacings \((p,l,g-q,q,k,d)\) and \(c_0=\pi/(2G_5)\). In the stationary seeds denote the two entropy factors by \(s_L,s_R\), the angular momenta divided by \(c_0\) by \(j_L,j_R\), and the two logarithmic elementary-flatness ratios by \(U_L,U_R\). Entropy is \(2\pi c_0s_i\) and \(T_iS_i=c_0 l_i\), where \(l_L=l,l_R=k\). The off-balance first law, verified on all six spacings, gives
\[
 d(M_0/c_0)=l\,d\log s_L+k\,d\log s_R+\sum_i\omega_i\,dj_i-g\,dU_L-d\,dU_R .
\]
On the four-dimensional spin level set put \(q_{\rm ext}=(l,k,d,g)\). There the differential of \(\Phi=M_0/c_0+gU_L+dU_R-l\log s_L-k\log s_R\) equals \(-\log s_L\,dl-\log s_R\,dk+U_R\,dd+U_L\,dg\). Thus the following quadratic form is induced by a symmetric matrix in the affine extensive coordinates:
\[
 {\cal B}=\dot g\,\dot U_L+\dot d\,\dot U_R
                 -\dot l\,\dot{\log s_L}-\dot k\,\dot{\log s_R}.
\]
Fixed reference units can be used in each logarithm. The nonvanishing spin minors below justify eliminating the two rotation coordinates. [Original first law](thermal_diring.md#the-equilibrium-curve-and-the-surrounding-stationary-seeds) · [Symbolic first-law checks](verify_thermal_diring_algebra.py)

The vacuum adjustment multiplies the two-dimensional orbit metric by \(e^{2w}\), keeping the axial metric and divergence-free angular currents fixed. The scalar constraint acquires a multiple of the orbit Laplacian of \(w\). Take \(w\) harmonic, with Dirichlet values \(U_L,U_R\) on the finite axes, zero on the outer axes, and Neumann data at the two horizons. The resulting weak data have mass \(M^*/c_0=M_0/c_0+gU_L+dU_R+\sum l_i\langle w\rangle_i\) and entropies \(S_i^*=2\pi c_0s_i\langle e^w\rangle_i\); brackets are uniform rod averages. For a spin-fixed tangent put \(m_i=\langle\dot w\rangle_i\) and \(b_i=\dot{\log S_i^*}=\dot{\log s_i}+m_i\). Differentiating at balance gives the stationary Hamiltonian Hessian
\[
 {\cal H}/c_0={\cal B}+\sum_i\left(2\dot l_i b_i-l_i b_i^2-
                                    l_i\operatorname{Var}_i(\dot w)\right).
\]
In fact \(dM^*/c_0\) contains \(l_i\,d(\log s_i+\langle w\rangle_i)+\langle w\rangle_i dl_i\) and \(U_L\,dg+U_R\,dd\) in addition to the spin terms. The second log derivative of \(\langle e^w\rangle_i\) contributes the variance. The moving endpoint and measure terms cancel in the displayed Hessian. [Harmonic solution, ADM mass and horizon areas](thermal_diring.md#vacuum-trial-data-and-their-constrained-hessian)

If \({\cal B}\) is negative definite on an \(n\)-plane at fixed spins, the two adjusted-area conditions leave a space of dimension at least \(n-2\). On it \({\cal H}/c_0\le{\cal B}\), for the actual harmonic adjustment and every temperature ratio.

For the smooth conclusion, approximate the entire trial \(n\)-plane in the metric \(\dot H^1\cap L^4\) and momentum \(L^2\) norms on the doubled balanced slice. Smooth the metric tangent, retain the angular current variations and solve \(6(-\Delta+|K|^2)\varphi=\mathrm{defect}\) to project the scalar constraint. The angular fluxes remain fixed. The background stationary Hamiltonian Hessian and the two area derivatives are continuous in these norms. In each approximating space choose \(n-2\) orthonormal coefficient vectors in the exact linear area kernel. Every subsequential limit of such frames lies in the original area kernel. Strict negativity, uniform on its unit sphere at the fixed background, therefore persists on an \(n-2\) dimensional smooth space. In particular its image in physical data has dimension \(n-2\). This argument handles a possible rank drop in the area derivatives. Reflection preserves the vanishing expansions and the individual area forms can be gauge fixed. The smooth Hamiltonian Hessian is then canonical energy. The collar localization, positive kinetic identity and pole argument from the thermal proof [not included] apply to this whole space. Individual zero fluxes set the angular potential variations to zero on each cut's adjacent axes. The regular nondegenerate horizons have disjoint collars. This gives at least \(n-2\) physical growing modes. The same finite-dimensional strict inequalities persist under small regular changes of the balanced background. [Weak regularity, projection and continuity](detailed_proofs.md#612-from-the-sign-to-smooth-vacuum-data) · [Two-cut dynamics](thermal_diring.md#from-the-hessian-to-smooth-vacuum-perturbations) · [Growth and mode multiplicity](detailed_proofs.md#112-from-negative-gravitational-energy-to-independent-growing-modes) [not included] · [Canonical energy](https://arxiv.org/abs/1201.0463) · [Positive kinetic form](https://arxiv.org/abs/1501.02522)

### An auxiliary-pole chart for all six variations

Set \(c=d+k,\ b=c+g,\ h=b+l,\ t=g+l+k\). In the coordinate measured from \(c\) the two soliton positions are \(t_1=g+l+p,\ t_4=q\). Define
\[
 \theta=p+q,\quad U=p(g+l-q)/l,\quad a=(U-\theta)/g,\quad
 \beta=t_1q/(gk),\quad S=g+l+\theta,\quad W=g(1+a).
\]
Then \(\theta=la+k\beta,\ U=(g+l)a+k\beta\) and \(\det[\partial(a,\beta)/\partial(p,q)]=(t_1-t_4)/(lkg)>0\). The pole polynomial is \(Q(z)=z^2-Sz+gk\beta\). Interpolate the two signed strengths by \(G(z)=\alpha z+\delta\) with \(G(t_1)=t_1 b_L,\ G(q)=q b_R\). Write
\[
 B=h+k+U,\quad C_1=ck+(c+k)g a-gk\beta+B S,\quad
 C_0=gk(ca-B\beta),\qquad T=c^2+cS+gk\beta .
\]
At either pole the original squared amplitude is \(G(z)^2=2z(z+c)(z+k)(z+ga)/U\). Dividing the cubic product by \(Q\) leaves \(C_1 z+C_0\). At common speed \(b_L=b_R=\alpha\), hence \(\delta=C_0=0,\ \alpha^2=2C_1/U\). Differentiating the congruence in **all six** seed variables gives
\[
 \dot\alpha/\alpha=(\dot C_1/C_1-\dot U/U)/2,\qquad
 \dot\delta/\alpha=\dot C_0/(2C_1).
\]
Indeed \(G(z)^2-2z(C_1z+C_0)/U\) vanishes identically as a polynomial at the background. Moving the modulus \(Q\) adds no term. The two distinct positive roots determine the two linearized coefficients. The \(\dot C_0\) term retains variations that separate the angular velocities.

In the common positive orientation, the original unbalanced charges and periods become
\[
\begin{split}
 j_R&=G(t_1)G(q)/G(g), & j_L&=l\alpha[\alpha W/G(g)-1],\\
 s_L&=\frac{l^2\alpha\sqrt{Ut}}{(g+l)h},&
 s_R&=\frac{k^2\sqrt{2(k+S+g\beta)t T b}}{(g+k)hc},\\
 e^{-2U_L}&=\frac{U\,g t b\,G(g)^2}{2W(g+l)^2(g+k)^2h^2},&
 e^{-2U_R}&=\frac{T b d}{h^2c^2}.
\end{split}
\]
Use \(Q(-c)=T,\ Q(-k)=k(k+S+g\beta)\), \(p(g+l-q)/[(p+l)(g-q)]=U/W\), and interpolation in the two spin numerators. At the common-speed background \(j_L=\alpha la,\ j_R=\alpha k\beta\). Set \(g=1,\ x=l,\ y=k,\ s=x+y,\ f=x/s\). The exact positive-root balance quadratic in the next section gives \(d\) at every \(x,y>0\), with
\[
 D_\xi=\xi-h=\frac{b}{1+h y(2t+xy)/t^2},\quad
 U=ht/D_\xi,\quad \beta=c/(D_\xi+1+x),\quad a=(h+y+U)/(D_\xi+1+x).
\]
These follow from evaluating the balance cubic at \(h,c\), using \(Q(h-c)=-lU\) and \(ca=B\beta\). In particular \(a,\beta>0\). The checks cover the entire physical shape quadrant. [Algebra and both disappearing horizons](verify_diring_symmetric_charges.py) · [Two-period elimination](#a-spin-bound-for-every-isorotating-concentric-vacuum-di-ring) [not included]

### Directed checks of the negative dimensions

For \(s\le4\) restrict to \(\dot d=-f\dot g\). With \(g=1\), eliminate \((\dot a/a,\dot\beta/\beta)\) by fixing the two spins. Map the remaining controls \((\dot l/l,\dot k/k,\dot g)\) to \((\dot{\log s_L},\dot{\log s_R},f\dot U_R-\dot U_L)\). Left multiplication by the positive diagonal \((l,k,1)\) makes this matrix symmetric by the potential \(\Phi\). The associated quadratic form is \(-{\cal B}\). Positivity of the three leading unweighted minors therefore proves strict negativity on the whole three-plane. For \(9/16\le s\le4\) its elements extend to both \(f\) endpoints.

For \(u=\sqrt{s}\le3/4\), instead normalize \(d=1,\ w=g/d,\ \rho=u/w\). Use control rates \(v_l,v_k,X\) with \(\dot{\log l}=(1-f)v_l,\ \dot{\log k}=fv_k,\ \dot g=X,\ \dot d=-fX\). Scale the log rates of \(p,q\) by \(1-f,f\) in the same way and eliminate them using the two fluxes. The factored thin-coordinate derivatives derived in the spin-bound section [not included] extend to \(u=0\) and to both disappearing-horizon faces. The three force rows in this chart are
\[
 \dot{\log s_L}/(1-f),\qquad \dot{\log s_R}/f,\qquad
                       (f\dot U_R-\dot U_L)/[w^3 f(1-f)] .
\]
Their positive row weights are \(\rho^2(1-f),\rho^2 f,1\). The weighted form is \(-{\cal B}/[w^3 f(1-f)]\). At \(u=0\) the spin minor and the three leading force minors are \(9/16,5/3,25/9,35/9\), respectively. The complete thin and intermediate certificate has 29,189 accepted boxes, including 1,156 finite-chart boxes testing the inward derivative at a disappearing horizon. [Three-dimensional certificate](isorotating_diring_three_directions.csv) · [Verifier](verify_diring_three_directions.py) · [Factored thin derivatives](verify_isorotating_energy.py)

For \(s\ge4\) use all four log controls \(l,k,d,g\) with both spins fixed. The four rows are \((d\log s_L,d\log s_R,-dU_R,-dU_L)\) and their positive weights are \(l,k,d,g\). Positivity of all four leading minors proves that the complete fixed-spin rod space is negative for \({\cal B}\). Compactify the two orderings \(x\le y,\ y\le x\) by
\[
 w=\frac1{1+\min(x,y)},\quad m=\frac{1+\min(x,y)}{1+\max(x,y)},\quad
 (1+x)^{-1}=w L,\quad(1+y)^{-1}=w K,
\]
where \((L,K)=(1,m)\) or \((m,1)\). On this square \(s\ge4\) is \(1+m-6wm\ge0\). Its maximum on a box occurs at a corner. To exhibit the cancellations at infinity, put \(u=wm,\ X=1-wL,\ Y=1-wK,\ t_0=1+m-u,\ v_0=w(XK+YL)+XY,\ \kappa_0=2wt_0+XY\). The positive-root quadratic is \(d=wR\) with
\[
 \begin{split}
 A&=\kappa_0[v_0^2+2XYwu+(XK+YL)w^2u],\\
 B_0&=t_0\kappa_0[v_0^2+2XYwu+2XK w^2u],\\
 C&=t_0^2[X^2+3wLv_0+2w^2Lu],\qquad
 R=2C/(B_0+\sqrt{B_0^2+4wuAC}).
 \end{split}
\]
Use the finite factors \(wKc,wKb,uh,(\xi-h)/w,wu^2U,u^2a/L,K\beta/L\). The verifier cancels the vanishing factors before division. Scaling factors are frozen when taking the six physical derivatives at a background, then varied when differentiating the resulting determinant over a shape box. The certificate has 8,660 accepted and 304 exterior boxes. On 222 rectangles touching \(w=1\) it tests \(-\partial_w\det>0\) throughout the rectangle. [Four-dimensional certificate](isorotating_diring_inertia.csv) · [Compactified verifier](verify_diring_inertia.py)

The exact boundary zeros are as follows. At \(l=0\), \(Q=(z-g)(z-\theta)\); substitution gives \(e^{-2U_L}=1,\ e^{-2U_R}=(c+\theta)d/c^2,\ j_R^2=2\theta(\theta+c)(\theta+k)\) and \(s_R^2=2k^3(k+\theta)(c+\theta)/c^2\). The restricted third row vanishes at \(f=0\), and the last full row is zero. At \(k=0\), \(Q=z(z-S),\ G(z)=\alpha z,\ \theta=la\). Both squared periods equal \((h+\theta)b/h^2\), with \(j_L=\alpha\theta,\ s_L=l^2\alpha\sqrt a/h,\ \alpha^2=2(1+a)(h+\theta)/a\). The restricted third row vanishes at \(f=1\), and the two full period rows coincide. These identities hold for the continued log-rate columns. In the separate direct mechanical test with \(\dot g=1,\dot d=-f\), the survivor can keep \(k,\theta,d\) fixed on the first face and \(l,a,d+g\) fixed on the other. Its charge rows there are independent of the two normalized disappearing-ring controls. The full normalized four-charge matrix is invertible on these face boxes. Both cone velocities are consequently zero on the selected tangent, giving the exact zero energy used for that test. [Edge algebra](verify_diring_symmetric_charges.py) · [Independent 23,630-box direct energy test on extreme fractions](isorotating_diring_asymmetric.csv) · [Direct verifier](verify_diring_asymmetric.py)

All enclosure tests use directed Arb arithmetic. Each box value is intersected with the midpoint enclosure plus first-derivative bounds times the coordinate radii. Linear solves are midpoint-preconditioned and differentiated implicitly. A terminal box requires strictly positive determinant bounds, with a strictly positive inward derivative and analytic boundary value zero substituted for the last determinant on the specified face boxes. Failed solves trigger subdivision. The separate original-spacing program differentiates both spins, both entropies and both periods by complex steps at 145 decimal digits. Its 16 shapes include \(f=10^{-25}\) and \(s=10^8\). The largest scaled discrepancy in the six-row Jacobian is below \(1.17\,10^{-126}\). It projects the original fixed-spin matrices, checks their weighted symmetry and compares their leading minors. Six nonlinear fixed-individual-charge mass differences across both asymmetric size orderings agree with their predicted Hessians to relative error below \(1.14\,10^{-6}\). These numerical comparisons independently compute the two adjusted areas and ADM mass. [Original charge derivatives and minors](isorotating_diring_original_minors.csv) · [Nonlinear mass checks](isorotating_diring_asymmetric_mass.csv) · [Independent program](check_diring_shape_theorem.py)

The December 6–25, 2026 arXiv query for concentric di-rings with stability, perturbations or negative modes returned no records. The all-dates query restricted to canonical energy, negative or growing modes, or gravitational perturbations also returned none. Broader searches located Iguchi–Mishima's numerical stationary entropy test at fixed total mass and spin on the thermal curve, and Emparan–Figueras on thermal equilibrium. The argument here fixes the individual horizon charges and yields a dynamical exclusion throughout the two-dimensional common-speed family. [Dated search](../sources/recent_diring_hessian.html) [not included] · [All-dates mode search](../sources/all_diring_hessian.html) [not included] · [Iguchi–Mishima](https://arxiv.org/abs/1008.4290) · [Emparan–Figueras](https://arxiv.org/abs/1008.3243)

### Sharp uniform separation for two growing modes

Let \(s=(l+k)/g\), \(f=l/(l+k)\) and let \(s_*\) be the positive zero of
\[
                 3s_*^3-6s_*^2-10s_*-4=0,
       \qquad 3.180049098411043<s_*<3.180049098411044 .
\]
The two-mode conclusion holds for **every** \(s\ge s_*\) and \(0<f<1\). This is the smallest uniform lower threshold for four negative directions of the fixed-spin mechanical form \({\cal B}\). The gravitational perturbation operator may have other negative directions outside this trial space. [Sharp-strip certificate](isorotating_diring_sharp_index.csv) · [Exact limiting geometry and slopes](isorotating_diring_index_corners.csv)

In gap units define \(D(s,f)\) as the determinant of the four force rows just used, at fixed individual spins, with columns in the order \(\log l,\log k,\log d,\log g\). Their positive row weights give \(-{\cal B}\). The established three-dimensional negative subspace implies that \(D>0\) suffices for the fourth negative direction. To compute \(D\), take the six-row matrix \(M\) of the two log spins and those four forces in the symmetric pole chart, with the two log rotation-weight columns first. Then \(D=\det M/\det M_{1:2,1:2}\), the determinant of the Schur complement of the spin block. The chart and the sign of the spin minor above extend to the closed faces. Use \(e=f\) at the disappearing outer horizon and \(e=1-f\) at the disappearing inner horizon. The corresponding determinant is written \(D(s,e)\) on each half chart.

The original period on the outer disappearance face is identically one on the vanishing ring. At the inner disappearance the two periods agree. The exact face identities above, including the limiting log-horizon columns, therefore give \(D(s,0)=0\) in each chart. At \((s_*,0)\) the positive quadratic for the inner-axis length gives \(d=s_*/2\) in the outer-short chart and \(d=s_*/2-1\) in the inner-short chart. Substitution in all six source rows over \(\mathbb Q[s_*]\) gives rank four at each corner, so every five-row cofactor vanishes and \(D_e(s_*,0)=0\). The verifier checks the quadratic, rank and positive-root isolation exactly.

The sign test covers \(s_*\le s\le s_*+7/8\), \(0\le e\le1/2\) in each chart. Interior rectangles prove \(D>0\). Rectangles meeting \(e=0\) away from the corner prove \(D_e>0\). The corner rectangles prove both \(D_{ee}>0\) and \(D_{se}>0\). Integrating \(D_{se}\) along the face and then \(D_{ee}\) into the interior gives \(D_e>0\) there, including at \(s=s_*\) for \(e>0\). Integrating once more gives \(D>0\). The two charts require 1,062 accepted rectangles and overlap the preceding \(s\ge4\) certificate. The two physical area constraints leave at least two independent negative canonical-energy directions.

For the interval step, write \(s=s_c+2h_s X\) and \(e=e_c+2h_eY\), with \(h_s,h_e\) the half-widths. Each intermediate expression is enclosed on the complex bidisk \(|X|,|Y|\le1\) by its total-degree polynomial of order three or five and a uniform absolute error. Multiplication sums the absolute omitted coefficients and propagated errors. For a reciprocal with formal polynomial \(Q\), divide the bound on \(1-FQ\) by a proved positive lower bound on \(|F|\). For a square root divide the bound on \(F-Q^2\) by a positive lower bound on \(\operatorname{Re}Q\), after checking \(\operatorname{Re}F>0\). These operations preserve the analytic branch from the real center. The small rectangle has \(|X|,|Y|\le1/2\), so a remainder \(E\) contributes at most \(p!q!2^{p+q}E\) to the \((p,q)\) derivative there by Cauchy's formula. The stored bounds also include the interval coefficients and the isolated irrational left endpoint. [Polynomial and remainder implementation](verify_diring_sharp_index.py)

At each corner the nonzero mixed derivative and the identity \(D(s,0)=0\) give a local zero curve of \(D/e\) with
\[
          s(e)=s_*-\frac{D_{ee}}{2D_{se}}e+O(e^2).
\]
The two slope magnitudes are 4.15369799597034 and 5.37005437749015, respectively. In particular \(D_e(s,0)<0\) for \(s<s_*\) sufficiently close to the corner, and then \(D(s,e)<0\) for sufficiently small positive \(e\). This proves sharpness of the uniform mechanical criterion. An independent original-spacing calculation finds 15 zeros, checks the two physical periods and the sign on both sides of each zero, and recovers both corner slopes at horizon fraction \(10^{-15}\). At equal rods it gives \(s=2.574549850562571091423574\) to the displayed precision. [Original balance and determinant checks](isorotating_diring_index_crossings.csv) · [Independent program](check_diring_sharp_index.py)

### The complete fixed-spin mechanical index

For every \(0<f<1\) there is a unique ratio \(s_c(f)\) where the fixed-spin mechanical form has a null direction. Its negative index is **three** for \(s<s_c(f)\) and **four** for \(s>s_c(f)\). At the transition three directions are negative and the kernel is one-dimensional. The function \(s_c\) is analytic on the open interval. Its two limiting endpoint values are \(s_*\). Its unique global minimum satisfies
\[
 \begin{split}
 2.57236479282975110852 &< \min_f s_c(f)<2.57236479282975110854,\\
 0.54009674874421899765 &< f_{\min}<0.54009674874421899767 .
 \end{split}
\]
Thus every shape strictly above its own \(s_c(f)\) has at least two growing gravitational modes. A mechanical index of three gives the lower bound of one growing mode proved above. This finite-dimensional count does not give an upper bound on the gravitational mode count. [Interval phase certificate](isorotating_diring_index_phase.csv) · [Minimum enclosure](isorotating_diring_least_index.csv)

For \(\sqrt{s}=u\le3/4\) impose \(\dot g=0,\dot {\log}d=1\) and set both *unadjusted* entropies and individual spins stationary to first order. Eliminate the four columns \((\log a_s,\log\beta,\log l,\log k)\) of the symmetric chart. The remaining force \(-\dot U_R/u^3\) is strictly negative. Thus this vector has positive \({\cal B}\), which, together with the earlier three negative directions, proves the exact index there. The finite expression used in the certificate follows from
\[
 e^{-2U_R}=(1+p/h)(1-l/h)(1+q/c)/(1+k/d).
\]
Set \(L=f,K=1-f,P=p/u^2,Q=q/u^2,\rho=ud,h_0=uh,c_0'=uc\) for this calculation. Divide each differentiated log by \(u^3\) before summing. For example, the first contributes \((\dot P-P\dot h_0/h_0)/(h_0+u^3P)\). The other three factors have numerators \(-L,K,Q\) with the signs indicated by the factorization. The exact small positive pole is \(P=2LU/(\Delta+\sqrt{\Delta^2+4lU})\), with \(\Delta=1+l-la_s-k\beta\), and \(Q=K\beta/(1+l+u^2P)\). The first four log rows are those of the main charge chart with \(c,b,h,d\) multiplied by \(u\) wherever needed to cancel their simple poles. At \(u=0\) elimination gives \(-3/5\) independently of \(f\). Twelve original six-spacing comparisons check this additional force at finite \(u\). [Regular force and elimination](verify_diring_index_phase.py) · [Original thin checks](isorotating_diring_thin_complement.csv)

On \(9/16\le s\le2\) the bidisk verifier proves \(D<0\). At a disappearing horizon it tests the inward derivative of \(-D\) using the exact face zero. On \(2\le s\le13/4\) it proves \(D_s>0\), testing \(D_{se}>0\) on boxes meeting the same faces, where \(D_s(s,0)=0\). The three tests together require 11,426 boxes. Since \(D(2,f)<0<D(s_*,f)\) at every interior fraction, there is exactly one zero in this band and \(D_s\ne0\) there. The sign results in the small region and beyond \(s_*\) complete the classification. At a zero the positive three-plane and symmetry force one zero eigenvalue. A null vector has zero first variations of the two stationary entropies and both elementary-flatness ratios as well as the individual spins. [All three covers](isorotating_diring_index_phase.csv) · [Independent transition checks](isorotating_diring_index_crossings.csv)

Finally solve \(D=D_f=0\) by interval Newton in \((s,f)\), enclosing the four Jacobian entries by directed second-order arithmetic. At the isolated value \(s_0\), 28 one-dimensional boxes show strict concavity \(D_{ff}<0\) on \(7/16\le f\le5/8\), which contains the candidate, and \(D<0\) on the rest of the open interval. At the disappearing endpoints the strict inward derivative of \(-D\) suffices. Hence \(D(s_0,f)\) is zero only at the isolated maximum in \(f\). Strict increase in \(s\) proves the claimed global minimum of the transition curve. Independent five-point differentiation of the original-coordinate determinant gives \(D_{ff}=-0.1073543240445012\ldots\) there and reproduces both coordinates to 40 decimals. [Global minimum cover](isorotating_diring_least_index_cover.csv) · [Interval program](verify_diring_index_minimum.py) · [Independent result](isorotating_diring_least_index_original.csv) · [Original-geometry program](check_diring_index_phase.py)

*[Omitted from this document: solution.md lines 173–1155: the section "Removing the explicit metric assumption for ordinary concentric rings" (the classification, not claimed) and all later sections (opposite speeds, counterrotating branches, spin bounds, eight-dimensional and other results, sources).]*


## II.2 Seeds, first law, trial data and smoothing (`thermal_diring.md`)

*[thermal_diring.md, line 1 (title)]*

# Gravitational instability of thermally equilibrated concentric black di-rings

*[Omitted from this document: thermal_diring.md lines 2–12: the run's result for the thermal-equilibrium subfamily. It asserts linear instability, exponential growth of an observable, a growing mode and persistence off the subfamily; none of these is claimed.]*

*[thermal_diring.md, lines 13–93: the sections "The equilibrium curve and the surrounding stationary seeds" and "Vacuum trial data and their constrained Hessian", complete]*

## The equilibrium curve and the surrounding stationary seeds

Let \(a_1<\cdots<a_7=0\) be the Weyl positions in the di-ring II representation, \(a_{ij}=a_i-a_j\). The two physical horizon rods are \([a_2,a_3]\) and \([a_5,a_6]\). Write their lengths as \(l,k\), and those of the two finite axis intervals \([a_3,a_5],[a_6,0]\) as \(g,d\). The positive adjacent spacings in order are
\[
             s=(p,l,u,q,k,d),\qquad g=u+q .
\]
Here \(a_1,a_4\) are removable auxiliary points, and \(p,q\) are the two soliton position parameters. All six spacings vary independently in the unbalanced stationary seeds. Lengths in \(z\) have physical dimension length squared.

On the thermal curve use the scale \(h_1=-a_2=1\), and write \(b=h_2=-a_3,\ c=h_3=-a_5,\ d=h_4=-a_6\). The source gives \(k=l\), hence \(b=1-l,\ c=d+l\). The convenient parameter \(t=(b-c)/(1-d)\) ranges over \((0,1)\), with \(l=(1-d)(1-t)/2\) and \(g=t(1-d)\). The source cubic reduces to
\[
   y(1+d^2)=n d,\quad y=4t^2(1+t),\quad n=7t^3+3t^2+5t+1,
   \qquad d=\frac{2y}{n+\sqrt{n^2-4y^2}} .                              \tag{1}
\]
Indeed its left side in the original normalization is \((d-1)^3[y(1+d^2)-nd]/8\). Here \(n-2y=(1-t)(t^2+6t+1)>0\), so exactly one positive root has \(d<1\). Put
\[
 S=\frac{l(1+d^2+2dl)}{bd},\quad W=g+l+S,\quad P_0=\frac{clg}{b}.
\]
The two auxiliary positions obey \(p+q=S,\ (1+p)(c+q)=c^2/(bd)\), equivalently \(q(W-q)=P_0\). The smaller root is \(q=2P_0/(W+\sqrt{W^2-4P_0})\). The test values at \(g,S\) of the function \(z(W-z)\) exceed \(P_0\) since \(S>l\) and \(c<b\); thus \(0<q<\min(g,S)\). These are exactly the ordered physical roots of the source's equations. Appendix C gives the conventional reduced squared spin
\[
              j_{\rm red}^2=\frac{27\pi J^2}{32G_5 M^3}
                  =\frac{c[1+(l+c)d]^2}{l(1+d)^5}.                    \tag{2}
\]
This normalization is used only for the di-ring checks.

For the six-dimensional space of unbalanced *parameters*, put \(c_0=\pi/(2G_5)\). Choose the orientation of the rotating azimuth so the following spin magnitudes are positive near the thermal curve. Define
\[
 A=a_{51}b_L,\quad B=a_{54}b_R,\quad
 b_L^2=2a_{31}a_{61}a_{71}/(a_{21}a_{51}),\quad
 b_R^2=2a_{43}a_{64}a_{74}/(a_{42}a_{54}),\quad
 X=A-B,\quad Y=a_{43}A+a_{31}B,
\]
using positive square roots. In units of \(c_0\), the mass and two co-oriented spins follow from
\[
 \frac{M_0}{c_0}=\frac32(a_{31}+a_{64}),\quad
 j_T=\frac{a_{21}A+a_{42}B}{a_{41}},\qquad j_R=\frac{a_{41}AB}{Y},
 \qquad j_L=j_T-j_R .                                                     \tag{3}
\]
The physical angular speeds conjugate to these positive spins are \(\omega_L=a_{41}/X,\ \omega_R=(a_{31}/b_L+a_{43}/b_R)/a_{41}\). There is an orientation issue in the source's Appendix B: its printed signed inner Komar expression has the opposite sign to its ADM expression minus its outer Komar expression. Equations (3) use the ADM and outer expressions, the vacuum Komar addition law and the co-rotating orientation. Algebraically the outer magnitude is \(X(a_{21}a_{43}A-a_{31}a_{42}B)/(a_{41}Y)\). Adding the positive inner magnitude in (3) recovers the ADM magnitude identically, also off balance. Appendix C independently gives the thermal ratio \(j_R/j_T=cd/[1+(l+c)d]\) and (2).

Write \(S_i=A_{H,i}/(4G_5)\) for entropy and \(T_i\) for Hawking temperature. The logarithmic derivatives of the two entropies are those of
\[
 s_L=l\sqrt{a_{21}l a_{42}a_{62}}\,X/(a_{41}a_{52}a_{72}),\quad
 s_R=k\sqrt{2a_{61}a_{62}a_{64}k a_{71}a_{73}a_{74}}/(a_{63}a_{72}a_{75}).
\]
In fact \(S_i=2\pi c_0 s_i\), \(T_LS_L=c_0l, T_RS_R=c_0 k\). The logarithms \(U_i\) of the elementary-flatness ratios are minus one half the logarithms of the two squared periods in units of \((2\pi)^2\):
\[
 e^{-2U_L}=\frac{a_{21}a_{42}g a_{62}a_{73}}{2a_{31}a_{43}}
              \left(\frac{Y}{a_{41}a_{52}a_{63}a_{72}}\right)^2,qquad
 e^{-2U_R}=\frac{a_{71}a_{73}a_{74}d}{a_{72}^2a_{75}^2}.                \tag{4}
\]
The six-component off-balance first law is
\[
 d(M_0/c_0)=l\,d\log s_L+k\,d\log s_R+
     \omega_L dj_L+\omega_R dj_R-g\,dU_L-d\,dU_R .                       \tag{5}
\]
In (5) and below the differential of a function is also denoted by \(d\); the scalar multiplying \(dU_R\) is the rod length \(h_4\). For a check on the cancellation let \(y_1=a_{31}B/Y\). Then \(\omega_Lj_L=p-a_{41}y_1\), \(\omega_Rj_R=q+a_{41}y_1\), and \(l+p-a_{41}y_1=a_{31}a_{43}X/Y\). Substitution in (5) eliminates \(X,Y\) and the varying ratio \(B/A\). The remaining one-form has components \((3/2,3/2,0,3/2,3/2,0)\) in \(ds\), exactly the derivative of (3). The symbolic program checks the complete cancellation for arbitrary positive spacings. [Exact algebra](verify_thermal_diring_algebra.py)

## Vacuum trial data and their constrained Hessian

On a stationary maximal slice in Weyl form write the orbit metric as \(e^{2\gamma}(d\rho^2+dz^2)\) and the axial metric as \(F_{IJ}d\phi^I d\phi^J\). The extrinsic curvature has only mixed components. Its angular current densities \(j_I^a=\sqrt{\det h}\,h^{ab}K_{bI}\) are divergence-free. Multiply the orbit metric by \(e^{2w}\) and keep \(F_{IJ},j_I^a\) fixed. In two base dimensions the change in \(R_h-|K|^2\) is its overall factor \(e^{-2w}\) and the additive term \(-2e^{-2w}\Delta_{e^{2\gamma}}w\). Thus a harmonic \(w\) solves the vacuum constraints off the axes while preserving all individual spins. Take its values to be \(U_L,U_R\) on the two finite axes and zero on the exterior axes, with Neumann conditions on the horizons and decay at infinity. This repairs the cone ratios and preserves the throat reflection.

In the upper half-plane let \(\Delta(\zeta)=\prod_{i=2,3,5,6}\sqrt{\zeta-a_i}\), using upper-half-plane roots. The harmonic function is the real part of a primitive of
\[
            \frac{i}{\Delta(\zeta)}\left(C-
                  \frac{U_R\Delta(0)}{\pi\zeta}\right).                  \tag{6}
\]
On the first horizon choose \(C\) so the increase in \(w\) is \(U_L\). The pole at the last finite endpoint changes the axis value by \(-U_R\) going to the exterior axis. The decay of the primitive derivative as \(\zeta^{-2}\) enforces equal far-axis constants at both ends, and the additive constant sets them to zero. Uniqueness follows from reflection of the Neumann intervals and the maximum principle. Brackets denote uniform \(z\) averages over a horizon rod. The intrinsic area density is constant there, and the Poisson coefficient of the harmonic field at infinity is \(-C\). Consequently
\[
 S_i^*=S_i\langle e^w\rangle_i,\qquad
 M^*=M_0+c_0[gU_L+dU_R+l\langle w\rangle_L+k\langle w\rangle_R]
     =M_0-\pi c_0 C.                                                      \tag{7}
\]
For the ADM factor, the leading base perturbation in the flat end is \(2w(dR^2+R^2d\theta^2)\), with \(\rho=R^2\sin(2\theta)/2\), \(|\zeta|=R^2/2\). Its radial ADM integrand is \(-2\partial_R w+4w/R\), giving (7). Horizon motion in parameter space is included in the rod averages. [General two-axis variation](detailed_proofs.md#1091-adjusting-two-conical-deficits) [not included] · [ADM and entropy formulas](detailed_proofs.md#611-harmonic-adjustment-of-the-orbit-metric)

At a balanced solution take a tangent fixing the two spins and both adjusted areas to first order. Let \(z_i=\dot U_i,\ m_i=\langle\dot w\rangle_i\). The first law gives \(\dot M^*=0\). Differentiating (5)–(7) and using \(\dot S_i/S_i=-m_i\) yields the fixed-background-multiplier Hessian
\[
 \frac{\mathcal E}{c_0}
   =\underbrace{z_L\dot g+z_R\dot d+m_L\dot l+m_R\dot k}_{K}
      -l\operatorname{Var}_L(\dot w)-k\operatorname{Var}_R(\dot w).       \tag{8}
\]
The terms containing accelerations of the charges cancel in \(\ddot M^*-\sum T_i\ddot S_i^*-c_0\sum\omega_i\ddot j_i\). The derivatives of the means, including those from moving endpoints, also cancel. The last squares from \(\langle e^w\rangle_i\) give precisely the two variances. A negative upper bound on \(K\) suffices.

*[Omitted from this document: thermal_diring.md lines 94–127: the section "Cover of the entire curve", a separate certificate for the equal-temperature curve only. The common-speed certificate of II.1 covers that curve as well.]*

*[thermal_diring.md, lines 128–134: the heading and the first three paragraphs of the section "From the Hessian to smooth vacuum perturbations"]*

## From the Hessian to smooth vacuum perturbations

The balanced geometry is analytic on the Weyl interior, has maximal \(t=\mathrm{constant}\) slices with axial shift and the time–angle reflection. The source's ordinary torus axes and nondegenerate horizons have the local polar and bifurcation charts. The auxiliary points are removed by the two square-root relations above also off balance. The two-soliton determinants give (g^{tt}<0) in the open exterior and on its ordinary and auxiliary axes. Axial shift, asymptotic flatness and the lapse at the two simple horizons imply that each constant-time surface is Cauchy in this exterior. [Metric inequality and horizon-end argument](diring_causality.md)

Formula (7) initially uses weak data on the axes. Here are the steps that produce smooth variations with the same strict sign. Fix the rod endpoints by translations in disjoint Weyl neighborhoods; the regular squared polar radii are proportional to \(|\zeta-a_i|\pm(z-a_i)\). In the locally regular period charts of the source, the seed functions are smooth in the squared radii after axial powers are factored out. On an ordinary axis \(w-U_i=O(R)\) in the collapsing radius, also at a horizon pole by the square-root expansion of (6). Only the axis–axis corner at \(a_7\) can have a boundary step. There its bounded angular limit has derivative \(O(1/R_c)\) in physical radius \(R_c\). The adjusted metric and its parameter derivatives have local \(H^1\) regularity in four spatial dimensions. Axis tube fluxes vanish by bounded first derivatives away from that corner; the corner surface measure is \(O(R_c^3)\). The leading flat-end metric perturbation is \(O(R^{-2})\). These estimates also permit the two differentiations of the stationary ADM multiplier functional giving (8). [Weak regularity and the constraint projection](detailed_proofs.md#612-from-the-sign-to-smooth-vacuum-data) · [Original regular rod charts](https://arxiv.org/abs/0706.1231)

On the ordinary doubled slice approximate each metric tangent by smooth even equivariant tensors in \(\|\nabla q\|_2+\|q\|_4\), cutting off the end, and keep its divergence-free angular current variations fixed. These densities are smooth when converted with the balanced reference metric: a collapsing circle contributes its volume factor, its own axial row contributes two further powers of radius, and its radial shift derivative one further power. At a bifurcation cut the shift is constant up to terms quadratic in normal distance. The smooth reconstructed momenta converge in \(L^2\). The scalar constraint defects tend to zero in the dual homogeneous \(H^1\) norm by the scalar-curvature divergence identity. Solving \(6(-\Delta+|K_{ab}|^2)\varphi=\mathrm{source}\) on the double with zero end values corrects these defects. Its Dirichlet form is coercive in the gradient norm. The canonical ADM multiplier Hessian is continuous in these norms after integration by parts; the lapse vanishes at each cut and the cut traces are controlled in \(L^2\). Thus the four-charge row rank and the negative sign both persist for sufficiently accurate simultaneous approximations of a tangent basis. In particular one can remove the small area errors by smooth **constraint** directions even where balanced stationary directions alone have insufficient rank. The first law then fixes the mass variation to zero, canceling the isotropic leading mass term of the conformal correction at infinity. This leaves the \(O(R^{-3})\) metric falloff and \(O(R^{-4})\) momentum falloff required for the energy estimates. Reflection preserves minimality of each cut, and its area form can be fixed by a tangential gauge. The smooth Hessian is the canonical energy of the resulting data. The nonlinear conformal constraint and the four-charge implicit function theorem at these smooth full-rank seeds give the exact fixed-charge lower-mass data asserted above [not included]. This construction keeps both independent individual spins as fluxes. [Smoothing and nonlinear realization](detailed_proofs.md#612-from-the-sign-to-smooth-vacuum-data) · [Two-bifurcation-cut canonical energy](detailed_proofs.md#452-constrained-variations-of-exact-vacuum-data) · [Canonical energy identity](https://arxiv.org/abs/1201.0463)

*[Omitted from this document: thermal_diring.md lines 135–154: the rest of that section and of the document. Lines 136–140 are the passage from negative energy to growth (collar cutoffs and kinetic pairing, the Prabhu–Wald-type exponential lower bound, and the growing mode via §112), which is not claimed; lines 142–154 are the run's checks on the equilibrium curve, its literature search and the commands.]*


## II.3 Individual charges, two-cut canonical energy, harmonic adjustment and smoothing (`detailed_proofs.md`)

*[detailed_proofs.md, line 1 (title)]*

# Supplementary derivations for PC-007554

*[Omitted from this document: detailed_proofs.md lines 2–3079: §§1–43 of the run's supplement (Myers–Perry, rings, Saturns and other families).]*

*[detailed_proofs.md, lines 3080–3160: §44 complete, and §45 up to the end of §45.2. These sections are written for black Saturns; they are included for the individual Komar charges (§44.1), the horizon structure and the homology lemma (§44.2), the conformal family (134) (§44.3), the strict stability of the minimal cuts (§45.1), and the two-cut first law (136) and canonical-energy identity (§45.2). Their black-Saturn statements are not claimed]*

## 44. Individual Komar charges and the two-horizon settling obstruction

For every fold of §43 [not included] there are arbitrarily small smooth, exact, biaxisymmetric vacuum perturbations for which the two horizon homology classes have **separate** area lower bounds strictly exceeding those of the fold for every compact cut in its respective class. Under nondecrease of each component's event-horizon area, these data cannot settle with two persisting components to a regular nondegenerate stationary vacuum endpoint with the ordinary black-Saturn interval pattern. The final mass can be arbitrary. The statement applies to the standard globally hyperbolic exterior and Weyl reduction described below. It gives an obstruction to asymptotic settling, including at folds whose total spin tends to zero by (132) [not included].

### 44.1. What the symmetry conserves, and which endpoints are compared

For an exact axial Killing field $\Phi$ in vacuum, $d{*}d\Phi^\flat=0$ by the Killing identity. Thus $(16\pi G_5)^{-1}\int_S{*}d\Phi^\flat$ is constant on each oriented homology class of horizon cuts, including during biaxisymmetric time evolution. The two axial generators give **four** such horizon charges for a Saturn. The sums give the two ADM angular momenta. For a small perturbation preserving both rotations it is meaningful to keep a vanishing central Komar spin even if the central horizon is dragged by the ring. Individual Komar masses do not follow from this argument in a nonstationary spacetime. [Komar integrals and dragging](https://arxiv.org/abs/hep-th/0701035)

For completeness, at these four fixed charges the Elvang–Figueras comparison covers the full ordinary rod pattern. Use the stationary biaxisymmetric vacuum class of Khuri–Weinstein–Yamada, with complete stationary orbits, globally hyperbolic domain of outer communications and an acausal spacelike slice as in their Theorem 1. The successive rods are $\phi,R,\phi,H,\psi$, with positive lengths $B,D,H_0$ for the three finite rods in this order. Here $H_0$ denotes a rod length, distinct from the area ratio $h$. There are no axis–axis corners. The rod vectors, endpoints, and twist constants on the axes fix the reduced harmonic map and, with flat-end normalization, the metric. Consecutive twist constants differ by the two Komar spins of the intervening horizon. The uniqueness part allows comparison *before* imposing elementary flatness on the bounded axis. [Harmonic-map theorem, §§1, 6–7](https://arxiv.org/abs/1711.05229)

To realize the required data, temporarily allow a cone angle on that axis. Put $X=L^2>H_0+D+B$ and take the unbalanced $\bar c_2=0$ Elvang–Figueras solution with $x=1-H_0/X$, $y=1-(H_0+D)/X$, $z=1-(H_0+D+B)/X$. These are normalized rod positions. The axis-removing choice of $c_1$ at the auxiliary point is imposed. The pre-balance Komar formula gives
$$
 \frac{2G_5^2J^2}{\pi^2}=X^2\frac{(X-H_0-D)(X-H_0-D-B)}{X-H_0}.               \tag{133}
$$
Its right side increases strictly from zero to infinity, as seen by logarithmic differentiation. The other three Komar integrals vanish. Consequently every set of three finite lengths with these charges has exactly one such comparison map. For clarity, the axial Gram matrix of this candidate is positive in the open orbit half-plane. For $\bar c_2=0$ the $g_{\psi\psi}$ positivity calculation of Chruściel et al. uses $c_1$ fixed at the auxiliary point and the strict rod inequalities. In the expression proportional to $M_0\rho^2-c_1^2M_1\mu_1^2$, exclusion of a zero for $\rho>0$ uses only the ordered $\mu_i$. The other diagonal entry is $G_x>0$. At rods the orbit coefficients have the ordinary axis zeros and positive finite complementary coefficients, as follows also from their axis expansions in ordered differences. A finite conical factor changes the ratio of the shrinking circle to normal distance, leaving the leading powers of these coefficients intact. At the poles use the two squared radii $\sqrt{\rho^2+(z-z_i)^2}\pm(z-z_i)$ in the Weyl plane, as in §29 [not included]. Matching axis twist values and the rod vectors then gives bounded distance of the maps through each rod and pole, with the distance tending to zero at the flat end. Equivalently these are the prescribed singularities in the harmonic-map theorem. Reconstruction fixes the remaining base conformal factor at infinity. For a regular candidate the cone angle must be $2\pi$, which is precisely (130) [not included]. This argument covers endpoints in the specified rod sector irrespective of their initial parametrization. Extra rods and degenerate horizons are outside the comparison. [Unbalanced periods and charges](https://arxiv.org/abs/hep-th/0701035) · [Metric coefficients, horizon and axis expansions](https://arxiv.org/abs/1007.3668)

### 44.2. The two individual minimum areas on the bridge

On a balanced background take the stationary time slice $E$ from the two bifurcation surfaces $B_H,B_R$ to the physical infinity. Its double $\Sigma$ has two ends and two throats. The spatial metric $g$ is even across each throat. Its second fundamental form $K_{ab}$ has only mixed axial–polar components and is trace free. Near each nondegenerate horizon one may use $u^2=\tilde r-r_+$ in the Kerr-type charts of the smoothness paper, including the regular polar charts at the rod endpoints. The intrinsic tangential metric is smooth even in $u$, the spatial radial coefficient is regular positive, the lapse $N$ vanishes linearly, and the shift is axial, equal to $-\Omega_i\partial_\psi+O(u^2)$. The stationary ADM formula for $K$ gives smooth extension to the double by minus its pullback under reflection. In particular the fixed sets are totally geodesic in $g$ and both null expansions vanish there. These local extensions can be made at the two disjoint rods independently. [Exterior and horizon regularity, §§5–6](https://arxiv.org/abs/1007.3668) · [Horizon data](https://arxiv.org/abs/hep-th/0701035)

Here is a check on the exterior causality needed for minimization. Positivity of the axial Gram matrix makes the stationary $t$ temporal. In the open exterior write the metric in lapse–shift form. Along any causal curve parametrized by $t$, the speed after adding the shift has spatial norm at most $N$. In an invariant Gaussian collar the shift has zero normal component. If $u$ denotes the distance to the horizon within $E$, $|du/dt|\le N\le C u$ uniformly, including at an axis. A causal curve thus cannot reach either horizon in a finite interval of $t$. At large radius its radial speed is bounded by the asymptotically flat estimates. In between, spatial speed is bounded on the compact remainder in smooth charts, with regular rotational axes included. A causal curve with a finite time endpoint therefore has a limit in the exterior and extends. This proves that the $t$ slices are Cauchy for the exterior cylinder used here. Its stationary asymptotic estimates are uniform and it is vacuum. The theorem excluding compact future weakly trapped submanifolds in a globally hyperbolic domain of outer communications applies. In particular there is no compact invariant minimal hypersurface in its open time slice, since the tangential trace of $K$ on any such surface vanishes. This last conclusion requires the shift and $K$ structure, not a sign of a thermodynamic Hessian. [Trapped-surface invisibility, §6](https://arxiv.org/abs/0808.3233) · [Identification of the Saturn exterior](https://arxiv.org/abs/1007.3668)

**Homology lemma.** In $\Sigma$ each $B_i$ is the unique area-minimizing integral cycle in its own oriented compact homology class. The individual throats need not separate the two ends. To prove the lemma, first truncate a single exterior $E$ at a large strictly mean-convex sphere. Its three boundary components have only the oriented sum as a relation among their fundamental classes, by the boundary map on the relative fundamental class of the connected orientable compact exterior. In particular $[B_H]$ and $[B_R]$ are independent there.

Minimize in $[B_i]$ in the truncated exterior, allowing contact with either horizon. Here are details of the symmetry and boundary issues. Attach a short collar behind each boundary and require a competing set to equal the whole collar behind $B_i$ and the empty set behind the other two. Its perimeter counts any interface at the old boundaries. This cut problem has the same infimum as the compact integral-cycle problem. Indeed a homologous cycle differs from $[B_i]$ by the boundary of a top-dimensional integral current of compact support. Its integer multiplicity, after adding the indicated collar values and choosing orientation, is a function of bounded variation with distributional boundary the cycle. Truncation to $[0,1]$ does not increase total variation and yields the characteristic function of an admissible set. Conversely each such set gives a cycle. Among minimizers select one of largest enclosed volume by compactness. Subadditivity of perimeter for union and intersection makes it outermost and invariant under both rotations. A large sphere and its neighboring strictly mean-convex spheres keep the minimizing interface off the truncation boundary. Exhaustions give the same assertion for any compact competitor. More explicitly one can first minimize on a larger truncation and apply the maximum principle to the end-radius maximum. Moving the outer truncation outward cannot create a new minimizing component at a larger radius.

A minimizing interface is smooth in spatial dimension four. At either horizon one may test a local oriented-current competitor in the double by folding it back to $E$. Folding is 1-Lipschitz in $g$, so local minimizing regularity holds there as well. A contact from one side with the closed minimal $B_j$ makes that component coincide by the maximum principle. Any remaining component would be compact, invariant, and minimal in the open exterior, already excluded. The class and the boundary values therefore give just $B_i$. The outermost minimizing set fills only the designated attached collar, hence every minimizing set is the same. If a minimizing integer-multiplicity competitor had additional nonconstant levels, their variations would add positive perimeter by the coarea formula. Thus the conclusion also holds for integral cycles. These uses of codimension-one regularity are in the dimension range of the minimal-boundary results used in §8 [not included]. [Minimal-boundary compactness and regularity](https://arxiv.org/abs/0705.1128)

Finally fold *both* halves of $\Sigma$ onto $E$ by the identity and the reflection. The pushforward of any compact integral cycle in $[B_i]$ remains in $[B_i]$ and its area cannot increase. This proves the lower bound on the double. If equality holds, the pushforward is $[B_i]$ and there is no mass cancellation. Since the preimage of $B_i$ is just $B_i$, the original minimizing cycle is $[B_i]$ with multiplicity one.

### 44.3. Exact perturbations and the area theorem

On that double solve the four-spatial-dimensional conformal constraint of §8.2 [not included], now with the **same** constant $1+\epsilon$ at both ends:
$$
 \widehat g=\Psi^2g,\quad \widehat K=\Psi^{-2}K,\qquad
 \Delta_g\Psi-\tfrac16|K|^2(\Psi-\Psi^{-5})=0.                               \tag{134}
$$
The weighted isomorphism for $\Delta_g-|K|^2$ and the implicit function theorem used in §8 [not included] apply on this smooth two-ended manifold. For example subtract the constant $1+\epsilon$ and use weight $-3/2$. The remaining source is integrable with differentiated asymptotically flat decay. A spatial dilation at each end restores the common asymptotic Cartesian normalization. The solution is invariant under the rotations and under interchange of the two copies by uniqueness. Each $B_i$ remains totally geodesic with vanishing two null expansions at *every* $\epsilon$. For $\epsilon>0$ the maximum principle gives $\Psi>1$ at every finite point. Its derivative $v=\partial_\epsilon\Psi|_0$ is strictly positive as the solution of $(\Delta_g-|K|^2)v=0$ tending to one at both ends. The factor in each axial flux $K_{ab}\Phi^a n^b dA$ is $\Psi^{-2}\Psi^{-1}\Psi^3=1$. Thus the four charges stay fixed exactly. [Conformal constraints and weighted inverse](https://arxiv.org/abs/gr-qc/0307117)

For any compact oriented cut $S_i$ in the class of $B_i$, the homology lemma gives
$$
 A_{\widehat g}(S_i)=\int_{S_i}\Psi^3\,dA_g>A_g(B_i).                         \tag{135}
$$
If the two physical event-horizon cuts on the initial slice are in these classes and persist separately with nondecreasing areas, then $h_{\rm final}>h$ and $r_{\rm final}>C(h)$ at a fold. The conserved Komar fluxes and strict decrease of $C$ contradict $r_{\rm final}\le C(h_{\rm final})$. This comparison uses neither a mass-loss estimate nor a choice of a branch for the endpoint. It leaves open evolution with horizon merger, loss of the specified endpoint structure, or failure of regular settling.

## 45. A mass defect on one side of every black-Saturn fold

At each $h>0,J>0$ and all $p=\kappa_3$ sufficiently close to $z_f(h)$ with $p>z_f(h)$, there are arbitrarily small smooth exact biaxisymmetric vacuum perturbations at the same four individual Komar spins and the same two minimum areas, with **strictly smaller ADM mass**. Their tangent has zero linearized mass, zero individual area and spin variations, and strictly negative gravitational canonical energy. If the two event-horizon components persist in the given classes with nondecreasing areas and the final mass does not exceed the initial ADM mass, these data cannot settle to a nearby stationary solution in the rod sector of §44. At the fold itself the charge-preserving stationary tangent changes $T_R$ to first order and is physically nontrivial. The mass-defect result holds on an open side of the fold for each fixed central area, without requiring thermodynamic equilibrium of the two horizons.

### 45.1. Persistence of the minimum areas

We give details because a fixed-total-charge entropy Hessian would allow transfers of both area and angular momentum between horizons. Write $L_B$ for the Riemannian minimal hypersurface Jacobi operator on either $B_i$, normalized so the change of outward mean curvature under normal displacement $f$ equals $L_B f$. The homology lemma gives nonnegative lowest eigenvalue. In fact it is strictly positive. The following is a local version of the bifurcation-surface stability argument of Hollands–Wald, including the exterior step needed for this application. [Horizon stability operator, §2.1](https://arxiv.org/abs/1201.0463)

If the eigenvalue were zero, its positive principal eigenfunction $f$ would be invariant by simplicity. Write the outward spatial unit normal as half the sum of a future-outward and a past-outward null normal, normalized by the future slice normal. The outgoing expansion of an invariant section in the slice equals its mean curvature. Its first variation along $f$ times the spatial normal vanishes by $L_B f=0$. The variation along the future-outward null normal weighted by $f$ also vanishes because all cuts of the future Killing horizon have zero outgoing expansion. It follows by linearity that the outgoing expansion has zero derivative along the outward past horizon displacement weighted by $f$. The expansion at the original surface is zero, so changing the smooth normalization of the null vector has no effect on this conclusion.

Take cuts displaced by affine distance $s f$ on the past horizon. The Killing boost about *this* bifurcation surface maps $s$ to $bs$ for $b>0$. Normalize the outgoing null normal of a cut by its scalar product with the affine past generator, which scales by $b$ under this map. Thus the outgoing expansion at $bs$ equals $b$ times that at $s$ after Killing transport. Its zero derivative at zero implies zero expansion on every sufficiently small such cut. Its future-outward null geodesics meet the original stationary slice just outside $B_i$. In regular null normal coordinates the cut starts on the past horizon at one coordinate zero and the other of order $s f$. The slice is spacelike through their common origin and meets the outgoing congruence transversely at affine parameter of order $s f$. Compactness and smoothness give an embedded cut before a caustic for small $s$. Raychaudhuri in vacuum makes its outward expansion nonpositive. It would be an invariant enclosure of $B_i$ in a collar with outward mean curvature nonpositive.

Such an enclosure is impossible here. If it is minimal, it is a compact weakly trapped surface in the open exterior. Otherwise a short smooth mean curvature flow with velocity $-H\nu$ gives a strictly mean-concave enclosure by the strong maximum principle for the scalar parabolic mean-curvature equation with bounded zeroth-order term. Minimize the perimeter of enclosures of that surface toward a large mean-convex sphere, prescribing the inside behind it and the outside at the sphere, as in §44.2. Strict mean concavity forbids contact from the outside at the inner obstacle by outward first variation and the barrier principle. The contact principle again forces a component meeting the other throat to coincide with it. There must be a free component enclosing the inner obstacle, since its boundary class cannot be represented by the other throat alone. An outermost winner is again invariant and minimal in the open exterior, a contradiction. This proves strict positivity separately for both components.

In (134) both $B_i$ stay exactly minimal by reflection. Their individual minimizing property persists for all sufficiently small parameter changes in the smooth stationary-plus-conformal family. To see this, confine minimizing integral cycles to a fixed compact set by the strictly mean-convex large spheres on both ends. Integral-cycle compactness, lower semicontinuity and the competitor $B_i$ give convergence to the unperturbed minimizer with convergence of mass. The class is fixed under the identifications (flat convergence in the compact region preserves the integral class, equivalently use small isoperimetric fillings). Uniqueness in §44.2 makes the limit $[B_i]$. Local area monotonicity on a ball centered on a minimizing cycle gives a uniform positive mass on any fixed smaller ball. Thus mass convergence forces the supports into any fixed neighborhood of $B_i$. In a collar, displace $B_i$ by signed multiples of its positive Jacobi eigenfunction to foliate it. The mean curvature in the direction of increasing leaf parameter has its sign, uniformly for the sufficiently close metrics, by strict positivity and the continued exact minimality. Projection of the leaves back to $B_i$ along their normal trajectories pulls the $B_i$ area form back to a closed calibration of comass at most one. Indeed each leaf area element changes along the trajectories at rate positive normal speed times the signed mean curvature, so its ratio to the central element is at least one on either side. Every cycle in the collar in this class therefore has area at least that of $B_i$. This proves the asserted persistence and identifies the two smooth area functions to be fixed below. [Minimal hypersurface estimates](https://arxiv.org/abs/0705.1128)

### 45.2. Constrained variations of exact vacuum data

Take (134) on the stationary surfaces parametrized by $(h,p)$ at fixed $J$. At $\epsilon=0$ its area derivatives at each fixed throat are $3\int_{B_i}v\,dA>0$. Use the stationary $h$ parameter to keep the *perturbed* central area at its chosen value. This is possible by the implicit function theorem, since its normalized derivative in stationary $h$ is one. Denote the remaining independent coordinates by $(p,\epsilon)$. Along $\epsilon=0$ they give the selected fixed-$h$ stationary curve. At fixed actual central area, the $\epsilon$ derivative of the ring area ratio is positive because it equals the positive conformal derivative of the ring ratio minus $r_h$ times the positive conformal derivative of the central ratio. Section 43.1 [not included] proves $r_h<0$ at fixed $p$. Write $S=A_R/(4G_5)$, $m=M_{\rm ADM}$ and $T=T_R$.

For arbitrary biaxisymmetric linearized vacuum data at a stationary background the first law on this physical exterior is
$$
 \delta M=\sum_{i=H,R}\left(T_i\delta S_i+\sum_a\Omega_i^a\delta J_{ia}\right).        \tag{136}
$$
One can obtain it by applying the vacuum Hamiltonian boundary identity to the single global stationary Killing field $t$. At each separate inner boundary write $t=k_i-\Omega_i^a\Phi_a$. The fixed $k_i$ vanishes there and its binormal derivative supplies $\kappa_i\delta A_i/(8\pi G_5)$. The axial part supplies the variation of the individual Komar integral. Contraction of the symplectic potential with a vector tangent to the cut pulls back to zero. The boundary at infinity gives the ADM variation. No common horizon generator enters this calculation. [First-law and variational identities](https://arxiv.org/abs/1201.0463) · [Black-Saturn first law](https://arxiv.org/abs/0705.3697)

In particular $m_p=T S_p$ and $m_\epsilon=T S_\epsilon$ hold **on the stationary curve**, including for the transverse conformal derivative. Since $S_\epsilon>0$, choose a further curve $\epsilon(p)$ keeping $S$ exactly constant through any chosen stationary point. There $\epsilon'=-S_p/S_\epsilon$ and $dm/dp=0$. Twice differentiating with the background multiplier held fixed gives
$$
 \left.\frac{d^2m}{dp^2}\right|_{S_H,S_R,J_{ia}}
 =-T_p S_p+\frac{S_p^2}{S_\epsilon^2}(m_{\epsilon\epsilon}-T S_{\epsilon\epsilon}).     \tag{137}
$$
For example $m_{p\epsilon}-T S_{p\epsilon}=T_pS_\epsilon$ follows by differentiating (136) along the stationary backgrounds. The corresponding pure $p$ derivative gives $T_p S_p$, and the terms with $\epsilon''$ cancel. The last coefficient of $S_p^2$ stays bounded smoothly near each fixed fold. There $S_p=0$, $S_{pp}<0$ and $T_p<0$ by §43 [not included]. Thus (137) is strictly negative just above $z_f(h)$. This proves the mass defect, with both areas and all four spins held fixed on exact data.

For the canonical-energy statement, keep the two cuts at fixed coordinate surfaces. Tangential diffeomorphisms can hold their area forms fixed since their total areas are fixed independently. Choose regular orthonormal normal frames for the perturbed metrics at each cut identified with the background frames, using independent collar gauges. The horizon-expansion conditions are satisfied since the data have zero expansions at both cuts. In the second variational identity for the fixed global $t$, the same local decomposition as in (136) applies in each boundary integral. The Noether charge of $k_i$ integrates to $\kappa_i A_i/(8\pi G_5)$ in these frames because $k_i=0$ on the cut and its fixed normal-plane boost derivative has magnitude $\kappa_i$. The tangent axial Noether charge gives the Komar term. The contraction of $t$ with the symplectic potential again vanishes on the cut. The boundary at infinity gives $\delta^2M$. Thus the exterior canonical energy $W(\delta g,\pounds_t\delta g)$ equals $\delta^2M-\sum_i (T_i\delta^2S_i+\sum_a\Omega_i^a\delta^2 J_{ia})$ in this gauge. On the constructed family this is (137). Neither the positive kinetic-energy theorem nor an exponential-growth theorem for a connected horizon is invoked for the Saturn. [Covariant second variation, §2.3](https://arxiv.org/abs/1201.0463)

For an endpoint close to the chosen fat-side background, $(S_H,S_R)$ are stationary coordinates at the fixed individual spins since $S_p\ne0$. Equation (136) gives positive partial derivatives $T_H,T_R$ of the stationary mass with respect to these two coordinates. Nondecrease of the component areas in the indicated classes requires each endpoint entropy to be at least the corresponding initial minimum entropy. The endpoint would consequently need at least the background mass, exceeding the perturbed initial mass. This is the claimed local settling obstruction. Section 46 [not included] uses additional evolution and kinetic estimates to prove exponential linear growth. A separated mode frequency and the nonlinear end state remain open.

*[Omitted from this document: detailed_proofs.md lines 3161–3963: the two closing paragraphs of §45 (Saturn literature, and a check of §41) and §§46–60 (among them §46, exponential growth for Saturns, which is not claimed).]*

*[detailed_proofs.md, line 3964: the heading of §61]*

## 61. A vacuum energy test from the finite rotation axis

*[Omitted from this document: detailed_proofs.md line 3966: the introduction of §61. It announces exponential instability of fat rings and Saturns in §§62–63, which is not part of this submission.]*

*[detailed_proofs.md, lines 3968–4021: §61.1 complete, and §61.2 up to its last paragraph]*

### 61.1. Harmonic adjustment of the orbit metric

Use normalized $2\pi$-periodic axial coordinates and the stationary Weyl coordinate $\rho=\sqrt{-\det g(T,\Phi_1,\Phi_2)}$, where the determinant is of the three-field Gram matrix. In the exterior write the induced spatial metric as $\sigma_{ab}dx^a dx^b+F_{IJ}d\phi^I d\phi^J$, $\sigma=e^{2\gamma}(d\rho^2+dz^2)$. Its maximal extrinsic curvature has only mixed components. Absorb the common ADM normalization in $j_I^a=\sqrt{\det h}\,h^{ab}K_{bI}$. The momentum constraint is $\partial_a j_I^a=0$. Use the explicitly unbalanced stationary solutions close to each regular background, with no change of the end periods. Their finite axis has elementary-flatness ratio $e^u$ (circumference divided by $2\pi$ times proper radius). The semi-infinite axes have ratio one. Denote the finite axis length in $z$ by $b$, the horizon rod lengths by $l_i$, their areas by $A_i$ and temperatures by $T_i=\kappa_i/(2\pi)$. Use $S_i=A_i/(4G_5)$, $c_0=\pi/(2G_5)$. The stationary rod area density per unit $z$ is $(2\pi)^2/\kappa_i$ since $N=\rho/\sqrt{\det F}$ and $e^{-\gamma}\partial_\rho N=\kappa_i$ at the horizon. In particular $T_i S_i=c_0 l_i$. [Unbalanced ring metric and charges](https://arxiv.org/abs/1108.1849) · [Unbalanced Saturn metric and charges](https://arxiv.org/abs/hep-th/0701035)

Let $f$ be harmonic on the upper Weyl half-plane, one on the finite axis, zero on the semi-infinite axes and at infinity, with zero normal derivative on every horizon rod. Each $f_i$ denotes its trace on rod $i$. Brackets and $m_i=\langle f_i\rangle_i$ are averages in $z$ over that rod. Here $0\le f\le1$. For one horizon with endpoints $a_1<a_2$ and finite-axis right endpoint $a_3$, set $\zeta=z+i\rho$, $d^2=(a_3-a_2)/(a_3-a_1)$ and $w=\sqrt{(\zeta-a_2)/(\zeta-a_1)}$ in the first quadrant. Even reflection about the imaginary $w$ axis reduces $f$ to the upper half-plane harmonic measure of $[-d,d]$. At $z=a_1+l\xi$ on the horizon,
$$
 f_B(\xi)=\frac2\pi\arctan\!\left(d\sqrt{\frac{\xi}{1-\xi}}\right),
 \qquad m=\int_0^1 f_B(\xi)d\xi=\frac{d}{1+d}.                         \tag{195}
$$
For the integral, integrate by parts and set $\xi=\sin^2\theta$. For two horizons $[a_1,a_2],[a_3,a_4]$ with the finite axis between them, take the real part of a primitive with derivative $iC/\sqrt{\prod_{j=1}^4(\zeta-a_j)}$, choosing the square roots from the upper half-plane. It is constant on each axis and has zero normal derivative on the horizons. The primitive has the same real limit at both infinities since its derivative is $O(\zeta^{-2})$. An additive constant and $C$ give the required values. The traces increase from zero to one on the left rod and decrease from one to zero on the right. Their derivatives in magnitude are proportional to $|\prod(z-a_j)|^{-1/2}$. These formulas give uniqueness by reflection and the maximum principle, and smooth parameter dependence for distinct endpoints.

Keep $F$ and the **densities** $j_I^a$ fixed and replace $\sigma$ by $e^{2uf}\sigma$. Then $K_{aI}$ stays fixed because $\sigma_{ab}/\sqrt{\det\sigma}$ is unchanged. Its squared norm scales by $e^{-2uf}$. In the block scalar curvature, all base-gradient contractions and the base Laplacians of the fiber coefficients scale by $e^{-2uf}$, since the base has dimension two. Its own scalar curvature changes to $e^{-2uf}(R_\sigma-2\Delta_\sigma(uf))$. The full scalar and momentum constraints therefore hold off the axes and through the interiors of the reflected throats. The finite axis now has unit elementary-flatness ratio. Each horizon rod is totally geodesic by reflection. The individual Komar fluxes stay fixed under this change.

Write $S_i^*,M^*$ for the adjusted areas in entropy units and ADM mass, and $M_0$ for the original unbalanced ADM mass. Their exact expressions are
$$
 S_i^*=S_i\langle e^{uf_i}\rangle_i,\qquad
 M^*=M_0+c_0\left(b+\sum_i l_i m_i\right)u.                           \tag{196}
$$
In fact the Poisson integral gives $f=\rho(b+\sum l_i m_i)/(\pi |\zeta|^2)+O(|\zeta|^{-2})$ at infinity, with differentiated remainder. In the leading flat polar coordinates $|\zeta|=R^2/2$, $\rho/|\zeta|=\sin2\theta$. The spatial perturbation there is $2uf(dR^2+R^2d\theta^2)$, up to $O(R^{-4})$ in orthonormal components. The radial ADM integrand is $-2u\partial_R f+4uf/R$. The area of the unit three-sphere is $2\pi^2$ and the average of $\sin2\theta$ is $\pi/4$. Substitution gives (196). The Lipschitz angular behavior of this end at the axes suffices for its surface integral.

On the original stationary families the unbalanced first law at fixed angular momenta is $dM_0=\sum_i T_i dS_i-c_0 b\,du$. The verifier differentiates the source formulas at arbitrary unbalanced parameters, including both angular-velocity terms for the doubly spinning ring. For the Saturn only the fixed-$J$, zero-central-spin subfamily is needed. At a balanced background take a parameter tangent with $\dot S_i^*=0$ and $\dot J_{iI}=0$. Then $\dot S_i/S_i=-m_i\dot u$ and $\dot M^*=0$. The stationary-multiplier Hessian on this tangent is
$$
 \mathcal E = c_0\dot u\left[\dot b+\sum_i m_i\dot l_i
                         -\sum_i l_i\operatorname{Var}_i(f_i)\dot u\right].
                                                                          \tag{197}
$$
To check the cancellation, differentiate the fixed-spin first law, (196) and $T_iS_i=c_0 l_i$. In $\ddot M^*-\sum T_i\ddot S_i^*$ the coefficients of $\ddot u$ cancel. The terms with $\dot m_i$ also cancel. The entropy constraint gives the remaining quadratic term $-c_0\sum l_i(\langle f_i^2\rangle_i-m_i^2)\dot u^2$. All statements at fixed spins can be computed along a curve holding them exactly fixed. Sections 62–63 [not included] give such local charge charts. Hence the strict algebraic test
$$
                 \dot u\left(\dot b+\sum_i m_i\dot l_i\right)<0         \tag{198}
$$
implies a negative Hessian even without evaluating the variances. A conically singular off-equilibrium ring supplied a mechanical test in earlier work. Formula (197) includes both the adjustment of the orbit metric and the change of the horizon areas. [Earlier radial mechanism](https://arxiv.org/abs/hep-th/0608076) · [Exact differential checks](check_conical_signs.py) [not included]

### 61.2. From the sign to smooth vacuum data

We justify using (197), including at the corner where two different axes meet on a single-ring slice. Work on the ordinary reflection double of the *balanced* background and use one exterior for the mass and horizon functional. Identify nearby rod endpoints by translations in the Weyl coordinates in disjoint neighborhoods of the endpoints, extending these identifications smoothly away from the rods and using identity at infinity. The squared polar coordinates at an endpoint are proportional to $|\zeta-a|\pm(z-a)$. The translations match these coordinates. Horizon-normal coordinates can be reflected across each cut. In these charts the original unbalanced fields have smooth coefficients in the squared collapsing radii after their axial powers are removed. A finite cone ratio changes the leading coefficient for the collapsing circle. This follows directly from the C-metric coordinates $1\mp x$ and $y-y_h$ or $-1-y$ in the ring metric. For Saturns one can use $\rho=st$, $z-a=(t^2-s^2)/2$ locally: the corresponding soliton potential is $s^2$, the potentials of the other endpoints are smooth nonzero or $s^2t^2$ times smooth nonzero factors. The base pole $1/(s^2+t^2)$ cancels the base-coordinate Jacobian. The phantom point is removed by the same $c_1$ condition also off balance. These are the usual local rod regularity expansions with the original finite-axis period allowed. [Ring charts](https://arxiv.org/abs/1108.1849) · [Saturn charts and pole cancellations](https://arxiv.org/abs/1007.3668)

At an ordinary axis of circle radius $s$, $f=f_{\rm axis}+O(s)$ on compact subsets. At an axis–horizon endpoint $f$ has a convergent expansion in $\sqrt{\zeta-a}$, with constant real part on the axis and even reflection across the horizon. The difference from the adjacent axis value is $O(s)$ there too, and the derivatives in the regular quadrant are bounded. Thus the adjusted metric is Lipschitz in ordinary Cartesian charts along those axes. In differentiating a radial projector there is a factor $1/s$, which is multiplied by the $O(s)$ difference between the radial and collapsing angular metric coefficients. At an axis–axis corner let $R_c=(s^2+t^2)^{1/2}$. The jump in Dirichlet data gives a constant times $\arg(\zeta-a)$ plus a smooth harmonic term. Its derivatives cost at most $C/R_c$ in a physical orthonormal frame. Near either adjacent axis the difference from its prescribed value is bounded by $Cs/R_c$ or $Ct/R_c$, respectively. These bounds again control derivatives of the frame projectors. The metric and its inverse are bounded near the corner and its first derivatives are $O(1/R_c)$. The same bounds apply to the first two parameter derivatives at fixed moving-endpoint charts. In four spatial dimensions the squared derivative has finite integral there. There is no distributional scalar-curvature source from an axis: outside a corner ball the small axis tube has surface measure $O(s)$ per bounded longitudinal volume and bounded first derivatives. At the removed corner the surface measure is $O(R_c^3)$. Its first-derivative flux is $O(R_c^2)$. These estimates also hold under two parameter differentiations. In contrast, leaving an uncompensated cone would retain a finite axis contribution.

Here are details of the smoothing and constraint projection. Let $q$ be the weak spatial-metric tangent and retain the variation $\delta j$ from the stationary seeds. The reference mixed tensor obtained by raising and lowering $\delta j$ with the **smooth balanced metric and density** is smooth. To verify this at a boundary, the stationary current is proportional in base coordinates to
$$
      \sqrt{\det\sigma}\,\sigma^{ab}\sqrt{\det F}\,F_{IJ}
                               \partial_b N^J/N .
$$
Each collapsing circle of radius $s$ supplies a volume factor $s$, its own angular row supplies $s^2$, and a radial derivative of the smooth shift coefficients supplies $s$. At a two-axis corner there is one volume factor for each circle with the corresponding factors for the row and differentiation index. In the square-root endpoint coordinates the base conformal density times its inverse is the identity. At a horizon the shifts are their constant values plus squared normal distance times smooth functions, and the single zero of $N$ gives the usual even normal and odd tangential components of $K_{aI}$. These expansions persist for parameter derivatives with endpoints fixed and under smooth equivariant changes of chart. They give precisely the parity and axial factors of a smooth mixed tensor with the reference metric; the function $f$ does not enter this current. In the end the reference tensor is $O(R^{-4})$ with differentiated falloff. The physical momentum variation also contains terms algebraic in $q$ times the smooth background $K$.

Approximate $q$ in the homogeneous norm $\|\nabla q\|_2+\|q\|_4$ on the double by smooth compactly supported metrics **at the level of tangent tensors**. Cut first at large radius; $q=O(R^{-2})$ and $\nabla q=O(R^{-3})$ there. On the compact part ordinary coordinate mollification and a partition of unity approximate a $W^{1,2}$ tensor. Average under both axial rotations, simultaneous angular reversal and throat reflection to preserve block form and parity. Keep $\delta j$ unchanged and reconstruct the mixed momentum. The resulting smooth data solve the linear momentum constraint and have the same individual angular flux variations. They converge in the indicated metric norm and in $L^2$ for the extrinsic-curvature variation, since $K\in L^4$. Their linear scalar defects tend to zero in $(\dot H^1)^*$. Indeed the two-derivative part is a divergence of first derivatives of $q$, the algebraic curvature terms are bounded using $\mathrm{Ric}\in L^2$, and the mixed-momentum terms use $K\in L^4$. The preceding tube estimates show that the limiting datum solves the distributional constraint.

The conformal linear correction at fixed density $j$ has scalar derivative $6(-\Delta+|K|^2)w$ in these four spatial dimensions. Solve on the whole double with zero end values. The norm of the solution in $\dot H^1$ is bounded by a constant times the dual norm of the defect, by the coercive Dirichlet integral. The $L^4$ Sobolev inequality holds here by the Euclidean inequality on each end and the compact interior Poincaré inequality with an end annulus. The inverse is unique, respects the reflection, and yields a smooth solution for each smooth approximation. The metric correction $2wh$ thus tends to zero in the same norm. Its asymptotic leading metric term is isotropic, proportional to $R^{-2}$. Indeed outside the compact metric seed the source from the remaining current is $O(R^{-8})$ and the background is asymptotically Euclidean with the differentiated stationary expansion; the scalar inverse has the monopole term followed by $O(R^{-3})$, also by the exterior weighted estimates used in §26 [not included]. These steps impose the constraints without requiring uniform high-derivative bounds in shrinking axis tubes. [Conformal constraint and weighted estimates](https://arxiv.org/abs/gr-qc/0307117)

For precision about the value of the energy, restrict to the block metrics and divergence-free current densities above. Use the ADM multiplier functional at the balanced background, with fixed stationary lapse and shift, inner area multipliers $\kappa_i/(8\pi G_5)$ and the individual angular multipliers. Its scalar bulk term is $-(16\pi G_5)^{-1}\int N(R_h-|K|^2)dV_h$ in the mass-minus-areas-minus-spins convention. Its momentum constraint term vanishes on these currents. Its first variation is zero at the stationary datum by the ADM Hamiltonian identity. The lapse vanishes on each cut and its outward derivative into the exterior is $\kappa_i$. This gives the area variation there, while the shift gives the separate angular terms as in §45. In particular the Hessian on a constraint tangent does not depend on the acceleration of its realizing curve.

This Hessian is continuous in the metric and momentum norms just used. After integration by parts the scalar terms with second derivatives of the variation have bounds by integrals of $N|\nabla q|^2$, $|\nabla N||q||\nabla q|$ and curvature or second-lapse-derivative coefficients times $|q|^2$. Those coefficients are in $L^2$, and $\nabla N\in L^4$. The algebraic terms with the momentum are bounded by the same norms. Boundary terms on a cut involve products of traces of $q$, since $N=0$ there. The local $H^1$ trace controls them in $L^2$; the ADM surface term cancels the first-derivative flux at infinity. These facts follow as well by differentiating the scalar-curvature formula $\delta R=\nabla^a\nabla^b q_{ab}-\Delta\operatorname{tr}q-\mathrm{Ric}:q$. Applying the multiplier identity along the adjusted family is legitimate by excising first its axis tubes outside a corner ball, then letting the ball shrink. All extra surface terms through two variations vanish by the bounds above. The constrained bulk vanishes for this weak family, so its quadratic value is precisely (197). This use of the stationary multiplier avoids assuming that a raw cone or a weak metric is acceptable dynamical initial data.

On the fat branches used below, the individual stationary area map at fixed individual angular momenta has full row rank. For a ring this is the nonzero derivative along its fixed-spin curve (§8 [not included]); for a Saturn take the $(h,z)$ chart and $\partial_z r|_h<0$ (§43 [not included]). Subtract a linear combination of these smooth stationary tangents from each corrected approximation to set each first area variation to zero. Their coefficients tend to zero by continuity of the trace. The first law now sets the mass variation to zero. Take the stationary comparison tangents in common asymptotically harmonic coordinates to leading order (§26 [not included]). Their leading spatial monopoles and the conformal correction are isotropic, so the zero ADM mass variation cancels the full $R^{-2}$ term after the free seed has been cut off. The remaining $O(R^{-3})$ metric variation and $O(R^{-4})$ mixed momentum meet the exterior norm conditions. Smooth reflection keeps the cuts minimal, with both null expansions zero by axial symmetry. Redistribute the area form tangentially on each cut if needed. The stationary-multiplier Hessian on such constrained tangents equals the gravitational canonical energy, as in §§8,45 [not included], and is invariant under this spatial reparametrization. Strict negativity in (198) therefore gives an actual smooth negative-energy even datum. For an exact mass comparison, vary its smooth free block metric and current, solve the nonlinear conformal constraint near the background, and use the same stationary area derivatives and the implicit function theorem to keep the cut areas fixed. The first derivative is the given tangent and the second mass derivative is (197) up to the arbitrarily small approximation error. The individual fluxes are fixed throughout by prescribing the current differences with zero flux and using the fixed-spin stationary family.

*[Omitted from this document: detailed_proofs.md lines 4022–10523: the last paragraph of §61.2 (exponential growth via §30 or §46, not claimed) and §§62–149 of the supplement, among them §112 (growing modes and their multiplicity, not claimed).]*


## II.4 The time function of the di-ring exterior (`diring_causality.md`, complete)

*[diring_causality.md, lines 1–66, complete]*

# A time function for vacuum concentric di-rings with either rotation orientation

Take the Evslin–Krishnan two-soliton di-ring with strictly ordered positions \(a_1<\cdots<a_7\), the two regularity values of the soliton strengths, and either relative sign. In the open Weyl half-plane the axial metric is positive definite and the stationary coordinate \(t\) has timelike gradient. The orbit metric is positive and has no dressing pole there. On regular balanced members \(t\) remains temporal through the exterior axes, including the two removed auxiliary points. Its constant-time surfaces are Cauchy in the exterior. This supplies the causal hypothesis of the gravitational perturbation arguments for the thermal and thin-pair subfamilies. The analytic inequality in the open half-plane also holds before imposing the two period balances. [Exact metric and inverse-scattering construction](https://arxiv.org/abs/0706.1231) · [Two equivalent vacuum di-ring representations](https://arxiv.org/abs/1008.4290)

## Two determinants

Use \(\mu_i=\sqrt{\rho^2+(z-a_i)^2}-(z-a_i)>0\), \(R_{ij}=\rho^2+\mu_i\mu_j\), \(a_{ij}=a_i-a_j\), ordered so \(\mu_1<\cdots<\mu_7\). Only the time and \(\psi\) coordinates are mixed by the two anti-solitons at \(i=1,4\). The original diagonal seed has
\[
 G^0_{\psi\psi}=\frac{\mu_2\mu_5\mu_7}{\mu_1\mu_4},\qquad
 G_{\phi\phi}=G^0_{\phi\phi}=\frac{\rho^2\mu_3\mu_6}{\mu_2\mu_5\mu_7}.
\]
In the rescaled seed to which the dressing is applied, \(\widetilde G_{tt}=1/(\mu_3\mu_6)\), \(\widetilde G_{\psi\psi}=-\mu_2\mu_5\mu_7/\rho^4\). For \(h_i=-\rho^2/\mu_i\), take the soliton covectors \(m^{(i)}=(1,0,b_i)\widetilde\Psi_0(h_i)^{-1}\) of the source. Write
\[
 x_i=\frac{m_\psi^{(i)}\sqrt{-\widetilde G_{\psi\psi}}}
           {m_t^{(i)}\sqrt{\widetilde G_{tt}}},\qquad
 \eta_i=\rho x_i/h_i,qquad
 T=\frac{\rho(\mu_4-\mu_1)}{R_{14}}>0.
\]
The normalized determinants for the orbit conformal factor and the \(\psi\) coefficient are
\[
 \begin{split}
 D&=(1-x_1x_4)^2+(x_1-x_4)^2/T^2,\\
 H&=(1+\eta_1\eta_4)^2-(\eta_1-\eta_4)^2/T^2,\\
 f&=f_0 D,\qquad
 G_{\psi\psi}=G^0_{\psi\psi}\,H/D,qquad
 -g^{tt}=\frac{\mu_3\mu_6}{\mu_1\mu_4}\frac{H}{D}.                    \tag{1}
 \end{split}
\]
To derive them, divide row and column \(i\) of the soliton matrix \(\Gamma\) by \(m_t^{(i)}\sqrt{\widetilde G_{tt}}\). Its entries become \((1-x_i x_j)/(\rho^2+h_ih_j)\). In the formula for the dressed \(G_{\psi\psi}\), the matrix determinant lemma replaces this kernel by \((1+\eta_i\eta_j)/(\rho^2+h_ih_j)\). Divide each determinant by the one with \(x_i=0\). The identity
\[
 (\rho^2+h_1^2)(\rho^2+h_4^2)/(\rho^2+h_1h_4)^2=1+T^2
\]
gives the two squares in (1). The overall scalar rescaling of the dressing cancels in the quotient relative to the original \(G^0_{\psi\psi}\). The last formula uses \(\det G=-\rho^2\); the seed conformal factor \(f_0\) is a product of positive factors. This derivation uses the source's generating matrix and dressing formula directly.

## A strict product inequality

Set \(P_{ij}=\mu_i(\mu_j-\mu_i)/R_{ij}\), so \(0<P_{ij}<1\) for \(j>i\). At \(i=1,4\) put \(V_i=|\eta_i|/T\). Substituting the two soliton regularity conditions gives
\[
               V_i^2=\frac{\prod_{j=2,3,5,6,7}|P_{ij}|}{P_{i,i'}^2},
               \qquad \{i,i'\}=\{1,4\}.                                \tag{2}
\]
In detail, \(m_t^{(i)}=R_{i3}R_{i6}/\mu_i^2\) and \(m_\psi^{(i)}=-b_i\rho^4(\mu_2-\mu_i)(\mu_5-\mu_i)/(\mu_2\mu_5\mu_i R_{i7})\). Use \(a_{ji}=(\mu_j-\mu_i)R_{ij}/(2\mu_i\mu_j)\) in
\(b_1^2=2a_{31}a_{61}a_{71}/(a_{21}a_{51})\), \(b_4^2=2a_{43}a_{64}a_{74}/(a_{42}a_{54})\). Cancellation gives (2) without a sign assumption.

Write \(\theta_j=\arctan(\mu_j/\rho)\), so \(T=\tan(\theta_4-\theta_1)\). For \(j=2,3\) put
\[
 U_j=\tan(\theta_j-\theta_1)/T,\qquad
 W_j=\tan(\theta_4-\theta_j)/T=(1-U_j)/(1+T^2U_j).
\]
These are positive and \(U_j+W_j+T^2U_jW_j=1\). For \(i=1,4\) set \(B_i=(P_{i5}P_{i6}P_{i7})^{1/2}<1\). Then (2) reads \(V_1=B_1\sqrt{U_2U_3}\), \(V_4=B_4\sqrt{W_2W_3}\). By Cauchy–Schwarz on the unit vectors \((\sqrt{U_j},\sqrt{W_j},T\sqrt{U_jW_j})\), we have the strict inequality
\[
                 V_1+V_4+T^2 V_1V_4<1.                                  \tag{3}
\]
It gives \(|\eta_1\eta_4|+|\eta_1-\eta_4|/T<1\) for either orientation. Thus \(H>0\). A zero of \(D\) would require \(x_1=x_4=\pm1\), where \(|\eta_1-\eta_4|/T=1+\eta_1\eta_4=R_{14}/\rho^2\), contradicting (3). All signs in (1) now follow throughout \(\rho>0\). In particular the \(t\)–\(\psi\) shift may be large without a chronological pathology.

## Exterior axes and the stationary slice

Here are details at \(\rho=0\). Use the regular rod charts and nonzero horizon areas of the source; balance fixes the two axial periods and removes their cones. At a fixed ordinary axis point the three useful forms of \(\mu_i\) are \(2(a_i-z)+O(\rho^2)\) for \(z<a_i\), \(\rho^2/[2(z-a_i)]+O(\rho^4)\) for \(z>a_i\), and \(\rho\) for \(z=a_i\). On the open nonhorizon segments \(z<a_1\), \((a_1,a_2)\), \((a_3,a_4)\), \((a_4,a_5)\) and \((a_6,a_7)\), (3) stays strictly below one in the limit. To see this, when \(T\to0\) the two retained products \(B_1,B_4\) have limits strictly below one at such a point. When \(T\to\infty\) on \((a_1,a_2)\) or \((a_3,a_4)\), these two products again have limits strictly below one: the three indices in each product are to the right of the point, with at least the indicated finite separation. Thus in all cases the left side is bounded by \(\max(B_1,B_4,B_1B_4)\) times the unshortened Cauchy–Schwarz sum. Both factors of \(H\) are then bounded below by a positive constant.

For the five segments just listed, the respective upper orders of \(D\) are \(O(1),O(\rho^{-2}),O(1),O(\rho^{-2}),O(1)\), while \(\mu_3\mu_6/(\mu_1\mu_4)\) has exactly those respective orders with positive leading coefficients. These follow by inserting the displayed \(\mu_i\) expansions in (2) and using \(|x_i|=\rho T V_i/\mu_i\). For instance on \((a_3,a_4)\), \(T\asymp\rho^{-1}\), \(V_1=O(\rho^2),V_4=O(1)\), hence both \(x_i\) are bounded. The regular limit of \(-g^{tt}\) on each such axis is therefore strictly positive. On the outer \(\psi\) axis \(z>a_7\), \(T=O(\rho)\), both \(B_i=O(\rho^3)\), and \(H,D\to1\) with a finite positive prefactor. The same conclusion holds at the regular two-axis corner \(a_7\), with \(B_i=O(\rho^{5/2})\).

At either auxiliary point \(z=a_i\), \(i=1,4\), \(T\to1\) and \(1-B_i\ge c\rho\), since for the other three finite positive \(\mu_j\), \(P_{ij}=(\mu_j-\rho)/(\mu_j+\rho)\) there. The corresponding unshortened factor \(\sqrt{U_2U_3}\) at \(a_1\) or \(\sqrt{W_2W_3}\) at \(a_4\) tends to one, and the other tends to zero. Thus the gap in (3) is at least \(c'\rho\). In \(H\), \(1+\eta_1\eta_4\to1\), so \(H\ge c''\rho\); \(D=O(1)\) at both points. The prefactor in (1) is asymptotic to a positive constant times \(\rho^{-1}\). Since these are removable points in the source's regularity charts, continuity now gives strict temporality there. The argument along these particular approaches suffices after the smooth extension. The true horizon rods are boundary components of the exterior.

The lapse is smooth and strictly positive off the horizons, and the shift is axial. In the neighborhood of either regular bifurcation cut, use corotating coordinates and proper distance \(s\) along the maximal slice. There \(N=\kappa_i s+O(s^3)\) with \(\kappa_i>0\); the shift has no radial component. A future causal curve reaching a horizon thus requires unbounded stationary time, by integrating \(|ds/dt|\le C s\). Reaching the flat end likewise requires unbounded stationary time. A curve confined to a compact exterior region over bounded time has bounded spatial speed and extends. Reversing the time orientation gives the corresponding past conclusion. Hence each complete stationary slice is Cauchy in the exterior. On balanced regular solutions the maximal-slice lapse equation \(\Delta_hN=N|K|^2\) with zero horizon values and unit limit at infinity also gives \(N\le1\) by the maximum principle. This step uses the two strictly positive-area, nondegenerate horizons and the source's smooth completed axes.

SymPy checks the two determinant identities and both regularity cancellations. Independently, direct dressing and inversion of the original three-by-three Killing metric at 24 points, including both spin signs, the auxiliary points approached at \(\rho=10^{-7}\), true horizon interiors approached from outside, and the end, agree with the product formula to relative error below \(10^{-53}\). Doubling the first soliton strength at \(z=a_1,\rho=0.018\), with the raw spacings specified in the program, reverses the sign: direct inversion gives \(g^{tt}=9.67559555780551\). This control violates the regularity relation in (2). A December 6–25, 2026 arXiv search for causality of these solutions returned no records. The all-dates comparison returned Gauntlett–Gutowski's concentric supersymmetric rings in minimal supergravity, where the no-closed-timelike-curve check in the abstract is numerical. [Verifier and direct dressing](verify_diring_causality.py) · [Metric comparisons](diring_causal_metric.csv) · [Dated search](../sources/recent_diring_causality.html) [not included] · [All-dates comparison](../sources/all_diring_causality.html) [not included] · [Gauntlett–Gutowski](https://arxiv.org/abs/hep-th/0408010)

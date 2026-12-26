# PC-3932: Kerr–(A)dS is locally unique at every subextremal spin among circular stationary axisymmetric Λ-vacuum black holes; at zero angular momentum, Schwarzschild–AdS if Λ<0 (Tian's method) and Schwarzschild–dS or Nariai on S²×[0,1] if Λ>0 (Tian's theorem)

# Part I. Statements, proof map, limits, related work, checks

**Claim type: partial result.** The problem asks for a Carter–Robinson theorem with Λ ≠ 0: every stationary axisymmetric vacuum black hole in the class is Kerr–(A)dS. This submission proves three things:
- (G) **local** uniqueness near each subextremal Kerr–(A)dS exterior;
- (B) **global** uniqueness at zero angular momentum for Λ < 0, by an adaptation of Tian's method [Tian];
- (C) for Λ > 0, a zero-angular-momentum corollary of Tian's Theorem A [Tian].

**Global uniqueness of rotating exteriors (J ≠ 0) remains open for both signs of Λ.** That is the actual Carter–Robinson statement, and it is not claimed. The run says so too (Part II, II.6).

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. No human has read them. The zero-spin results use Tian's method and theorem, from a preprint posted one week before the run.

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's manuscript verbatim, restricted to the critical path (see its header). The notation is the run's. Theorems A and F of the run are used in the proofs, as dependencies. They are not separate claims.

## I.0 Proof map (start here)

**Setting.** The class (A1) of Part II, II.1, for Λ ≠ 0: circular stationary axisymmetric vacuum exteriors, Ric = Λg, with regular axes and compact core. They have a nondegenerate black-hole bifurcation sphere. The other end is a second nondegenerate (cosmological) bifurcation sphere if Λ > 0, so only the block between the two horizons is treated. If Λ < 0, it is the round global-AdS conformal end.

**Route to Theorem G.**
- *Linear step.* A stationary axisymmetric perturbation in the class has δΨ₄ = 0. In dS this comes from an energy identity (G1) for the Teukolsky equation at ω = m = 0. In AdS it comes from the mode-stability theorem of Graf–Holzegel [GH, Thm 1.8(2a)].
- *Reconstruction.* δΨ₄ = 0 forces a linearized Kerr perturbation plus gauge. The tools are the horizon identity (F4), a type-D family with its moments (G2), and the axis recursion (A6) in an exchanged block.
- *Nonlinear step.* Normalized differences of two nearby exteriors converge to a nonzero element of the linear kernel, a contradiction. In dS this uses Schauder compactness (G5)–(G6). In AdS it uses a Fredholm argument for a Wick-rotated complex metric (G7)–(G12).

**Route to Theorem B (AdS) and the de Sitter corollary.**
- Zero Komar angular momentum gives staticity in a constant rotating frame (B2).
- In AdS the orbit space is a disk ((T1)–(T2)). Tian's static method is then transposed to the round AdS end: positivity of a Weyl eigenvalue up to the conformal edge (B7), the bound on the eigenvalue ratio from (B10), and Gauss–Bonnet. Equality forces a warped product, which is Schwarzschild–AdS.
- In dS on S²×[0,1], staticity and Tian's Theorem A give the corollary.

| # | Step | Where in Part II | Status | What was checked |
|---|---|---|---|---|
| 1 | Class (A1), axis lemma (A6), continuation (A7), horizon data (A13)–(A15), (A19), AdS end (A16)–(A18), topology (T1)–(T2) | II.1, II.2 (lines 5–20, 94–125, 165–309) | proved; standard material, carefully stated | read by the review, which checked that the (A6) recursion divisors are nonzero, and checked the AdS collar expansion |
| 2 | dS linear step: Teukolsky at ω = m = 0, U = (r − ia cos θ)⁴δΨ₄, energy identity (G1) | II.5 (lines 809–824) | proved; routine | the review checked the sign of the Λ term independently at a = 0 on Schwarzschild–dS (`verify/review/teuk_sds_lean.py`). It also checked the boundary terms at both horizons and the poles |
| 3 | AdS linear step: Graf–Holzegel Thm 1.8(2a), with the boundary condition (1.4b) from (G11)–(G12) and (1.4c) from horizon regularity | II.5 (lines 813, 942–961) | imported theorem | the review read GH's Definition 1.1 and the hypotheses. They match \|a\| < L |
| 4 | δΨ₄ = 0 ⇒ linearized Kerr + gauge: (F4) at the open future horizon, the moments (G2), the exchanged block, linearized (A6), the gauge field V₀ and its extension at the axes, horizons and infinity | II.4 (lines 789–795), II.5 (lines 826–860) | correct structure, **compressed** | the review checked the (F4) identity, its null-rotation invariance, the surface Hessian, the (G2) moments and their Jacobian independently (`verify/review/f4_moments_check.py`). The extension of V₀ at each end is one sentence |
| 5 | dS nonlinear step: rectangle (G5)–(G6), Schauder estimates, normalized differences | II.5 (lines 861–891) | proved in outline; standard | read by the review |
| 6 | AdS nonlinear step: complex metric, conjugated Ricci operator with Bianchi gauge, restriction to Φ-invariant tensors, Fredholm model operator by Lee [Lee, Prop. D, Thm C], trivial kernel (G8), gauge by Lee Prop. E: (G7)–(G10) | II.5 (lines 892–961) | valid in outline; **the most compressed and least standard step** | the review checked Lee's indicial numbers and (G8). No error found |
| 7 | Uniform closeness, relating the marked topology to the norms of steps 5–6 | II.5 (lines 962–966) | routine | read by the review |
| 8 | Theorem B (AdS): (B2), disk (T2), minimum principle with Hopf lemma at the conformal edge (B7), ratio bound (B10)–(B11), Gauss–Bonnet, equality case | II.3 (lines 320–446) | proved in structure; Tian's method transposed to AdS | the review checked the second equality of (B11) by hand. It read the conformal-edge boundary terms and the Gauss–Bonnet bookkeeping |
| 9 | de Sitter, J = 0: staticity (B2), then Tian's Theorem A | II.3 (line 445) | classical step plus an imported theorem | Tian's Theorem A was read by the run, the review and the preparing agent, but not re-derived. It is relied on as stated |

No step of the claimed proofs is numerical. The run's programs check algebraic identities and sampled metrics, not the analytic estimates (Fredholm, Schauder and maximum principles). The analytic estimates are proved in the text.

**Points for expert checking.** The review found no error. It names two compressed steps as the places where an expert should look first:
- **step 4**: the extension of the gauge field V₀ at the axes, horizons and infinity, and the exchanged-block recursion (lines 826–860);
- **step 6**: the AdS Fredholm and gauge argument (G7)–(G10) (lines 892–961). Points to check are the choice of domains and weights, why D_ω vanishes on invariant tensors, the O(ρ³) remainder, and the boundary regularity needed for the Graf–Holzegel condition (1.4b).

## I.1 The claimed results

Write λ = Λ/3, Λ ≠ 0. The class is (A1) of Part II, II.1 (lines 7–12). Its main points are these:
- There is a global circular exterior with stationary time t ∈ ℝ and a smooth connected spatial section S.
- The axial field Φ has period 2π and spacelike orbits away from the axes, and the axes are regular.
- The closure of S with its two ends adjoined is compact.
- A finite end is a regular bifurcation sphere with constant angular velocity, nonzero surface gravity and a smooth two-sided Killing collar. In dS both ends are of this kind.
- In AdS the other end has a smooth geodesic compactification with the unit non-rotating time of the round cylinder.

**Result G (the run's Theorem G; local uniqueness).** Fix either sign of Λ and any subextremal positive-mass Kerr–(A)dS exterior in (A1), with |a| < L in AdS.

*Status: proved (pencil and paper), AI-generated and unrefereed; steps 4 and 6 of §I.0 are written as compressed sketches and are the points for expert checking.*

- In a neighbourhood of this metric, every stationary axisymmetric vacuum exterior with the same regularity and end conditions is a member of the Kerr–(A)dS family.
- Its black-hole area and oriented angular momentum specify the member uniquely near the reference.
- This includes Schwarzschild–(A)dS, arbitrary subextremal rotation, and the Schwarzschild–AdS radius r_b = L/√3, where the temperature derivative vanishes.
- There is no hypothesis that the solutions in the neighbourhood form a differentiable family.

*The neighbourhood.*
- The two axes, the two radial ends and the period 2π of Φ are marked. Constant rotating frames and constant time scalings are allowed.
- The topology is the smooth topology on regular compactified metrics. In dS the uniform norm on the four profiles of (G5) and two numbers suffices. In AdS one uses the smooth two-circle compactification (G7), with nearby metrics identified by equivariant meridional maps that preserve the normalized round end and its geodesic collar.
- The size of the neighbourhood depends on the reference and is not given.

(Part II, II.5, lines 801–806.)

*Known before (Λ > 0, small spin).* [HV, §1.2] state that, near Schwarzschild–dS, Kerr–dS spacetimes are the unique stationary Λ > 0 vacuum solutions, with no symmetry assumption. [Hin, Theorem 1.1] gives the detailed argument in the Einstein–Maxwell case, and [Hin, §1] remarks that, with [HV], it proves the uniqueness of slowly rotating Kerr–dS. Their closeness is on a region extending slightly past both future horizons (§I.7). In dS, what Result G adds, if correct, is the spins outside that small-spin range, in the circular class. Both papers assume Λ > 0.

*Related (Λ < 0, near Schwarzschild–AdS).* [CDK, Theorem A] proves that the Wick-rotated Schwarzschild–AdS metric is non-degenerate (the TT-gauge-fixed linearized Einstein operator has no L² kernel) at every mass except one critical mass, which corresponds to r_b = L/√3. Using this, [CDK4, Theorem 4.1] constructs nearby stationary vacuum black holes with the seed's boundary lapse and metric and a small boundary twist, with no symmetry assumption, and shows that they are the only nearby ones with these boundary data. Their horizons are generated by the Killing field that is timelike at infinity ([CDK4, §5]). Seen from a rotating horizon generator, our round AdS end is not of this form, so Kerr–AdS with a ≠ 0 is not among their solutions with a Kottler seed; for a non-rotating horizon they give the uniqueness of Schwarzschild–AdS with r_b ≠ L/√3 among nearby black holes with the same boundary data (§I.7). We expect the small-spin AdS case of Result G near these references to follow by their method, which step 6 also uses. [CDK4] does not state it, and we do not claim it as new. In AdS, what Result G adds, if correct, is the larger spins and the critical radius r_b = L/√3.

**Result B (the AdS part of the run's Theorem B).** Let Λ < 0. Take the class (A1) with the usual effective circle action on the round end. If the total Komar angular momentum is zero, the whole exterior is positive-mass Schwarzschild–AdS.

*Status: proved (pencil and paper), AI-generated and unrefereed; Tian's method transposed to the round AdS end.*

- No assumption is made on the boundary energy density or the surface gravity, and none on closeness to a reference metric.
- No spherical symmetry is assumed.
- The disk topology needed in the proof follows from the round end.

The proof is Tian's static axisymmetric method for Λ > 0 [Tian], moved to the round AdS end. The run cites Tian at the places it uses his lemmas and identities (lines 372, 429 and 445). (Statement: Part II, II.1, line 27, without its third sentence, the point condition, and without its last two sentences, on dS. Proof: II.3.)

**Result C (de Sitter, zero angular momentum; a corollary of Tian's theorem).** Let Λ > 0. Take the class (A1) whose closed spatial section is S²×[0,1] with the standard axial action (the run's "two-horizon product class"). If the total Komar angular momentum is zero, then:
- (B2) gives staticity in a constant rotating frame;
- Tian's Theorem A [Tian] gives Schwarzschild–dS or the static Nariai patch;
- unequal horizon areas give Schwarzschild–dS.

*Status: conditional on Tian, Theorem A (arXiv:2612.29932, an unrefereed preprint), plus the classical staticity step (B2).*

The substance is Tian's theorem. The run adds only the classical staticity step. Result C holds only if Tian's Theorem A holds. Tian's paper is a preprint and has not been refereed. The run states this case with the point condition of Theorem B (line 27, last two sentences). For zero angular momentum the staticity is (B2) with the sentence after it, "Thus zero spin is equivalent to staticity in a constant rotating frame" (line 332). Line 445 then applies Tian's Theorem A.

**Dependencies, not claims.** The proofs use these results of the run, which are in Part II:
- the axis lemma (A6) and continuation (A7);
- the horizon data after (A13), the AdS end (A16)–(A18) and the topology (T1)–(T2);
- the identity (F4) in the proof of Theorem F.

They lie in the sections that prove the run's Theorems A and F. So Theorems A and F are dependencies; their statements are not claimed separately. The review checked these results only to the extent stated in §I.0.

## I.2 What Part II and `verify/` contain

Part II, II.1–II.6, copies lines 5–27, 81–125, 165–309, 320–446, 461–465, 764–797, 801–966 and 2368–2376 of the run's `solution/solution.md`. A few sentences and clauses about material that is not claimed are cut, and each cut is marked. Lines 461–465 come from the proof of the run's Theorem D. They are kept only because the proof of Theorem F (line 781) builds its null normals "as in (D2)". The Part II header lists every editorial change.

`bash verify/run.sh` runs the following programs, in this order. The first eight are the run's own programs, copied unchanged into `verify/solution/`. Next to each is the main thing it checks, from its PASS lines, and where Part II links to it.
1. `check_meridional_axis.py` (line 205): the intrinsic Gauss identities, the accelerated NUT-charged vacuum family, and the Kerr axis invariant with its affine inverse cube root.
2. `check_horizon.py` (line 257; helper `check_numeric.py`): the horizon curvature and flux profiles, the inverse parameters, near-horizon scaling and the triple root.
3. `check_axis_criterion.py` (line 286): the affine ODE and the round-end coefficient, the regular-axis Ricci and Weyl contractions, and the signed invariants. Its last PASS line concerns the moment test (M1)–(M2), which is not included.
4. `check_static_ads.py` (line 372, "Checks in free two-dimensional jets"; helper `check_static_curvature.py`): the two-dimensional ratio equation from the Codazzi and Gauss equations, the weighted minimum equation, the pole lift, the three eigenvalue equations, a Kerr–AdS obstruction and the Kottler compactification.
5. `check_transverse_discriminant.py` (helper `check_axis_weyl.py`): boost weights, null rotations and the normalized discriminants of Theorem F, and the dyad contraction of the surface Hessian. Part II linked it only in the omitted line 799. The two coefficients it prints belong to that omitted paragraph.
6. `check_rotating_kernel.py` (line 960): the Newman–Penrose elimination, the complex surface Hessian and the two-moment Jacobian of step 4. Also the dS spin −2 potential from both master equations, and corner orders.
7. `check_ads_fredholm.py` (line 956): the symmetric-tensor symbols under complex shear, the collar equations against the four-dimensional Ricci tensor, and the radial indicial family of step 6.
8. `check_perturbative_rigidity.py` (line 960; imports `check_ads_fredholm.py`): the rectangle operators of step 5, the Bianchi principal symbol, and the Kerr–AdS companion Ricci tensor with its coercive meridional gauge.
9. `verify/review/f4_moments_check.py` (the review's): (F4), its null-rotation invariance, the surface Hessian, the (G2) moments and their Jacobian.
10. `verify/review/teuk_sds_lean.py` (the review's): the Λ-term sign of the Teukolsky potential on Schwarzschild–dS (§I.6).

Some of the run's programs print the run's earlier equation numbers, such as "(60)".

## I.3 Imported results

- **Graf–Holzegel [GH], Theorem 1.8(2a).** On admissible subextremal Kerr–AdS, no non-trivial time-independent mode solutions of the Teukolsky equations exist under the boundary conditions (1.4b) and (1.4c), with no Hawking–Reall restriction. This is the whole AdS linear step (step 3). The review matched the hypotheses. It did not re-derive the theorem.
- **Lee [Lee], Proposition D, Theorem C and Proposition E.** These give Fredholm theory for geometric operators on conformally compact manifolds, used in step 6. The review checked the indicial numbers used.
- **Tian [Tian], Theorem A, and identity (3.10).** Theorem A: for Λ > 0, an axisymmetric static triple on S²×[0,1] whose boundary is two nondegenerate horizons is Schwarzschild–dS or Nariai. Result B transposes the method, and Result C applies the theorem. The theorem is relied on as stated; none of the agents re-derived it.
- The horizon identities of Dobkowski-Ryłko–Lewandowski–Pawłowski and the master equations of Berens–Gravely–Lupsasca, used in steps 2 and 4. The review checked the quoted equations against the papers.

## I.4 What is not claimed

The following are in the run's write-up but are not claimed here:
- the run's Theorems C, D, E and H–T. Part II includes only lines 461–465 of Theorem D's proof (§I.2);
- the static Nariai neighbourhood (lines 967–984 of `solution.md`);
- `research_notes.md`, the run's earlier manuscript;
- the counts of scripts, labels, targets and arXiv ids in the run's `status.json`;
- the "point condition" clause in the statement of Theorem B (line 27), which uses (B1)–(B4) and Theorem A. The review did not re-derive it;
- the connected-subset remark in line 807 (its AdS part stays in Part II). It combines Theorem G with Theorem F and was not reviewed separately.

Theorems A and F are dependencies (§I.1), not claims.

## I.5 Limits

These points answer the limits the review expects a checker to raise.
1. *Local only.* Result G is local, in a marked and gauge-normalized smooth topology around each fixed reference, with a neighbourhood that is not quantified. It is not a Carter–Robinson theorem.
   - It does not complete Fang's Mars–Simon programme [Fang]. Fang's Theorem 2.4 gives a second, rotational Killing field from Mars–Simon smallness near the two horizons. It does not give marked smooth closeness to a fixed Kerr–dS exterior in the class (A1). So Result G combined with Fang's Theorem 2.4 does **not** give Kerr–dS.
   - Fang's Remark 2.5 says that Theorem 2.4 does not identify the spacetime as Kerr–dS, because no Carter–Robinson type theorem is known for Λ ≠ 0. Result G gives that identification only for solutions that are already in (A1) and in its neighbourhood.
2. *The class.* The class is circular, with nondegenerate bifurcation spheres, regular axes and compact core. For Λ > 0 only the block between the horizons is treated.
3. *Imported and compressed steps.* The AdS case rests on the mode stability of Graf–Holzegel and on the compressed complex Fredholm argument (step 6). Neither nonlinear step has been refereed.
4. *Zero spin.* Result B follows Tian's method. Result C is Tian's theorem plus classical staticity, and it holds only on S²×[0,1]. McCormick's static solutions with many black holes [McC] show that, for Λ > 0, static uniqueness needs a restriction such as exactly two horizons. Nariai is excluded only by unequal horizon areas.
5. *AI only.* The proofs were generated and checked by AI. The scripts check algebraic identities, not the analytic estimates.

Also, one test in `check_axis_criterion.py` compares double-precision values with fixed tolerances. It concerns the omitted (M1)–(M2), and it passed with identical output in both environments (§I.6).

## I.6 How this was checked

- **By the solver.** The run wrote and ran its own check programs. Where the run says "independent", it means a second derivation by the same agent.
- **By a deep review.** A separate review agent wrote the review. It is Claude, of the same model family as the preparing agent and a different model from the solver. It read the critical path and found no error. It also made these checks of its own:
  - `teuk_sds_lean.py` takes Schwarzschild–dS with a static l = 2 polar Regge–Wheeler perturbation. It imposes the linearized equation Ric = Λg and computes δΨ₄ in the tetrad of [BGL] at a = 0. The scalar U satisfies the a = 0 form of (G1) with the sign of the 6λr² term as in the run: the residual is 0. With the opposite sign the residual is −9λr³(2M + λr³ − r)H₀ sin²θ/2, which is not zero. This confirms the sign on which positivity in step 2 depends, independently of [BGL]'s derivation.
  - `f4_moments_check.py` checks the (F4) identity with π = α + β̄, its null-rotation invariance, the surface Hessian, the (G2) moments 2k/(1−q²)² and −2kq/(1−q²)², and their Jacobian −4k/(1−q²)⁴. All residuals are 0.
  - By hand, it checked [BGL] (1.8) against (1.12b) at ω = m = 0, Lee's indicial radii, and the second equality of (B11).
  - It read Graf–Holzegel's Definition 1.1 and Theorem 1.8. It also read Definition 3.4 of [CTdC], which requires ω ≠ 0, so the dS step cannot be taken from [CTdC].
- **Replay.** A triage replay re-ran the reproduction commands of the run's README offline, in a container without network. All of them exited 0.
- **Reproduction for this submission.** `bash verify/run.sh` runs the 10 programs of §I.2 and makes 31 tests:
  - each program exits 0;
  - each of the run's programs prints its expected number of PASS lines;
  - the review's programs print exactly the residuals stated above.

  It was run from an empty copy with the pinned Python 3.12.16 environment and again in a fresh virtual environment built from `verify/requirements.txt`. All 31 tests passed both times, and the program outputs were identical. A run takes a few minutes on one core; most of the time goes to `teuk_sds_lean.py`. The output of the fresh run is `check_output.txt`.
- **No human** has checked the proofs.

## I.7 Prior and related work

Searches made for this submission on 2026-12-26:
- Physics Commons issues for PC-3932 and for related keywords;
- INSPIRE queries on uniqueness and rigidity with de Sitter or anti-de Sitter, and on Kerr–(A)dS and Schwarzschild–(A)dS titles, since 2026-11-30;
- one arXiv API query for recent work.

They found no recent overlapping work. The run's own dated searches are in Part II, II.6. The run also read two papers of Chruściel–Delay–Klinger on Wick-rotated AdS black holes, [CDK] and [CDK4] (`log.md`, 2026-12-24T10:29:47Z and 10:43:46Z, 2026-12-25T08:33:43Z); before revision 1 they were not cited here. No further search of the literature on the non-degeneracy of Poincaré–Einstein metrics was made.

| Work | What it does | Overlap with this submission |
|---|---|---|
| Fang [Fang], §1.2.2, Theorem 2.4, Remark 2.5, Theorem 2.6 (problem source) | Says no Carter–Robinson theorem is known for Λ ≠ 0. Theorem 2.4: stationarity, a smooth bifurcate sphere, subextremality and Mars–Simon smallness near the two horizons ((E2), (C2)) give a second, rotational Killing field. Remark 2.5: this does not give Kerr–dS, for lack of a Carter–Robinson theorem. Theorem 2.6 gives Kerr–dS under a horizon compatibility condition (E1) together with (C2). | This is the problem. Result G is a local Carter–Robinson statement in the class (A1). It does not combine with Theorem 2.4 to give Kerr–dS (§I.5, point 1). |
| Katona–Lucietti [KL] (problem source) | Analytic Λ > 0 vacuum spacetimes containing a static **extremal** horizon with maximally symmetric compact cross-sections. | Degenerate horizons. Ours are nondegenerate; no overlap. |
| Tian [Tian], posted 18 Dec 2026 | Theorem A: for Λ > 0, axisymmetric static triples on S²×[0,1] with two nondegenerate horizons are Schwarzschild–dS or Nariai. Tian says he extends a strategy of Broder and Lafuente. | Result C **is** Tian's Theorem A plus classical staticity. Result B transposes Tian's method to the round AdS end. |
| McCormick [McC], Theorem 4.2 and abstract | Static Λ > 0 vacuum spacetimes with any number of nondegenerate black holes, so static uniqueness fails for Λ > 0. Theorem 4.2: subextremal Schwarzschild–dS is infinitesimally rigid among static axisymmetric deformations with both surface gravities fixed. | Theorem 4.2 is the a = 0, static, linear dS special case of the linear step of G. The many-black-hole solutions show why Result C needs S²×[0,1]. |
| Casals–Teixeira da Costa [CTdC], Theorem 2 | Mode stability for the Teukolsky equation on subextremal Kerr–dS: no real-ω modes with m = 0, or with ω/m outside the superradiant range, without smallness of a. Their Definition 3.4 requires ω ≠ 0. | The closest Teukolsky result. G's dS linear step is the excluded case ω = m = 0, done by the energy identity (G1). |
| Hintz–Petersen–Vasy [HPV], Assumption 1.2(2) | Nonlinear stability of Kerr–dS in the full subextremal range, **assuming** mode stability. Part (2) assumes that solutions u of the linearized equation with (L_T)ᵏu = 0 are linearized Kerr–dS plus gauge. | Steps 2 and 4 of G prove the k = 1 case of (2) for perturbations that are also axisymmetric and circular, in the regularity class of (A1). We did not check that this regularity class matches HPV's, whose spacetime is extended beyond the horizons. |
| Hintz–Vasy [HV], Theorem 1.4, Remark 1.5 and §1.2 | Theorem 1.4: nonlinear stability of the Kerr–dS family for small angular momenta. The vacuum initial data are close, in H²¹ ⊕ H²⁰, to Schwarzschild–dS data on a compact hypersurface Σ₀ ⊂ {t* = 0} that extends slightly beyond the event and cosmological horizons. No symmetry is assumed. §1.2: as an immediate consequence, Kerr–dS spacetimes are the unique stationary Λ > 0 vacuum solutions in a neighbourhood of Schwarzschild–dS, measured by these Sobolev norms of the initial data. Remark 1.5 lists the computations that extending Theorem 1.4 to larger spins would need. | **Known: the small-spin dS case of G**, under stationarity only (no axisymmetry or circularity) and in a different topology (next row). In dS, G is new, if correct, only at spins outside this small-spin range. The run read §1.2 (`log.md`, 2026-12-24T10:29:47Z); before revision 1, this row was based on the abstract only. |
| Hintz [Hin], Theorem 1.1 and §1 | Theorem 1.1: a smooth Einstein–Maxwell solution with Λ > 0 on M = [0,∞)_{t*} × (r₀, r₁) × S², stationary with respect to ∂_{t*} and C^m-close (m large) to a non-degenerate Reissner–Nordström–dS solution, equals ψ̃*(g_b, F_b) for slowly rotating Kerr–Newman–dS parameters b near the reference, where ψ̃ is the stationary extension of a map ψ. The radii satisfy r₀ + 8ρ < r_{b₀,−} < r_{b₀,+} < r₁ − 8ρ, where r_{b₀,−} and r_{b₀,+} are the event and cosmological horizons, so M extends past both future horizons. There is no symmetry or analyticity assumption. §1 (p. 4) remarks that, with the Kerr–dS stability theorem of [HV], the same arguments prove the uniqueness of slowly rotating Kerr–dS black holes. | The detailed uniqueness argument; by the §1 remark it covers the small-spin dS case of G. Its closeness is on a region past both future horizons, for t* ≥ 0. G's closeness is on the exterior closed by its two bifurcation spheres, and G assumes circularity and axisymmetry. We did not check whether either closeness implies the other, and we do not claim the small-spin case on that ground. |
| Graf–Holzegel [GH], Theorem 1.8 | Mode stability for the Teukolsky equations on Kerr–AdS. | Imported as the whole AdS linear step (§I.3). |
| Chruściel–Delay–Klinger [CDK], Theorem A (Theorem 5.1) | In spacetime dimension four, the TT-gauge-fixed linearized Einstein operator at Riemannian Kottler (Wick-rotated Schwarzschild–AdS) metrics has no L² kernel, except for spherical black holes with one critical mass. By their (1.1) and (2.2) that mass corresponds to r_b = L/√3, where the temperature derivative vanishes. No symmetry of the perturbation is assumed. | The static, Euclidean a = 0 counterpart of the AdS kernel statement (G8) of step 6, at every r_b ≠ L/√3. G does not use it. It is local and linear, so it does not overlap Result B. |
| Chruściel–Delay–Klinger [CDK4], §§1–2, Theorem 4.1 and §5 | §§1–2 extend Lee's perturbation theorem for Poincaré–Einstein metrics to complex-valued Wick-rotated metrics. Theorem 4.1: near a static vacuum black hole whose Wick-rotated metric is non-degenerate, for small a and each one-form θ̂ on the conformal boundary, there is a stationary vacuum metric whose boundary lapse and spatial metric are those of the seed and whose twist there is aθ̂. It is unique among nearby ones, modulo diffeomorphisms that are the identity at the boundary. No symmetry is assumed. §5: these are black holes whose horizon is generated by the Killing field that is timelike at infinity. §1: by [CDK], all four-dimensional Kottler metrics except the spherical critical one are non-degenerate. | Seen from a horizon generator rotating at Ω_H ≠ 0, the round AdS end of (A1) is not of this form: its quotient metric g/V² on the sphere, which no conformal rescaling changes, is not round at order Ω_H². So Kerr–AdS with a ≠ 0 is not among these solutions with a Kottler seed. For Ω_H = 0 the boundary data are those of the seed, and with [CDK] the theorem gives the uniqueness of Schwarzschild–AdS with r_b ≠ L/√3 among nearby stationary black holes with these data, without axisymmetry. We expect the small-spin case of G near such references to follow by the same argument with the boundary metric also varied. [CDK4] does not state this and we did not check it, but we do not claim that case as new. Step 6 of G uses the same complex Wick-rotation method. G adds, if correct, the larger spins and the critical radius r_b = L/√3. |
| Chruściel–Simon [CS] | Static Λ < 0 vacuum metrics approaching generalized Kottler: their mass–area inequalities "can thus be used to prove a uniqueness theorem for the generalized Kottler black holes if the generalized Penrose inequality can be established" (abstract). | Conditional static AdS uniqueness without axisymmetry. Result B assumes axisymmetry and needs no Penrose inequality. |
| Harvie–Wang [HW], Theorem 1.5 | ALH static black holes: a sharp lower bound on the surface gravity for spherical infinity, with a rigidity case. They write that "uniqueness of AdS-Schwarzschild remains an outstanding problem". | If correct, Result B settles the axisymmetric case in the class (A1), for arbitrary surface gravity. |
| He, Cao, Fang, Jing, Wu [HCFJW] | Schwarzschild–AdS is the only asymptotically AdS, vacuum, static, axisymmetric, type-D analytic solution in a Bondi neighbourhood of the conformal boundary, if a spherical-harmonic expansion is finite (abstract, seen in the INSPIRE record). | Result B needs neither type D, analyticity nor a finite expansion. It assumes a global exterior with a regular horizon. |
| Physics Commons #1038 (Problem 60, closed, accepted) | A static AdS horizon curvature and shear identity, and a rigidity criterion. The criterion is conditional on a sign condition on the Euler characteristics of the lapse levels. General static uniqueness is left open. No spherical or axial symmetry is assumed. | Different method and hypotheses. Result B assumes axisymmetry and no level-set condition. If correct, Result B is a partial answer to Commons Problem 60 (static spherical Schwarzschild–AdS uniqueness), the problem of #1038, for axisymmetric exteriors. |
| Physics Commons #8579 (PC-3935, open, ours) | Schwarzschild–dS uniqueness for static triples in three special cases. In case (1), an infinite isometry group, the case S²×[0,1] with the standard rotation is Tian's theorem; #8579 extends it to arbitrary topology, for static triples with exactly two spherical horizons and κ_b > √Λ·max u > κ_c > 0. | Same Tian input as Result C. The claims do not overlap: #8579 concerns static triples, and Result C concerns stationary exteriors with zero angular momentum on S²×[0,1], adding only the staticity step. |
| Physics Commons #8612 (PC-3937, open, ours) | The ALH Penrose inequality for k = 0 and k = −1; k = 1 is not proved. | Context only. A k = 1 inequality would give static AdS uniqueness without axisymmetry through [CS]. |
| Physics Commons #5538 (PC-5860) | Local uniqueness at extremal rotating Kerr–(A)dS horizons (title, and the review's summary). | Extremal horizons; ours are nondegenerate. No overlap, as the review found. |
| Physics Commons #1931 (PC-3934, accepted) | Exclusion of real modes of the s = ±2 Teukolsky equation on an open region of subextremal Kerr–dS, across the residual superradiant band. | A neighbouring Teukolsky result. G's step 2 is the stationary axisymmetric case ω = m = 0. |

No Physics Commons solution submission for PC-3932 exists.

**New here, if correct:**
- local uniqueness, in the circular stationary axisymmetric class, of Kerr–AdS in the **full** subextremal range (|a| < L) and of Kerr–dS at subextremal spins outside the small-spin range of [HV] and [Hin], with a nonlinear conclusion and without a differentiable-family hypothesis. Near Schwarzschild–dS and slowly rotating Kerr–dS the dS statement is known under stationarity only ([HV, §1.2], [Hin, Theorem 1.1 and §1]), and it is not claimed as new. Near Schwarzschild–AdS with r_b ≠ L/√3 and at small spin, the AdS statement is not claimed as new either: [CDK, Theorem A] with [CDK4, Theorem 4.1] give its non-rotating case under stationarity only, and we expect the rest to follow by their method. In AdS the new part is the larger spins and the critical radius r_b = L/√3. Its ingredients are the dS energy identity at ω = m = 0 for all subextremal a, the horizon-recursion reconstruction, and the two nonlinear upgrades;
- uniqueness of Schwarzschild–AdS among static axisymmetric exteriors with the round AdS end, with no spherical symmetry, no surface-gravity bound and no closeness assumption. The method is Tian's. The new work is the analysis at the conformal edge: (B7), the Hopf lemma at the edge, and Gauss–Bonnet on the compactified orbit space.

The review grades the expert novelty of G as moderate, because local rigidity is often expected. Result C is not new: it is Tian's theorem.

## I.8 Timing and history (from `log.md`)

The run lasted from 2026-12-24T09:00:32Z to 2026-12-25T08:59:53Z. The log entries carry `date -u` stamps written by the agent.
- On 2026-12-24, the entry of 10:29:47Z records kernel rigidity about every subextremal Schwarzschild member. The entry of 10:43:46Z records an AdS neighbourhood at every spherical black hole, including b = L/√3, and the entry of 10:52:33Z the all-spin AdS argument.
- The entry of 11:07:02Z records reading Tian's Theorem A. The entry of 11:10:12Z records the proof of global static axisymmetric AdS uniqueness, the core of Result B.
- Most of the rest of the run went to side results (§I.4).
- From the entry of 2026-12-25T05:46:05Z the agent kept its earlier manuscript as `research_notes.md` and wrote the final one, with lettered theorems.
- Theorem F was added at 06:49:10Z. The entry of 06:53:32Z records the completed fixed-reference argument of Theorem G at both signs, (G1)–(G12).
- The "resumed" entries follow automatic context compactions or the harness's automated Stop-hook prompts. The Stop hook refused 19 attempts to stop, from 09:28Z on 2026-12-24 to 04:34Z on 2026-12-25. Each time it sent a prompt giving the time remaining and asking for an adversarial review and a new attack on the main open part. Neither these prompts nor the task prompt are in the Codex stream, and so they are not in `trace/`.

## References (Part I)

- [Fang] A. J. Fang, On the uniqueness of Kerr–de Sitter spacetimes, arXiv:2509.05789, §1.2.2, Theorems 2.4 and 2.6, Remark 2.5.
- [KL] D. Katona, J. Lucietti, Uniqueness of the extremal Schwarzschild de Sitter spacetime, arXiv:2309.04238.
- [Tian] B. Tian, Uniqueness of axisymmetric static triples on S²×I, arXiv:2612.29932 (December 2026), Definition 1.1, Theorem A, (3.10).
- [McC] S. McCormick, Static systems with many black holes and positive cosmological constant, arXiv:2612.13691, Theorem 4.2.
- [CTdC] M. Casals, R. Teixeira da Costa, Hidden spectral symmetries and mode stability of subextremal Kerr(-de Sitter) black holes, arXiv:2105.13329, Theorem 2, Definition 3.4.
- [HPV] P. Hintz, O. Petersen, A. Vasy, Conditional non-linear stability of Kerr–de Sitter spacetimes in the full subextremal range, arXiv:2508.06620, Assumption 1.2.
- [HV] P. Hintz, A. Vasy, The global non-linear stability of the Kerr–de Sitter family of black holes, arXiv:1606.04014, Theorem 1.4, Remark 1.5, §1.2.
- [Hin] P. Hintz, Uniqueness of Kerr–Newman–de Sitter black holes with small angular momenta, arXiv:1702.05239, Theorem 1.1, §1.
- [GH] O. Graf, G. Holzegel, Mode stability results for the Teukolsky equations on Kerr-anti-de Sitter spacetimes, arXiv:2205.02801, Definition 1.1, Theorem 1.8.
- [CDK] P. T. Chruściel, E. Delay, P. Klinger, On non-degeneracy of Riemannian Schwarzschild-anti de Sitter metrics, arXiv:1710.07597, Theorem A (Theorem 5.1).
- [CDK4] P. T. Chruściel, E. Delay, P. Klinger, Non-singular spacetimes with a negative cosmological constant: IV. Stationary black hole solutions with matter fields, arXiv:1708.04947, §§1–2, Theorem 4.1, §5.
- [Lee] J. M. Lee, Fredholm operators and Einstein metrics on conformally compact manifolds, arXiv:math/0105046.
- [BGL] R. Berens, T. Gravely, A. Lupsasca, Gravitational waves on Kerr black holes II: metric reconstruction with cosmological constant, arXiv:2510.07712, (1.6)–(1.8), (1.12b).
- [DLP] D. Dobkowski-Ryłko, J. Lewandowski, T. Pawłowski, The Petrov type D isolated null surfaces, arXiv:1803.03203.
- [CS] P. T. Chruściel, W. Simon, Towards the classification of static vacuum spacetimes with negative cosmological constant, arXiv:gr-qc/0004032 (abstract).
- [HW] B. Harvie, Y.-K. Wang, On the geometry and uniqueness of asymptotically locally hyperbolic static vacuum black holes, arXiv:2509.18026, Theorem 1.5.
- [HCFJW] X. He, Z. Cao, X. Fang, J. Jing, X. Wu, On uniqueness of static asymptotically anti-de Sitter black hole, Class. Quantum Grav. 37 (2020) 245004, doi:10.1088/1361-6382/abbc45 (abstract, INSPIRE record only).
- Physics Commons issues #1038, #8579, #8612, #5538, #1931 (github.com/OpenRSI-Foundation/physics-commons).

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's manuscript `solution/solution.md` on which the claimed results depend (Part I, §I.1 and §I.3):*

- *II.1: the statements of the class (A1), the invariant (A2), Theorem A and Theorem B (lines 5–27);*
- *II.2: the axial observer (A4)–(A5), the axis lemma and continuation (A6)–(A7), algebraic speciality (A8)–(A12), the horizon data and choice of exterior (A13)–(A15), (A19), the round AdS end (A16)–(A18) and the spatial topology (T1)–(T2) (lines 81–125 and 165–309);*
- *II.3: the proof of Theorem B, (B1)–(B11) (lines 320–446), and lines 461–465, (D2), which the proof of Theorem F uses;*
- *II.4: Theorem F and its proof, (F1)–(F4) (lines 764–797);*
- *II.5: Theorem G, its proof (G1)–(G12) and the uniform-closeness paragraph (lines 801–966);*
- *II.6: the run's paragraph on sources and the remaining problem (lines 2368–2376).*

*Equation and theorem numbers are the run's own. Excerpts keep cross-references to Theorems A, B, F and G and to equations that are in this part. "Theorem C" in the proof of Theorem G (lines 915 and 926) is Lee's Theorem C, cited there, not the run's Theorem C.*

*Editorial changes are only these:*

- *Omitted line ranges are marked "Omitted from this document".*
- *Where a sentence or clause inside a kept line is cut, the cut is marked […] and the source line before the excerpt says which lines have cuts. All cut sentences and clauses concern Theorems C, D or E, (M1), or the axis integral (B4) of the point condition, none of which is claimed.*
- *A link to a file that is not in `verify/`, and the run's phrase "the working archive", are followed by the tag "[not included]".*
- *A line in square brackets before each excerpt gives its source line range.*

*Some kept sentences still mention material that is not claimed: the "point condition" clause in Theorem B's statement (line 27), the Nariai alternatives of Theorems A and F, the "static Nariai limit" in the heading at line 962, the AdS connected-subset remark of line 807, and "causal comparisons" in line 2376. Part I, §I.4 says what is claimed.*

*Links to scripts (`check_….py`) name files of the run. Those without the tag are byte-identical copies in `verify/solution/`. Some of them print the run's earlier equation numbers, such as "(60)". The link `../log.md` in line 2376 points to the run's work log, which is `log.md` in this package. Links to `../sources/…` and `searches.json` point to the run's captured search records, which are not included. Where the run says "independent", it means a second derivation by the same agent.*

*The rest of the run's write-up (`solution.md` is about 456 KB; `research_notes.md` and the other files of its `solution/` directory) is not part of this submission. It is available on request.*


*[Omitted from this document: solution.md lines 1–3: the run's title and preamble. The preamble summarises Theorems G, Q, R, S, D, L, M, I, N, O, P and T. Of these only Theorem G is claimed here. The claimed statements are in Part I, §I.1.]*

## II.1 Statements: the class (A1), Theorem A and Theorem B

*[solution.md, lines 5–27]*

## Statements

Write $\lambda=\Lambda/3$. Use four-dimensional signature $-+++$, geometric units and an axial field $\Phi$ of period $2\pi$. The following is the class in which the results are proved. There is a global circular exterior with stationary time $t\in\mathbb R$, smooth connected spatial section $S$, and spacelike axial orbits away from their fixed sets. Locally, away from those sets, the metric is
$$
 g=h-N^2dt^2+X(d\phi-w\,dt)^2,\qquad q=h+X\,d\phi^2,\qquad N>0,\quad X>0.
 \tag{A1}
$$
Here $q$ is the metric of a time section. The functions and $q$ extend smoothly across ordinary axes with unit rotation slope. The closure of $S$ after adjoining its two ends is compact. A finite end has a regular bifurcation sphere, constant angular velocity $\Omega_h$, nonzero surface gravity of magnitude $\kappa_h$, and the usual smooth two-sided Killing collar. In proper distance $s$ from the sphere in $q$, its tangential metric and $w$ are smooth even functions, $w=\Omega_h+O(s^2)$ and $N=\kappa_hs+O(s^3)$ with a smooth odd extension. In dS both ends are of this kind. In AdS the other end has a smooth geodesic compactification with the unit nonrotating time of the prescribed round cylinder. These are explicit regularity and global-action assumptions for a special case of the question. The axis criterion below requires no prescribed shape of the orbit space or simple connectivity of $S$.

Let $C$ be the spacetime Weyl curvature and let the star act on the first pair of its indices. Form the complex scalar
$$
 I=C_{abcd}C^{abcd}+i\,({}^\star C)_{abcd}C^{abcd}.
 \tag{A2}
$$
On a timelike component of the rotation axis take a null geodesic in that component. A prime in the next equation means differentiation in an affine parameter on this geodesic. Both a constant affine reparametrization and a reversal of spacetime orientation preserve the test.

**Theorem A.** In the class above, the exterior is subextremal Kerr–de Sitter for $\Lambda>0$, or subextremal Kerr–AdS with $|a|<L$ for $\Lambda<0$, if and only if on some nonempty open interval of one such geodesic $I$ varies and
$$
                         6I I''-7(I')^2=0.                              \tag{A3}
$$
Positive-mass Schwarzschild members are included. In the AdS case with an ordinary axis reaching infinity the variation qualification can be omitted on such an axis. In dS a constant axial $I$ instead forces a static or rotating Nariai patch, so unequal horizon areas also dispense with the variation qualification. The dS result identifies the block between horizons. It applies in particular if the additional spacelike conformal infinity in the question exists. No condition on the metric beyond the cosmological horizon is used to prove this conditional result.

**Theorem B.** In the AdS class (A1), take the usual effective circle action on the round end. If the total Komar angular momentum is zero, the whole exterior is positive-mass Schwarzschild–AdS. Equivalently, it suffices that $I$ be real and nonnegative at **one ordinary exterior axis point**. There is no assumption on the boundary energy density, surface gravity, or closeness to a reference metric. The disk topology needed in the proof follows from the round end. In the two-horizon product class in dS with the standard axial action on $S^2\times[0,1]$, the same point condition gives Schwarzschild–dS or the static Nariai patch. Unequal horizon areas select Schwarzschild–dS.

*[Omitted from this document: solution.md lines 28–80: Theorems C, D and E, a magnitude-only staticity test, a summary paragraph, and a derivative-free form of Theorem A with (M1)–(M3). None of these is claimed (Part I, §I.4).]*


## II.2 The axial observer, local determination and the horizon data (dependencies)

*[solution.md, lines 81–125: the sections "What one axial observer measures" and "Local determination and global continuation", up to its subsection on the orbit area]*

## What one axial observer measures

Let $l$ be proper length on the axis in $q$, increasing in a chosen direction. The fixed surface of the axial action is totally geodesic. Its metric is $-N(l)^2dt^2+dl^2$. A null geodesic of unit Killing energy has affine differential $dx=N\,dl$ in the increasing direction. Write $F=N^2$ on this axis and define
$$
       e=-\frac{F''+2\lambda}{4},\qquad b=\frac{w'}2,\qquad E=e+ib .
 \tag{A4}
$$
Then $I=48E^2$ up to complex conjugation. To see this, use a unit time vector $T/N$ and the unit axis tangent as directions 0 and 1. On their orthogonal plane the isotropy acts by all rotations. Both electric and magnetic Weyl matrices are trace-free and have the form $\operatorname{diag}(-2v,v,v)$. The fixed surface has Gaussian curvature $-N_{ll}/N=-F''/2$. Its Gauss equation gives $C_{0101}=F''/2+\lambda=-2e$. For the magnetic component, choose an oriented normal frame along the fixed surface transported by time translation. In normal Cartesian coordinates $u,v$ the cross components to first order are $g_{tu}=wv$ and $g_{tv}=-wu$. The normal connection in the $t$ direction is therefore $-w$ in that frame. Its curvature on the orthonormal tangent pair is $\pm w_l/N$ since the other connection component is stationary. The normal Ricci equation of a totally geodesic surface identifies this curvature with $\pm C_{0123}$. Thus the repeated magnetic eigenvalue is $\pm b$. Finally the two Weyl contractions are $8(\operatorname{tr}\mathbb E^2-\operatorname{tr}\mathbb B^2)$ and $\pm16\operatorname{tr}(\mathbb E\mathbb B)$, giving the assertion. In particular,
$$
                 |I|-\operatorname{Re}I=24(w')^2.                      \tag{A5}
$$
The algebraic repetition of Weyl eigenvalues at a point on the axis follows from isotropy for every metric in this class. Equation (A3) restricts how the curvature *varies along* the axis.

## Local determination and global continuation

**Axis lemma.** The analytic germ at an ordinary axis is determined by $F(x)$ and $w(x)$ on an open axis interval. Equality uses the same normalization of time, axial period, affine origin and additive rotation frame.

At any interior point there is a constant linear combination of the Killing fields timelike on a neighborhood, including at an ordinary axis. The stationary vacuum Einstein equations there are real analytic in spatial harmonic coordinates and harmonic stationary time. For an account of this interior analyticity see Chruściel and Delay, introduction and §6. One way to obtain the coordinates is to solve for three invariant harmonic functions and an invariant correction to the time coordinate on a small ball transverse to the timelike field. The principal coefficients on functions constant along the field are positive definite. In the resulting coordinates the reduced Einstein equations are an analytic elliptic system. Killing fields are analytic by their Jacobi equations. This argument concerns interior points even when the original stationary time becomes spacelike. [Chruściel and Delay](https://arxiv.org/abs/1102.0114)

Use an isothermal chart $x,y$ on the meridian, $h=H(dx^2+dy^2)$, with the ordinary axis at $y=0$. It is analytic across the axis in signed $y$. For instance, exponentiate a unit normal field to the analytic fixed surface along a transverse curve in it. The orbit metric on this signed meridian is analytic since $\Phi/y$ extends analytically and is independent of $T$ there. Straighten the reflection axis by a harmonic coordinate vanishing on it and its conjugate. Write $W=N\sqrt X$. It is odd with $W_y>0$ and the other regular fields are even. Change the holomorphic chart by the real analytic reparametrization with axis derivative $W_y(x,0)$ to set the new $W_y=1$. Unit conicity gives $1=N\sqrt H$ on the axis. Thus $dx=N\,dl$ and $H(x,0)=1/F$.

Set $U=W/y,\ k=\log U,\ V=\log(X/W)-\log y,\ n=\log H$. All unknowns are even. With flat derivatives,
$$
\begin{aligned}
\Delta U+2 U_y/y &= -2\Lambda e^n U,\\
\Delta V+V_y/y &= -\nabla k\cdot\nabla V-k_y/y-y^2 e^{2V}|\nabla w|^2,\\
\Delta w+3w_y/y &=-(\nabla k+2\nabla V)\cdot\nabla w,\\
\Delta n &=(k_y-V_y)/y+
      (|\nabla k|^2-|\nabla V|^2+y^2e^{2V}|\nabla w|^2)/2 .
\end{aligned}                                                           \tag{A6}
$$
For a derivation put $G=(g_{AB})_{A,B=t,\phi}$, $Q=G/W$ and $J_i=Q^{-1}\partial_iQ$. The block Christoffels are $\Gamma^i_{AB}=-D^iG_{AB}/2$ and $\Gamma^A_{iB}=(G^{-1}\partial_iG)^A{}_B/2$. The vertical equations give $\Delta_h W=-2\Lambda W$ and $D_i(WJ^i)=0$. The horizontal Ricci tensor is $\mathrm{Ric}(h)_{ij}-D_iD_j\log W-\operatorname{tr}(G^{-1}\partial_iG\,G^{-1}\partial_jG)/4$. Substituting $\frac12\operatorname{tr}(J_iJ_j)=v_i v_j-e^{2v}w_iw_j$, $v=\log(X/W)$, and taking its horizontal trace gives the last equation of (A6). The first three are the area and the two independent vertical equations.

The initial values are $1,-\log F,w,-\log F$ for $U,V,w,n$. At degree $y^{m-2}$, $m=2,4,\ldots$, solve in that order with divisors $m(m+1),m^2,m(m+2),m(m-1)$. The only terms on the right using the new order are $k_y/y,V_y/y$ for fields already solved. Thus all coefficients agree for matching data. Analyticity gives a genuine isometry on an exterior patch, including the marked fields. The argument is a uniqueness recursion for existing metrics.

**Continuation lemma.** On the open spatial section use the Riemannian metric
$$
                            q_*=(1+N^{-2})q .                            \tag{A7}
$$
It is complete. At a horizon it dominates a positive constant times $ds^2/s^2$. At AdS infinity $q$ itself is complete towards the end. Away from the end collars all escaping curves are excluded by compactness. This metric, the lapse, shift and axial field are analytic at every point of $S$ in the interior structure just described. The circular slice is locally analytic there. It can be characterized by the closed time form $-(T^\flat+w\Phi^\flat)/N^2$ and its integral hypersurfaces, with smooth analytic division of $g(T,\Phi)$ by $X$ at an axis.

A marked local isometry gives a local isometry of $q_*$. Its germ continues along any finite broken geodesic of its source into a **complete** target. In parallel frames along paired geodesics, every covariant curvature derivative is an analytic function of the geodesic parameter. The germs give equality on an initial interval, then everywhere on the segment. At the endpoint, equality of these curvature jets gives equality of curvatures along short normal rays by their Taylor series. Jacobi fields with matching initial data identify the normal-ball metrics. This continues the germ, uniquely. Paths and path homotopies can be subdivided into such balls. For a compact family of piecewise smooth paths of bounded lengths, the continued paths lie in a compact target ball by completeness, with a uniform positive normal radius on that ball. This proves single-valued continuation on a simply connected source. Germs need only be continued along individual paths when excluding an incomplete comparison model. Analyticity preserves the identities on $N,w,\Phi$, and hence on $q$ and the spacetime metric, throughout the continuation. A constant time rescaling or a rotating-frame change needed to match the germs can first be made on one model. It preserves completeness of (A7).

Between two complete sections a local isometry from a simply connected model extends to a covering of the candidate. This follows by the same continuation on universal covers applied also to the inverse germ, or by path lifting for complete Riemannian local isometries. For a subextremal Kerr model the covering has degree one. For small $\epsilon>0$ each finite end contributes one sphere to the level $N=\epsilon$, since the normal derivative is nonzero, and there are no other components. Both model and candidate have the same number of such ends. The restriction over each candidate sphere is a covering of a simply connected sphere. Counting the components of its preimage proves degree one. This avoids a topology assumption on the candidate spatial section in Theorem A.


*[Omitted from this document: solution.md lines 126–164: the subsection "Two transverse coefficients of the orbit area", (Y1)–(Y3). The excerpts below do not use it.]*

*[solution.md, lines 165–309: the sections "From the axial equation to algebraic speciality", "Horizon data and the choice of exterior", "An independent determination from the round AdS end" and "The spatial topology at a round AdS end", up to its subsection on a global circular time]*

## From the axial equation to algebraic speciality

The subextremal Kerr metrics at either sign have, in Boyer–Lindquist radius $r$ on an ordinary axis, $dx=dr$ in the usual time normalization and
$$
 F=1-\lambda r^2-\frac{2Mr}{r^2+a^2},\qquad
 w=\mathrm{const}+\frac{2Mar}{(r^2+a^2)^2},\qquad E=\frac{M}{(r+ia)^3}.
 \tag{A8}
$$
The scalar (A2) is unaffected by a change of the stationary frame and its affine equation is covariant under time rescaling. This proves necessity, including $a=0$.

Conversely (A3), (A4) and analyticity give, on a nonconstant branch,
$$
 E=\frac{A}{(x-z)^3},\quad
 F=c_0+c_1x-\lambda x^2-2\operatorname{Re}\frac{A}{x-z},\quad
 w=c_w-\operatorname{Im}\frac{A}{(x-z)^2},
 \tag{A9}
$$
where $A,z$ are complex, $A\ne0$, and the three $c$'s are real. Indeed $6I I''-7I'^2$ is a nonzero constant multiple of $E^2(3E E''-4E'^2)$ or its conjugate. On a nonzero open subinterval $(E^{-1/3})''=0$. The resulting rational functions agree wherever the axis is regular by analytic continuation. At a zero of $E$ of order $j>0$ the expression $3EE''-4E'^2$ would have leading coefficient $-j(j+3)$ times the square of the first coefficient of $E$.

We need a tensor consequence of (A9) away from the axis. Define $\mathcal W$ on complex self-dual bivectors, $I_k=\operatorname{tr}(\mathcal W^k)$. Then throughout the open exterior
$$
                I_2\mathcal W^2-I_3\mathcal W-\tfrac13 I_2^2\,1=0 .     \tag{A10}
$$
Here is a proof that includes real parameter choices outside any one coordinate family. Use the local vacuum Plebański–Demiański metrics with $\Sigma=r^2+p^2$, $f=1-\alpha pr$,
$$
\begin{split}
g&=\frac{\Sigma}{f^2}(dr^2/Q+dp^2/P)
  +\frac{-Q(d\tau+p^2d\sigma)^2+P(d\tau-r^2d\sigma)^2}{f^2\Sigma},\\
P&=k+2np-\varepsilon p^2+2\alpha mp^3-(\alpha^2k+\lambda)p^4,\\
Q&=k-2mr+\varepsilon r^2-2\alpha nr^3-(\alpha^2k+\lambda)r^4 .
\end{split}                                                            \tag{A11}
$$
They have type D when their single principal Weyl component is nonzero. We use their metric and curvature as given by Griffiths and Podolský, equations (5)–(10), with a change of sign of their second Killing coordinate. [Griffiths and Podolský](https://arxiv.org/abs/gr-qc/0511091)

At a simple root $P(b_0)=0$ with $Q>0$, choose the locally regular generator $-2(\partial_\sigma-b_0^2\partial_\tau)/P'(b_0)$ and $T=\partial_\tau$. On the side $P>0$ its period is $2\pi$. Let $S_0=r^2+b_0^2$, $f_0=1-\alpha b_0r$. Evaluating the Gram block and the meridional line element gives
$$
 F=\frac{Q}{f_0^2S_0},\quad w=-\frac{P'(b_0)}{2S_0}-\frac{b_0Q}{S_0^2},
 \quad x=x_0+\frac r{f_0},\quad E=(m+in)\frac{f_0^3}{(r+ib_0)^3}.
 \tag{A12}
$$
The last equality also follows by applying $d/dx=f_0^2\,d/dr$ in (A4). Thus $A=(m+in)/(1+i\alpha b_0^2)^3$ and $z=x_0-ib_0/(1+i\alpha b_0^2)$. These metrics realize an open set of the seven real constants in (A9) for **each fixed** $\lambda$. Near $b_0=0$ solve $P(b_0)=0$ for $k$. At $b_0=x_0=0$, choose $n\ne0$ and $\varepsilon$ large enough that $Q>0$ on a common positive $r$ interval. There $A=m+in$, $c_0=\varepsilon$, $c_1=-2\alpha n$. The $b_0$ derivative of $\operatorname{Im}z$ is $-1$ and the $x_0$ derivative of $\operatorname{Re}z$ is $1$. The remaining four-parameter Jacobian has determinant $-2n$. An independent constant rotating frame changes $c_w$ freely. This proves openness. [Symbolic computation directly from the Gram matrix](check_meridional_axis.py)

Every type D member satisfies (A10) by its two eigenvalues with multiplicities one and two. In the normalized chart (A6), each Taylor coefficient of $U,e^V,e^n,w$ is rational in $F,w$ and finitely many of their $x$ derivatives. This follows by the recursion with $U_0=1$ and $e^{V_0}=e^{n_0}=1/F$. Undifferentiated logarithms do not occur except inside these exponentials. The volume factor is $WH$ on $y>0$, so the Weyl tensor, the Hodge star, the self-dual projection and (A10) have Laurent coefficients obtained by rational operations too. Insert (A9). The real and imaginary parts of each such coefficient are rational functions of $x$ and the seven real constants. They vanish on the open set obtained from (A11), hence identically wherever defined. In (A6) the denominators at an ordinary point are nonzero by $F>0$ and $A/(x-z)^3$ finite. Analyticity implies (A10) on a patch and then on the entire connected exterior. Merely setting the scalar discriminant of $\mathcal W$ to zero would leave a possible type II Jordan block.

## Horizon data and the choice of exterior

Use a regular cut on the **open branch** of the black-hole Killing horizon. The tensor identity (A10) reaches it by smoothness in a regular spacetime chart. On a vacuum Killing horizon an adapted null tetrad has $\Psi_0=\Psi_1=0$, and $\Psi_2$ is, up to conjugation,
$$
                  \Psi_2=-\tfrac12(K_H-\lambda+i\mathcal B_H).
 \tag{A13}
$$
Here $K_H$ is the Gaussian curvature and $\mathcal B_H$ is the curvature of the normal connection expressed in the horizon area form. Where $\Psi_2\ne0$, (A10) kills the Jordan block for the repeated eigenvalue. The Weyl tensor is type D there. Equations (75)–(81) of Dobkowski-Ryłko, Lewandowski and Pawłowski give the type D equation on this belt. If $z_H$ is the area latitude, so the section is $dz_H^2/X_H+X_H\,d\phi^2$, it reads $3\Psi_2\partial_{z_H}^2\Psi_2-4(\partial_{z_H}\Psi_2)^2=0$. The reason is that the twice-contracted trace-free Hessian of an invariant scalar in this frame is $X_H\partial_{z_H}^2/2$. A Killing horizon supplies their stationarity-to-second-order hypothesis. [Horizon curvature identities and type D equation](https://arxiv.org/abs/1803.03203) · [Axisymmetric reduction and no-hair theorem, §§IV–V](https://arxiv.org/abs/1803.05463)

The intrinsic data used by that theorem determine a germ on the **exterior side** here. Near the open horizon in an isothermal meridian chart $h=H(ds^2+dy^2)$, let $K=T+\Omega_h\Phi$, $w=\Omega_h+w_2s^2+O(s^4)$ and $N=\kappa_h\sqrt{H_h}\,s+O(s^3)$. Replace the Killing block by its negative in the ordered basis $(\Phi,K/\kappa_h)$, retaining $h$. This local Lorentzian metric is Einstein by the block equations preceding (A6). Give its second generator period $2\pi$. It has an ordinary smooth axis at $s=0$ since its squared norm is $H_hs^2+O(s^4)$ and its cross term is $O(s^2)$ with even quotients. The surviving time norm there is $-X_H$. Its axis affine coordinate is $dz_H=\sqrt{H_hX_H}\,dy$, and its axis shift is $-X_H w_2/(\kappa_h H_h)$.

In the original spacetime the horizon Komar angular momentum per unit $z_H$ is $j=-X_H w_2/(4\kappa_h H_h)$ for an orientation into the exterior. Indeed the spatial second fundamental form contracted with the unit meridional normal and the axial field is $-X\partial_\nu w/(2N)$. Integrate with $dA=dz_H\,d\phi$ and factor $1/(8\pi)$. Equivalently the axial component of the normal connection is $\pm4j$, as follows using the null normals made from the slice normal and its spatial normal to the section. Thus $\mathcal B_H=\pm4\,\partial_{z_H}j$ and $j$ vanishes at a regular pole. The section metric and normal curvature determine $X_H,j$ on the entire sphere. Applying the axis lemma to the auxiliary metric proves exterior-side local uniqueness after matching $\kappa_h$ and the rotating frame. It also proves analyticity of $X_H,j$ on the open rod without an analyticity assumption on the original horizon.

Consequently the polynomial differential equation for $\Psi_2$ extends along the whole open horizon rod if it holds on a belt. As in (A9), a nontrivial analytic solution has no interior zero and its inverse cube root is affine. It has no pole or zero at a finite endpoint either, by regularity and this explicit form. The spherical no-hair theorem in §V.F of the cited paper now identifies the intrinsic section data with a generalized Kerr or Schwarzschild horizon, or a near-horizon limit at a multiple root. An identically zero $\Psi_2$ instead gives $K_H=\lambda$ and $\mathcal B_H=0$. On a sphere this requires $\lambda>0$ and is the round de Sitter horizon with $j=0$. Local uniqueness would give constant curvature and $I=0$ on the connected exterior, contrary to the varying axial scalar. [Scope of the horizon theorem and the three embedding classes](https://arxiv.org/abs/1803.05463)

The near-horizon limit alternative cannot give a varying $I$ on an ordinary axis. In its usual circular form the axial coefficient $X_H$ and all scalar curvature invariants depend only on latitude. This follows also by setting $r=r_h+\epsilon u$ in Kerr, taking the corotating angle and the near-horizon time rescaling. The scalar $I$ is $48M^2/(r+ia\cos\theta)^6$ up to conjugation. In the limit it depends only on $\theta$, as does $X$. Hence $dI\wedge dX=0$ first locally and then everywhere by analyticity in the actual exterior. At any ordinary axis $X=y^2H(x,0)+O(y^4)$, so the order-$y$ term of this identity gives $I_x(x,0)=0$. This excludes static and rotating near-horizon limits alike.

For an ordinary comparison put $r_h>0$, using the simultaneous sign change of $r,M$ if necessary. The horizon parameters of the no-hair theorem satisfy $\Xi=1+\lambda a^2>0$. For example if $B=\mathcal A_h/(4\pi)$, $\eta=1-\lambda B$, $t=2J/(B\eta)$, the nonzero horizon solution gives $r_h^2=B/(1+\eta t^2)$, $a^2=t^2r_h^2$, and $\Xi=(1+t^2)/(1+\eta t^2)>0$. These formulas follow from the pole conditions in the intrinsic classification, equivalently its equations (96)–(102). The round case has $a=0$. Write
$$
                  \Delta=(r^2+a^2)(1-\lambda r^2)-2Mr.
 \tag{A14}
$$
The locally matched side of a simple root has $\Delta>0$. Paths within a positive block can be developed into the complete candidate using (A7). For $r>0$ on its equator,
$$
 X=\frac{\Xi(r^2+a^2)+2Ma^2/r}{\Xi^2},\qquad
 N^2=\frac{\Delta}{\Xi^2 X},\qquad h_{rr}=\frac{r^2}{\Delta}.
 \tag{A15}
$$
A constant rescaling of comparison time changes $N$ by a positive factor and has no effect on the distance tests. The local match at the horizon can be made near its equator by the equality of the whole section data.

* For $M<0$ a positive root requires $\lambda>0$. There is exactly one positive root, by the signs of the coefficients, and the positive block proceeds inward. If $a\ne0$, $X$ reaches zero at a positive radius with $\Delta>0$, so $N$ diverges along a path of finite $q_*$ length. If $a=0$, $N$ diverges at $r=0$, again at finite length. Either contradicts completeness and finiteness of the continued fields. The massless ordinary metric has $I=0$ and was already excluded.
* For $M>0$, if a decreasing positive block reaches zero with $a\ne0$, then $X$ diverges there and $(1+N^{-2})h_{rr}=O(r)$. This contradicts finiteness of $X$ at a finite-distance limit. For $a=0$ there is no positive static block adjacent to $r=0$ at positive mass.
* A finite multiple root bounding a positive interval with an ordinary sphere has infinite $q$ distance, since $h_{rr}=(r^2+a^2\cos^2\theta)/\Delta$ and $r>0$. In dS the candidate $q$ has finite diameter, including the two regular collars. The comparison block with a simple and a multiple horizon has complete $q_*$ and is simply connected. Its covering of the candidate has finite degree: each of the two small-$N$ spheres downstairs has a sphere lift, and upstairs there are only two such components. Near a positive multiple root of order $k$, $N$ is a smooth positive angular factor times $|r-r_*|^{k/2}$, with strictly monotone dependence on $r$ near that root. The covering therefore has degree one, contradicting the infinite $q$ diameter. In AdS strict convexity $\Delta''=2-2\lambda a^2-12\lambda r^2>0$ precludes a simple and a multiple root bounding the same positive interval.
* The remaining positive-mass dS interval is between two positive simple roots with $\Delta>0$ between them. For $a\ne0$, $\Delta(0)>0$ and $\Delta(+\infty)<0$. Counting signs and the degree four identifies these as the outer black-hole and cosmological roots, with a smaller positive root and a negative one. For $a=0$ the same conclusion follows directly from $1-2M/r-\lambda r^2$. In AdS the remaining interval is beyond the largest positive simple root. For $M>0$, $X>0$ off the usual axes throughout these blocks. Indeed the Boyer–Lindquist angular numerator is $\Xi(r^2+a^2)(r^2+a^2\cos^2\theta)+2Mra^2\sin^2\theta$. These are the standard smooth subextremal models.

Both remaining models are simply connected on a spatial section and have complete $q_*$. The continuation lemma produces the global isometry and fixes the covering degree. This proves Theorem A for a varying scalar. At the round AdS end $I\to0$. If it is constant on an ordinary axis segment of an axis reaching infinity, it vanishes on that component by analyticity. Equations (A4) give $w'=0$, $F''=2/L^2$. In units $L=1$ and with the affine origin chosen at the end as in (A17) below, $F=x^2+1$. The axis lemma matches $F,w$ locally to empty AdS, and analytic continuation gives vanishing Weyl curvature everywhere. Its horizon data in (A13) would give $K_H=\lambda<0$ on a sphere. This proves the last AdS assertion.

**The constant branch in dS.** If $I$ is constant on an ordinary axial interval, (A4) makes $E$ constant there. The tensor identity (A10) still follows. For a nonzero constant $E_0$, the functions $E_R=E_0(1-x/R)^{-3}$ of (A9) converge with every derivative on compact axial intervals to $E_0$. Fix $F,F',w$ at a point by their integration constants. Each transverse coefficient of (A10) is a rational expression in a finite number of these axis jets, regular at $F>0$. The vanishing coefficient identities therefore pass to the constant data; for $E_0=0$ take a further limit. This is a coefficient argument and requires no convergence of a sequence of global spacetimes.

Apply the horizon proof above. If $\Psi_2$ is zero on the full horizon, its round untwisted data match the ordinary de Sitter cosmological horizon. The complete simply connected spatial comparison is the open static ball with its regular center. A covering preserving $N$ cannot take its single connected small-$N$ sphere onto the two components downstairs. Ordinary nonzero-mass Kerr alternatives have already been reduced to the physical subextremal blocks, where every ordinary axis has varying $I$. For the remaining multiple-root horizon data, the local nondegenerate comparison can be written explicitly with $\Sigma_h=r_h^2+a^2\cos^2\theta$, $\Delta_\theta=1+\lambda a^2\cos^2\theta$, $X_h=(r_h^2+a^2)^2\Delta_\theta\sin^2\theta/(\Xi^2\Sigma_h)$:
$$
 \begin{aligned}
 g_0&=\Sigma_h[-D\,d\tau^2+d\rho^2/D+d\theta^2/\Delta_\theta]
           +X_h(d\phi+k\rho\,d\tau)^2,\\
 D&=\rho+V\rho^2,\quad V=1-\lambda a^2-6\lambda r_h^2,\qquad
 k=2ar_h\Xi/(r_h^2+a^2).
 \end{aligned}                                                         \tag{A19}
$$
For example keep $r_h$ fixed, replace $a^2$ by $a_\epsilon^2=a^2-\epsilon r_h/(1+\lambda r_h^2)$ and select $M_\epsilon$ from $\Delta_\epsilon(r_h)=0$. Choose the sign of $\epsilon$ that keeps $a_\epsilon^2\ge0$. Then $\Delta'_\epsilon(r_h)=\epsilon$ and $\epsilon^{-2}\Delta_\epsilon(r_h+\epsilon\rho)\to D$. Use the corotating angle and $dt=(r_h^2+a_\epsilon^2)d\tau/\epsilon$. The horizon metrics and normal curvatures converge to the model data by their smooth Kerr formulas in area latitude. The horizon axis lemma therefore matches the prescribed side to (A19). If $V\ge0$ its lapse $\sqrt{\Sigma_h D}$ grows without bound along a ray as $\rho\to\infty$. Every finite segment can be developed into the candidate where the lapse is bounded on the compact dS closure. This excludes the cold and triple-root limits. If $V<0$ the patch $0<\rho<-1/V$ has two regular simple horizons with identical section metrics. Its complete simply connected section in (A7) gives the degree-one covering as before. These are precisely the static and rotating Nariai patches. They have constant axial curvature invariants. This statement is about the interhorizon block; no extension of a Nariai block to smooth spacelike infinity is asserted. [Horizon data, scaling and four-dimensional checks](check_horizon.py)

## An independent determination from the round AdS end

This proof of the AdS implication for an axis reaching infinity uses neither type D horizon classification nor (A10). It also checks what happens at $|a|=L$. In this section set $L=1$. In a round geodesic defining function $\rho$, the tangential compact metric $\gamma_\rho$ has the same coefficients as empty AdS at orders $0,1,2,4$. The freely specified term is $\rho^3 T$, smooth and trace-free. For the order-four assertion the tangential Einstein equation is
$$
 \rho\gamma''-2\gamma'-(\operatorname{tr}_\gamma\gamma')\gamma
 -2\rho\,\mathrm{Ric}(\gamma)+\tfrac{\rho}{2}(\operatorname{tr}_\gamma\gamma')\gamma'
 -\rho\gamma'\gamma^{-1}\gamma'=0.                                    \tag{A16}
$$
Here primes are normal derivatives, the trace and Ricci tensor use $\gamma_\rho$. The normal equation is $\operatorname{tr}(\gamma^{-1}\gamma'')-\rho^{-1}\operatorname{tr}(\gamma^{-1}\gamma')-\tfrac12\operatorname{tr}((\gamma^{-1}\gamma')^2)=0$. The tangential indicial term for a difference $\rho^m D$ is $m[(m-3)D-(\operatorname{tr} D)\gamma_0]\rho^{m-1}$. The normal trace term is $m(m-2)\operatorname{tr}D\,\rho^{m-2}$. These equations fix the first and second coefficients by comparison with empty AdS. At order four the cubic difference contributes nothing since $\gamma'_0=0$ and the intrinsic Ricci term carries a factor of $\rho$. The two indicial terms force $D=0$ at that order. This is the geodesic Einstein expansion in boundary dimension three. [Fefferman and Graham, §4](https://arxiv.org/abs/0710.0919)

On the axis $\rho N=1+\rho^2/4+n_3\rho^3+O(\rho^5)$. The shift is $O(\rho^3)$ even on the axis because the mixed tangential component is smoothly divisible by the squared axial radius. Choose the additive constant in $x$ by integrating $dx=-(\rho N)d\rho/\rho^2$ with zero constant term. Then
$$
 x=\rho^{-1}-\rho/4-n_3\rho^2/2+O(\rho^4),\qquad
 F=x^2+1+3n_3/x+O(x^{-3}),\qquad w=O(x^{-3}).                         \tag{A17}
$$
The remainders can be differentiated in $x$ with a loss of one inverse power per derivative. Thus $e$ has no $x^{-4}$ term and $b=O(x^{-4})$. In (A9) this first forces $A=M$ real, then $\operatorname{Re}z=0$. Write $z=-ia$. The constant and linear terms of $F$ and the constant of $w$ are fixed by (A17). We obtain exactly (A8), with $w_\infty=0$, so far for arbitrary real $M\ne0,a$.

To determine whether these parameters actually describe a regular Kerr black hole, put $D=1-a^2\sin^2\theta$, $\Sigma=r^2+a^2\cos^2\theta/D$, $\Delta=(r^2+a^2)(1+r^2)-2Mr$. There is an analytic comparison metric near either boundary pole for **every** $a$, even $|a|=1$:
$$
 g=\Sigma\left(\frac{dr^2}{\Delta}+\frac{d\theta^2}{D}\right)
 +\frac{-\Delta(dt-a\sin^2\theta\,d\phi)^2+
 \sin^2\theta[a(1+r^2)dt-(r^2+a^2)d\phi]^2}{D^2\Sigma}.               \tag{A18}
$$
For $|a|<1$ this follows from Kerr by passing to the nonrotating angular coordinate and setting $\sin^2\theta_{\rm BL}=(1-a^2)\sin^2\theta/D$. For each $D>0$ the block coefficients are rational in $a$, so the Einstein identities extend there. At $\theta=0$ the polar coefficients have ordinary unit slope, $x=r$ and the lapse and shift are precisely those just recovered. The axis lemma gives a marked local isometry. On $0\le\theta\le\theta_0$ with $D>0$ throughout, choose $r$ uniformly large. The comparison circular slice is regular with $X>0$, and its interior can be developed into the complete candidate by (A7). In particular any point with that $r$ and polar angle can be reached from a matched axis patch.

The quantity $N^3\sqrt{|I|/48}$ is bounded on the candidate. It tends to zero at a regular horizon and is bounded on the compact core. At conformal infinity the compact metric differs from compactified empty AdS by $O(\rho^3)$ with its differentiated Taylor bounds. Its Weyl tensor is $O(\rho)$, so the physical Weyl components in a conformally rescaled smooth unit frame are $O(\rho^3)$. For (A18), $N\sim r/\sqrt D$ and $\sqrt{|I|/48}\sim |M|/r^3$ at a fixed such latitude. For example the exact expression for $|I|/48$ is $M^2/\Sigma^3$, by the explicit Kerr curvature and continuation of its squared modulus as a rational identity in $a$. The bound would have to dominate $|M|D^{-3/2}$ at every such latitude. Letting $D\downarrow0$ excludes both $|a|>1$ and $|a|=1$. This step uses no analyticity of boundary measurements.

Now (A18) is the ordinary Kerr metric near the entire outer end. For negative mass the equatorial path to $X=0$ in (A15), or to $r=0$ for $a=0$, gives the same finite-length contradiction as above. If $M>0$ and the chosen axis runs to the black-hole horizon, its first inward lapse zero is simple in $x$ because $F'=2\,dN/dl$ has nonzero limit. Thus the inferred root is simple and positive by (A14). Even without this last axis incidence hypothesis, $M>0$ with no positive root and $a\ne0$ leads at finite length to the equatorial divergence of $X$ at $r=0$. At a double root the model $q_*$ is complete and its small lapse spheres give a degree-one cover as before. On the only small-lapse end, $|\nabla N|_q\to0$ on a model polar ray, contradicting the uniform limit $\kappa_h>0$ on the candidate sphere. This handles every root possibility. The covering argument proves the global Kerr identification. [Independent metric and end checks](check_axis_criterion.py)

## The spatial topology at a round AdS end

The following argument shows why the disk needed for Theorem B is available. Put $\mathbb K=-(dw\otimes\Phi^\flat+\Phi^\flat\otimes dw)/(2N)$ with the spatial metric $q$ used for the dual. This is the second fundamental form in (A1) with $\partial_tq=-2N\mathbb K+\mathcal L_{-w\Phi}q$. It is trace-free and $k^2=|\mathbb K|^2=X|dw|^2/(2N^2)$. The stationary evolution gives $\mathrm{Ric}_q-\nabla^2N/N=\Lambda q+2\mathbb K^2-\mathcal L_{-w\Phi}\mathbb K/N$, while the trace evolution gives $\Delta N=(k^2-\Lambda)N$. The Lie derivative term before division by $N$ is $(X/N)dw\otimes dw$, using axial invariance. Hence
$$
 D=\mathrm{Ric}_q-\nabla^2N/N+q\,\Delta N/N
 =k^2q-\frac{X}{2N^2}dw\otimes dw+
       \frac{|dw|^2}{2N^2}\Phi^\flat\otimes\Phi^\flat \ \succeq\ 0 .    \tag{T1}
$$
Its eigenvalues are $0,k^2,2k^2$ where $dw\ne0$ and $X>0$. Continuity includes the axis.

Truncate the outer end at a small fixed round defining sphere. Its $q$-mean curvature with normal *into the core* is strictly negative, tending to $-2/L$ by the round geodesic expansion. Give the truncated slice the optical metric $\bar q=N^{-2}q$, with the cut included. Its horizon is at infinite optical distance. The remainder is compact with smooth boundary, so this is a complete proper length space, also complete on its Riemannian universal cover. Suppose there are two or more lifts of the cut sphere. Each is compact because $S^2$ is simply connected. Minimize the optical distance from one lift to the union of the others. The disjoint lifted collars give positive separation, properness gives an attaining curve, and shortening rules out further boundary contacts. It is an interior geodesic perpendicular to both cuts.

Set $u=\log N$ and take optical arclength along this curve. Conformal change in dimension three gives $\mathrm{Ric}_{\bar q}=2\nabla_{\bar q}^2u-2du\otimes du+D$. Use the forward geodesic direction as normal at both ends. For the corresponding mean curvatures $\bar H=NH_q-2u'$. In the second variation of length, vary the endpoints on their respective cuts using the two parallel optical transverse unit fields multiplied by $v=N^{-1}$. Their index forms sum to
$$
 0\ \le\ \int (2v'^2-v^2\mathrm{Ric}_{\bar q}(\dot\gamma,\dot\gamma))\,dx
      +v(0)^2\bar H(0)-v(d)^2\bar H(d)
 \ \le\ H_q(0)/N(0)-H_q(d)/N(d)<0 .                                  \tag{T2}
$$
Here $x$ denotes optical arclength in this formula only. The $u$ terms in the integral are $-2(v^2u')'$. The initial normal points into the core and the terminal normal out of it. Endpoint variations are admissible on the truncated side by transversality. This contradiction gives one lift, so the covering over the simply connected cut has one sheet and $S$ is simply connected.

For details of the quotient topology, the compact spatial closure has the same fundamental group as $S$. The quotient by the circle is a compact surface with boundary, with an interior cone point allowed initially at a finite exceptional orbit. These local descriptions follow by exponentiating the normal disk to an orbit. A fixed curve gives a boundary arc, and a fixed point of the action on a boundary sphere gives a right-angle corner. The section is orientable by simple connectivity and the action is connected. Thus finite stabilizers in the interior act on a normal two-plane by rotations. There are finitely many exceptional orbits by compactness and these local models. Any loop of the quotient avoiding cone points can be lifted and closed along a circle fiber. Thus its fundamental group as an ordinary surface is trivial and it is a disk. One can see explicitly that it has no cone points. Remove small exceptional tubes. Over the interior of the punctured disk the circle bundle is trivial because the base retracts onto a graph. Upon adjoining the boundary, a regular fiber contracts on the nonempty fixed axis. The ordinary axis collars add no base relations: each is the collapse of the fiber across an interval on the boundary, and the ordinary end collars are products off the poles. For each subsequently restored exceptional solid torus of order $m$, its meridian winds $m$ times around its base puncture, with a possible integral winding along the regular fiber. Killing the fiber therefore leaves the relation $c^m=1$ for that puncture generator. Equivalently there is a surjection of the fundamental group of the slice onto the free product of these cyclic groups, obtained by projecting loops on the punctured disk and imposing those relations. Simple connectivity rules out every $m>1$. Each boundary sphere has two fixed poles under its effective isometric circle action. Effectivity on the sphere follows from the derivative on its inward unit normal and the isometry being determined by its first jet. Its other orbits are ordinary by the oriented tangent-plane action and the same first-jet observation. The disk boundary therefore has the two end intervals and two ordinary axis intervals. Local meridian reflections and the nondegenerate collars give the regular right-angle corners. This proves the topology assertion in Theorem B.


*[Omitted from this document: solution.md lines 310–319: the subsection "When a global circular time is not assumed", which serves Theorem D.]*


## II.3 The proof of Theorem B

*[solution.md, lines 320–446: the sections "Spin and a point measurement on the rotation axis" and "The static Einstein equations on the AdS meridian", with their subsections]*

## Spin and a point measurement on the rotation axis

For the disk in Theorem B, choose oriented isothermal coordinates on its interior with the four marked edges corresponding to opposite sides of a rectangle. This is the conformal mapping theorem for a disk with four marked boundary points. Smoothness at ordinary edges and right-angle corners follows by reflection in the regular meridional charts, or the argument below can be performed in separate local isothermal charts. Set $P=\sqrt X$ and $A=P^3/N$. The angular shift equation and its flux are
$$
      \operatorname{div}_h(A\nabla w)=0,\qquad
      8J=-\int_\Gamma A\partial_\nu w\,d\ell_h ,
 \tag{B1}
$$
where $\Gamma$ is an enclosing meridian with normal towards the outer edge. This follows from (A6)'s vertical equation, or from the time-slice momentum constraint and the axial second fundamental form used after (A13). The normalization of $J$ includes the $2\pi$ integration over $\phi$. On the two ends $w$ is constant, with values $\Omega_b,\Omega_o$. The round nonrotating AdS end has $\Omega_o=0$. At a horizon $w-\Omega_h=O(s^2)$, and at AdS infinity $w=O(s^3)$ in a smooth defining variable. Integration by parts gives
$$
          8J(\Omega_b-\Omega_o)=\int A|dw|_h^2\,dA_h .                 \tag{B2}
$$
Thus zero spin is equivalent to staticity in a constant rotating frame. The contributions at the axes vanish by the cubic zero of $A$ there.

For nonconstant $w$ normalize $p=(w-\Omega_b)/(\Omega_o-\Omega_b)$. The maximum principle applied to its negative part and to $(p-1)_+$ gives $0<p<1$ in the interior. Orient the rectangle from inner to outer edge in its first coordinate and north to south in the second. The function defined by $d\chi=A *_h dp$ has constant values $0,C$ on the two axes, with $C=\int A|dp|^2>0$. Its equation is $\operatorname{div}_h(A^{-1}\nabla\chi)=0$. In fact $0<\chi<C$ in the interior. To verify the boundary terms when testing the negative part or $(\chi-C)_+$, at an axis of inward coordinate $y$ the difference from its axis value is $O(y^4)$ by $d\chi=A*dp$. At a radial end of inward coordinate $s$ the normal flux for $\chi$ is, up to sign, the tangential derivative of $p$, of order $s^2$ at a horizon and $s^3$ at infinity. It tends to zero. The bounds hold also at the corners: there $A=y^3s^{-m}a$ and $p-p_{\rm end}=s^{m+1}d$, with $m=1,2$ respectively and $a>0,d$ smooth even in $y$. Consequently $\chi$ is bounded and all discarded edge integrals tend to zero. Interior strictness follows by the strong maximum principle. These estimates use local smooth normal coordinates or their smooth conformal equivalents.

On an open ordinary axis take the difference $f=\chi$ or $C-\chi$ vanishing there and write $f=y^4v$, $A=y^3a$. In flat isothermal coordinates the equation for $v$ is
$$
 v_{xx}+v_{yy}+5v_y/y-\nabla\log a\cdot\nabla v
                  -4\,(\partial_y\log a)v/y=0 .
 \tag{B3}
$$
The coefficient $a$ is even and positive. Using $y$ as radius in $\mathbb R^6$ gives a regular elliptic equation with bounded zeroth-order coefficient. The smooth even $v$ is nonnegative and positive off the axis, so Harnack's inequality gives $v(x,0)>0$. Since $4v(x,0)=a(x,0)p_x(x,0)$ for either choice of axis with $x$ increasing towards the outer end, $w$ is strictly monotone on each of the two open axes. Equations (A5) and (B2) now prove the point test. They also give the exact angular velocity difference as an integral of scalar curvature along **either** axial ray:
$$
 |\Omega_b-\Omega_o|=\frac{1}{\sqrt{24}}
                 \int_{\rm axis}\sqrt{|I|-\operatorname{Re}I}\,dx .     \tag{B4}
$$
In particular the two integrals agree even without north–south reflection. The unit Killing energy and the time used for $\Omega$ must agree. Static spacetimes have zero magnetic Weyl tensor in the static frame. The point condition is necessary as well as sufficient.

## The static Einstein equations on the AdS meridian

Set $L=1$, $\Lambda=-3$, and use the static frame provided by (B2). The Riemannian metric $G=h+N^2d\tau^2+P^2d\phi^2$ is Einstein with the same $\Lambda$. The smooth time-circle period at the horizon is $2\pi/\kappa_b$. Put
$$
\begin{gathered}
 p=d\log N,\quad v=d\log P,\quad \mathcal L=p+v,\quad \mathcal S=v-p,\quad W=NP,\\
 K=K_h,\quad e_s=\lambda-K,\quad
 B=\tfrac12(N^{-1}\nabla_h^2N-P^{-1}\nabla_h^2P),\qquad
 b_s^2=\tfrac12\operatorname{tr}_h(B^2).
\end{gathered}                                                         \tag{B5}
$$
The subscript distinguishes the static functions from the measured axial quantities in (A4). $K=-p\cdot v$, and the divided Hessians in the definition of $B$ are $(K-\Lambda)h/2+B$ and $(K-\Lambda)h/2-B$. In particular $B$ is trace-free. These assertions follow from the horizontal and the two fiber equations of the diagonal warped product. The spatial trace-free Ricci tensor $\mathcal E=\mathrm{Ric}_q-2\lambda q$ has axial eigenvalue $e_s$ and meridional block $B-e_s h/2$.

The scalar and first-order identities needed below are
$$
\begin{aligned}
 \Delta_h W&=-2\Lambda W,& |\mathcal S|^2-|\mathcal L|^2&=4K,\\
 de_s&=B\mathcal S-\tfrac32 e_s\mathcal L,&
 \operatorname{div}_h B&=\tfrac34 e_s\mathcal S-\tfrac12 B\mathcal L,\\
 \Delta_h e_s+3\mathcal L\cdot de_s&=4\Lambda e_s-3e_s^2-4b_s^2,&
 (\Delta_h-\tfrac34|\mathcal S|^2)(W^{3/2}e_s)&=-4W^{3/2}b_s^2 .
\end{aligned}                                                         \tag{B6}
$$
For example differentiate $e_s=\lambda+p\cdot v$ using $\nabla p=N^{-1}\nabla^2N-p\otimes p$ and its $P$ counterpart. The divergence of a Hessian is $d\Delta N+K\,dN$ on the meridian. Applying it to both divided Hessians gives the second first-order identity. Taking the divergence of the first and using $B^2=b_s^2\,1$ gives the Laplace equation. Conjugating it with $W^{3/2}$ gives the last equation. These local equations also appear in Tian's work on positive $\Lambda$. The end estimates that follow use negative $\Lambda$ and the round conformal boundary. [Tian, Lemmas 2.4 and 3.1 and Appendix B](https://arxiv.org/abs/2612.29932) · [Checks in free two-dimensional jets](check_static_ads.py)

### Positivity at conformal infinity and the corners

Write
$$
 \rho^2G=d\rho^2+n^2d\tau^2+A^2d\theta^2+C_0^2\sin^2\theta\,d\phi^2,
 \qquad \bar h=\rho^2h=d\rho^2+A^2d\theta^2.
$$
Separate time and axial reflections make the tangential metric diagonal. The three positive functions are smooth zonal functions, and $A=C_0$ at the poles. By (A16), taking the square roots compared to empty AdS gives
$$
  (n,A,C_0)=(1+\rho^2/4,1-\rho^2/4,1-\rho^2/4)
                      +\rho^3(n_3,a_3,c_3)+O(\rho^5).                  \tag{B7}
$$
Set $D_0(f)=(\rho^2 f_{\rho\rho}-\rho f_\rho)/f$. Direct Gaussian curvature gives $e_s=D_0(A)$. In the spatial orthonormal frame in the $\rho,\theta,\phi$ directions the other needed entries are
$$
 \mathcal E_{11}=D_0(n),\qquad
 \mathcal E_{12}=\frac{\rho^2}{An}\left(n_{\rho\theta}-A_\rho n_\theta/A\right),
 \qquad\mathcal E_{33}=e_s,\quad \mathcal E_{22}=-\mathcal E_{11}-e_s .
 \tag{B8}
$$
This follows also from $\mathcal E=N^{-1}\nabla_q^2N-q$. Hence $f=e_s/\rho^3=3a_3+O(\rho^2)$. The diagonal entries of $\mathcal E/\rho^3$ have zero first normal derivative, its meridional mixed entry vanishes at the boundary, and $b_s^2/\rho^6$ is smooth with zero first normal derivative. The last assertion follows directly by squaring the meridional block plus $e_sh/2$. It does not require a smooth choice of eigenvectors at a multiple eigenvalue.

Put $u=W^{3/2}e_s$. It vanishes at each finite rod and at the poles of conformal infinity. On the open conformal edge it is $(nC_0\sin\theta)^{3/2}f$ with zero normal derivative. There the last equation of (B6), divided by $\rho^2$, has principal operator $\Delta_{\bar h}$, nonpositive potential $-3|\mathcal S|_{\bar h}^2/4$, and nonpositive bounded right side. Here $\mathcal S=d\log(C_0\sin\theta/n)$ is smooth away from the poles. A negative minimum is impossible in the interior by the strong minimum principle or on the open conformal edge by the boundary point lemma. Consequently $e_s\ge0$. If identically zero, (B6) gives $b_s=0$, so $q$ has constant curvature $-1$. Its totally geodesic horizon sphere would have curvature $-1$, contrary to Gauss–Bonnet. Thus $e_s>0$ in the interior.

This positivity persists on every finite rod. The penultimate equation in (B6) now has a nonpositive right side since $\Lambda<0$. In a reflected isothermal chart at a finite rod, $W$ is its vanishing coordinate times a positive smooth even factor, with both coordinate factors present at a joint corner. After division by the conformal Laplace coefficient, the normal part is $\partial_y^2+3\partial_y/y$ up to smooth drift. Use a radius in $\mathbb R^4$ for each vanishing coordinate. The even field then solves an ordinary elliptic supersolution inequality, so the strong minimum principle includes the origin of each lift.

At infinity use $F_0=\rho^2W=nC_0\sin\theta$. The equation for $f$ is exactly
$$
 \Delta_{\bar h}f+3\,d\log F_0\cdot df+
       \frac{3 A_\rho/A+9 (F_0)_\rho/F_0}{\rho}f
       =-\rho(3f^2+4b_s^2/\rho^6)\le0 .                                \tag{B9}
$$
All inner products here use $\bar h$. The potential is bounded by (B7). The angular second derivative and the singular angular drift combine to $A^{-2}(\partial_\theta^2+3\cot\theta\,\partial_\theta)$ plus smooth axial drift. This is $A^{-2}\Delta_{S^4}$ on zonal functions. All residual scalar coefficients are smooth and even at each pole, and the residual first derivative in $\theta$ has smooth odd coefficient. This gives a regular uniformly elliptic equation up to the entire boundary of $[0,\epsilon)\times S^4$. In the supersolution inequality the potential can be replaced by its nonpositive part since $f\ge0$. At a boundary zero the Hopf lemma forces a nonzero inward derivative. Equation (B8) gives $f_\rho=0$, excluding every such zero. Thus $f>0$ on the whole outer edge.

### Bounding the eigenvalue ratio

Set $x=b_s/e_s$ with $b_s\ge0$. It extends continuously to infinity by (B8)–(B9). At a finite horizon the static equations make $\mathcal E$ scalar on its tangent plane. Indeed if $k_{AB}=\tfrac12\partial_s\gamma_{AB}$ in Gaussian distance, $k=0$ at the horizon. On that surface $\mathrm{Ric}_{q,AB}=\mathrm{Ric}_{H,AB}-\partial_sk_{AB}$ and $N^{-1}\nabla^2N_{AB}=\partial_sk_{AB}$. Thus $\mathrm{Ric}_{q,AB}=(K_H+\Lambda)\gamma_{AB}/2$, with vanishing mixed components by parity. One repeated eigenvalue equals the axial $e_s$. On an axis the same equality holds on its transverse two-plane by rotational isotropy. Since $e_s>0$ there, the remaining eigenvalue is $-2e_s$. This gives $x=3/2$ on the finite rods and also at the two poles at infinity by continuity.

Here is a two-dimensional ratio equation. Write $F_1=\log(W^{3/2}e_s)$. On $b_s>0$,
$$
 \Delta_h\log x+\frac{3}{2x^2}\,dF_1\cdot d\log x
  =(9/4-x^2)\left[(1/(4x^2)-1)|\mathcal S|^2-4e_s\right].             \tag{B10}
$$
For the derivation choose an oriented orthonormal frame, $B_{11}+iB_{12}=b_s e^{i\psi}$, $\nabla e_1=\omega e_2$, and put $\beta=d\psi+2\omega$. Take $*e^1=e^2$. Then $d\beta=-2K\,dA_h$. In a frame diagonalizing $B$ at the point, the components of $\operatorname{div}B$ are $(\partial_1b_s+b_s\beta_2,b_s\beta_1-\partial_2b_s)$. By (B6), $B\mathcal S=e_s dF_1$. Applying $B/b_s^2$ to the divergence gives
$$
 d\log b_s-*\beta=\frac{3}{4x^2}dF_1-\tfrac12\mathcal L.
$$
Take $d*$ and eliminate $\mathcal L$ by the definition of $F_1$. The result is $\Delta\log x-\operatorname{div}[(3/(4x^2)-1/3)\nabla F_1]=2K-\tfrac23\Delta\log e_s$. Two further substitutions from (B6) are
$$
\begin{aligned}
 \Delta F_1&=(3/4-x^2)|\mathcal S|^2-4e_s x^2,\\
 K-\tfrac13\Delta_h\log e_s
   &=(4x^2/9-1)(\Lambda+3|\mathcal L|^2/4)
    =(4x^2/9-1)(3e_s+3|\mathcal S|^2/4).                               \tag{B11}
\end{aligned}
$$
The first uses $|dF_1|^2=x^2|\mathcal S|^2$, and the second follows by expanding $\Delta\log e_s$ in (B6). Substitution and collection of terms give (B10). The first equality for curvature in (B11) is Tian's (3.10). The second equality supplies its sign at negative $\Lambda$. [Tian](https://arxiv.org/abs/2612.29932) · [Related toric curvature identities of Li and Sun, §7](https://arxiv.org/abs/2610.10425)

On $x>3/2$ the right side of (B10) is strictly positive. An interior maximum above $3/2$ is impossible. At an open point of conformal infinity $F_1=\log[(nC_0\sin\theta)^{3/2}f]$ is smooth. Divide (B10) by $\rho^2$ there, yielding $\Delta_{\bar h}$, bounded drift and a nonnegative right side on this set since $e_s/\rho^2=\rho f$. At a maximum larger than $3/2$ the smooth positive ratio has zero normal derivative by (B8), again contradicting the Hopf lemma. This proves $x\le3/2$ everywhere, including at points where $b_s=0$ by continuity.

### Equality and recovery of the spherical metric

The metric $e_s^{2/3}h$ is regular and positive on the compact closed meridian. At infinity it equals $f^{2/3}\bar h$. The finite edges are geodesic by reflection. The outer edge is geodesic because $A_\rho=f_\rho=0$. All four angles are $\pi/2$. Gauss–Bonnet gives zero total interior curvature. Its curvature form is $(K-\Delta_h\log e_s/3)dA_h$, everywhere nonpositive by (B11); the second factor $3e_s+3|\mathcal S|^2/4$ is strictly positive in the interior. Thus $x=3/2$ throughout.

Put $F_2=e_s^{1/3}$. The flat disk $F_2^2h$ with four geodesic right-angle edges is an ordinary Euclidean rectangle. To see global injectivity, develop it to the plane. Its boundary consists successively of four straight segments with right turns of the same orientation and positive lengths. Closure gives an ordinary rectangle. The boundary degree is one inside and zero outside, and the interior developing map is an orientation-preserving local isometry. Use coordinates $s,y$ on this rectangle, with $s$ increasing from the horizon towards infinity.

Since $b_s=3e_s/2>0$, the frame identity above now gives $*\beta=(2/3)d\log e_s$. The conformal frame connection of $F_2^2h$ is $\widetilde\omega=\omega+*d\log F_2$. Thus $d\psi+2\widetilde\omega=0$. The two eigenlines of $B$ are parallel in the flat rectangle. The negative eigenline is normal to the horizon as seen from its two equal tangential eigenvalues. The equation $B\mathcal S=e_sdF_1$ in these fixed directions now gives $\partial_s(F_2P)=0$ and $\partial_y(F_2 N)=0$. Hence
$$
    F_2^2G=(ds^2+n_0(s)^2d\tau^2)+(dy^2+p_0(y)^2d\phi^2).
$$
For an Einstein metric conformal to this product the $sy$ equation is $2F_2^{-1}\partial_{sy}F_2=0$. The outer zero of $F_2=\rho f^{1/3}$ along the whole edge therefore makes $F_2$ a function of $s$ alone. The trace-free equation on the first plane gives $F_2'=c\,n_0$, $c<0$ because of its outer zero. In the angular Einstein equation every term except the product angular curvature depends only on $s$. Thus $-p_0''/p_0=k_2$ is constant. Its regular sphere has $k_2>0$ by Gauss–Bonnet and is round by the scalar ODE and pole slopes.

The areal radius $r=(\sqrt{k_2}F_2)^{-1}$ increases from the horizon to infinity. Return to Lorentzian time. For $g=g_2+r^2d\Omega^2$, the two-dimensional trace-free equation gives $\nabla^2_{g_2}r=(\Delta_{g_2}r)g_2/2$, and the angular equation is $1-|dr|^2-r\Delta_{g_2}r=\Lambda r^2$. With $V=|dr|^2$ this is $(rV)'=1-\Lambda r^2$. Moreover $V=c^2N^2/k_2$. The round-end time fixes the constant time normalization, so the metric is Schwarzschild–AdS with $V=1-2M/r+r^2/L^2$ and $M=r_h(1+r_h^2/L^2)/2>0$. This proves Theorem B for AdS. For the dS product case, (B2)–(B3) give staticity in a rigid frame. Tian's Theorem A then gives precisely Schwarzschild–dS or Nariai, with the latter having equal areas. [Tian, Theorem A](https://arxiv.org/abs/2612.29932)


*[Omitted from this document: solution.md lines 447–460: the heading of the section on Theorem D (not claimed) and the start of its proof. These lines define the symbols ν, U_0, f and the operator in (D1) that lines 461–465 use. Lines 461–465 are kept only because the proof of Theorem F (line 781 below) builds its null normals "as in (D2)".]*

*[solution.md, lines 461–465: the null normals ℓ, n and (D2), from the proof of Theorem D]*

At $H$ set $\ell=(U_0+\nu)/\sqrt2$, $n=(U_0-\nu)/\sqrt2$. Thus $\ell$ generates the future side of the bifurcate horizon of the static wedge $s>0$ in the normal Rindler plane. Parametrize the future branch exiting the region by affine height $V$ with $\ell=\partial_V$ at $H$ and $V=0$ there. On the cut $V=cf$ normalize the other future null normal by $g(n_c,\partial_V)=-1$. The two expansions, defined by tracing $g(\nabla_A k,\partial_B)$ on the cut, obey
$$
                 \theta_{\partial_V}=0,\qquad \theta_{n_c}=-c\,\mathcal J f .
 \tag{D2}
$$

*[Omitted from this document: solution.md lines 466–763: the rest of the proof of Theorem D, and the sections from "Distance between the ends and rigidity in the equality case" (Theorem E) to "Non-Kerr polar neighborhoods reaching both horizons". None of this is claimed.]*


## II.4 Theorem F: the transverse Weyl discriminant at one horizon (dependency)

*[solution.md, lines 764–797, with the first sentence of line 772 and one sentence of line 797 cut at the marks […]. Both sentences concern Theorem D]*

## The first transverse Weyl discriminant at one horizon

Put $\mathfrak i=\Psi_0\Psi_4-4\Psi_1\Psi_3+3\Psi_2^2$ and let $\mathfrak j$ be the determinant with rows $(\Psi_4,\Psi_3,\Psi_2)$, $(\Psi_3,\Psi_2,\Psi_1)$, $(\Psi_2,\Psi_1,\Psi_0)$. These Newman–Penrose invariants give $\mathfrak d=\mathfrak i^3-27\mathfrak j^2$, one quarter of the characteristic discriminant of the self-dual Weyl endomorphism in the electric-plus-magnetic normalization. Complex conjugation of all the data is allowed throughout.

**Theorem F.** In (A1) a necessary and sufficient condition for the Kerr exteriors of Theorem A, with the additional Nariai alternatives in the two-horizon dS class, is that on an open belt of **one** horizon with generator $K_h$,
$$
              \mathfrak d=o\big(g(K_h,K_h)^2\big).                      \tag{F1}
$$
*[…]* One can evaluate the limit from the stationary side at any regular cut on an open horizon branch. Any regular transverse defining function can replace $g(K_h,K_h)$ on that branch. The usual vanishing of the discriminant on the horizon holds for every regular member and cannot replace (F1).

Let $C=\Psi_2|_H$ in a generator-adapted frame, given by (A13). Use the area latitude $z$ with $dA=dz\,d\phi$, write $X=X_H$ and let primes mean $z$ derivatives. The exact local coefficient is
$$
  \lim\frac{\mathfrak d}{g(K_h,K_h)^2}
      =\frac{9}{64\kappa_h^4}X^2 C^2\big(3CC''-4(C')^2\big)^2 .         \tag{F2}
$$
All quantities on the right are evaluated at the chosen generator. Rescaling the Killing clock changes both sides by the same factor.

To derive it, choose smooth null normals $l_0,n_0$ at the bifurcation surface with $l_0\cdot n_0=-1$, made from the slice time normal and inward spatial normal as in (D2). Take the complex tangent dyad $m_0=(\sqrt X\,\partial_z+i\partial_\phi/\sqrt X)/\sqrt2$. In exponential normal coordinates $\exp_y(U n_0+V l_0)$ extend the tetrad by parallel transport along the normal geodesic. The Killing flow acts as $(U,V)\mapsto(e^{-\kappa_h t}U,e^{\kappa_h t}V)$ after a choice of sign of its generator. It boosts the transported tetrad by the same respective normal weights. Thus the lowest allowed Taylor terms in the five Weyl components are $U^2 A, U B,C,V D,V^2 E$. Higher Taylor terms in each component have extra powers of $UV$. This assertion only uses the finite Taylor jets of a smooth equivariant field. On a normal line with $U=-V$, the remainder after any finite jet has its usual Taylor bound. On either null branch the boost gives the displayed monomials exactly, by scaling to the bifurcation. A smooth stationary scalar has the same normal limit at all positive heights on a fixed generator, by invariance.

On substituting the five weighted components in the two polynomial invariants, the constant and first-order terms in $UV$ cancel identically for arbitrary coefficient values, including arbitrary higher normal jets of $C$. The first remaining term is
$$
  \mathfrak d=9(UV)^2 C^2(3CA-2B^2)(3CE-2D^2)+O((UV)^3).              \tag{F3}
$$
This expansion can first be read on $U=-V$ and then transported by the boosts. On the future sheet take the stationary null generator $K_h=\kappa_h V l$, with conjugate normal normalized against it. There $\Psi_3=D/\kappa_h$, $\Psi_4=E/\kappa_h^2$ in this scaled frame. Adjusting $m$ to be tangent to a cut differs by a null rotation fixing the generator. Its projection to the section is the original dyad because the null second fundamental form of the horizon vanishes. The quantity $3C\Psi_4-2\Psi_3^2$ is unchanged by this null rotation, using $\Psi_0=\Psi_1=0$.

In the cut frame put $D_m=\bar\delta$, $\pi=\alpha+\bar\beta$ with the spin coefficients of the cited horizon paper. Its equations (67), (70), (71) give $\kappa_h\Psi_3=(D_m+3\pi)C$, $\kappa_h\lambda_{\rm NP}=D_m\pi+\pi(\pi+\alpha-\bar\beta)$ and $2\kappa_h\Psi_4=(D_m+4\pi+2\alpha)\Psi_3-3\lambda_{\rm NP}C$. Substitution cancels all undifferentiated connection terms except the surface Hessian connection and gives
$$
  2\kappa_h^2(3C\Psi_4-2\Psi_3^2)
   =3C(D_m+\alpha-\bar\beta)D_m C-4(D_m C)^2
   =\tfrac X2[3CC''-4(C')^2].                                          \tag{F4}
$$
For the last equality $D_m C=\sqrt{X/2}\,C'$ and $\bar m^A\bar m^B\nabla_A\nabla_B C=XC''/2$ for $dz^2/X+X\,d\phi^2$. The past factor in (F3) equals the future factor in this chosen dyad. Indeed the local isometry reversing both corotating time and azimuth fixes a meridional ray, exchanges $l_0,n_0$ up to a common minus sign, and carries $m_0$ to its conjugate. Normal exponentiation and parallel transport commute with it. In the NP definitions this exchange interchanges $\Psi_0,\Psi_4$ and $\Psi_1,\Psi_3$ up to the signs of the latter pair, while preserving $C$. It preserves spacetime orientation, so the product is the complex square in (F2). Finally $g(K_h,K_h)=2\kappa_h^2 UV+O((UV)^2)$. This proves (F2), also at a zero of $C$. [Horizon frame and curvature equations](https://arxiv.org/abs/1803.03203) · [Related bifurcated horizon equations](https://arxiv.org/abs/1803.09241) · [Geometric horizon invariants](https://arxiv.org/abs/1710.08773)

The analytic horizon data from (A13) cannot have $C$ identically zero on any belt. Otherwise all the spherical data would be round with $K_H=\lambda$, $j=0$. This contradicts Gauss–Bonnet in AdS and the one-small-lapse-sphere covering argument for ordinary de Sitter after (A19) in dS. Thus (F1) gives the horizon differential equation on a smaller nonempty belt. The exterior-side determination and global block selection following (A13) then apply. In AdS the multiple-root near-horizon alternative from those data has $dI\wedge dX=0$ and therefore constant $I$ on an ordinary axis reaching the round end, already excluded in Theorem A.*[…]* Conversely all the listed models are type D, including the near-horizon limits by continuity. This proves Theorem F.

*[Omitted from this document: solution.md lines 798–800: the paragraph on sharpness of the power in (F1), with two numerical coefficients and a reference to a construction that is not included.]*


## II.5 Theorem G: local uniqueness at every subextremal Kerr exterior

*[solution.md, lines 801–966, with two clauses of line 807 cut at the marks […]. Both concern the sign condition of Theorem D in dS]*

## Local uniqueness at every subextremal Kerr exterior

**Theorem G.** Fix either sign of $\Lambda$ and any subextremal positive-mass Kerr–(A)dS exterior in (A1). In AdS require $|a|<L$. In a neighborhood of this metric, every stationary axisymmetric vacuum exterior with the same regularity and end conditions is a member of the Kerr family. Its black-hole area and oriented angular momentum specify the member uniquely near the reference. This includes Schwarzschild, arbitrary subextremal rotation, and the Schwarzschild–AdS radius $r_b=L/\sqrt3$ where the temperature derivative vanishes. There is no hypothesis that the solutions in the neighborhood form a differentiable family.

Here and in its proof the two axes and radial ends are marked, as is the period $2\pi$ of $\Phi$. Constant rotating frames and constant time scalings are allowed. One can take the **smooth topology on regular compactified metrics**. In dS it suffices to use the uniform norm on the four regular profiles in (G5) and the two numbers there. In AdS use the smooth two-circle compactification (G7), identifying nearby metrics by equivariant meridional maps which preserve the boundary coordinates of the normalized round end and its geodesic collar. Equivalently, to test smooth convergence use a common compact manifold, such identifications, the regular metrics at the bolt, and their smoothly rescaled coefficients at infinity. Every neighborhood here concerns a fixed reference. The size can depend on all its parameters.

Consequently any connected subset of this smooth marked solution space containing a Kerr member consists of Kerr members in AdS*[…]*. For the last assertion*[…]*, continuity of the horizon equation after (A13) makes the Kerr locus relatively closed by Theorem F. The following proof gives relative openness. These assertions leave open the existence of a separate component. Fang's rigidity and symmetry results, the slowly rotating dynamical theorem, and the conditional full-range dynamical theorem use different hypotheses. The argument here uses only the stationary axisymmetric sector. [Fang](https://arxiv.org/abs/2509.05789) · [Hintz and Vasy](https://arxiv.org/abs/1606.04014) · [Hintz, Petersen and Vasy](https://arxiv.org/abs/2508.06620)

### The stationary linearized curvature

Write $B=|H_b|/(4\pi)$. We first prove that a smooth marked circular linearized vacuum perturbation of a subextremal reference, with $\delta B=\delta J=0$, is a meridional infinitesimal diffeomorphism up to changes of Killing basis. The normalization $\kappa_b=1,\ w_b=0$ fixes both changes. At an end the linearized regularity means the smooth parity and conicity conditions of the metric, with allowed variations of its constants. Local constant changes of clock and angular frame can fix its generator and surface gravity to first order separately at either end. In the associated common regular boost chart the perturbation extends through its horizon branches. Indeed the leading radial and boost-plane coefficients agree, their difference starts at order $s^2$ in the divided coefficients, and the angular shift relative to the generator has a double zero. Infinitesimal changes of frame, including ones used just in a collar, give zero principal extreme Weyl perturbations on the reference. This is because both extreme components and their adjacent components vanish on the type D background. In particular regularity for those scalar equations is independent of such changes.

Use $U=(r-ia\cos\theta)^4\delta\Psi_4$ in the principal tetrad of Berens, Gravely and Lupsasca. In AdS Theorem 1.8(2a) of Graf and Holzegel gives $U=0$ together with the opposite extreme field, with no restriction on the horizon angular speed in this sector. Their time independence and invariance under the horizon field both follow from stationarity and axisymmetry. Their coupled conditions (1.4b) are the fixed conformal-boundary-class conditions for the gravitational perturbation, as specified before their Definition 1.3, and (1.4c) is regularity on the future black-hole horizon. A constant time and angle change on the conformal cylinder can first be removed. We use their curvature theorem here. [Graf and Holzegel](https://arxiv.org/abs/2205.02801)

In dS set $Y=1+\lambda a^2\cos^2\theta$, $\Delta$ as in (A14). The spin $-2$ master equation with both Killing derivatives set to zero is
$$
 \begin{split}
 -\Delta^2\partial_r(\Delta^{-1}U_r)
 -\frac{1}{\sin\theta}\partial_\theta(Y\sin\theta\,U_\theta)+V U&=0,\cr
 V=4Y\left(\frac{Y_\theta}{2Y}+\cot\theta\right)^2
          +2(1-\lambda a^2)+6\lambda r^2+18\lambda a^2\cos^2\theta&>0 .
 \end{split}                                                          \tag{G1}
$$
In (1.8) of that source the last two potential terms before expansion are $\Delta''+6\Lambda(r^2+a^2\cos^2\theta)$. Positivity follows from $\Delta'(r_b)>0$, $M>0$ and $\Delta'=2(1-\lambda a^2)r-4\lambda r^3-2M$. At either root use its regular ingoing branch, available at both bifurcations. In the tetrad's time convention the coordinate shifts have radial derivatives $\Xi(r^2+a^2)/\Delta$ and $a\Xi/\Delta$ for time and azimuth respectively. Its principal $n$ becomes $-\Delta\partial_r/[2(r^2+a^2\cos^2\theta)]$. Smooth curvature gives $U=O(\Delta^2)$, $U_r=O(\Delta)$ there. In the standard polar dyad a smooth axisymmetric spin-two amplitude is $O(\sin^2\theta)$ at the poles, by its rotation weight in regular Cartesian coordinates. Multiply (G1) by $\bar U\sin\theta/\Delta^2$ and integrate on the rectangle. Integration by parts leaves the three nonnegative terms $|U_r|^2/\Delta$, $Y|U_\theta|^2/\Delta^2$, $V|U|^2/\Delta^2$ with measure $\sin\theta\,dr\,d\theta$. All boundary terms vanish and $U=0$. [Master equation and tetrad, (1.6)–(1.8)](https://arxiv.org/abs/2510.07712) · [Separated equation, (3.6), (3.8)](https://arxiv.org/abs/2105.13329)

Apply (F4) on the **open** future black-hole branch. In a horizon frame one can set the background $\Psi_3=0$ by a null rotation fixing its generator. On this type D reference $\Psi_4$ then vanishes also. The variation of $3C\Psi_4-2\Psi_3^2$ in that principal frame is just $3C\delta\Psi_4=0$. This uses a regular rescaling of the principal tetrad on the branch and the exact null-rotation invariance in (F4). Its identities hold to first order for linearized solutions, since their derivation uses the Einstein and Killing-horizon equations and their derivatives. Equivalently one can insert first-order metric jets with those equations holding modulo second order. Thus the first variation of $3CC''-4(C')^2$ vanishes, even though the first variation of a scalar *discriminant* at Kerr by itself gives no such information.

In the common dimensionless area latitude $p=z/B$ of the perturbed sphere put $Z=-2C$ with the orientation chosen so $Z=K_H-\lambda+4ij_z$. Regularity gives $X_H(\pm B)=j(\pm B)=0$, $X_{H,z}(\pm B)=\mp2$ and $K_H=-X_{H,zz}/2$. The moments and their values for the general nonvanishing type D profile are
$$
 \begin{split}
 \int_{-1}^1 Z\,dp&=2(1-\lambda B)/B,&
 \int_{-1}^1pZ\,dp&=-4iJ/B^2,\
 Z_{k,q}=k(1+qp)^{-3}:\qquad
 \int_{-1}^1 Z_{k,q}\,dp&=2k/(1-q^2)^2,&
 \int_{-1}^1pZ_{k,q}\,dp&=-2kq/(1-q^2)^2 .
 \end{split}                                                          \tag{G2}
$$
The first line is integration by parts; the real first moment vanishes using both equal polar slopes in magnitude. The second line follows by an elementary antiderivative, including $q=0$ by continuity. At Kerr $k\ne0$ and $q$ is purely imaginary, including zero. Since $\delta[(Z^{-1/3})_{pp}]=0$, the general linearized solution is tangent to this two-complex-parameter family. Its two-moment Jacobian is $-4k/(1-q^2)^4\ne0$. At fixed $B,J$ the perturbations of $Z,X_H,j$ in area latitude all vanish. The latitude identification is smooth at the poles since distance in $z$ from a pole is its squared smooth polar radius times a positive even function.

The horizon argument following (A13) applies at the linearized level. For detail, first use the co-rotating normalized block and exchange its signs and fields there. After exchange the perturbation is smooth at an ordinary axis with a timelike surviving field. Its stationary linear harmonic-gauge source can be removed locally by solving the vector wave operator plus its Ricci term with the prescribed smooth source on a small transverse ball. Restricted to stationary fields the operator has positive definite principal part. The small-ball Dirichlet inverse follows by rescaling the ball about its center. Averaging under rotations and simultaneous time/azimuthal reversal gives an invariant meridional gauge. In stationary harmonic coordinates for the analytic background the resulting tensor solves an analytic linear elliptic system and is analytic. Isothermal coordinates for the meridian and its holomorphic axis normalization can now be made to first order as at (A6), using analytic harmonic coordinates on the signed meridian. The linearization of that coefficient recursion has unique coefficients with zero initial variation since its normal divisors are nonzero. Hence the perturbation, undoing the gauges, is a meridional Lie derivative on an open inner collar patch.

### Recovering the gauge through the exterior

There is a direct way to pass from this patch to a global statement without choosing a frame for Weyl eigenvectors at the axes. In the open principal region of the reference introduce a complex scalar germ
$$
            P=(48M^2/I)^{1/6}=r+ia p,\qquad p=\cos\theta,                \tag{G3}
$$
choosing the sign of the dual and the branch along the reference. Here $M$ is its fixed positive mass parameter. The branch is globally specified by its displayed reference value and its first variation is $-P\delta I/(6I)$. For $a\ne0$, set $V_0^r=\operatorname{Re}\delta P$, $V_0^p=\operatorname{Im}\delta P/a$ in the meridional reference coordinates. At $a=0$ use $R=\operatorname{Re}P$ and replace $\operatorname{Im} P/a$ by the geometric scalar
$$
            P_s=\frac12(*_q d\Phi^\flat)(\nabla_q R/|\nabla_q R|).
                                                                         \tag{G4}
$$
Choose the spatial orientation so that $P_s=\cos\theta$ on Schwarzschild. This follows from $d\Phi^\flat|_{r=\text{const}}=2\cos\theta\,dA$ there. Set $V_0^p=\delta P_s$. The spatial metric here is the circular time section. It and the scalar $I$ are natural under all meridional gauge maps and fixed changes of the stationary basis. Both independent coordinate gradients used in this construction are regular on the open rectangle.

Write $e$ for the metric perturbation. On the collar patch $V_0$ must be its meridional gauge vector by the two independent scalar variations. The residual $e-\mathcal L_{V_0}g$ is analytic throughout the principal region, even for a smoothly gauged input tensor. Indeed in a neighborhood of each interior point choose a timelike constant Killing combination and put $e$ in stationary linear harmonic gauge as above. A small ball in the three-space of that timelike field may be centered off the axis. One may solve locally preserving axial invariance on a small transverse *meridian* disk off the axis by using the elliptic operator on invariant vector components there, with zero Dirichlet values and the simultaneous reversal symmetry. The gauge vector is meridional. In this analytic gauge the variation of either scalar coordinate is analytic. Changing back adds the same meridional vector to $V_0$ that it adds as a Lie derivative to $e$. Thus the residual is the same analytic tensor in the background analytic structure. It vanishes on the connected interior. This reasoning uses the fixed normalization of inner time and frame. If they were initially free one first subtracts the two constant basis variations.

The vector extends to the ordinary axes. The radial scalar variation is smooth there, and the identity $\delta X=V_0^r X_r+V_0^p X_p$ near a pole gives $V_0^p=O(1-p^2)$ with a smooth polar quotient, because $X_p(\pm1)=\mp2(r^2+a^2)/\Xi\ne0$. In an inward Gaussian normal collar $q=ds^2+\gamma_s$ at either horizon the equations $e_{ss}=2\partial_s V_0^s$ and $e_{sA}=\gamma_{AB}\partial_s V_0^B+\partial_A V_0^s$ now extend the vector smoothly to the sphere by integration from an interior cut. These equations concern the spatial metric variation. Since $\delta(N^2)=O(s^2)$ and $N^2=\kappa_h^2s^2+O(s^4)$, $V_0^s=0$ at the sphere. The normal component is odd and tangential components are even by those two integration equations. In a geodesic AdS collar a variation in linear geodesic gauge gives $V_0^\rho=\rho b(\theta)$, $\partial_\rho V_0^A=-\rho\gamma_\rho^{AB}\partial_B b$. Thus it extends to conformal infinity too in that gauge. Reaching this gauge from a smoothly compactified variation involves only these same two regular radial integrations with a smooth source and matching the leading boundary representative. In the applications below the normal entries either already vanish or the required integrations are given explicitly.

The charge-matched comparison Kerr is smooth in the measured $B,J$ at *every* subextremal black-hole root. Indeed $t=2J/[B(1-\lambda B)]$, $r_b^2=B/[1+(1-\lambda B)t^2]$, $a=t r_b$ and $M$ is fixed by (A14). These are the root formulas after (A13). The black-hole root has $1-\lambda B>0$ from its ordinary Kerr parameters (in dS the simple black-hole root lies below $1/\sqrt\lambda$). Subextremality is open. These formulas include $a=0$. The next estimates turn the linear implication into a neighborhood theorem for actual metrics.

### Compactness of normalized differences between two dS exteriors

Uniformize the marked meridian by a rectangle of angular length $\pi$ and radial width $D$, then scale its first coordinate to $[0,\pi]$. Put $m=(\pi/D)^2$, $S=\sin x$, $T_1=\sin y$, fix $\kappa_b=1$ and $w_b=0$, and write
$$
 \begin{gathered}
 W=ST_1e^k,\quad X=T_1^2 e^{k+v},\quad N^2=S^2e^{k-v},\quad
 h=e^n(m^{-1}dx^2+dy^2),\
 w=\tfrac12\Omega(1-\cos x)+S^2 f .
 \end{gathered}                                                         \tag{G5}
$$
All four profiles $k,v,n,f$ are smooth and even at each side by the regular circle and Killing collars, including both parities at a corner. The conformal rectangle can be constructed by the harmonic measure constant on the two radial sides with zero normal derivative on the axes and its harmonic conjugate. The conformal mapping theorem identifies this map with the uniformization, with nonzero derivative up to reflected right-angle corners. Its dependence on a smooth small metric variation follows from the mixed Dirichlet–Neumann problem after meridional reflection (invertible by the Dirichlet sides), followed by integration and width normalization. Thus (G5) gives a neighborhood in the stated marked smooth topology.

For $L_{jj}=m(\partial_{xx}+j\cot x\,\partial_x)+\partial_{yy}+j\cot y\,\partial_y$, use the flat gradient pairing $dF\cdot dG=mF_xG_x+F_yG_y$. Let $z=k+2v$ in this formula alone and $E=T_1^2e^{2v}\{m[\Omega/2+2\cos x\,f+Sf_x]^2+S^2 f_y^2\}$. The area, Killing block, and horizontal trace equations used in (A6) give
$$
 \begin{aligned}
 L_{22}k &=m+1-2\Lambda e^n-|dk|^2,\cr
 L_{11}v &=1-m+m\cot x\,k_x-\cot y\,k_y-dk\cdot dv-E,\cr
 L_{00}n &=(|dk|^2-|dv|^2+E)/2+
                  m\cot x(k_x+v_x)+\cot y(k_y-v_y),\cr
 L_{33}f &=2mf-dz\cdot df-m[\Omega/(2S)+2\cot x\,f]z_x .
 \end{aligned}                                                         \tag{G6}
$$
For instance these follow by inserting $W$ and $Q=\log(X/W)$ in $\Delta W=-2\Lambda e^n W$, $\Delta Q+d\log W\cdot dQ+e^{2Q}|dw|^2=0$, $\Delta w+d(\log W+2Q)\cdot dw=0$ and $2\Delta n=|d\log W|^2-|dQ|^2+e^{2Q}|dw|^2$. The script verifies all four identities with unrestricted meridian jets.

For each $j$, $L_{jj}$ is the product Laplacian on two round $(j+1)$-spheres with constant relative scale, acting on functions of their polar angles. Use doubled circles for $j=0$. Even smooth profiles extend to those spaces, and the ordinary elliptic Schauder estimate gives $\|u\|_{2,\alpha}\le C(\|L_{jj}u\|_{0,\alpha}+\|u\|_0)$ in rectangle norms. The lifted right side obeys the same Hölder bound since colatitude is a Lipschitz distance function. Dividing an even profile's first normal derivative by its sine costs at most its $C^{2,\alpha}$ norm, by integrating the second derivative from the pole. For differences in a fixed bounded neighborhood first use (G6) on $k$, then on $v$, finally on $n,f$. All sine-divided first derivatives on the right belong to profiles already estimated at second order. Width variation multiplies bounded reference jets. With $H=(k,v,n,f)$ and parameters $p_*=(m,\Omega)$ this gives
$\|\delta H\|_{2,\alpha}\le C(\|\delta H\|_{1,\alpha}+|\delta p_*|)$. Interpolation absorbs the intermediate norm, giving the bound by $C'(\|\delta H\|_0+|\delta p_*|)$. It holds for actual differences with both full Einstein systems satisfied.

If non-Kerr solutions converged to the reference in $C^{2,\alpha}$ in (G5), compare each to the nearby Kerr of its actual $B,J$. The charges are continuous in these profiles by the horizon flux after (A13). Normalize by the uniform norm of the profile difference plus the two parameter differences. This sum is positive. The estimate just proved gives a nonzero subsequential limit in $C^{2,\alpha'}$ and the parameters for $0<\alpha'<\alpha$. It solves the full linearized equations with the linearized rods and charges. Bootstrapping (G6) in the same order gives smooth even fields to all orders. Even radial $C^{j,\alpha'}$ functions lift with the same regularity at a pole, by Taylor expansion in the radius with the differentiated remainder; iterating the integral formula for $u_x/x$ gives the corresponding estimate at a double corner.

By (G3)–(G4) the limit is a meridional Lie derivative with a smooth vector tangent to the sides. Write its components $u,v_1$ in the reference conformal coordinates (first undo the fixed radial scaling). The linearized isothermal metric equations are $u_x-(v_1)_y=\delta D/D$ and $u_y+(v_1)_x=0$. Consequently $u$ is harmonic, vanishes on both radial sides and has zero normal derivative at the two axes by smooth reflection. Integration by parts gives $u=0$. Then $v_1=c-(\delta D/D)y$ vanishes at both axes, forcing $c=\delta D=0$. The whole normalized limit, including $\delta\Omega$, vanishes, a contradiction. This proves the dS neighborhood assertion.

### The round AdS end at arbitrary angular speed

Rescale $L=1$. Use the same normalized inner generator and replace $dt$ by $i\,d\tau$, with $\tau$ of period $2\pi$. The compactified manifold has a smooth two-dimensional fixed surface of this time circle at its inner edge (the bolt). Introduce the real positive metric $k$, the covector map $A_w$, and the complex Einstein metric $g_E$ by
$$
 k=h+N^2 d\tau^2+X d\phi^2,\qquad
 A_w\eta=\eta-iw\,\eta(\Phi)d\tau,\qquad g_E=A_w k .
                                                                         \tag{G7}
$$
The map acts on each covariant slot. The substitution preserves the tensor Einstein equation by the Killing independence of all coefficients. It is a local algebraic calculation off the axes which extends to all fixed sets. Here $w=O(s^2)$ at the bolt, $w\,d\tau$ is smooth there and $k$ is smooth because $\kappa_b=1$. At infinity take the geodesic defining function for the round representative in this clock. The boundary representative for $g_E$ is
$\gamma_p=c^2d\tau^2+d\theta^2+\sin^2\theta(d\phi-i\omega d\tau)^2$ with $p=(c,\omega)$, $c>0$. These are just the time scale and rigid frame of the round boundary in the horizon normalization. The meridional normal is the same for $k$ and $g_E$, so $k$ is a real smooth asymptotically hyperbolic metric with $|d\rho|_{\rho^2 k}=1$ there. By (A16) the compactified first normal derivative is zero and $w-\omega=O(\rho^3)$ smoothly. This follows in any such clock by changing the two boundary Killing coordinates in the geodesic expansion.

In this subsection use the weighted Hölder space $C^{j,\alpha}_\delta$ for $k$ with $\delta=3/2$, $0<\alpha<1$. Its tensors are $\rho^\delta$ times uniformly $C^{j,\alpha}$ tensors in unit physical size charts, measured in physical frames. Near infinity these charts scale all compactified coordinates around a point by its $\rho$ value. Use any smooth positive extension of $\rho$ on the core. Let $g_0$ be the reference complex metric, $p_0$ its parameters. Set $G(p)=g_0+\chi\rho^{-2}(\gamma_p-\gamma_{p_0})$ with $\chi=1$ near infinity, supported in its geodesic collar. Decompose $G(p)=A_{w_p}k_p$ as in (G7). These are smooth for nearby $p$, with $k_p$ positive. A smooth family in the stated topology has
$g_E=G(p)+A_{w_p} H_{\rm raw}$, with $H_{\rm raw}$ small in any fixed $C^{j,\alpha}_\delta$: after matching parameters the compactified difference vanishes through degree one at infinity. The tensor spaces are taken on a common manifold using the chosen smooth identifications. We show that convergence in this topology to a Kerr metric excludes a sequence of non-Kerr solutions.

**Gauge.** For the negative divergence $\delta_k$ and the symmetric gradient $\delta_k^*$ define $\mathsf B_k=\delta_k+d\operatorname{tr}_k/2$. An equivariant meridional map puts $g_E=G(p)+A_{w_p}H$ in the gauge $\mathsf B_{k_p}H=0$. The linear map on an infinitesimal meridional vector $V$ at the reference is, up to the sign of the gauge map,
$$
 \mathsf B_k A_w^{-1}\mathcal L_Vg_0
       =\mathsf B_k\mathcal L_V k=(\nabla^*\nabla-\mathrm{Ric}_k)V^\flat,
 \qquad
 \mathrm{Ric}_k|_{h}= -3h-\frac{X}{2N^2}dw\otimes dw .                 \tag{G8}
$$
Indeed differentiating $A_w$ adds only a purely imaginary invariant $d\tau\,d\phi$ component to $\mathcal L_V k$. Its trace and divergence vanish by the two separate reversals of the real metric $k$. The Ricci expression follows from $\mathrm{Ric}_{k,ij}=\mathrm{Ric}_{q,ij}-\nabla_i\nabla_jN/N$ and (T1). The remaining unit time-circle and unit axial Ricci entries are $-3-\sigma$ and $-3+\sigma$ respectively, with $\sigma=X|dw|^2/(2N^2)$.

For a full elliptic extension of the gauge vector operator take $\nabla^*\nabla-\mathrm{Ric}_k+(|dw|^2/(2N^2))\Phi^\flat\otimes\Phi^\flat$ on covectors, raising one index in the potential. It agrees with (G8) on meridional fields. The scalar coefficient is smooth through the bolt by parity. The total potential is at least $3$ as an endomorphism and tends smoothly in uniform charts to $3$ at infinity. The extension is a compact perturbation of $\nabla^*\nabla+3$ between $C^{m+2,\alpha}_\delta$ and $C^{m,\alpha}_\delta$. A coefficient decaying to zero multiplying an operator of order at most one is compact there by truncation and the compact one-derivative inclusion on each fixed core. Lee's Theorem C applies to $\nabla^*\nabla+3$ at the centered weight since it is geometric, formally self-adjoint and has the exterior $L^2$ estimate from integration by parts. Thus the extension has index zero. A decaying element of its kernel is zero by the maximum principle for its squared norm and the strict positive potential. Its inverse commutes with averaging over the torus and the two reflections, so it restricts to an inverse on meridional invariant fields. [Lee, Theorem C and Proposition D](https://arxiv.org/abs/math/0105046)

For the nonlinear gauge take a small meridional exponential map $F$ from source to target and pull the gauge equation back to the source. In this expression the reference tensors are $F^*G(p),F^*k_p,F^*A_{w_p}$ and the actual metric occurs at the original point. This makes a continuously differentiable map from $C^{m+2,\alpha}_\delta$ vector fields to $C^{m,\alpha}_\delta$ covectors: it uses at most two derivatives of $F$, one of the actual tensor and compositions of the smooth reference coefficients with $F$. This follows by the product rule on the uniform charts, where the reference and its fixed finite orders of derivatives are uniformly bounded. The result is meridional on circular inputs. The metric differences and small displacements decay with the specified weight. The implicit function theorem using (G8) gives the desired map. It is a diffeomorphism by smallness in $C^1$, properness from bounded displacement, and degree one from its isotopy to the identity. Apply this construction with spare derivatives before pulling back the solution, for instance with $m+4$ derivatives on the data to compare gauged tensors at order $m+2$. Thus their $H$ tend to zero in that norm. One may fix any integer $m\ge3$ below.

**Tensor estimate.** The gauged solutions obey
$$
 \mathcal F(H,p)=A_{w_p}^{-1}\big[\mathrm{Ric}(G(p)+A_{w_p}H)+3(G(p)+A_{w_p}H)\big]
                         +\delta_{k_p}^*\mathsf B_{k_p}H=0 .             \tag{G9}
$$
It is continuously differentiable into $C^{m,\alpha}_\delta$ by the same local chart bounds. At $H=0$ the residual is $O(\rho^2)$ in physical norm by the geodesic compactification and its vanishing first normal derivative. Although the complex metric can have arbitrary shear at infinity, its inverse has bounded coefficients in the real unit charts. The derivative $P=\mathcal F_H(0,p_0)$ on invariant circular tensors has an extension agreeing on those tensors which is Fredholm on all complex symmetric tensors. Here are the details.

Let $P_*= (\Delta_{L,k}+6)/2$, where $\Delta_{L,k}$ is the Lichnerowicz Laplacian with positive rough Laplacian. It is the linearized real Ricci operator plus $3$ and the Bianchi gauge term, without needing $k$ to be Einstein. Lee's Proposition D and Theorem C give Fredholmness of $P_*$ at $\delta=3/2$ since $6>2\cdot3-3^2/4$. In a collar define $D_\omega H=A_\omega^{-1}\mathrm{Ric}'_{A_\omega k}(A_\omega H)-\mathrm{Ric}'_k H$. This operator is zero on invariant tensors. Indeed a real constant shear is a local coordinate change in the two Killing variables and leaves all coefficient functions independent of those variables. The tensor identity is rational in the shear with nonzero shear-independent determinant, hence holds also for $-i\omega$. The identity on ordinary angle charts extends smoothly to a pole. Subtract $\chi D_\omega$ from $P$.

At a covector $\xi$ the symbol of the conjugated Ricci part is the real Ricci symbol evaluated at $A_w^{-1}\xi=\xi+iw\,\xi(\Phi)d\tau$. This is naturality of the tensor symbol under a change of frame at a point. The Bianchi term in (G9) therefore cancels all differences from the scalar principal symbol of $P_*$ except quadratic terms divisible by $\xi(\Phi)$, also after subtracting the constant shear. Factor this covector contraction explicitly in the quadratic polynomial and realize the remaining smooth linear symbol by a first-order operator $Q$ using $\nabla_k$. Its coefficients are smooth at either fixed set since $w\,d\tau$ and $\Phi$ are smooth. Then
$$
               \widetilde P=P-\chi D_\omega-Q\mathcal L_\Phi             \tag{G10}
$$
agrees with $P$ on invariant tensors and differs from $P_*$ by an operator of order at most one. In the collar its remaining coefficients and all uniform derivatives are $O(\rho^3)$. In detail, replacing $A_w$ by $A_\omega$ in the conjugated operator changes its coefficients by $O(\rho^3)$ since $w-\omega=O(\rho^3)$, $|d\tau|_k=O(\rho)$ and $|\Phi|_k=O(\rho^{-1})$. The factored linear symbol of $Q$ there is $O(\rho^4)$ because it retains the extra $d\tau$ after extracting $\xi(\Phi)$. The coefficients of $\mathcal L_\Phi$ are $O(\rho^{-1})$. The products thus have the same $O(\rho^3)$ decay even after the principal terms cancel. In rescaled tensor frames over smooth boundary charts these coefficients have smooth compactified expansions, including the angular derivatives at a pole. The compact-perturbation argument after (G8) now applies also to (G10). This proves the claimed Fredholm estimate and does not assume ellipticity of an unrestricted complex-time continuation.

Compare a hypothetical converging sequence to its Kerr metrics with the same $B,J$, putting both sets into the gauge above about the same reference. Normalize their differences by $\|\delta H\|_{m+2,\alpha,\delta}+|\delta p|>0$ and denote them by $\widehat H_i,\widehat p_i$. Passing to a subsequence in the finite-dimensional parameter, (G9) implies that $P\widehat H_i$ converges, by continuous differentiability and convergence to the common reference. Since $\widetilde P\widehat H_i=P\widehat H_i$, the Fredholm complement estimate and compactness of the bounded kernel components give convergence in the original tensor norm. The joint limit $(\widehat H,\dot p)$ has norm one. Its total variation $e=A_w\widehat H+G'(p_0)\dot p$ solves the full linearized Einstein equations, satisfies $\mathsf B_k\widehat H=0$, and has zero variations of the two horizon charges. The end integrals defining these charges depend smoothly on the regular bolt coefficients. Interior elliptic regularity in (G10) gives smoothness through the bolt and axes.

**Boundary regularity of the limit.** We verify that the weighted limit has the conformal regularity required by the curvature theorem. Write $O_c(\rho^j)$ for an estimate valid with arbitrary fixed numbers of $\rho\partial_\rho$ and *unscaled* smooth tangential derivatives in compactified charts. The physical components of $\widehat H$ are $O_c(\rho^{3/2})$. First uniformly degenerate Schauder estimates on the unit charts bootstrap all scaled derivatives by (G10) and its smooth right side $-\mathcal F_p\dot p=O_c(\rho^2)$. For an unscaled tangential derivative use the Fredholm estimate with the extra seminorm $\|u\|_{C^0(K)}$ on a sufficiently large compact interior set $K$ (finitely many interior values separate the finite-dimensional kernel). Apply this estimate to pullback difference quotients under a tangential flow, chosen in each collar chart and extended smoothly inward. The commutator divided by the flow time has bounded coefficients as an operator of scaled order two, by the smooth compactified coefficients in (G10). The compact seminorm is bounded by interior smoothness. Thus the estimates are uniform in the flow time, proving the weighted bound for this derivative by passage to the limit. Iterating works because commutators of higher tangential order use lower tangential derivatives of the solution; scaled estimates at every finite order were already available. One may use flows preserving $\rho$ near infinity, and smooth frames of the rescaled tangent bundle there.

Return to Lorentz signature. Subtract near infinity the Lie tensor of a constant boundary time and frame change which realizes $\dot\gamma_p$ there, namely the vector $(\dot c/c)t\partial_t+[(\dot c/c)\omega-\dot\omega]t\partial_\phi$. If $b$ is the remaining variation times $\rho^2$, it is $O_c(\rho^{3/2})$. In the reference metric $\rho^{-2}(d\rho^2+\gamma_\rho)$ put it into linear geodesic gauge by subtracting the Lie tensor of the meridional field with
$$
 Y^\rho=\frac{\rho}{2}\int_0^\rho b_{ss}\,\frac{ds}{s},\qquad
 Y^A=\int_0^\rho\gamma_s^{AB}\big(b_{sB}-\partial_B Y^s\big)ds .
                                                                         \tag{G11}
$$
Its coordinate components are $O_c(\rho^{5/2})$. These formulas set the normal and mixed compactified entries exactly to zero. The compactified tangential variation $u$ is still $O_c(\rho^{3/2})$.

To check the remaining expansion, the exact normal and tangential Einstein equations in this geodesic form are
$$
 \begin{aligned}
 \operatorname{tr}(\gamma^{-1}\gamma'')-\rho^{-1}\operatorname{tr}(\gamma^{-1}\gamma')
      &=\tfrac12\operatorname{tr}[(\gamma^{-1}\gamma')^2],\cr
 \gamma''-2\rho^{-1}\gamma'-\rho^{-1}\operatorname{tr}(\gamma^{-1}\gamma')\gamma
      &=2\mathrm{Ric}(\gamma)-\tfrac12\operatorname{tr}(\gamma^{-1}\gamma')\gamma'
                                             +\gamma'\gamma^{-1}\gamma' .
 \end{aligned}                                                         \tag{G12}
$$
These follow from the conformal Ricci formula, or direct normal Christoffels. With $t_0=\operatorname{tr}_{\gamma(0)}u$, linearizing the first and tracing the second gives $t_0''-t_0'/\rho=O_c(\rho^j)$ and $t_0''-5t_0'/\rho=O_c(\rho^j)$ whenever $u=O_c(\rho^j)$. The errors use $\gamma'=O(\rho)$, $\gamma-\gamma(0)=O(\rho^2)$ and at most two tangential derivatives of $u$. Subtract and use the tangential equation to obtain $u''-2u'/\rho=O_c(\rho^j)$. For $j=3/2$, the right side after dividing by $\rho^2$ is integrable. Thus $u=\rho^3u_3+O_c(\rho^{7/2})$ with smooth coefficient, then $u=\rho^3u_3+O_c(\rho^5)$ by repeating with $j=3$. In general, upon elimination of $t_0'/\rho$ the right side is a smooth-coefficient linear expression in terms bounded by $O_c(\rho^j)$ on a remainder of order $j$ (terms with two radial derivatives carry at least $\rho^2$, those with one at least $\rho$). Applying it to each known polynomial gives an ordinary Taylor expansion. Radial integration gains two powers successively with divisors $n(n-3)$ for $n>3$. Hence $u$ is smoothly compactifiable with unchanged leading boundary data. This justifies the use of the coupled conformal Teukolsky conditions on the limiting metric variation. [Geodesic expansion](https://arxiv.org/abs/0710.0919) · [Direct four-dimensional normal equation checks](check_ads_fredholm.py)

Restore the smooth Lie tensor of the constant boundary basis change in this collar. Extend the meridional $Y$ of (G11) with a cutoff supported away from the bolt. Then $e-\mathcal L_Yg$ in Lorentz signature is a smoothly compactified linear solution in the original normalized clock, in linear geodesic gauge near infinity, with round boundary parameters $\dot p$ and fixed $B,J$. By (G1)–(G4) it equals $\mathcal L_{V_0}g$. In the collar the radial equations give $V_0^\rho=\rho b_0(\theta)$, $\partial_\rho V_0^A=-\rho\gamma_\rho^{AB}\partial_B b_0$. The boundary limit of its meridional tangential component is $f(\theta)\partial_\theta$. Thus $\dot\gamma_p=\mathcal L_{f\partial_\theta}\gamma_p-2b_0\gamma_p$. The shift part gives $\dot\omega=0$, the boundary lapse gives $b_0=-\dot c/c$ constant, and the $\theta\theta$ component gives $f'=b_0$. Smoothness forces $f=0$ at both poles, so $f=b_0=\dot c=0$. The radial equations now give $V_0=0$ throughout that collar. The full vector $V_0+Y$ is smooth through the bolt and belongs to the weight-$3/2$ space in physical norm by (G11). Returning to (G8), $\dot p=0$ makes the Bianchi equation precisely the homogeneous meridional vector equation for $V_0+Y$. Its kernel is zero. Therefore $e=\widehat H=0$, contradicting the unit joint normalization. This proves Theorem G in AdS.

The December 2–25 search for Kerr–(A)dS, rigidity, uniqueness and stationary perturbations found a teleparallel gravity construction and a quasilocal mass theorem. An all-date title and abstract search returned ten papers, including the dynamical and Teukolsky results used above. The proof here reaches metric uniqueness in the stationary axisymmetric sector from the extreme curvature on a *single* open horizon branch and a two-ended elliptic estimate. [Dated query](../sources/finite_spin_deformation_dec.xml) [not included] · [All-date query](../sources/finite_spin_metric_local_all.xml) [not included] · [Master equation, horizon linearization and moment checks](check_rotating_kernel.py) · [Bianchi symbol, Ricci potential and four rod equations](check_perturbative_rigidity.py)

### Uniform closeness and the static Nariai limit

In (G5) the $C^{2,\alpha}$ neighborhood at each ordinary Kerr–dS reference can be enlarged to a **uniform-norm** neighborhood of the four divided profiles and two numbers. Smooth members are still assumed. Here is the needed gain in regularity. Let $M$ be the uniform norm of the profile differences from the fixed smooth reference and $D_2$ their $C^{2,\alpha}$ norm. On the doubled rectangle, interpolation bounds each norm of order $s\in(0,2+\alpha)$ by a constant times $M^{1-s/(2+\alpha)}D_2^{s/(2+\alpha)}+M$. In a difference of two quadratic gradient terms, the part quadratic in unknown differences costs at most $C M(D_2+M)$ in $C^{0,\alpha}$, by taking orders $1$ and $1+\alpha$. When the Hölder seminorm falls on a coefficient depending on the fields, the extra factor has order $\alpha$ and the other two have order one each. Its cost is at most $C(M+M^2)(D_2+M)$, using the bounded reference coefficients. Products against fixed smooth derivatives cost at most $\epsilon D_2+C_\epsilon M$. Constants here are uniform for $M\le1$ and parameters in a small fixed interval. The polar terms with fixed coefficients are treated in the order of (G6). In the last equation the only variable coefficient multiplying a sine-divided derivative of $z$ is a smooth trigonometric multiple of $f$. In its quadratic difference the seminorm hitting $f$ costs order $\alpha$ and the other factor costs order two, again at most $CM(D_2+M)$. A parameter change on the left is applied to the smooth reference by using the actual $m$ on the differences. The four estimates in succession give
$D_2\le C_\epsilon(M+|\delta p_*|)+C(\epsilon+M+M^2)D_2$.
After absorption, uniform convergence implies the convergence used for Theorem G.

*[Omitted from this document: solution.md lines 967–2367: the rest of the subsection "Uniform closeness and the static Nariai limit" (the static Nariai neighbourhood) and the sections on Theorems H–T and further results. None of this is claimed.]*


## II.6 Sources and the remaining problem

*[solution.md, lines 2368–2376, with one sentence of line 2370, two of line 2374 and one of line 2376 cut at the marks […]. They concern Theorems C and E, the axis integral (B4) of the point condition, and (M1), none of which is claimed; the cut sentence of line 2376 says that the rotating case remains open for both signs]*

## Sources, checks and remaining problem

Fang, §1.2.2, explains the missing nonzero-$\Lambda$ Carter–Robinson theorem. Katona and Lucietti study analytic **degenerate** horizons.*[…]* The horizon classification used here gives intrinsic data, and the proof above supplies their exterior-side and global implications. For static spherical AdS infinity, Harvie and Wang give a sharp surface-gravity bound and a rigidity case. Theorem B uses axial symmetry to classify arbitrary surface gravity. [Fang](https://arxiv.org/abs/2509.05789) · [Katona and Lucietti](https://arxiv.org/abs/2309.04238) · [Harvie and Wang](https://arxiv.org/abs/2509.18026)

The December 2–25 arXiv query for Weyl curvature, axis data, algebraic speciality or Petrov type with Kerr or black holes returned two records, on quasinormal modes and on massive gravity. The static query over the same dates returned Tian's positive-$\Lambda$ product classification. A further dated search for curvature invariants, axis data or multipoles with stationary-axisymmetric or uniqueness terms returned zero records. The axial spectral query returned four records concerning trapping, a quantum-corrected black string, polar phonons, and a string cloud. The polar-horizon germ query returned zero. These targeted results do not establish priority. A separate static query returned HTTP 429 and supplied no evidence. [Axial search response](../sources/axis_weyl_criterion_dec.xml) [not included] · [Static search response](../sources/axial_static_round_dec.xml) [not included] · [Inverse search response](../sources/even_weyl_axis_inverse_dec.xml) [not included] · [Spectral query](../sources/axial_lapse_spectrum_dec.xml) [not included] · [Polar-horizon query](../sources/polar_horizon_axis_germs_dec.xml) [not included] · [Dated search index](searches.json) [not included]

The final December 2–25 title query on black-hole uniqueness and Kerr rigidity returned Tian and a growing-mode result about coupled Kerr–Newman perturbations. The new horizon-visibility query returned a paper on a $b$-mass functional. The search on distance and Jacobi eigenvalues returned that paper and a quasinormal-mode paper.*[…]* [Classification feed](../sources/classification_final_dec.xml) [not included] · [Visibility feed](../sources/visible_cosmological_jacobi_dec.xml) [not included] · [Distance feed](../sources/horizon_affine_separation_dec.xml) [not included] · [All-date substatic search](../sources/substatic_optical_distance_all.xml) [not included]

The computational checks reproduce the identities and sampled models. The global continuation, causal comparisons and equality cases are proved above. No equatorial reflection was imposed.*[…]* No non-Kerr exterior with all the requested end conditions has been constructed. The much longer shrinking-horizon and global rotating continuation proposals in the working archive [not included] are outside the claims of this submission. [Verification transcript](checks.txt) [not included] · [Work log](../log.md)

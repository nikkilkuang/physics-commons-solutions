# Minima of the seven-dimensional next-to-leading coefficient

> *Note added for this submission:* links to `../reviews/` point to the run's own written review passes. They are self-reviews by the authoring model (GPT-6.2 Astra), not independent reviews, and they are not included in these materials. Links to data files that are not included resolve only in the run's full data; the sha256 of every file of the run's `solution/` folder is in `../run_files.sha256.gz`.

## Problem and conventions

Let H be positive definite of determinant one in dimension five, up to H ↦ UᵀHU for U in SL(5,ℤ). The two questions are whether the only local minima of the renormalized Λ₃ Eisenstein series are D₅ and its dual, with the dual lower, and whether D₅ globally minimizes the seven-dimensional next-to-leading Wilson coefficient. The full-space comparison proves that the unique global minimizing orbits are D₅* for the third weight and D₅ for the Wilson coefficient. Both D orbits are strict third-weight local minima. Whether further local minima occur at higher values remains open. [Proof](absolute_comparison.md) · [Wilson review](../reviews/83-wilson-global-minimum.md) · [Third-weight review](../reviews/89-third-weight-global-minimum.md)

## Critical path of the two global theorems (added for this submission)

*This section was added for this submission. It restates the two theorems of `absolute_comparison.md` and lists what they rest on; it adds no step to the proof.*

**Theorem W** (`absolute_comparison.md`, "Wilson coefficient on the full moduli space"). With the subtraction (2.12) of Bossard–Loty, every positive definite 5×5 matrix H with det H = 1 satisfies E_(1,0)(H) ≥ E_(1,0)(H_D5), whose value is 26.231529091807763 (to within 2 × 10⁻¹⁴), with equality exactly when H = UᵀH_D5U for some U in SL(5,ℤ). This answers the second question.

**Theorem E** (`absolute_comparison.md`, "Third weight on the full moduli space"). With the same subtraction, Ê₃(H) ≥ Ê₃(H_D5*) = 68.83107012601807 (to within 2 × 10⁻¹⁴), with equality exactly on the SL(5,ℤ)-orbit of H_D5*. Both H_D5 and H_D5* are strict local minima of Ê₃ (`hessians.md`); the value at H_D5 is 68.86280533090045. Whether Ê₃ has further local minima, at higher values, is **not** decided; the results on that question further down are partial.

**Arithmetic model.** The branch-and-bound trees (the two marked-plane forests with 19,232,879 and 14,963,727 terminal boxes, and the fifteen reflection charts with 282,125,213 terminal boxes) are computer-assisted proofs in binary64 round-to-nearest arithmetic with a priori rounding-error guards (`marked_arithmetic.md`), not in interval arithmetic: C++ programs whose frozen sources are in `data/marked_tree/builds/` and `pivot_batch.cpp`. The anchor values (`comparison_levels.md`), the Hessian certificates at D₅ and D₅* (`hessians.md`), the cusp bounds (`cusps.md`) and the root inequalities (`absolute_comparison.md`, "Numerical inequalities used at the root") use exact integer or rational arithmetic and Arb ball arithmetic (python-flint). The theorems also rest on the 20 computer-assisted antecedent files per objective (27 distinct files) listed with their sha256 in `data/marked_tree/hypotheses_Wilson.json` and `data/marked_tree/hypotheses_E3.json`; these are separate computations, mostly in Arb or exact arithmetic. Two are not: the reflection-mirror condition comes from the fifteen reflection charts, and the frame census `data/frame_projective/census.json` (612 trees, `unequal_frame.md`) is, like the trees, computed in binary64 with a priori rounding-error guards; its second replay uses exact integer cofactors with guarded binary64 quotients.

**What the proof rests on** (steps 1–7 of `absolute_comparison.md`):
- P0. Definitions and evaluation formulas: "Split sums" below, (A), (B), (C); they agree with (2.12) of arXiv:2504.17840 up to an H-independent constant.
- P1. Cusps and properness, so that a global minimizer exists: `cusps.md`.
- P2. Necessary conditions at a competing global minimizer (stationary, positive semidefinite Hessian, value at most the reference value): squared systoles above 79/64 (Ê₃) and 159/128 (E_(1,0)) (`quotient_heat.md`; `data/quotient_heat/census.json`, `data/polar_floor_E3.json`, `data/polar_floor_Wilson.json`, `data/stationary_systole_76.json`); least area in (151/128, 327/250) (`least_plane.md`, `paired_sections.md`; `data/least_plane_census.json`, `data/paired_sections_census.json`, `data/product196_check.json`); integral successive-minimal bases and their length and rank cutoffs (`unequal_frame.md`, `frame_lengths.md`, `opposite_trace.md`; `data/frame_lift_bounds_detailed.json`, `data/frame_lift_bounds_audit.json`, `data/frame_projective/census.json`, `data/opposite_trace.json`); paired trace above 10 + 19/25 against every integral D centre (`stationary_centers.md`; `data/stationary_center_census_8.json`); the reflection-mirror inequality (`reflection_census.md`, the fifteen reflection charts; `data/pivot_charts/radius300_input_checks/reflection_transfer.json`); Hessian and fourth-variation bounds at a minimizer (`interval_filter_audit.md`, `marked_displacements.md`; six files `data/interval_filter_audit/*.json` per objective).
- P3. The root domain of the marked least-plane chart: `absolute_comparison.md` ("Numerical inequalities used at the root"), `marked_domain.md`, `data/pivot_charts/14_0_0_least/input.txt`.
- P4. Terminal certificates (geometric contradictions, or strict trace inequalities from lower energy supports): `marked_arithmetic.md`, `marked_energy_supports.md`, `pooled_supports.md`, `marked_convex_heat.md`, `marked_displacements.md`.
- P5. Coverage and joins of the two forests: `absolute_comparison.md` step 7; `data/marked_tree/continuation/global_conclusion_join.json`, `data/marked_tree/third/continuation/global_conclusion_join.json`, the replay records `data/marked_tree/replay/final.json`, `data/marked_tree/third/replay/final.json`.
- P6. Anchor values and the ordering: `comparison_levels.md` (`data/marked_tree/comparison_anchors.json`, `data/marked_tree/comparison_anchor_shells.json`); the comparison ceilings 68.831070127 and 26.231529092 lie strictly between the values at the two D orbits, which keeps the other D orbit out.

The rest of this file is the run's record of its results in the order they were obtained. Several older, weaker brackets for the minima (for example 68.31 < min Ê₃) remain in it; they are marked as superseded and are not used by the theorems.

Write Eᵖₙ(M,s) for the sum of vol(P)⁻²ˢ over primitive **unoriented** rank-p sublattices of (ℤⁿ,M). In a full-rank boundary case Eⁿₙ=1, and E⁰ₙ=1. Write ξ(z)=π⁻ᶻᐟ²Γ(z/2)ζ(z). For n=5 the definitions in Bossard–Loty (1.8), (1.9) are

$$
E_1(s)=\frac{1}{2\zeta(2s)}\sum_{v\ne0}H[v]^{-s},\qquad
E_3(s)=\frac{1}{2\zeta(2s)}\sum_{0\ne q\in\wedge^2\mathbb Z^5,\ q\wedge q=0}
\big[(\wedge^2 H^{-1})[q]\big]^{-s}.
$$

Thus E₁(s)=E¹₅(H,s), E₃(s)=E²₅(H⁻¹,s)=E³₅(H,s). The Plücker vector of a saturated plane is unique up to sign, and a nonzero integer decomposable two-vector is an integer multiple of one of these. A rational plane and its integer annihilator have equal covolumes for dual unimodular metrics, by completion to an integral basis and the complementary minor identity. Equation (2.12), with ε=s−5/2, is

$$
\widehat E_1=\lim_{\epsilon\to0}\left[E_1(s)-\frac{\xi(1+2\epsilon)}{\xi(5+2\epsilon)}\right],\quad
\widehat E_3=\lim_{\epsilon\to0}\left[E_3(s)-
\frac{\xi(1+2\epsilon)\xi(2+2\epsilon)}{\xi(5+2\epsilon)\xi(4+2\epsilon)}\right].
$$

The residues in s are 1/(2ξ(5)) and ξ(2)/(2ξ(5)ξ(4)). Keep the finite constants of these subtractions. Equation (1.7) reads
$$\mathcal E_{(1,0)}=\zeta(5)(\widehat E_1+(\pi/15)\widehat E_3).$$
The published reference values are (2.21) and (2.22). Their Fourier expansions (2.4), (2.7), (2.13) use a maximal parabolic. The authors explicitly leave a study of the entire moduli space open in the paragraph following (2.21). [Bossard and Loty, arXiv:2504.17840](https://arxiv.org/abs/2504.17840)

## Additional ambient minima on the symmetry loci

On the union of all catalogue fixed loci of normalized dimension at most three there are **41 inequivalent critical points of each objective**. All have nonsingular fourteen-dimensional Hessians. The D₅ and D₅* orbits are the two strict ambient minima. The other 39 are saddles. The full census adds six saddles per objective to the earlier 35 orbits. It covers 9,983 patches in 67 three-dimensional charts at arbitrary critical height. [Proof](critical_three.md) · [Individual values, representatives and indices](critical_three_table.md) · [Review 54](../reviews/54-three-dimensional-critical-census.md)

On all 37 four-dimensional catalogue fixed loci every ambient third-weight local minimum is also a D orbit, at arbitrary height. These comprise 21 integrally split classes, eight nonsplit rational flats and eight repeated-block families. Any additional local minimum has determinant-one integral stabilizer of order at most eight. The eight flat covers have 122,296 terminal boxes. [Flat proof](four_flat_minima.md) · [Repeated-block proof](hermitian_local_minima.md) · [Flat and block review](../reviews/78-four-dimensional-flats-and-fourth-block-family.md) · [Final four-dimensional review](../reviews/93-complete-four-dimensional-local-minima.md) · [Stabilizer proof](local_stabilizers.md)

## Global comparison on symmetry loci

On every catalogue fixed locus of dimension at most eight, each objective is at least its proposed value, with equality only at its proposed D orbit. The dimension-eight proof uses all three loci, 63 nonsplit chart representatives, and a fresh replay of 16,340,527 nodes. [Derivation and census](pivot_comparison.md) · [Review 50](../reviews/50-eight-dimensional-fixed-loci.md)

## Current unrestricted results

The two full-dimensional strict third-weight minima have values 68.86280533090045 at D₅ and 68.83107012601807 at D₅*. The Wilson values there are 26.231529091807763 and 26.238614687428889, respectively. Two complete charge enumerations with different tail bounds enclose each printed value to within 2 × 10⁻¹⁴. [Calculation](comparison_levels.md) · [Review 77](../reviews/77-comparison-levels.md)

The full reflection comparison is complete for both objectives. Its fifteen chart roots contain 282,125,213 terminal boxes. Every primitive pairing-two reflection must move an additional global minimizer a distance greater than 3/5 in the log Frobenius metric. This gives the pointwise comparisons on the two remaining ten-dimensional fixed loci. The completed Wilson comparison proves that its unique absolute minimum on the full space is the root orbit. All 19,232,879 terminal boxes passed the final join. The separate third-weight comparison proves that its unique global minimizer is D₅*. Its 14,963,727 terminal boxes pass both the covered-domain and backwards checks. [Third-weight review](../reviews/89-third-weight-global-minimum.md) [Wilson proof and final review](../reviews/83-wilson-global-minimum.md) [Reflection review](../reviews/82-complete-reflection-comparison.md) [Contradiction argument, equality case and comparison ledgers](absolute_comparison.md) · [Reflection transfer](reflection_census.md) *Added for this submission:* these trees are computer-assisted proofs in binary64 round-to-nearest arithmetic with the a priori rounding-error guards of `marked_arithmetic.md`, not interval arithmetic. The two theorems also rest on the 20 computer-assisted antecedent files per objective listed in `data/marked_tree/hypotheses_Wilson.json` and `data/marked_tree/hypotheses_E3.json` (27 distinct files). Replaying the trees takes about 16 h (Wilson forest), 22 h (third-weight forest) and 25 h (reflection charts) of single-core time, by the `elapsed` and `seconds` fields of their records.

At any further third-weight local minimum the kissing numbers are at most 24 in both orientations, and the squared systoles exceed 73/64 on the primal side and 37/32 on the reciprocal side. The restricted candidate set has invariant probability below 0.0554%. [Shortest lines](contact_local_minima.md) · [Oriented length proof](local_height_section.md) · [Volume proof](local_measure.md) · [Volume review](../reviews/88-all-ten-shears-volume.md)

A 128-start Newton search enclosed strictly negative curvature in neighborhoods of 127 outputs. Its 255 numerical descents reached only D neighborhoods. Another 254 trajectories from the same 127 negative neighborhoods used the corrected integer multiplicities throughout. Of those, 101 ended at the root orbit and 153 at its dual, each within a verified distance of 5.45 × 10⁻⁸. [Search](strata.md) · [Wall and neighborhood checks](../reviews/86-floating-wall-and-stationary-neighborhoods.md) · [Mixed-direction review](../reviews/90-mixed-unstable-descents.md)

The explicit all-height region for any further ambient third-weight minimum has invariant probability below **0.08%** (*edited for this submission:* an earlier bound; the sharper bound 0.0554% is stated two paragraphs above). A conditional Haar search from 1,024 exactly checked starts found 486 root and 538 dual endpoints. [Volume bound](local_measure.md) · [Search report](strata.md) · [Review 74](../reviews/74-local-volume-and-Haar-search.md)

At any additional ambient third-weight local minimum both kissing numbers are at most **24**. The thirteen-line calculation covers 5,763 labelled shortest systems and both physical orientations. [Proof](contact_local_minima.md) · [Review 84](../reviews/84-thirteen-shortest-lines.md)

No additional ambient third-weight minimum can contain a shortest A₄ root section in either lattice, for any complementary shift. Two directed covers of the four phases used 10,775 and 25,094 visits. [All-height proof](a4_local_minima.md) · [Review 76](../reviews/76-A4-arbitrary-height.md)

Any further third-weight local minimum has an integral basis of squared lengths below 1.4523, 53/32, 7/4, 29/16 and 11/6 in both orientations. There are 28 remaining sign-normalized pairing matrices between Gauss bases of the two actual least planes. [Proof and matrix list](local_frames.md) · [Review 73](../reviews/73-local-bases-and-pairings.md)

At any additional ambient third-weight local minimum, no successive-minimal frame in either lattice can have index two with four-coordinate glue. The two remaining kinds are an integral basis and an index-two frame with all five glue coordinates. The proof uses the sign of a shear derivative on the full four-shift chamber. [Derivation](d4_local_minima.md) · [Review 69](../reviews/69-local-four-coordinate-glue.md)

Any further ambient local minimum of the third weight has smaller least plane area across the lattice and its dual strictly between **17/16 and 21/16**. [Lower area certificate](least_plane.md) · [Review 70](../reviews/70-local-plane-floor.md) Both D orbits have area \(\sqrt{3}\,4^{-1/5}>21/16\). [Section proof](paired_sections.md) · [Review 68](../reviews/68-local-minimum-plane-cap.md)

No ambient local minimum of the third weight lies within log Frobenius radius **173/1024** of an integral copy of the first A extension or **151/1024** of the reciprocal extension. The mean of six log-coordinate second derivatives is strictly negative on each entire ball. [Full variation and tail proof](extension_local.md) · [Review 66](../reviews/66-extension-local-hessian.md)

The product of its two squared systoles at any additional ambient third-weight minimum is **strictly below 199/100**. The eight convex-polytope comparisons cover all perfect charts at or above that product at arbitrary local-minimum height. [Proof](product_exclusion.md) · [Review 67](../reviews/67-arbitrary-height-product.md)

Any additional ambient local minimum of the third weight lies outside the two closed log Frobenius balls of radii **19/32 about D₅** and **5/8 about D₅***. Both its primal and reciprocal squared systoles belong to **(73/64, 1.4523)**. This uses the first and second radial variations at a possible minimum and covers degenerate critical points. [Derivation](local_radial_annuli.md) · [Density implication](local_density.md) · [Review 72](../reviews/72-eighth-degree-D-balls.md)

Every third-weight critical point outside the two D orbits has primal squared systole below **1.4628** and reciprocal squared systole below **1.4615**. Its log distance to every D₅ center exceeds **25/64** and to every D₅* center exceeds **13/32**. These are all-height exclusions for the full fourteen-dimensional tangent space. [Radial derivative proof](local_radial_annuli.md) · [Density bound](local_density.md) · [Review 64](../reviews/64-local-radial-ellipse-and-density.md)


At any global minimizer outside its proposed orbit, projecting the reciprocal lattice off any of its shortest lines gives a normalized quaternary metric at log Frobenius distance greater than **1/25** from each of seven explicit projected shapes. The result covers all four marked shears and the entire remaining scale interval. [Derivation](rank_one_projection.md) · [Review 53](../reviews/53-marked-quaternary-projections.md)

At any additional global minimizer the successive squared lengths in each lattice are bounded strictly by \(283/200,53/32,111/64,111/64,16/9\), respectively. The primal and reciprocal successive-minimal bases pair only in \(\{-1,0,1\}\). [Derivation and independent calculation](frame_lengths.md) · [Review 51](../reviews/51-successive-lengths.md)

An additional global minimizer has at most ten unoriented shortest lines on either side. At cutoff eleven the complete atlas reduces to sixteen residual projective sections. Their 223 root simplices pass the directed value and center tests. [Derivation](shortest_contacts.md) · [Review 49](../reviews/49-eleven-shortest-lines.md)

At an additional global minimizer of either function every successive-minimal frame in both lattices is an integral basis. A 612-piece fourteen-dimensional cover excludes the five-coordinate index-two case at arbitrary successive lengths. Neither orientation permits a shortest-root A₄ section. [Frame proof](unequal_frame.md) · [Section proof](a4_shortest_section.md) · [Review 46](../reviews/46-successive-minimal-frames.md) · [Review 47](../reviews/47-a4-shortest-section.md)

At a global minimizer at distance \(r\le1/2\) from the midpoint of its integral rank-one reflection, the energy increase to that midpoint is at most \(149r^4/24\) for Wilson and \(399r^4/24\) for the third weight. An explicit ten-dimensional fixed patch consequently excludes an additional global minimum in every normal direction through radius one half. [Derivation](reflection_transport.md) · [Review 45](../reviews/45-reflected-stationary-segment.md)

The 23 relative chart positions leave at most **1,192 simultaneous choices** for the two actual shortest directions up to the specified chart groups. Of 2,627 initial marked representatives, 1,435 have strictly negative rational product certificates. [Derivation and vector lists](marked_chart_comparison.md) · [Review 44](../reviews/44-marked-position-products.md)

Both squared systoles exceed **33/32** throughout either comparison sublevel, and **19/16** at every stationary point on it. The latter applies to restricted minima on whole symmetry loci. [Derivation](sublevel_lengths.md) · [Review 42](../reviews/42-stationary-lengths.md)

The normalized primal and inverse metrics at a competing global minimizer have explicit positive-definite convex enclosures. Their D and extension charts have 6,256 and 4,282 inner perfect vertices and 603,920 and 530,250 trace-plane vertices. [Vertex sets and matrix bounds](ryshkov.md) · [Review 43](../reviews/43-ryshkov.md)

Any additional global minimizer admits one of **23 explicit pairs of perfect cones** for its metric and inverse. There are thirteen root/root, six root/extension and four extension/extension positions. Testing the inverse identity and keeping a pair with simultaneous interior points reduces the 463 positions left by the initial hull comparison. [Remaining cones](reciprocal_cones.md) · [Initial enumeration](simultaneous_charts.md) · [Review 41](../reviews/41-reciprocal-cones.md)

Every stationary point at or below its proposed comparison value, other than the proposed orbit, has paired shape greater than **19/25** and log distance greater than **0.8510813677153** from every integral D or dual-D center. The result applies to restricted minima on any full finite-group fixed locus. [Proof and certificate](stationary_centers.md) · [Review 39](../reviews/39-stationary-centers.md)

Every additional global minimizer has paired shape greater than **17/25** about every integral copy of either D lattice. Its log Frobenius distance to each orbit exceeds **0.8069888189658**. This uses the choice of a nearest D center in both orientations. [Unrestricted center proof](d_center_comparison.md) · [Review 38](../reviews/38-all-integral-d-centers.md)

If successive-minimal vectors in either lattice give an index-two frame supported on four glue coordinates, a global minimizer must be the proposed D orbit. The pointwise comparison covers every shear of its scaled D₄ section, and a transverse log distance of 1/18 still excludes an additional global minimizer. [Section proof](four_section_tori.md) · [Review 34](../reviews/34-four-section-tori.md)

The five-coordinate index-two frame also excludes an additional global minimum of either objective if all five successive lengths on that side are equal. The proof uses the half-sign polytope and twelve stationary paired-matrix certificates. [Proof](equal_frame.md) · [Review 37](../reviews/37-equal-length-index-two.md)

At a global minimizer inequivalent to the proposed orbit, the lesser primal or dual plane area is **strictly below 327/250**. Both D orbits have area \(\sqrt3\,4^{-1/5}>327/250\). The proof compares the sections orthogonal to a shortest primal and a shortest dual vector in their common integral coordinates. [Proof](paired_sections.md) · [Same-author review](../reviews/32-paired-sections.md)

At a global minimizer, every eigenvalue of the Wilson Hessian is below 10 and every eigenvalue of the third-weight Hessian is below 30 for its own objective and the unit-Frobenius tangent. Two complete six-shear tori exclude a competing global minimizer throughout block-distance radii 9/200 and 17/640, respectively. [Exact domains and proof](shear_displacement.md) · [Author review](../reviews/30-shear-displacement.md)

Every ambient local minimum of Ê₃ is strictly stable. Each proper nonzero primitive sublattice has covolume greater than one. At a global minimizer of either objective, the **smaller of the minimum binary areas in the form and its inverse** is strictly between **151/128 and 4/3**. At an arbitrary ambient local minimum of the third weight it lies between **1 and 4/3**. [Upper area proof](projected_phase.md) · [Author review](../reviews/31-projected-phase.md) [Proof and closed-area comparisons](least_plane.md) · [Author review](../reviews/29-least-plane.md)

At every ambient local minimum of Ê₃, both shortest squared lengths exceed **73/64** and **Ê₃ < 73.5**. The marked rank-four identity and two reduced-basis counts exclude the interval from 9/8 through 73/64 in either orientation. [Systole proof](local_height_section.md) · [Review 63](../reviews/63-arbitrary-height-marked-section.md) The proof bounds the negative energy using the nonnegative Hessian of the positive series. [Derivation](local_energies.md) · [Author review](../reviews/28-upper-local-energy.md)

At any putative additional global minimizer, both the form and its inverse avoid the entire A₅ perfect cone and its integral translates. In the other two cone types, only twenty explicit pairs of shortest directions remain at a possible additional minimum. [A₅ proof](graph_minima.md) · [Direction list](shortest_flags.md) · [Review](../reviews/27-shortest-directions.md)

The unrestricted minima satisfy **68.3100654568 < min Ê₃ < 68.831070127** and **26.0442072587 < min E₍₁,₀₎ < 26.231529092**. At a global minimizer both squared systoles exceed **79/64** for Ê₃ and **159/128** for Wilson. The bound combines the full-space heat identities with Poisson summation in the rank-four lattice perpendicular to a marked shortest line. Two directed computations enclose all 96 required closed intervals. [Derivation](quotient_heat.md) · [Review 55](../reviews/55-quaternary-marked-heat.md)

> *Note added for this submission:* the bracket in the first sentence is an earlier, weaker bound, superseded by Theorems W and E in "Critical path" above. The systole floors 79/64 and 159/128 in the second sentence are used by the theorems (P2).

 The two proposed global values and the classification of ambient minima hold throughout the full-dimensional region where the larger primal or dual squared systole is at least **1.4884**. The proof uses perfect domains, physical charge-shell moments, and a certified Taylor expansion in all fourteen tangent directions. [Energy bound](perfect_comparison.md) · [High-systole proof](radial_tensor.md)

The same conclusions hold on the entire region \(q_H q_{H^{-1}}\ge2-2^{-19}\). A finite polytope calculation separates neighborhoods of the D lattices from those of the two A-extension saddles. [Proof](dual_peak.md) · [Referee pass](../reviews/15-dual-product.md)

At any global minimizer the smaller squared systole exceeds 37/32 for the third weight and 75/64 for Wilson. If either metric belongs to an A₅ perfect cone, the opposite squared systole is strictly below 21/16. [Systole proof](global_systoles.md) · [Single chart](perfect_single.md) · [Referee pass](../reviews/16-single-chart-and-global-systoles.md)

Any additional global minimizer must be outside both closed log balls of radius **9/16** about D₅ and D₅*, and have both squared systoles strictly below **1.47422**. This uses a tensor lower bound on 49 geodesic intervals. [Derivation](geodesic_annuli.md) · [Review](../reviews/17-annular-competitors.md)

The paired physical-matrix certificates improve the upper cutoff to **1.435642 for both squared systoles** at any additional global minimizer of either objective. The proof covers the determinant-one spectrum, the two chart orientations and the other perfect domains. [Proof](paired_matrix.md) · [Review](../reviews/18-paired-matrix.md)

The opposite-systole gate lowers this upper cutoff to **1.414125**, strictly below √2. Twelve additional D bands and four A-extension annuli give the full-space localization. [Proof](opposite_trace.md) · [Review](../reviews/19-opposite-trace.md)

At any additional global minimizer of either objective, the product of the two squared systoles is **strictly below 49/25**. The proof uses the two physical polytopes and 350,676 directed vertex inequalities. [Product exclusion](product_exclusion.md) · [Author review](../reviews/22-product-polytope.md)

The conjectured pointwise comparisons hold on every catalogue fixed locus of dimension at most seven. The six seven-dimensional fixed loci use 35 nonsplit chart trees and three integral splitting witnesses. [Seven-dimensional census](data/real_census_7.json) · [Review 36](../reviews/36-seven-dimensional-fixed-loci.md) All thirteen six-dimensional loci pass the sublevel comparison, with 74 reduced nonsplit chart representatives. [Six-dimensional proof](real_block_comparisons.md) · [Review 35](../reviews/35-six-dimensional-fixed-loci.md)

The corresponding five-dimensional census is as follows. For the eighteen five-dimensional loci there are nine integral splittings and nine real binary families. All 31 reduced representative trees passed the comparison. The critical-point classification with full Hessians covers the union through dimension three. [Five-dimensional proof](hermitian_charts.md) · [Review](../reviews/23-five-dimensional-comparisons.md)

At every one of the six binary/ternary shears, an explicit block-shape neighborhood has strict lower bounds 68.8505 for the third weight and 26.2360 for Wilson. The second neighborhood has Wilson value above 26.2478. Both bounds use positive Fourier coefficients in the complete torus and allow variation in all eight Levi parameters. [Bounds and centers](shear_fourier.md) · [Review](../reviews/24-six-shear-comparisons.md)

The local-minimum and pointwise comparisons also hold on two full-dimensional regions containing the root and dual D lattices. For each block shape in the stated scale interval, the six-dimensional shear torus has exactly 64 critical points and its unique minimum has six half shears. [Bounds, reciprocal transform and classification](cubic_tori.md) · [Review 25](../reviews/25-cubic-shear-critical.md)

## Split sums

Set n=5, d=n/2 and G=H⁻¹. Define
$$J_u(x)=\int_1^\infty e^{-xt}t^{u-1}\,dt=x^{-u}\Gamma(u,x).$$
In any sum below containing v/±, take every nonzero integral vector once up to sign, including multiples. Poisson summation of θ_M(t)=Σ_v exp(−πtM[v]) gives θ_M(t)=t⁻ᵈθ_{M⁻¹}(1/t). The Mellin integral of (θ−1)/2, split at one, gives
$$
F(M,s)=\xi(2s)E^1_n(M,s)=
\frac1{2s-n}-\frac1{2s}
+\sum_{v/\pm}\{J_s(\pi M[v])+J_{d-s}(\pi M^{-1}[v])\}. \tag{A}
$$

For the rank-two series let K_M(t,z) sum
$$\exp[-\pi t(M[m+xn]/y+yM[n])]$$
over all ordered m,n ∈ ℤ⁵, where z=x+iy is in the standard fundamental domain of PSL(2,ℤ). In this kernel alone the symbol n inside M[n] denotes the second column. Let I_M(t) be the integral with dx dy/y² of the rank-two portion. Unfold by the sublattice generated by the columns. Each unoriented sublattice L yields two orientation classes and the central element −1 counts twice when unfolding onto the upper half-plane. If its area is A, the integrated seed on the hyperbolic plane is
$$2\pi\int_0^\infty e^{-2\pi t A\cosh r}\sinh r\,dr=e^{-2\pi tA}/(tA).$$
Indeed the determinant-one binary form attached to a basis corresponds to a point of the hyperbolic plane and its pairing with the binary kernel has trace 2A cosh r at distance r. Equivalently one can complete the square in x and perform the Gaussian integral. Consequently
$$ I_M(t)=4\sum_L e^{-2\pi t A_L}/(tA_L). $$
Here L runs over **all** rank-two sublattices, including finite-index ones in their saturation. The number at index j in each saturation is σ₁(j), by triangular Hermite normal form in rank two. Mellin integration in t, initially for Re s sufficiently large (for example Re s>5 by the reduced-pair bound below), and the duplication formula give
$$ \frac12\int_0^\infty I_M(t)t^{2s}\frac{dt}{t}
=\xi(2s)\xi(2s-1)E^2_n(M,s). $$

To split this integral we need the boundary terms. Truncate the modular domain at y=Y. The rank-zero integral tends to π/3. Rank one unfolds from primitive bottom rows up to sign with seed θ_M(t/y)−1 (the nonzero integer vector includes both signs). On the truncated domain the unfolded strip integral is
$$\int_0^Y(\theta_M(t/y)-1)\,dy/y^2+o(1)
=t^{-1}\int_{t/Y}^\infty(\theta_M(u)-1)\,du+o(1).$$
The strip with its top removed also contains the images of the removed horoball under non-parabolic elements. Their interiors are disjoint in the translation strip, as they come from distinct tiles of the modular tessellation. They lie at y≤1/Y since Im(γz)≤1/y when the lower-left entry is nonzero. Their **total** missing integral is bounded by the strip integral from 0 to 1/Y, exponentially small for fixed t,M. Using θ_M(u)=u⁻ᵈθ_{M⁻¹}(1/u) below one gives the asymptotic
$$\frac{t^{-d}Y^{d-1}}{d-1}+\frac2t F(M,1)+o(1).$$
The identity on *all* ranks K_M(t,z)=t⁻ⁿK_{M⁻¹}(1/t,z) follows by Poisson on both columns and the integral change of binary basis interchanging a determinant-one binary form with its inverse. The divergent terms on the two sides coincide. Subtract ranks zero and one and pass to the limit to obtain
$$
I_M(t)=t^{-n}I_{M^{-1}}(1/t)+(\pi/3)(t^{-n}-1)
+2t^{1-n}F(M^{-1},1)-2t^{-1}F(M,1).
$$
The small-t identity now gives convergence of the radial Mellin integral for Re s>d. For real s there the lattice terms are nonnegative and Tonelli gives absolute convergence of the original series. For any compact vertical strip the split sums below are locally uniformly convergent, by polynomial counting and exponential decay. Thus continuation from that half-plane gives
$$
\begin{aligned}
\xi(2s)\xi(2s-1)E^2_n(M,s)
={}& \xi(2)\left(\frac1{2s-n}-\frac1{2s}\right)
+\frac{F(M^{-1},1)}{2s-n+1}-\frac{F(M,1)}{2s-1}\\
&+\sum_{L\subset M}\frac2{A_L}J_{2s-1}(2\pi A_L)
+\sum_{L\subset M^{-1}}\frac2{A_L}J_{n-2s-1}(2\pi A_L).
\end{aligned}\tag{B}
$$
The notation L⊂M specifies the metric for the all-sublattice sum. Both rational lower-rank terms matter numerically.

Put c=(γ−log(4π))/2, the Laurent constant of ξ at 1. From (A), ξ(5)Ê₁ equals −1/5−c plus the two vector sums at s=d. From (B), ξ(5)ξ(4)Ê₃ equals its two plane sums at s=d, M=G, plus
$$F(H,1)-\tfrac14 F(G,1)-\xi(2)(1/5+c)-\xi'(2).\tag{C}$$
In particular the kernel in the H plane sum is J₋₁ and that in the G plane sum is J₄. These formulas do not evaluate lower-rank Eisenstein series at a separate metric for every Fourier coefficient.

## Implementation and checks

The Gauss-based numerical evaluator enumerates integer vectors in a five-dimensional Cholesky ellipsoid. Each binary sublattice of area A has a Gauss-reduced basis u,v satisfying a=|u|²≤b=|v|² and 2|⟨u,v⟩|≤a. Hence a≤2A/√3 and b≤A²/a+a/4. In either column fix the first nonzero coordinate positive. A generic reduced pair then occurs once, a length or shear boundary has multiplicity two, and the hexagonal corner has multiplicity six. These follow by listing the shortest generators and then the nearest representatives of a generator of the cyclic quotient. The original numerical implementation divided by these multiplicities using a floating tolerance. The current implementation assigns integer content weights as described below. The exact enumeration used for certificates is specified separately.

The original numerical benchmark uses the matrix saved in data/benchmark.json, one thread for BLAS and eleven warm evaluations per cutoff. For area ≤5.5 and vector norm squared ≤13 the median was 0.0901 s for all three reported values together, compared to 0.00842 s at 3.5 and 8. At the larger cutoff the two published reference values are 68.83107013 and 26.23152909. The large-s check in large_s.py uses a separate Plücker chart enumeration. For every pivot at which the largest absolute coordinate m first occurs, take its sign positive. The six mixed coordinates determine the last three by the 2×2 minor relations divided by m. Enforce integrality, primitivity, the pivot rule, and the Euclidean radius. data/large_s.json gives both direct sums, positive-series tail bounds, and (A),(B) at s=25/2. At the generic H the two methods give 924.4493309162 and 22922.52719516, respectively for the vector and plane series. This test is in ordinary floating point. For a direct-sum metric with smallest eigenvalue c₀, the tail beyond a Euclidean radius R is at most (2s)/(2s−a)·(1+2R)ᵃ/(R√c₀)²ˢ in ambient dimension a. This follows by integrating the packing bound for the counting function against 2s r⁻²ˢ⁻¹.

### Gauss-reduction walls in the numerical path

The original floating evaluator assigned each nearly reduced Gauss basis weight \(1,1/2\) or \(1/6\) according to approximate wall tests. At a metric close to a hexagonal binary wall these tests can disagree between bases. A stationary-search gradient difference exposed this at opposite displacements \(4\times10^{-5}\) from output 393. On each side of the difference, nine primal and three reciprocal blades had excess weight \(1/3\). The original search used these floating weights. Its endpoint isometry checks and the exact Hessian certificates are separate from those trajectories.

The current numerical evaluator uses the reduced pairs only to propose blades. It canonicalizes the sign of every integral blade, retains each distinct blade once, and assigns it \(\sigma_1(d)\), where \(d\) is the gcd of the ten entries. Indeed the content-\(d\) blade determines a saturated plane and an index. Inside the plane Hermite normal forms with diagonal entries \(a,b>0,ab=d\) give \(\sum_{a\mid d}a\) sublattices. This counts all generators at an exact or near wall with the same integer rule. The true Gauss pair for an admitted plane meets the length, area and shear tests, subject to ordinary floating rounding in the numerical search. The directed evaluator establishes the rigorous value enclosure by a separate Plücker enumeration with outward bounds.

For the generic benchmark, the two D forms, and three points at and near output 393, a separate integer comparison against the directed Plücker implementation matches 662,257 distinct blade labels counted across the twelve oriented calculations, with identical divisor weights on every label. The corrected generic median was 0.1963 seconds at squared-vector cutoff 13 and area cutoff 5.5 under the active replay load. At \(s=25/2\) the independently enumerated positive partial sums again agree within their tail and floating errors. [Correction and tests](check_gauss_wall.py) · [Counts and timing](data/gauss_wall_check.json) · [Large-\(s\) comparison](data/large_s_content.json) · [Directed evaluator](validated_value.py)

## Full-space numerical bracket with proof

The independent moving-split coercivity estimate and degree-19 certificate in e3_global.md put the unrestricted Ê₃ minimum strictly between 68.04311611121 and 68.831070127. The four nonnegative residual sums in global_bound.md put the true Wilson minimum strictly between 25.94301353498 and 26.231529092. Every point with value at most the D₅ value has all Minkowski-reduced diagonals below 4. The proof uses 40 rational multipliers, vector and binary Poisson identities, and interval sign covers on four scalar half-lines.

> *Note added for this submission:* the bracket in this paragraph is an earlier, weaker bound. It is superseded by Theorems W and E in "Critical path" above and is not used by them.

## Cusp control

The full maximal-parabolic constant terms and the bounds for their nonconstant terms are derived in cusps.md. That file treats simultaneous Levi degeneration, proves properness for all three functions and excludes critical points beyond its explicit reduced-domain bound (H). The later four-face and 1,318-cell certificate in compact_stationary.md sharpens this to Minkowski diagonals below 64, with both squared systoles above 3/128 at every stationary point of all three functions.

A shifted-scale positive Fourier estimate and an independently replayed first-variation heat comparison give **both squared systoles greater than 7/8 at every stationary point of Ê₃ or Wilson**, at every Morse index and without an energy ceiling. The first stage alone gives 5/16 for all three functions. [Proof](diagonal_radial.md) · [Author review](../reviews/52-critical-systole-floor.md)

## Critical points checked

hessians.md derives the integer/Arb certificates and gives the full-space Hessian signatures at seven isolated lattices. For both functions D₅ and D₅* are strict ambient minima; each of the other five checked lattices has both Hessian signs. For Ê₃ the dual gives the smaller of the two D values; for the Wilson coefficient D₅ gives the smaller value.

In the first 128 deterministic unrestricted starts per function, Ê₃ reached the D₅ and D₅* basins respectively 67 and 61 times. The Wilson counts were 74 and 54. The classification in this first pass used the final value and the kissing shell; integral change-of-basis checks and further stratum work are reported separately. The largest fine-stage gradient norm in these 256 runs was 7.85×10⁻⁷ in the stated normal coordinates. The optimizer searched all fourteen tangent directions.

## Symmetry strata

The integral Bravais catalogue, all 22 one-dimensional fixed loci, and the full-dimensional search are treated in strata.md. Each line has a rigorous end cutoff and a finite interval proof; line_table.md gives the critical parameters and their ambient Morse indices. Across the 22 lines there are 36 incidences per objective, and only the two known D orbits have index zero. reducible.md gives a shear descent at every integral orthogonal direct sum, with exact common projectors exhibiting this obstruction on 101 entire Bravais cones.


The validated_value.py entry point takes a rational Gram matrix and normalizes its determinant with Arb. Its exact Plücker parametrization, certified norm filters and divisor weights are described in planes.md. On the generic benchmark its warm median was 0.373 s at vector/area cutoffs 13/5.5 over 11 repetitions, and 0.798 s at 15/6.5 over seven. The latter enclosures are Ê₁=15.36665918 ± 0.00000000575, Ê₃=101.8199452 ± 0.0000000852, Wilson=38.0467236 ± 0.0000000649. The previous independent auxiliary-metric Gauss evaluator produced overlapping enclosures at 13/6.


## Geometry of the two comparison sublevels

Every proper nonzero primitive sublattice at or below the conjectured global value has covolume greater than 513/512, for either objective. This includes ranks 1 through 4 in both metrics. The proof combines a conditioned three-multiple functional with three Gauss-basis vectors and a vector in the dual annihilator. Consequently an orthogonal direct sum always exceeds both proposed global values. [Stability proof](stability.md)

The two D centers have explicit radial isolation in the full tangent. The third-weight objective increases out to radius 5/128, and Wilson out to 6/128, along every unit-Frobenius trace-free geodesic direction. [Neighborhood proof](d_balls.md) · [Review](../reviews/06-stable-sublevel-and-balls.md)


## Intermediate sublevel and invariant-measure bounds

The four projected-length gaps of a reduced rank-five flag, its shortest-section inequalities, and the positive residual sums on its first primal and last dual binary sections improve the global brackets to
\[
 68.04504108686<\min_H \widehat E_3(H)<68.831070127,\qquad
 25.94382909259<\min_H \mathcal E_{(1,0)}(H)<26.231529092.
\]
The sublevels through D₅* and D₅, respectively, have invariant probability less than 0.00193224 and 0.00193212 on the entire quotient. The integration includes all ten shear coordinates. [Flag and measure proof](flag_measure.md) · [Author review](../reviews/09-measure-and-flag-bound.md)

> *Note added for this submission:* the two brackets above are earlier, weaker bounds, superseded by Theorems W and E in "Critical path" above and not used by them.

## Complete classification through dimension two

On the union of the seven isolated forms, all 22 fixed lines and all 39 fixed planes, each objective has exactly **35 critical orbits** under integral equivalence. Their ambient Morse indices have counts \(2,3,0,1,5,6,4,3,6,4,1\) at indices zero through ten. All nullities vanish. The only ambient local minima there are D₅ and D₅*. The least value on this union is attained uniquely at D₅* for the third weight and D₅ for Wilson. The 315,228 leaf tests cover the entire finite domains after 836 positive end checks. The ambient and restricted signatures are listed separately. [Plane proof](planes.md) · [Plane table](plane_table.md) · [Author referee pass](../reviews/07-planes-and-orbits.md)

For the global comparison, the proof extends to **all 41 three-dimensional fixed loci**. The 24 split loci are excluded by stability. The eight nonsplit rational scaling flats and the 46 reduced binary charts covering the other nine loci pass the finite tangent tests. The rational and split part of this argument covers 29 of 37 four-dimensional loci. The remaining eight now pass the real and Hermitian binary chart comparison, completing all 37. [Binary chart proof](hermitian_charts.md) · [Review 20](../reviews/20-four-dimensional-comparisons.md) The separate full critical-point classification in dimension three is given above. [Derivation](higher_comparisons.md) · [Author review](../reviews/08-higher-dimensional-comparisons.md)

## A compact domain for every ambient local minimum

The initial axial proof gave **69/64** for both squared systoles at every Ê₃ minimum. The height calculation above improves this to **9/8**. At every local minimum of the Wilson coefficient they both exceed **71/64**. All Minkowski-reduced diagonal entries are below **3** in either metric. The Fourier bound first puts both squared systoles above 3/32 at every stationary point of all three functions. The local-minimum bounds also use the axial gradient and three restricted Hessian traces. [Fourier estimate](frequency_bound.md) · [Local-minimum derivation](axis_derivation.md) · [Axial review](../reviews/10-axial-necessities.md) · [Fourier review](../reviews/11-frequency-lattice.md)

## Five successive lengths in both metrics

Retaining the ten binary sections forced by five independent successive-minimal vectors improves the unrestricted lower endpoints to **68.08897508655** and **25.96056876871**. There are 21,381,228 possible ordered length-bin tuples on each side before enforcing the joint systole constraint. [Derivation](successive.md) · [Referee pass](../reviews/12-successive-minima.md)

> *Note added for this submission:* the bracket in this paragraph is an earlier, weaker bound. It is superseded by Theorems W and E in "Critical path" above and is not used by them.

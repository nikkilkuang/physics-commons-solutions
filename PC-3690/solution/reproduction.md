# Reproduction commands

From /workspace, use Python 3.12 with numpy, scipy, sympy, mpmath, numba and python-flint. Benchmark timings use one BLAS thread. The two original papers and search records are cached in sources/. [Posing paper](https://arxiv.org/abs/2504.17840) · [Vector-series predecessor](https://arxiv.org/abs/2308.02847)

```sh
export OPENBLAS_NUM_THREADS=1
python solution/ewald.py
python solution/large_s.py
python solution/benchmark.py
python solution/interval_value.py --vector 13 --area 6 --out /workspace/reproduced-generic.json
python solution/check_cusps.py
python solution/check_bounds.py
python solution/certify.py --out /workspace/reproduced-certificates.json
python solution/optimize.py --count 1024 --jobs 8 --out /workspace/reproduced-starts.jsonl
```

The CARAT tables used here are archived under sources/carat. [CARAT](https://github.com/lbfm-rwth/carat)

```sh
python solution/catalogue.py
python solution/kernel_table.py
python solution/lines.py
python solution/isolate_lines.py --jobs 6
python solution/line_roots.py
python solution/ambient.py --jobs 6
python solution/line_table.py
python solution/replay_lines.py
python solution/reduce_search.py solution/data/search_000.jsonl solution/data/search_128.jsonl --out /workspace/reproduced-matches.jsonl
python solution/strata_search.py --out /workspace/reproduced-strata.jsonl
```

The global inequality can be verified directly from its 40 rational coefficients.

```sh
python solution/verify_spectral.py solution/data/lower_Wilson_19.json --out /workspace/reproduced-global-bound.json
python solution/check_functional.py
```


```sh
python solution/check_e3_bound.py
python solution/check_moving.py
python solution/validated_value.py --vector 15 --area 6.5 --runs 7 --out /workspace/reproduced-fast-interval.json
```

The fast floating evaluator took 0.0901 s per generic evaluation at area 5.5. The direct Plücker interval evaluator took 0.373 s per warm generic evaluation at area 5.5 and 0.798 s at area 6.5. At the latter cutoff its Ê₃ enclosure is 101.8199452 ± 0.0000000852.


```sh
python solution/stable_sublevel.py
python solution/check_stability.py
python solution/d_balls.py
python solution/check_d_balls.py
python solution/check_shape_witnesses.py
python solution/compact_stationary.py --replay
```


```sh
python solution/flag_residuals.py
python solution/flag_measure.py --grid 512 --jobs 7
python solution/check_flag_measure.py
```


```sh
python solution/replay_planes.py
python solution/check_plane_ends.py
python solution/verify_plane_exclusions.py $(seq 0 38) --jobs 6
python solution/stratum_orbits.py --replay
```


```sh
python solution/check_higher_comparisons.py --samples 1
```


```sh
python solution/cover_frequency.py --target .09375 --prefix 6 --check --jobs 4
python solution/check_frequency.py
python solution/certify_local_domain.py --jobs 5
python solution/check_local_cover.py
python solution/local_diagonals.py
```

```sh
python solution/successive_bound.py E3 --grid 64 --angle 128
python solution/successive_bound.py Wilson --grid 64 --angle 128
python solution/check_successive.py
```

```sh
python solution/perfect_shells.py
python solution/perfect_envelope.py E3 --step 1
python solution/perfect_envelope.py Wilson --step 1
python solution/check_perfect.py
python solution/radial_mass.py
for degree in 4 5 6 7 8; do python solution/radial_polynomials.py "$degree"; done
python solution/radial_radius.py 8
python solution/check_radial.py 8
python solution/high_systole.py 8
```

```sh
python solution/saddle_balls.py
python solution/saddle_cubic.py
python solution/dual_peak.py 19
python solution/check_dual_peak.py
```

```sh
python solution/check_extremal_systoles.py --jobs 2
python solution/check_perfect_single.py
python solution/check_perfect_single.py --vectors-only
```

The annular proposal uses Clarabel 0.11.1. The outward replay reads the saved integer Gram factors.

```sh
python solution/matrix_shells.py D5 --checks
python solution/check_annular_scalars.py
python solution/check_annular.py --jobs 4
python solution/annular_consequence.py
```

The paired-matrix census reads all twenty certificates, checks both A-extension covers, and independently evaluates the shell polynomials. The conic proposal stage uses Clarabel 0.11.1.

```sh
python solution/check_matrix_physical.py
python solution/check_matrix_scalar.py
```

The opposite-systole census reassembles all twelve new rational bounds.

```sh
python solution/check_opposite_trace.py
```

The primary replay commands for the four-dimensional census and the latest unrestricted bounds are

```sh
python solution/check_four.py --dim 4 --jobs 2 --samples 2
python solution/check_four.py --dim 5 --jobs 2 --samples 2
python solution/check_chart_edges.py --dim 5 --jobs 2
python solution/check_polar_kernels.py
python solution/check_polar_survey.py E3 --goal 68.285 --jobs 2
python solution/check_polar_survey.py Wilson --goal 26.035 --jobs 2
```

```sh
python solution/check_product_cover.py solution/data/product_exact196 --jobs 2
```

```sh
python solution/check_fourier_modes.py
python solution/check_shear.py solution/data/shear_final29.json
python solution/check_shear.py solution/data/shear_final29_E3fine.json --mesh 128
python solution/check_shear.py solution/data/shear_final54.json
```

```sh
python solution/parabolic32.py --out /workspace/reproduced-reciprocal-modes.json
python solution/cubic_certificate.py --radius 1/512
python solution/cubic_certificate.py --dual --radius 1/512
python solution/cubic_bands.py --out /workspace/reproduced-root-bands.json
python solution/cubic_bands.py --dual --out /workspace/reproduced-dual-bands.json
python solution/cubic_audit.py --range --out /workspace/reproduced-root-audit.json
python solution/cubic_audit.py --range --dual --out /workspace/reproduced-dual-audit.json
python solution/check_cubic_records.py
```

```sh
python solution/graph_singletons.py --jobs 2 --target /workspace/reproduced-six
python solution/check_graph_minima.py --jobs 3 --source /workspace/reproduced-six --target /workspace/reproduced-six-review
```

```sh
python solution/cone_flags.py --replay
python solution/check_cone_flags.py
```

The upper-energy certificates can be replayed and assembled with the following commands.

```sh
export OPENBLAS_NUM_THREADS=1
for limit in 68.28 73 73.5
do
  python solution/cover_local_ceiling.py --goal "$limit" --audit --force --job 3
done
python solution/check_local_ceiling.py
```


The complete shortest-plane census can be joined with the first command. The remaining commands regenerate the independent numerical checks from the forty witnesses.

```sh
python solution/check_least_plane.py
python solution/check_plane_angles.py solution/data/plane_bern_??a.json solution/data/minimum_area_{local,e3,wilson}/*_128.json --out /workspace/planes-angle-replay --jobs 3
python solution/check_plane_shapes.py solution/data/plane_bern_??a.json --records solution/data/plane_shape_global_v2 --out /workspace/planes-broad-replay --jobs 3
python solution/check_plane_shapes.py solution/data/minimum_area_local/*_128.json --records solution/data/plane_shape_local_v2 --out /workspace/planes-local-replay --jobs 3
python solution/check_plane_shapes.py solution/data/minimum_area_{e3,wilson}/*_128.json --records solution/data/plane_shape_extended --out /workspace/planes-extended-replay --jobs 3
```


## Directional curvature and the two shear tori

```sh
python solution/check_shear_displacement.py
for spec in min_hess_W_tight min_hess_E_tight shape_hess_W_low shape_hess_E_low; do
  python solution/check_hessian_displacement.py "solution/data/$spec.json"
  python solution/audit_hessian_displacement.py "solution/data/$spec.json" --out "/workspace/reproduced-$spec.json"
done
python solution/shear_section_certificate.py solution/data/shear_bernstein_29_full.json --out /workspace/reproduced-29.json
python solution/check_section_fibre.py /workspace/reproduced-29.json --out /workspace/reproduced-29-grid.json
python solution/shear_section_certificate.py solution/data/shear_bernstein_37_full.json --out /workspace/reproduced-37.json
python solution/check_section_fibre.py /workspace/reproduced-37.json --out /workspace/reproduced-37-grid.json
python solution/check_projected_phase.py --symbolic
```

## A competing minimizer's two sections

From the workspace root, compile the fixed-point checker with a C++17 compiler supporting signed 128-bit integers. The published local records contain all bin endpoints. The join checks the full integer replays, an independent Arb ternary tree and the symbolic metric identities.

```sh
mkdir -p /workspace/.build
c++ -O3 -UNDEBUG -std=c++17 solution/check_four_sections.cpp -o /workspace/.build/four_sections
OPENBLAS_NUM_THREADS=1 python solution/check_paired_sections.py --binary /workspace/.build/four_sections --symbolic
```

For the alternate four binary-plane trees, run `python solution/paired_four_sections.py --amin A --radius R` with the four decimal pairs in the proof table. The upper area defaults to 1.22475. In the research container the compiler was Zig's bundled Clang from the PyPI package ziglang 0.14.1.

## Three-dimensional ambient minima and the constrained search

The census checker joins all 879 binary patches, the 256 rational-flat subtrees and the 54-leaf repair. The directional checker can reuse its per-witness files. Removing the cache in a separate workspace copy regenerates the nineteen independent directed boxes. The last two commands regenerate the raw interval trees into a separate directory and repeat the independent incomplete-gamma sample audit.

```sh
export OPENBLAS_NUM_THREADS=1
python solution/check_three_minima.py
python solution/check_three_directions.py --jobs 2
python solution/rebuild_three_minima.py --out /workspace/three-reproduction --jobs 6
python solution/check_three_samples.py --jobs 2
```

For the constrained Wilson batch and the smaller trust radius for the original iteration-limit case, run the following commands. Individual starting matrices, each trust step and all endpoint matrices are saved with their seed.

```sh
python solution/distance_search.py --count 256 --jobs 3 --out distance_wilson
python solution/distance_search.py --start 218 --count 1 --trust .20 --out distance_wilson_retry
python solution/check_distance_search.py
```

## Four-shear D₄-section comparison

The two production commands use distinct data directories. The two checkers reconstruct the strict comparisons with direct incomplete gamma functions and exact vertex arithmetic. The census checks the traversal and endpoint inequalities.

```sh
python solution/four_section_torus.py --depth 4 --save --jobs 2
python solution/four_section_torus.py --depth 4 --tube --save --jobs 2
python solution/check_four_torus.py --jobs 2
python solution/check_four_torus.py --tube --jobs 2
python solution/four_section_census.py
```

## Six-dimensional fixed loci

The grouped integer packets and power coefficients give all strict production comparisons; the separate checker also evaluates 219 selected boxes with Arb.

```sh
python solution/real_block_charts.py --dim 6
python solution/real_block_cover.py --dim 6 --fast --save --jobs 4
python solution/check_real_blocks.py --dim 6 --jobs 3
python solution/real_block_census.py --dim 6
```

For the seven-dimensional comparison run the following with one BLAS thread.

```sh
python solution/real_block_charts.py --dim 7
python solution/real_block_cover.py --dim 7 --fast --lean --save --jobs 3
python solution/check_real_blocks.py --dim 7 --jobs 2
python solution/real_block_census.py --dim 7
```

Check the equal-length frame exclusion and its twelve individual witnesses.

```sh
python solution/check_equal_frame.py
python solution/matrix_verify.py solution/data/equal_matrix/*1.393*129_7*_dual.json solution/data/equal_matrix/*0.76_0.905*1.393*63_7*_dual.json --cap 2000000 --jobs 3
```

For the unrestricted 17/25 exclusion around every D center, run the following from the workspace. The audit joins the supplied records. To regenerate a numerical verification from the witnesses in a separate copy, start with an empty certified subdirectory there.

```sh
python solution/check_d_cone_radius.py
python solution/matrix_verify.py solution/data/center_matrix/nearest_*_0.47_0.54_*_dual.json solution/data/center_matrix/nearest_*_0.54_0.6_*_dual.json solution/data/center_matrix/nearest_*_0.6_0.68_*_dual.json --jobs 3 --cap 2400000
python solution/check_center_matrix.py
```


For the stationary-point exclusion through paired shape 19/25, run the final census below. To regenerate the continuum certificates, use a separate copy with an empty center_matrix/certified directory and the supplied just_d witnesses. The census checks every record, including both orientations.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python solution/matrix_verify.py solution/data/center_matrix/just_d_*_tight_conditioned_mesh_area1.00195_dual.json --jobs 4 --cap 2400000
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python solution/check_conditional_centers.py --bands 8
```

## Simultaneous perfect coordinates

For each pair in the table, run the following commands from the workspace, substituting its two class names. The names are D5 and A5plus2. The first line generates the integral keys. The two audit commands independently recover the keys and verify each hull exclusion.

```sh
python solution/simultaneous_charts.py D5 A5plus2
python solution/check_simultaneous_charts.py D5 A5plus2
python solution/chart_intersection.py D5 A5plus2 --jobs 2
python solution/check_chart_intersections.py D5 A5plus2
```

For the 23-position cover, repeat these three commands with each of the three class pairs. The included witnesses allow the two checks to run directly.

```sh
python solution/joint_chart_relax.py D5 A5plus2 --iterations 50 --jobs 2
python solution/check_joint_charts.py D5 A5plus2
python solution/interior_charts.py D5 A5plus2 --replay
```

### Shortest lengths and positive-definite hulls

From the workspace root, with one BLAS thread, run the following.

```sh
python solution/stationary_systoles.py verify --level 76
python solution/stationary_systoles.py report --level 76
python solution/stationary_systoles.py verify --derivatives 0 --level 66
python solution/stationary_systoles.py report --derivatives 0 --level 66
for n in D5 A5 A5plus2; do python solution/ryshkov_vertices.py neighbors "$n"; done
for n in D5 A5plus2; do python solution/ryshkov_vertices.py packet "$n" && python solution/check_ryshkov.py "$n"; done
```
The two heat generation commands replace `verify` by `generate`. To repeat the independent heat computation into a fresh record, move the corresponding saved check directory before invoking `verify`.

```sh
for pair in "D5 D5" "D5 A5plus2" "A5plus2 A5plus2"; do python solution/check_marked_products.py $pair; done
```

## Reflection midpoint comparison

```sh
for tag in Wilson E3 thick_Wilson thick_E3
do
    python solution/check_reflection_quartic.py "$tag"
    python solution/audit_reflection_quartic.py "$tag"
done
python solution/check_reflection_transport.py
python solution/audit_reflection_patch.py
```

## Successive-minimal frames and the rank-four A₄ section

The 612 binary trees and both arithmetic traversal records are under data/frame_projective. To rebuild the independent replays move its replay directory aside or use a clean copy without that directory. The census also reads all the compressed trees. For the two rank-four masks, the A₄ check reads the exact ten-line atlas.

```sh
python solution/check_frame_domain.py
python solution/frame_certificate.py --jobs 5
python solution/audit_frame_certificate.py --jobs 4
python solution/frame_census.py
python solution/check_contact_atlas.py --low 10
python solution/check_a4_section.py
```

For the shortest-line comparison, reproduce the vertex and face lists before the projective trees. The optional integer-tensor replay uses its own direct radial tangents and exact integer square-root divisions.

```sh
python solution/equal_basis_domain.py
python solution/minimal_faces.py --minimum 5
python solution/contact_sections.py --minimum 7
python solution/check_contact_atlas.py --low 12
python solution/check_contact_table.py
python solution/contact_cover.py --low 12 --jobs 2
python solution/audit_contact_cover.py --ids 4 6 7 8 10 --jobs 2
python solution/contact_census.py --low 12
```

The next inclusive cutoff is checked by the following commands. The tree and audit drivers skip existing completed files. To regenerate a record in a reproduction copy, move the corresponding JSON out of the covers and checked directories first.

```sh
python solution/check_contact_atlas.py --low 11
python solution/audit_contact_cover.py --integer-support --ids 21
python solution/contact_census.py --low 11
```

## Five successive lengths

```sh
python solution/frame_length_bounds.py --detailed
python solution/audit_frame_lengths.py
```

## Remaining symmetry loci in physical pivots

The census checks the rational fixed spaces, finite-index chart maps and all parent-to-child ranges. The last command recompiles four executables and compares every regenerated report, sample and binary frontier. It uses the supplied Zig C++ compiler under .build/compiler.

```sh
python solution/check_pivot_inputs.py --table
python solution/check_pivot_census.py 8 --require
python solution/replay_pivot_coverage.py 8 --build --jobs 5
```

To recheck the 68 input folders, pass the union of the closed records’ `inputs` arrays in data/pivot_charts/census_8_0.json to `solution/check_pivot_inputs.py --jobs 4`. The rational vertex samples and their driver are in data/pivot_charts and audit_pivot_traces.py.

For the stationary-point squared-systole floor, the first two commands replay all 510 successor trees. The last two re-enclose the stationary identities and join both objectives and orientations on the closed interval through 7/8.

```sh
python solution/audit_diagonal_cusp.py solution/data/diagonal_cusp_03125 --jobs 4
python solution/audit_diagonal_cusp.py solution/data/diagonal_cusp_03125 --alternate --jobs 4
python solution/critical_systoles.py check --jobs 4
python solution/check_critical_floor.py --jobs 4
```

## Marked reciprocal-line projections

From the workspace root these commands reconstruct the seven exact shapes, both continuous four-shear comparisons and the geodesic transport bounds.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/rank_one_shapes.py
python solution/rank_one_torus.py prepare
python solution/rank_one_torus.py run 0 --grid 16 --K 4 --maxdepth 5 --excess .06 .016
python solution/rank_one_torus.py run 3 4 5 6 --grid 32 --K 4 --maxdepth 8 --excess .06 .016
python solution/rank_one_d_fibres.py 1 --grid 32 --K 4 --depth 6
python solution/rank_one_d_fibres.py 2 --grid 16 --K 5 --depth 4
python solution/check_rank_one_torus.py --samples solution/data/rank_one_torus/cover_{3,4,5,6}_0_1_32_4_8_0.06_0.016.json solution/data/rank_one_torus/cover_0_0_1_16_4_5_0.06_0.016.json
python solution/check_rank_one_d_fibres.py solution/data/rank_one_torus/d_cover_1_32_4_6.json solution/data/rank_one_torus/d_cover_2_16_5_4.json
python solution/rank_one_summary.py
~~~

The complete three-dimensional critical census has 67 representative charts. Run the chart audit before replaying the two covers. The `replay/`, `membership/` and `indices_audit/` subdirectories of `solution/data/critical_three/` contain the saved checks. To rerun all arithmetic from the supplied patch proofs, use a fresh copy of that directory without its `replay/` records, pass that copy via `--out` to `critical_three_verify.py`, and use `--force` for independent membership and inertia. The orbit, index and table commands below use the supplied default directory.

```sh
python solution/check_critical_three_charts.py
python solution/critical_three_verify.py flat --require --jobs 4
python solution/critical_three_verify.py binary --require --jobs 4
python solution/critical_three_membership.py --jobs 4 --force
python solution/critical_three_orbits.py --objective E3 --restricted --require
python solution/critical_three_orbits.py --objective Wilson --restricted --require
python solution/critical_three_audit.py --objective E3 --require --force --jobs 4
python solution/critical_three_audit.py --objective Wilson --require --force --jobs 4
python solution/critical_three_table.py
python solution/check_three_descents.py
```

## Marked-line unrestricted comparison

The required join below rereads the witness domains and coefficient vectors on both sides of each paired record, checks fourteen Gaussian transforms and the symbolic derivatives, and covers the closed smaller-systole interval. The identity check uses an unrelated unimodular marked basis as one of its three cases.

~~~sh
python solution/check_quotient_identity.py
python solution/check_quotient_heat_cover.py --require
~~~

To regenerate the production proofs use the four objective-orientation sweeps, their repairs, the direct floor fits and the special packing witness. Supplied verified bins and matched directed replays are reused. Regenerate into a copy with the corresponding proof directories removed to force every computation. The selected records and both finite-cell counts are listed in the census.

~~~sh
python solution/quotient_heat_cover.py --jobs 4
python solution/audit_quotient_heat.py --jobs 4
python solution/quotient_heat_repair.py --jobs 4
python solution/quotient_heat_floor.py 156 157 158 159 160 161 --jobs 4
python solution/quotient_heat_floor.py 176 --objectives E3 --orient 1 --goal 68.31
python solution/check_quotient_heat_cover.py --require
~~~

## Full-space comparison ledgers

Run from `/workspace`. The recorded parent paths are rooted there. The numerical build uses the supplied Zig 0.14.1 compiler in `.build/compiler/ziglang` with binary64, assertions enabled and multiply/add contraction disabled. The five marked-source archives and the reflection translation units supply the arithmetic. The census and input-ledger commands check the actual documents installed in the workspace. The replay commands reuse stored confirmations only after testing their necessary file identities. To force every arithmetic run, work in a separate copy at the recorded path with the corresponding individual replay records omitted. The `--require` joins demand a completed production tree.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/check_pivot_census.py 10 --radius 300 --require
python solution/check_reflection_graph.py
python solution/audit_reflection_ledger.py --jobs 2
python solution/pivot_replay_checkpoints.py --pinned --long-first --jobs 8
python solution/check_global_conclusion.py reflection
python solution/check_marked_forest.py --require
python solution/replay_marked_forest.py --require --jobs 8
python solution/check_global_conclusion.py Wilson
python solution/check_marked_forest.py --third --require
python solution/replay_marked_forest.py --third --require --jobs 8
python solution/check_global_conclusion.py E3
~~~

The following two short checks reconstruct all fifteen reflection parity lattices and compare the assumptions used by the marked trees with the earlier interval results. They run independently of the large forest traversals.

~~~sh
python solution/check_reflection_parities.py
python solution/check_minimizer_hypotheses.py
~~~

The fixed-locus replay uses the manifest in `solution/data/pivot_charts/ten_replay_build.json`. The command `python solution/pivot_replay_build.py` alone does not compile the programs. To rebuild in a reproduction copy, use `--pinned --build` on the reflection replay and compare the regenerated manifest. The marked replay reconstructs its translation units directly from the five archives. The files named `final.json` and the corresponding final joins distinguish completed comparisons from in-progress partial trees. [Proof and comparison dependencies](absolute_comparison.md)

To replay the all-height local exclusion at squared-systole product 199/100, use the eight saved trees.

~~~sh
python solution/check_local_product.py solution/data/extension_local/product199 --jobs 2
~~~

## Local exclusions in the four-coordinate glue case

~~~sh
python solution/d4_local_fourier.py --radius 7
python solution/d4_local_certificate.py --inner 6
python solution/check_d4_local.py --direct 36 --steps 12 --grid 24
python solution/check_d4_local.py --gradients
~~~

The local area join takes all witness names from the saved bin records. These commands read them in interval order.

~~~sh
python solution/join_local_plane_traces.py 136
python solution/check_plane_trace_variations.py
~~~

To repeat the underlying numeric inequalities, pass the source files listed in the join to `solution/check_local_plane_traces.py` in a fresh reproduction copy, with the corresponding `verified` and shape/sign output files omitted. The generator writes the radial tail and both shape traversals.

For the 128 full-space parameter paths, read the counts and the independent distance bounds with the last command. Each path file contains the initial metric, the six terminal metrics, the fine endpoint and its integral orbit witness.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/parameter_continuation.py --benchmark
python solution/parameter_continuation.py --count 128 --jobs 2
python solution/check_parameter_continuation.py --count 128
~~~

## Eighth-degree angular comparison at both D centers

The endpoint checker reads the integer factors for all fourteen endpoint and orientation pairs. The last two commands reconstruct the three integral bounds on every radius interval.

~~~sh
python solution/check_eighth_angular.py
python solution/check_local_operator.py 4 5 6 7 8 9 10
python solution/check_blade_contour.py
python solution/join_eighth_annuli.py
python solution/check_eighth_radial_join.py
~~~

## Short bases and both least planes at arbitrary local height

~~~sh
python solution/local_frame_lengths.py --save
python solution/audit_frame_lengths.py --local
python solution/local_plane_pairings.py
python solution/check_local_plane_pairings.py
~~~

### Full-space Haar search and volume of the region for a further third-weight minimum

```sh
OPENBLAS_NUM_THREADS=1 python solution/haar_local_search.py --benchmark
OPENBLAS_NUM_THREADS=1 python solution/haar_local_search.py --seed 1 --count 1024 --jobs 4
OPENBLAS_NUM_THREADS=1 python solution/check_haar_local.py starts
OPENBLAS_NUM_THREADS=1 python solution/check_haar_local.py ends
OPENBLAS_NUM_THREADS=1 python solution/local_flag_volume.py --grid 512 --arc-grid 128
OPENBLAS_NUM_THREADS=1 python solution/check_local_flag_volume.py --grid 512 --coarse 128
```

The search resumes accepted starts and endpoints already present in `solution/data/haar_local/seed_1`. In a separate reproduction copy, omit this directory to regenerate the starts from the seed and repeat every descent.

### Shortest A₄ sections at arbitrary height

These commands reconstruct both shear-derivative covers. To repeat the initial mass calculation in a separate copy, remove its saved `shells_5.json` before running the first command.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/a4_local_fourier.py --radius 5
python solution/check_a4_local_fourier.py
python solution/check_a4_local_fourier.py --gradients
python solution/a4_local_cover.py --bins $(seq 352 371) --save
python solution/check_a4_local_chamber.py 2 $(seq 276 290)
python solution/check_a4_local_chamber.py 3 $(seq 276 290)
python solution/audit_a4_local.py
~~~

## Reference levels and the marked comparison inputs

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/check_global_anchors.py
python solution/check_anchor_shells.py
python solution/check_global_inputs.py
python solution/check_comparison_builds.py
~~~

## Eight rational four-dimensional flats and repeated-block local minima

The flat replay reconstructs the enclosing charge packet for each patch and traverses the stored tree. In a fresh copy omit the files under the per-family replay directories to repeat every arithmetic decision. The weakest-leaf checker builds new packets at larger cutoffs. The repeated-block checks use the two polynomial bases and the independent physical rectangles.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/audit_four_flat_minima.py domains
python solution/four_flat_replay.py --jobs 4
python solution/audit_four_flat_minima.py weakest
python solution/check_four_flat_conclusion.py
python solution/check_hermitian_local.py join 3
python solution/check_hermitian_mirrors.py 3
python solution/check_hermitian_curvature.py 3
python solution/audit_hermitian_join.py 3
~~~

## Direct values on the deepest resumed boxes

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/check_deep_marked_values.py Wilson E3
python solution/audit_deep_marked_values.py Wilson E3
python solution/check_deep_hull_floors.py Wilson E3
~~~

## Arbitrary-height minimum checks on shortest-line faces

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/contact_local_domain.py 13
python solution/contact_local_cover.py 0 1 2 3 4 5 6 7 --n 10
python solution/contact_a5_curvature.py gauss
python solution/contact_a5_curvature.py plucker
python solution/check_contact_saddles.py 3 0
python solution/check_contact_local_atlas.py 14
python solution/check_contact_edge.py
~~~

The two traversals in catalogue family `2-2;1,1;1/1/4` are joined by the following commands.

~~~sh
python solution/check_hermitian_local.py join 6
python solution/check_hermitian_mirrors.py 6
python solution/audit_hermitian_join.py 6
~~~

The final edge join also checks the determinant and charge-derivative polynomials over the rationals.

~~~sh
python solution/check_contact_edge_join.py
python solution/check_contact_local_samples.py 0 1 2 3
~~~

## Final comparisons and numerical wall check

The final backward reconstruction checks the histogram of terminal descendants, the physical orientations, the root intervals and the scalar prerequisites. It requires the corresponding completed global join.

~~~sh
python solution/check_final_minimum.py Wilson
python solution/check_final_minimum.py E3
python solution/check_gauss_wall.py
python solution/large_s.py
~~~

The 128-start Newton experiment and the two additional local comparisons can be replayed as follows. The closed-region check re-evaluates the numerical spectrum and uses physical gradient differences on the saved dyadic directions. To regenerate the historical numerical trajectories, see the note below.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/stationary_basin_search.py --benchmark
python solution/stationary_basin_search.py --count 128 --jobs 4
python solution/check_stationary_neighborhood.py --jobs 4 --force
python solution/check_stationary_basins.py --regions
python solution/check_contact_local_atlas.py 13
python solution/check_contact_local_samples.py 0 1 2 3 4 5
python solution/check_contact_local_samples.py --tight 6 7
python solution/check_hermitian_local.py join 5
python solution/check_hermitian_mirrors.py 5
python solution/check_hermitian_curvature.py 5
python solution/audit_hermitian_join.py 5
~~~

The saved numerical search trajectories used the original Gauss-basis wall weights. To reproduce those runs from their seeds in a separate copy, place the following one-line assignment at the end of that copy of `ewald.py`. Restore the default content weights before running physical checks on the saved outputs.

~~~python
charges = basis_weight_charges
~~~

## Oriented local lengths and the ten-shear measure

Use the following commands on the saved 92-coefficient reciprocal witness and on both integral orientations. The two modes evaluate different binary-radius bounds and use separate grouped and individual cell sums.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/check_oriented_local_systoles.py reciprocal
for mode in circumcenter sides
do
  python solution/local_long_shears.py "$mode" --grid 1024 --arc-grid 256 --long-grid 64
  python solution/local_long_shears.py "$mode" --grid 1024 --arc-grid 256 --long-grid 64 --inverse
done
python solution/check_local_long_shears.py --totals
~~~

The additional mixed-direction descents use the default integer content weights. The following commands reproduce their benchmark, trajectories and endpoint checks.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/unstable_descents.py --benchmark
python solution/unstable_descents.py --jobs 3
python solution/unstable_descents.py --join
~~~

To repeat the last four-dimensional comparisons, use the same exact chart manifests and run the two polynomial traversals followed by the derivative checks. These commands reuse saved patch outputs. To regenerate them from scratch, move the corresponding per-chart `models`, `bernstein`, and `exceptional` outputs aside in a separate workspace copy before the run.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/screen_hermitian_patches.py 4 --nodes 7 --finish --jobs 8
python solution/check_hermitian_local.py join 4
python solution/check_family_leaves.py 4 --jobs 4
python solution/check_family_leaves.py 4 --join
python solution/check_family_ambient.py 4
python solution/audit_hermitian_join.py 4 --streamed
~~~

The possible integral stabilizers of an additional local minimum follow from two exact enumerations of the pointwise groups of the residual catalogue form spaces.

~~~sh
python solution/local_minimum_stabilizers.py
~~~

For the final family, each frozen patch identifies its complete input rectangle, basis, charge cutoffs and interpolation orders. The following commands recompute one such traversal in a separate directory, verify the selected 5,324 root proofs and check their exceptional leaves. A fresh build can use the seven-node screen on family 7 and `refine_family_roots.py` with the chart index and prefix of an unresolved root. The two bases can choose their refinements independently. Runtime fields vary between machines.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/reproduce_family_patch.py solution/data/hermitian_local/selected_7/models/chart_07_05/111000100000.json.gz /workspace/reproduced-family-patch
python solution/select_family_seven.py --jobs 4 --follow
python solution/check_final_family.py
~~~

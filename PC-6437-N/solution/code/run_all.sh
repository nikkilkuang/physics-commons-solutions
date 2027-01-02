#!/bin/bash
# runs all checks in parallel; outputs in out/
cd "$(dirname "$0")" && mkdir -p out
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2   # the scripts run at the same time
for f in check_nt_exponents check_theoremQ check_static_identities check_theoremN_identities check_theoremN_example_caps check_slab check_liouville review_slab_formulas review_kasner_slab review_liouville_exponents review_gap_remainder review_linearised_contact check_lapse_representation check_partF_section6 review_static_signs_schwarzschild review_small_radii_sums review_conformal_ricci review_gauss_image_kasner review_gauss_image_schwarzschild review_core_constants review_fourpi_exact review_random_densities review_partF6_identity61 review_partF6_identity69 review_partF6_identity41 review_partF6_gauge review_partF6_bookkeeping review_partG_orientation check_partH_identities check_ends_T review_partH_weyl check_cone_half_space check_partI_identities check_partI_stokes review_partI_bulk_jets review_partI_sigma review_partI_global review_partI_ricci_weak review_partI_orientation; do
  ( s=$(date +%s); timeout 300 python3 $f.py > out/$f.txt 2>&1; echo "$f: exit $?, $(( $(date +%s)-s )) s" ) &
done
wait

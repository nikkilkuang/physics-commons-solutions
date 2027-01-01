#!/bin/bash
# Reproduces every number of Section 8 (and Figure 1) of solution.md.  29 independent runs in three parallel lanes (no script reads the output of another one); 6 minutes on 14 cores.
# Needs Python >= 3.10 with numpy, scipy, sympy, mpmath, python-flint, matplotlib.  Outputs: ../data/*.txt, ../data/scan_*.npy, ../figure1.png
# usage: bash run_all.sh        (limit the cores with e.g. "taskset -c 0-13 bash run_all.sh"; every process uses one thread)
cd "$(dirname "$0")"; mkdir -p ../data; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; D=../data
run() { local n=$1 t=$SECONDS; shift; python3 "$@" > $D/$n.txt 2> $D/$n.err; local r=$?; [ -s "$D/$n.err" ] || rm -f "${D:?}"/"${n:?}".err; echo "$n: exit $r, $((SECONDS-t)) s"; }
lane1() {
  run exact_checks exact_checks.py; run mii_bp mii_bp.py; run mi_circles mi_circles.py; run mii_log_branch mii_log_branch.py; run gj_example gj_example.py
  run acc_poles acc_poles.py; run segments segments.py; run cross_check cross_check.py; run check_formulas check_formulas.py; run miii_lemmas miii_lemmas.py
}
lane2() {
  run figure figure.py; run mi_branch mi_branch.py; run ass_on_d ass_on_d.py; run mii_large_t mii_large_t.py; run mi_product mi_product.py
  run scan_real  pie_scan.py 0 1 12 45 14 $D/scan_real.npy;      run scan_realL pie_scan.py 0 13.1 40.3 5 5 $D/scan_realL.npy
  run scan_cplx  pie_scan.py -0.24 0.6 9.0 24 12 $D/scan_cplx.npy; run scan_cplx2 pie_scan.py 0.12 0.55 9.1 24 12 $D/scan_cplx2.npy
  run scan_cplxL pie_scan.py 0.24 12.2 24.3 5 5 $D/scan_cplxL.npy
}
lane3() {
  run miii_pie6 miii_pie.py 79.9 80.9 4 4 & run miii_pie5 miii_pie.py 40.6 41.6 6 6; run miii_pie4 miii_pie.py 20.1 21.1 10 2 & run miii_pie3 miii_pie.py 10 12 20 2; wait
  run miii_pie1 miii_pie.py 1 3 40 3 & run miii_pie2 miii_pie.py 3 9 30 3 & wait
  run miii_int miii_int.py; run mi_pencil mi_pencil.py; run mii_nr mii_nr.py
}
lane1 & lane2 & lane3 & wait

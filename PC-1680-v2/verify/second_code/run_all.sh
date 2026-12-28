#!/bin/bash
# Reruns everything: tests, certificates, negative controls, stability runs.   usage: bash run_all.sh [part ...]
# parts: tests certificates controls stability explore      (default: all of them, in this order)
# Every run uses at most 8 processes.  Logs: out/<name>.txt ; one line per run: out/SUMMARY.txt
# A certificate ends with status 0 only if every inequality in it is proved.
cd "$(dirname "$0")" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p out
PARTS="${*:-tests certificates controls stability explore}"
SUM=out/SUMMARY.txt
[ $# -eq 0 ] && : > "$SUM"
bad=0
run() {        # run <name> <expected: 0 or fail> <command ...>
    local name=$1 want=$2; shift 2
    local log=out/$name.txt t0 t1 st res
    t0=$(date -u +%s)
    { echo "start: $(date -u)"; echo "command: $*"; echo; } > "$log"
    "$@" >> "$log" 2>&1; st=$?
    t1=$(date -u +%s)
    { echo; echo "exit status: $st"; echo "end: $(date -u)"; } >> "$log"
    if { [ "$want" = 0 ] && [ $st -eq 0 ]; } || { [ "$want" = fail ] && [ $st -eq 1 ] && ! grep -q Traceback "$log"; }; then res=ok; else res=UNEXPECTED; bad=1; fi
    printf '%-10s %-22s status %s (wanted %s) %5d s   %s\n' "$res" "$name" "$st" "$want" $((t1-t0)) "$(date -u)" | tee -a "$SUM"
}
for p in $PARTS; do case $p in
tests)
    run test_metric 0 python3 test_metric.py
    run test_ops 0 python3 test_ops.py
    run test_operator 0 python3 test_operator.py
    run test_residual 0 python3 test_residual.py
    run test_ext 0 python3 test_ext.py
    run test_text_formulas 0 python3 test_text_formulas.py
    run test_tderiv 0 python3 test_tderiv.py
    run test_boxes 0 python3 test_boxes.py
    run test_interior 0 python3 test_interior.py
    ;;
certificates)
    run cert_dtP 0 python3 dtp_sign.py
    run cert_C2_C3 0 python3 c2c3.py 48 48 8
    run cert_C5 0 python3 c5.py 32 8
    run cert_C5_sharp 0 python3 c5.py 32 8 sharp
    run cert_C4_C6_C8 0 python3 c468.py
    run cert_C7_054 0 python3 c7.py 80 8 -1
    run cert_C7_057 0 python3 c7.py 80 8 1
    run cert_C1 0 python3 exterior.py 1 8 1 2
    run cert_C1_literal 0 python3 exterior.py 1 8 1 2 literal
    run cert_C1_sharp 0 python3 exterior.py 16 8 37 100
    run cert_C1_literal_sharp 0 python3 exterior.py 16 8 37 100 literal
    ;;
controls)       # false constants: the programs must NOT prove them
    run ctrl_C2 fail python3 c2c3.py 24 24 8 controlP
    run ctrl_C3 fail python3 c2c3.py 24 24 8 controlXi
    run ctrl_C5_C1 fail python3 c5.py 16 8 controlC
    run ctrl_C5_J2 fail python3 c5.py 16 8 controlJ
    run ctrl_C6 fail python3 c468.py control
    run ctrl_C7_swap fail python3 c7.py 40 8 -1 swap
    run ctrl_C1 fail python3 exterior.py 1 8 33 100
    ;;
stability)      # other working precisions, other subdivisions, other enclosure of the polynomials
    run stab_C2_C3_p64 0 env SC_PREC=64 python3 c2c3.py 24 24 8
    run stab_C2_C3_p160 0 env SC_PREC=160 python3 c2c3.py 24 24 8
    run stab_C5_p64 0 env SC_PREC=64 python3 c5.py 24 8
    run stab_C1_p64 0 env SC_PREC=64 python3 exterior.py 4 8 1 2 literal
    run stab_C1_p160 0 env SC_PREC=160 python3 exterior.py 4 8 1 2 literal
    run stab_C1_shift 0 python3 exterior.py 4 8 1 2 literal shift
    ;;
explore)        # floating point sampling, no proof
    run explore_d 0 python3 explore_d.py
    run explore_C 0 python3 explore_C.py
    run literal_c1 0 python3 literal_c1.py
    run readings 0 python3 readings.py
    ;;
*) echo "unknown part $p"; exit 2;;
esac; done
[ $bad -eq 0 ] && echo "all runs ended as expected" | tee -a "$SUM" || echo "SOME RUNS DID NOT END AS EXPECTED" | tee -a "$SUM"
exit $bad

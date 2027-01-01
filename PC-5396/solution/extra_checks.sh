#!/bin/sh
# Additional checks of statements in solution.md that verify.py does not cover (they are not needed for the certificates).  About 1 minute on 16 cores, 2-3 minutes with a compiler.
#   sh extra_checks.sh [LOGDIR ["C compiler command"]]          needs numpy, scipy, highspy, PyNormaliz
# Every script stops with an error if a number quoted in solution.md is not confirmed.  With a compiler, adjacency_check.py computes the local cones with
# two programs, and compare_published.py is run (comparison with published inequalities in more than four variables, sections 5.2 and 7).
# The type numbers are checked by reproduce.sh with the catalogue file as third argument.
D=$(cd "$(dirname "$0")" && pwd); L=${1:-$(mktemp -d)}; CC=$2; mkdir -p "$L"; L=$(cd "$L" && pwd); cd "$D"; export OMP_NUM_THREADS=1; unset PYTHONOPTIMIZE; DD=        # python -O would switch the checks off
ALL="dual_check four_variables pc5395_map rule_i2 one_copy adjacency_check mmrv second_proof published_forms"
[ -z "$CC" ] || { $CC -O3 -march=native -pthread -DD=25 -o "$L/dd25" enum/dd.c && DD="--dd $L/dd25"; } || exit 1
run() { n=$1; shift; if "$@" > "$L/$n.log" 2>&1; then echo "ok" > "$L/$n.rc"; else echo "FAILED" > "$L/$n.rc"; fi; }
run dual_check      python3 enum/dual_check.py &
run four_variables  python3 enum/four_variables.py &
run pc5395_map      python3 enum/pc5395_map.py &
run rule_i2         python3 search/rule_i2.py &
run one_copy        python3 search/one_copy.py 6 &
run adjacency_check python3 enum/adjacency_check.py 6 $DD &
run mmrv            python3 search/mmrv.py 4 &
run second_proof    python3 second_proof.py &
run published_forms python3 search/published_forms.py &
wait
[ -z "$CC" ] && echo "not run without a compiler: compare_published" || { run compare_published python3 search/compare_published.py "$CC"; ALL="$ALL compare_published"; }
for n in $ALL; do echo "== $n: $(cat "$L/$n.rc")"; tail -12 "$L/$n.log" | cut -c1-400; done
for n in $ALL; do [ "$(cat "$L/$n.rc")" = ok ] || exit 1; done

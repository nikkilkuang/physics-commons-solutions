#!/bin/bash
# Reruns every check and numerical test of the run, from the package folder: bash verify/run.sh [parallel jobs, default 3]
# Needs Python 3.12 as python3, with the packages of requirements.txt (numba is needed only by radial.py and
# test_kernel_large.py). Each job uses 2 threads, so 3 jobs use about 6 cores; this took about 13 minutes on 6 cores.
# Step 1 runs the run's driver code/run_all.sh, unchanged: the 10 computer-algebra scripts check_A ... check_J and 97
#   numerical runs of the test_*.py scripts, one log per command in data/ (first line: the command; last line: its exit code).
# Step 2 prints every log.
# Step 3 decides pass or fail (see README.md, "How to check it"):
#   - there are 107 logs, and every command ended with "exit code 0";
#   - no log has a line containing FAIL;
#   - each of the 10 check_*.log has its "ALL PASS" line;
#   - the 43 runs of the five test scripts with a built-in criterion print it as met: test_all_data.py (11 runs) and
#     test_growth_functional.py (4) "PASS", test_forbidden.py (5) "PASS", test_modestability.py (6) "PASS",
#     test_kernel_large.py (17) "accurate, bounded" (it also stops with an assertion error if a solve is not accurate).
#   The other 54 numerical runs only print numbers; they are support, not proof, and step 3 checks only their exit codes.
# Exit status 0 only if step 3 holds.
cd "$(dirname "$0")" || exit 2
jobs=${1:-3}
export PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR="$PWD/data/numba_cache"
rm -rf ./data && mkdir -p ./data
echo "== environment"
python3 -c "import platform, numpy, scipy, sympy, mpmath, numba; print('Python', platform.python_version(), '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__, '| numba', numba.__version__)"
echo
echo "== step 1: bash code/run_all.sh all $jobs (one line per command, sorted; times in seconds)"
bash code/run_all.sh all "$jobs" > data/progress.txt 2>&1
sort data/progress.txt
echo
echo "== step 2: the logs"
for f in data/*.log; do echo; echo "---- $f"; cat "$f"; done
echo
echo "== step 3: pass or fail"
bad=0
n=$(ls data/*.log | wc -l)
if [ "$n" -ne 107 ]; then echo "FAILED: $n logs, expected 107"; bad=1; fi
for f in data/*.log; do
  last=$(grep '^exit code' "$f" | tail -1)
  if [ "$last" != "exit code 0" ]; then echo "FAILED: $f ends with '${last:-no exit code}'"; bad=1; fi
  if grep -q 'FAIL' "$f"; then echo "FAILED: $f has a line containing FAIL"; bad=1; fi
done
need() {  # need <pattern> <expected number of logs> <log files...>
  local pat=$1 want=$2; shift 2; local k=0 f
  for f in "$@"; do if grep -q -- "$pat" "$f"; then k=$((k+1)); else echo "FAILED: $f lacks '$pat'"; fi; done
  if [ "$k" -ne "$want" ] || [ "$#" -ne "$want" ]; then echo "FAILED: '$pat' in $k of $# logs, expected $want"; bad=1; else echo "ok: '$pat' in all $want logs ${1%%_*}*"; fi
}
need 'ALL PASS' 10 data/check_*.log
need 'last exponents below the proved ones up to 0.45: PASS' 11 data/all_data_*.log
need 'decreases faster than tau^(-1/6) in the last octave: PASS' 4 data/growth_functional_*.log
need 'increasing in l, decreasing in |w|: PASS' 5 data/forbidden_*.log
need '^PASS$' 6 data/modestability_*.log
need 'accurate, bounded' 17 data/kernel_large_*.log
echo "logs: $n; commands with exit code 0: $(grep -l '^exit code 0$' data/*.log | wc -l); logs with a line containing FAIL: $(grep -l 'FAIL' data/*.log | wc -l)"
if [ "$bad" -eq 0 ]; then echo "ALL CHECKS ENDED AS EXPECTED"; else echo "SOME CHECKS FAILED"; exit 1; fi

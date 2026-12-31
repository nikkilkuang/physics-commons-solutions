#!/usr/bin/env bash
set -euo pipefail
S=${EVAL}
date -u +"start %FT%TZ"
srun --jobid=2798 --overlap -N1 -n1 -c4 bash -c "timeout --kill-after=60 4h $S/tools/dock.sh check l1trig-eval-check bash /tools/run_checks.sh; echo rc=\$?"
date -u +"end %FT%TZ"

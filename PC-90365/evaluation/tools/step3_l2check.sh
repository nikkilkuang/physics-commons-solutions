#!/usr/bin/env bash
set -euo pipefail
S=${EVAL}
date -u +"start %FT%TZ"
srun --jobid=2798 --overlap -N1 -n1 -c4 bash -c "timeout --kill-after=60 2h $S/tools/dock.sh check l1trig-eval-l2check bash /tools/run_l2.sh; echo rc=\$?"
date -u +"end %FT%TZ"

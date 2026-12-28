#!/bin/bash
# Runs one line "name|arguments" of jobs.txt in code/ with $PY; output to out/<name>.txt, exit status and seconds to
# out/<name>.status.  Called by run.sh.
n="${1%%|*}"; c="${1#*|}"
cd "$(dirname "$0")/code" || exit 1
s=$(date +%s)
"$PY" $c > "../out/$n.txt" 2>&1
e=$?
echo "$e $(( $(date +%s) - s ))" > "../out/$n.status"
echo "$n exit $e $(( $(date +%s) - s )) s"

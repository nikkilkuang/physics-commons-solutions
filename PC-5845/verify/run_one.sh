#!/bin/bash
# Runs one check: bash run_one.sh <name>.  Writes out/<name>.txt (stdout and stderr) and out/<name>.status ("exit seconds").
n="$1"
t0=$(date +%s)
"$PY" -I "code/$n.py" > "out/$n.txt" 2>&1
e=$?
echo "$e $(( $(date +%s) - t0 ))" > "out/$n.status"
echo "$n exit $e"

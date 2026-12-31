#!/bin/bash
# Phase B (task.md section 12): check.py on the Phase B copy sub_l2/ (retrained files in place of the drawn ones), check container (no GPU):
# --write-hashes, then the full scoring with the official test file and the published standard reference. Usage: phaseb_check.sh TAG
S=${EVAL:?set EVAL to the evaluation work folder}; TAG=$1
echo "start $(date -u +%FT%TZ) $TAG"
DIR=$S/sub_l2 srun --jobid=2798 --overlap -N1 -n1 -c16 --export=ALL $S/tools/dock.sh check b2eval-check-$TAG none bash -c \
  "python3 -I /task/check.py /sub --write-hashes && python3 -I /task/check.py /sub --truth /test/TFlaT_test_samples.parquet --standard /task/reference/standard --report /sub/phaseb_report_$TAG.json"
echo "exit $? $(date -u +%FT%TZ)"
mv $S/sub_l2/phaseb_report_$TAG.json $S/logs/phaseb_report_$TAG.json

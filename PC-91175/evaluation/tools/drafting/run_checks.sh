#!/bin/bash
# Inside a "check" container of review/scratch/hh4b-eval/tools/dock.sh (task code only; /eval = my check dirs, /out = this folder).
set -u
cd /out
python -c "import sys, numpy, scipy; print(sys.version.split()[0], numpy.__version__, scipy.__version__)" > env.txt 2>&1
# 1) the task's make_manifest.py on a copy of the completed directory (same bytes expected)
python /task/make_manifest.py --submission /eval/v0c_mm > make_manifest.txt 2>&1; echo "rc=$?" >> make_manifest.txt
sha256sum /eval/v0c/manifest.json /eval/v0c_mm/manifest.json >> make_manifest.txt
# 2) verification 0 on the completed copy (submitted weights' predictions)
{ time python /task/check.py --prep /prep --submission /eval/v0c --verification 0 --report /out/v0c.json ; } > v0c.txt 2>&1; echo "rc=$?" > v0c.rc
# 3) the same on the copy with the evaluator's placeholder fields (must equal the evaluation's v0.txt)
{ time python /task/check.py --prep /prep --submission /eval/v0_evalfields --verification 0 --report /out/v0_evalfields.json ; } > v0_evalfields.txt 2>&1
# 4) the record rule with the present record of #14591 (mean 5.495634000996265), on the three new runs with completed fields
{ time python /task/check.py --prep /prep --submission /eval/v2c --verification 2 --submitted 5.405158468165609 --record 5.495634000996265 --report /out/v2c_record14591.json ; } > v2c_record14591.txt 2>&1
{ time python /task/check.py --prep /prep --submission /eval/v2c --verification 2 --submitted 5.405158468165609 --report /out/v2c.json ; } > v2c.txt 2>&1
ls -la /out > listing.txt

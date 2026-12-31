#!/bin/bash
# For the coordinator: predictions of all submitted networks and of the matched reference for the test file, written into this folder, then the hashes and the check.
#   ./run_on_test.sh /path/TFlaT_test_samples.parquet /path/task_package          (with NO_ID=1 in front: also the network without the 160 identification columns, in a folder of its own; it decides nothing)
# Before: put the name of the submitter into statement.txt (last line); check.py refuses the folder until then. Use a GPU.
# After: every call evaluates the test file once. Set "test_evaluations" in manifest.json by hand; this script does not count.
set -e
DATA=$(realpath "$1"); TASK=$(realpath "$2"); cd "$(dirname "$(realpath "$0")")"
for d in networks/seed*; do k=${d##*seed}; python predict.py --data "$DATA" --seed "$k" --out "predictions_seed$k.parquet"; done
for d in reference/networks/seed*; do k=${d##*seed}; python reference/predict_reference.py --data "$DATA" --seed "$k" --out "reference_seed$k.parquet"; done
if [ -n "$NO_ID" ]; then
  for d in networks_without_identification/seed*; do k=${d##*seed}; mkdir -p test_without_identification; f=test_without_identification/predictions_seed$k.parquet
    python predict.py --data "$DATA" --networks networks_without_identification --seed "$k" --out "$f"
    python - "$TASK" "$DATA" "$f" <<'P'
import sys; sys.path.insert(0, sys.argv[1]); import check
y = check.load_truth(sys.argv[2])[0]; print("eps without the identification columns, for eps_without_id_columns in manifest.json:", round(check.eps_public(check.load_predictions(sys.argv[3], len(y)), y)[0], 6))
P
  done
fi
python "$TASK/check.py" . --write-hashes
python "$TASK/check.py" . --truth "$DATA" --standard "$TASK/reference/standard" --report report.json
echo "The test file was evaluated once by this call: set test_evaluations in manifest.json."

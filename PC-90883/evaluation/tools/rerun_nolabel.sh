#!/bin/bash
# Inside an infer_nolabel container: every submitted network of S and R on the test inputs without the label and index columns.
set -e
cd /sub
for d in networks/seed*; do k=${d##*seed}; python predict.py --data /inputs/TFlaT_test_inputs.parquet --seed "$k" --out "predictions_seed$k.parquet"; done
for d in reference/networks/seed*; do k=${d##*seed}; python reference/predict_reference.py --data /inputs/TFlaT_test_inputs.parquet --seed "$k" --out "reference_seed$k.parquet"; done
echo done

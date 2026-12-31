#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python check_symbolic.py
python check_numeric.py
python check_likelihood.py

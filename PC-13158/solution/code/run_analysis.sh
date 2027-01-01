#!/bin/bash
# complete analysis from the stored spectra (about 15 CPU hours, about one hour with 16 processes): fits, checks, tables.  usage: run_analysis.sh [number of processes]
cd "$(dirname "$0")"; NP=${1:-5}; O=${ATDATA:-../data}/record7; mkdir -p $O; rm -f $O/checks.done
python3 run_all.py $NP

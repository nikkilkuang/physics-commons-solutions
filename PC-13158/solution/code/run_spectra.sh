#!/bin/bash
# recomputes the spectra listed in jobs.tsv into ../data_new.   usage: run_spectra.sh small|medium|large [threads per run] [parallel runs]
# small: sizes <=16 (minutes);  medium: 18,20 (hours; up to 8 GB per run);  large: N=21, 22, L=22, 24 (up to 31 GB, 16 minutes per run with 13 threads)
cd "$(dirname "$0")"; NT=${2:-4}; NP=${3:-1}; mkdir -p ../data_new/{prod,row,tc,tc_lev,odd,odd_tx}
awk -F'\t' -v c="$1" -v t="$NT" '$1==c{print $2,$3,t,$4,$5}' jobs.tsv | xargs -P "$NP" -L 1 python3

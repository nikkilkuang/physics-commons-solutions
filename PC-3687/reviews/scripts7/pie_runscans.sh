#!/bin/bash
# sequence of short jobs (each < 60 s, 5 processes)
cd reviews/scripts7; export OMP_NUM_THREADS=1
: > pie_scan_out.txt
r() { timeout 59 python3 pie_scan.py "$@" >> pie_scan_out.txt 2>&1 || echo "  FAILED/timeout: $*" >> pie_scan_out.txt; }
r 5 6 45 0 5; r 6 7 45 0 5; r 7 8 40 0 5; r 8 9 40 0 5
r 14 15 30 0 5; r 15 16 28 0 5; r 16 17 26 0 5; r 17 18 26 0 5
r 5 7 25 0.05 5; r 7 9 22 0.05 5; r 14 15 12 0.05 5; r 15 16 11 0.05 5
r 5 7 25 0.02 5; r 14 15 12 0.02 5; r 15 16 12 0.1 5; r 5 7 25 0.1 5
echo done >> pie_scan_out.txt

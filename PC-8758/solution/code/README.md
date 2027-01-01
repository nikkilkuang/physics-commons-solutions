# Code and data of this solution

- `../code/`: all programs (simulation codes in C, analysis in Python). `../data/red/`: block means of the measured quantities, one file per dimension, model and size (`d5m0_L32.npz`: d = 5, m = 0, L = 32; arrays `cols`, `B` [blocks, columns], `W` [records per block]). Columns `P2.1.1.0.0`: power of the mode n = (2,1,1,0,0) averaged over its orbit; `w2`, `w3`, `w4`: moments of the height; `b4_3`: third moment of the heights averaged over blocks, 4 blocks per side.
- `../data/red_w/`: the same for the width fits at d = 4 (first runs and production runs joined).
- `../data/red_d2s/`: the same for the runs at d = 2 with block moments, with and without evaporation (analysis of the skewness, `stepR.py`, and ratio of the powers, `shelltab.py`).
- `../data/evtrans/red/`: block means of the short runs with larger evaporation rates at d = 3 and 4 (`src/evtrans.py`; commands with seeds: `evtrans_jobs.sh`)
- `../data/rsq/`: block means of the runs with randomly selected sites at d = 4 (`src/rsq.c`; commands with seeds: `rsq_jobs.sh`); `rsqtab.py raw` turns the text files into `red/*.npz`, `rsqtab.py` prints the table of section 11a
- `../tables/`: unedited program outputs quoted in the text; `INDEX.md` gives for every table the command and the place where it is used, `spec.txt` the commands that `tables.py` runs.

The programs use paths relative to the folder in which they are started (for the submission the container path of the run was replaced by `.`). That folder must have the run's layout: `src/` (this folder), `data/` (`../data/`) and `solution/` (the folder that contains solution.md) side by side. `repro_fits.sh` in this folder makes such a folder from a copy and runs the fits of the statement. In such a folder, for example, `python3 src/protocol.py 5 1,0` prints the table of section 7c in a few seconds (Python 3.12, numpy, scipy).

Raw run files (time series, about 40 GB, in the run's folder `data/`) are not in this folder. `../data/jobs.txt` has every simulation command with its seed. The scripts that read raw files (`reduce.py`, `ana.py`, `splitcheck.py`, `blocktest.py`, `dynlib.py`, `burncheck.py`, `topcheck.py`) need them.

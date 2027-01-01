#!/bin/sh
# the solutions of the random searches that were found on the coarse grid only (bad*) or depend on |w| only (rad*), followed to finer grids in small steps: run_refine.sh file.npz ... (output for searches/refine.log)
for f in "$@"; do echo "== $(basename $f .npz)"; python3 refine.py $f; done

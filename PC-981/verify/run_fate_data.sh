#!/bin/bash
# Extension (Theorems 5, 6, 9, Corollaries 7, 8; sections 8, 9 of solution.md).  Needs the output of run_pipeline.sh.  About 6 h on 6 cores, up to 24 GB memory.  Steps whose output exists are skipped.
# Data directory: $DATA (absolute path).  Called by run.sh full; to recompute everything, use an empty directory.
# manifold.py only produces approximations (not rigorous); all other steps are certified.
set -e; cd "$(dirname "$0")"; D=${DATA:?set DATA to the output directory, see run.sh}; B=$D/bgqH_384_736.txt; T="$B $D/background_cert.npz $D/mode.txt $D/evolve.npz $D/spectrum.json $D/existence.json $D/eigenmode.json"
LN="[(1,.5,8,400,4,3200),(2,.25,16,400,4,3200),(4,.25,24,800,2,3200),(8,.125,32,800,2,3200)]"; LP="[(1,.5,1,400,1,400)]"
step() { f=$1; shift; if [ ! -f "$D/$f" ]; then echo "$(date -u +%H:%M:%S) $f"; "$@"; fi; }
r() { l=$1; shift; "$@" > "$D/$l" 2>&1; }
export OPENBLAS_NUM_THREADS=1
step manifold_A_raw.npz   env OPENBLAS_NUM_THREADS=6 bash -c "python3 manifold.py A $B $D/mode.txt $D/manifold_A_raw.npz 88 44 13 16 104 6 > $D/manifold_A_raw.log 2>&1"
step manifold_A_patch.npz r manifold_A_patch.log python3 correction.py patch $T $D/manifold_A_raw.npz $D/manifold_A_patch.npz
step manifold_A.npz       r manifold_A.log python3 manifold.py P $D/manifold_A_raw.npz $D/manifold_A_patch.npz $D/manifold_A.npz 104 6
step manifold_A_res.json  r manifold_A_res.log python3 manifold_residual.py A $D/manifold_A.npz $D/manifold_A_res.json 6
pid=; if [ ! -f $D/correction.json ]; then echo "$(date -u +%H:%M:%S) correction.json (background)"; python3 correction.py $T $D/manifold_A.npz $D/manifold_A_res.json $D/correction.json > $D/correction.log 2>&1 & pid=$!; fi
step manifold_Nneg.npz    env OPENBLAS_NUM_THREADS=2 bash -c "python3 manifold.py N $D/manifold_A.npz -1 $D/manifold_Nneg.npz 128 12 12 .08 1.35 152 5 > $D/manifold_Nneg.log 2>&1"
step manifold_Npos.npz    env OPENBLAS_NUM_THREADS=2 bash -c "python3 manifold.py N $D/manifold_A.npz 1 $D/manifold_Npos.npz 88 12 12 .2 1.6 104 5 > $D/manifold_Npos.log 2>&1"
step manifold_Nneg_res.json r manifold_Nneg_res.log python3 manifold_residual.py N $D/manifold_Nneg.npz $D/manifold_A.npz $D/manifold_Nneg_res.json 5
[ -z "$pid" ] || wait $pid || { echo "FAILED correction.py"; tail -5 $D/correction.log; exit 1; }
step manifold_Npos_res.json r manifold_Npos_res.log python3 manifold_residual.py N $D/manifold_Npos.npz $D/manifold_A.npz $D/manifold_Npos_res.json 6
A="$D/manifold_A.npz $D/manifold_A_res.json $D/correction.json"; P=$D/fate_past_16_400.npz
step fate_neg.pkl         r fate_neg.log python3 fate.py $A - $D/manifold_Nneg.npz $D/manifold_Nneg_res.json $D/fate_neg.pkl 16 400 "$LN" 6
step fate_pos.pkl         r fate_pos.log python3 fate.py $A + $D/manifold_Npos.npz $D/manifold_Npos_res.json $D/fate_pos.pkl 16 400 "$LP" 6
step exterior_start.json  r exterior_start.log python3 exterior.py startup $A $P $D/exterior_start.json .18 .32 5 6
step exterior_pos.json    r exterior_pos.log python3 exterior.py orbit $A $P $D/manifold_Npos.npz $D/manifold_Npos_res.json $D/fate_pos.pkl $D/exterior_pos.json .32 5 6
step dispersal.json       r dispersal.log python3 dispersal.py $D/fate_pos.pkl $D/exterior_pos.json $D/dispersal.json .15
step peak.json            r peak.log python3 peak.py $D/fate_pos.pkl $D/manifold_Npos.npz $D/dispersal.json $D/peak.json
step modulation.json     r modulation.log python3 modulation.py $D/manifold_A.npz $D/manifold_A_res.json $D/correction.json $D/fate_neg.pkl $D/manifold_Nneg.npz $D/manifold_Nneg_res.json $D/modulation.json 6
step modulation_peak.json r modulation_peak.log python3 modulation_peak.py $A $P $D/manifold_Npos.npz $D/manifold_Npos_res.json $D/fate_pos.pkl $D/dispersal.json $D/modulation_peak.json 56 184
step transversality.json r transversality.log python3 transversality.py $B $D/background_cert.json $D/mode.txt $D/evolve.npz $D/existence.json $D/eigenmode.json $D/correction.json $D/manifold_A.npz $D/transversality.json
step mts_radius.json     r mts_radius.log python3 mts_radius.py $A $D/fate_neg.pkl $D/manifold_Nneg.npz $D/manifold_Nneg_res.json $D/mts_radius.json 4
step tail_start.json     r tail_start.log python3 exterior_tail.py startup $A $P $D/tail_start.json 64 4 6
step tail_orbit.json     r tail_orbit.log python3 exterior_tail.py orbit $A $P $D/fate_neg.pkl $D/tail_orbit.json 64 4 6
step final_mass.json     r final_mass.log python3 final_mass.py $D/tail_orbit.json $D/tail_start.json $D/mts_radius.json $D/exterior_start.json $D/final_mass.json 5.3 .8
for s in pos neg; do r verify_residuals_$s.log python3 verify_residuals.py $D/manifold_A.npz $D/manifold_A_res.json $D/manifold_N$s.npz $D/manifold_N${s}_res.json 3000; done
r verify_majorant.log python3 verify_majorant.py $D/manifold_A.npz; r verify_ends.log python3 verify_ends.py; r verify_class.log python3 verify_class.py $B $D/existence.json; r verify_rounding.log python3 verify_rounding.py $D/background_cert.npz $D/kmatrix.npz $D/manifold_A.npz $D/manifold_Nneg.npz $D/manifold_Npos.npz
echo "$(date -u +%H:%M:%S) extension complete"; command grep -h -a "OK\|FAIL\|PASS" $D/verify_residuals_*.log $D/verify_majorant.log $D/verify_class.log $D/verify_rounding.log
python3 summary.py $D

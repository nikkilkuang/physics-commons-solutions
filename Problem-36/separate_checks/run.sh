#!/bin/bash
# Separate checks by our evaluator (Claude Opus 5.5) of the submitted coil set (not by the run; see README.md in this folder).
#
#   TASK=<task folder with check.py and files/target.json> PY=<python of a venv from requirements.txt> ./run.sh quick OUT
#   TASK=... PY=... ./run.sh full OUT        # quick, then the slow checks and the CPU replays (needs jax==0.12.2 as well)
#
# quick (about 10 minutes with 8 threads): check.py on ../submission/, compared with the run's ../submission_check.json;
#   indep.py J geom link (J on the protocol grids and on finer grids, straight-segment Biot-Savart with Richardson
#   extrapolation, full torus; the true geometry; Gauss linking numbers); show_links.py; extra.py.
# full (about 1.5 hours with 8 cores; JAX uses every core it can see, so restrict it with taskset if needed): quick, then indep.py Jhi sens (two more dense grids; 1 mm perturbations), the CPU replay
#   of the run's last stage from ../repro/last_stage.json (replay_finish.py) and of its last sub-stage from the recorded smooth
#   end point inputs/finish_t_p_0.npz (replay_polygons.py), each followed by check.py. The replays run the run's own code from
#   a sandbox copy of ../code in which only the JAX compilation-cache folder (code/polish2.py, /workspace/jax_cache) is moved
#   into the sandbox; COIL_TARGET points the run's code to $TASK/files/target.json.
# Every output goes to OUT (an empty or new folder). Nothing in this folder or the rest of the materials is written.
set -euo pipefail
MODE=${1:?quick or full}; OUT=${2:?output folder}
HERE=$(cd "$(dirname "$0")" && pwd); MAT=$(dirname "$HERE")
PY=${PY:-python3}; TASK=${TASK:?set TASK to the folder of the task package (check.py, files/target.json)}
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-1} MKL_NUM_THREADS=${MKL_NUM_THREADS:-1}
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
sha() { $PY -I -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
echo "== hashes"
echo "check.py        $(sha "$TASK/check.py")  (expected 60973c0fe42f78dde97e162e6d154a0f24b7f28ff7a6b39993b4097fcc4848f3)"
echo "target.json     $(sha "$TASK/files/target.json")  (expected 9ba8eee32303143ae025115d801ac168de41978572b5010c62fa1f743fd1af71)"
echo "coils.json      $(sha "$MAT/submission/coils.json")  (expected 738804675dcbe29257c57f51941f8feb0a5d9ea476815bd9281cf45a98173808)"
$PY -I -c 'import sys, numpy, scipy; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)'
echo "== check.py on ../submission/"
(cd "$OUT" && $PY -I "$TASK/check.py" "$MAT/submission" > "$OUT/check_submission.json"); echo "rc=$?"
cat "$OUT/check_submission.json"
echo "== comparison with the run's ../submission_check.json (only elapsed_seconds should differ)"
$PY -I "$HERE/cmp_json.py" "$OUT/check_submission.json" "$MAT/submission_check.json" | tee "$OUT/cmp_check.txt"
echo "== indep.py J geom link"
$PY -I "$HERE/indep.py" "$MAT/submission/coils.json" "$TASK/files/target.json" "$OUT/indep_J_geom_link.json" J geom link > "$OUT/indep_J_geom_link.log"; echo "rc=$?"
grep -v '^{' "$OUT/indep_J_geom_link.log"
$PY -I "$HERE/show_links.py" "$OUT/indep_J_geom_link.json" | tee "$OUT/links_table.txt"
echo "== extra.py"
$PY -I "$HERE/extra.py" "$MAT/submission/coils.json" "$TASK/files/target.json" | tee "$OUT/extra.txt"
if [ "$MODE" = full ]; then
  echo "== indep.py Jhi sens"
  $PY -I "$HERE/indep.py" "$MAT/submission/coils.json" "$TASK/files/target.json" "$OUT/indep_Jhi_sens.json" Jhi sens > "$OUT/indep_Jhi_sens.log"
  grep -v '^{' "$OUT/indep_Jhi_sens.log"
  echo "== CPU replays of the run's last stage (run's code, sandbox copy)"
  SB="$OUT/sandbox"; mkdir -p "$SB"; cp -r "$MAT/code" "$MAT/repro" "$MAT/submission" "$SB/"
  export COIL_TARGET="$TASK/files/target.json"   # the run's code/coilbase.py reads the target from here (default /task/files/target.json)
  $PY -I -c 'import sys; p=sys.argv[1]+"/code/polish2.py"; t=open(p).read(); assert t.count("/workspace/jax_cache")==1; open(p,"w").write(t.replace("/workspace/jax_cache", sys.argv[1]+"/jax_cache"))' "$SB"
  $PY -I "$HERE/replay_polygons.py" "$SB" "$HERE/inputs/finish_t_p_0.npz" "$OUT/replay_polygons" | tee "$OUT/replay_polygons.log"
  (cd "$OUT" && $PY -I "$TASK/check.py" "$OUT/replay_polygons" > "$OUT/check_replay_polygons.json"); cat "$OUT/check_replay_polygons.json"; echo
  $PY -I "$HERE/replay_finish.py" "$SB" "$OUT/replay_finish" | tee "$OUT/replay_finish.log"
  (cd "$OUT" && $PY -I "$TASK/check.py" "$OUT/replay_finish" > "$OUT/check_replay_finish.json"); cat "$OUT/check_replay_finish.json"; echo
fi
echo "== done ($MODE)"

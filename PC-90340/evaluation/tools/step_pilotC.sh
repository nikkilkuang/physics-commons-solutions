#!/usr/bin/env bash
# Same-machine rerun of the record model (task reference code only, pilot.py final C), as in hepex/build/xenon1t/verify_in_container.sh
set -euo pipefail
S=${EVAL}
sudo -n docker run --rm --name xe-eval-pilotC --log-driver none --network none --user 10001:10001 \
  --cpus 4 --memory 16g --memory-swap 16g --pids-limit 4096 --tmpfs /tmp:size=2g \
  -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 \
  -v $S/task_copy:/t -v ${DATA}/derived:/t/data/derived:ro \
  -v ${VENV}:/opt/venv:ro -w /t pc-hx-hh4b \
  bash -c 'cp reference/pilot_C/predictions.csv /tmp/shipped.csv; /opt/venv/bin/python -I reference/pilot.py final C && cp reference/pilot_C/predictions.csv /t/pilot_C_rerun_here.csv && cp /tmp/shipped.csv reference/pilot_C/predictions.csv'

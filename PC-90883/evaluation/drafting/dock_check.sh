#!/usr/bin/env bash
# Drafting check (2026-12-31): the task's check.py at verification 0 on the published submission folder, in the evaluator's sandbox
# (image pc-hx-belle2 = the agent's image, venv read-only at /opt/venv, --network none, user 10001, --rm), with 4 CPUs, 32 GB and no GPU.
# Mounts: /sub = SUB (read-only), the official test file (read-only), /task = the task package v1.3 (read-only), /out = OUTDIR (the report).
# Usage: ROOT=... VENV=... SUB=... OUTDIR=... dock_check.sh   (ROOT holds hepex/; same check mode as the evaluator's tools/dock.sh)
set -euo pipefail
R=${ROOT:?set ROOT to the folder that holds hepex/}
V=${VENV:?set VENV to the Python 3.11.18 environment of environment_lock.txt}
D=$R/hepex/data/belle2-flavour-tagging
SP=lib/python3.11/site-packages
LDP=$(cd $V/$SP && ls -d nvidia/*/lib | sed "s#^#/opt/venv/$SP/#" | paste -sd:)
exec sudo -n docker run --rm --name pc90883-draft-check --log-driver none --network none --user 10001:10001 \
  --cpus 4 --memory 32g --memory-swap 32g --pids-limit 1024 --tmpfs /tmp:size=4g \
  -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -e LD_LIBRARY_PATH="$LDP" \
  -v "${SUB:?}":/sub:ro -v "$D/data/full/TFlaT_test_samples.parquet":/test/TFlaT_test_samples.parquet:ro \
  -v "$R/hepex/tasks/belle2-flavour-tagging":/task:ro -v "${OUTDIR:?}":/out -w /out -v $V:/opt/venv:ro pc-hx-belle2 \
  bash -c 'date -u; python3 -I /task/check.py /sub --truth /test/TFlaT_test_samples.parquet --standard /task/reference/standard --report /out/v0_published.report.json; echo "exit $?"; date -u'

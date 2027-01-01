#!/bin/sh
# runs one job; a failing job is recorded in ../runs/failures.log and does not stop the others (xargs stops when a child is killed by a signal)
F=$(dirname "$0")/../runs/failures.log; "$@"; rc=$?; [ $rc -eq 0 ] || echo "$(date -u '+%F %T') rc=$rc $*" >> "$F"; exit 0

#!/bin/sh
# run_to.sh LOG command... : output of one job into its own log file; exit code is passed on
L=$1; shift; "$@" > "$L" 2>&1

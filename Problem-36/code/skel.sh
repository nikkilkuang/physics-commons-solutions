#!/bin/bash
# systematic scan of two-giant-loop arrangements in the semi-ghost landscape (code/semi_stream.py, code/skeleton.py):  skel.sh GPU CPUS OUT SEED HOURS [CLASS]        stop: touch OUT/STOP
cd /workspace; O=$3; mkdir -p $O; rm -f $O/STOP; export NW=${NW:-4} TH=${TH:-20:-5,40:-9.5,60:-13,80:-14.5,100:-15.8,140:-17.2,200:-18.2,300:-19.5,400:-20.5,500:-21.2,600:-21.3}
CPUS=$2 bash code/keep.sh $1 $O logs/$(basename $O).log python3 code/semi_stream.py $O $4 $5 ${6:-skel2}

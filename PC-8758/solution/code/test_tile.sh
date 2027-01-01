#!/bin/bash
# bit-identity test of the skewed 2D tile pass: within a model/size group all checksums must be equal (first line = plain sweep order)
cd .
t() { c=$(timeout 60 bin3/hash_$1 -L $2 -s $3 -M $4 -K 2 -n2 4 -burn 12 -n 2 -every 13 -check ${@:5} 2>&1 | grep -E "checksum|FATAL" | tr '\n' ' '); echo "$1 L=$2 s=$3 | $c | ${@:5}"; }
g4() { for o in "-T 1" "-T 1 -tb 4 -tw 5 -th 1" "-T 3 -tb 8 -tw 4 -th 2" "-T 2 -tb 6 -tw 3 -th 3" "-T 4 -tb 2 -tw 16 -th 4" "-T 1 -tb 8 -tw 1 -th 1"; do t $1 16 2,4,1,1 16 $o; done; for o in "-T 1" "-T 2 -tb 4 -tw 3 -th 2"; do t $1 16 2,4,2,2 16 $o; done; }
g5() { for o in "-T 1" "-T 1 -tb 4 -tw 5 -th 1" "-T 3 -tb 8 -tw 4 -th 2" "-T 5 -tb 6 -tw 7 -th 3" "-T 2 -tb 2 -tw 16 -th 4"; do t $1 16 2,4,4,1,1 16 $o; done; for o in "-T 1" "-T 2 -tb 4 -tw 3 -th 2"; do t $1 12 1,2,2,1,1 12 $o; done; }
g6() { for o in "-T 1" "-T 2 -tb 4 -tw 5 -th 1" "-T 3 -tb 2 -tw 4 -th 2"; do t $1 12 2,2,2,2,1,1 12 $o; done; for o in "-T 1" "-T 4 -tb 4 -tw 6 -th 2"; do t $1 16 2,8,8,4,1,1 8 $o; done; }
case_() { "$@" > /tmp/tt_$2.txt; }
case_ g4 d4m1 & case_ g4 d4m0 & case_ g5 d5m0 & case_ g5 d5m1 & case_ g5 d5m2 & case_ g6 d6m0 & case_ g6 d6m1 & wait
cat /tmp/tt_d4m1.txt /tmp/tt_d4m0.txt /tmp/tt_d5m0.txt /tmp/tt_d5m1.txt /tmp/tt_d5m2.txt /tmp/tt_d6m0.txt /tmp/tt_d6m1.txt

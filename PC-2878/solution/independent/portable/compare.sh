#!/bin/bash
# usage: compare.sh [number of operand triples] [threads] [options for the portable part, for instance -march=haswell]        status 0 only if all results agree as announced
cd "$(dirname "$(readlink -f "$0")")"; CXX=${CXX:-python3 -m ziglang c++}; d=$(mktemp -d); F="-O3 -std=c++20 -Wall -Wno-psabi"
$CXX $F -march=cascadelake -DPART=1 -c compare.cpp -o $d/1.o && $CXX $F ${3:--march=haswell} -ffp-contract=off -I. -DPART=2 -c compare.cpp -o $d/2.o && $CXX $F -DPART=0 compare.cpp $d/1.o $d/2.o -o $d/compare -lpthread || exit 1
$d/compare ${1:-10000000} ${2:-4}; s=$?; rm -r $d; exit $s

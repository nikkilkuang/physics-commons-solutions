#!/bin/sh
# usage: build.sh FILE.cpp ...   Tested with ziglang 0.17.1 (clang 22.1.8) and with GCC 14.3.0 (CXX="g++ -march=x86-64-v3"; ../../archive/ubcheck/gcc.sh).  Other C++17 compilers: set CXX; keep -ffp-contract=off, never use -ffast-math
set -e   # one file after the other: two zig processes at the same time block each other on the compiler cache
[ "$(uname -m)" = x86_64 ] && cpu=-mcpu=x86_64_v3 || cpu=      # no processor option on other machines, for instance ARM64
CXX="${CXX:-python3 -m ziglang c++ $cpu}"
for f in "$@"; do $CXX -O3 -ffp-contract=off -fno-fast-math -std=c++17 -o ${f%.cpp} $f -lpthread; done

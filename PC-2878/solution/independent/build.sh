#!/bin/bash
# usage: build.sh file.cpp [option] -> executable without suffix. Two zig builds must never run at once: own builds are serialised, foreign ones are waited for.
# Nothing is done if the executable is newer than all sources in its directory and was built with the same options (these are kept in the file .NAME.options).
# Without AVX-512 in the processor (or with PORTABLE=1 in the environment) the operations of portable/immintrin.h take the place of the AVX-512 instructions: same decisions and
# numbers of boxes, a few printed margins with other last digits, slower.
cd "$(dirname "$(readlink -f "$0")")"; o="${1%.cpp}"; d="$(dirname "$1")"; n="$d/.$(basename "$o").options"
F="-march=cascadelake -frounding-math"; if [ "$PORTABLE" = 1 ] || ! grep -qw avx512dq /proc/cpuinfo 2>/dev/null; then F="-march=native -Iportable -ffp-contract=off -Wno-psabi"; fi
if [ -x "$o" ] && [ "$(cat "$n" 2>/dev/null)" = "$F $2" ] && [ -z "$(find "$d" portable -maxdepth 1 \( -name '*.h' -o -name '*.hpp' -o -name "$(basename "$1")" \) -newer "$o")" ]; then echo "$o is up to date"; exit 0; fi
exec 9>.buildlock; flock 9
while ps -eo stat,comm | grep -w zig | grep -qv '^Z'; do sleep 2; done
python3 -m ziglang c++ -O3 $F -std=c++20 -Wall -Wno-unused-function -Wno-unused-variable -Wno-overriding-option $2 "$1" -o "$o" -lpthread && echo "$F $2" > "$n"

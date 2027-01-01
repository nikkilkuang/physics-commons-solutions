#!/bin/sh
# Rebuild all data from scratch in a NEW directory and verify it (about 4 minutes on 16 cores).  The proofs (relations to be certified) are read from solution.md.
#   sh reproduce.sh NEWDIR ["C compiler command"] [rays_all.json]
# Needs python3 with numpy, scipy, highspy, PyNormaliz and a C compiler (default: cc; e.g. "python3 -m ziglang cc").
# rays_all.json (optional): the Boege-Bolt-Studeny catalogue as redistributed in github.com/unbowedgod/openrsi-physics-submissions,
# PC-5395/submission/search/dl/rays_all.json (commit cb35e202).  With it, the catalogue numbers in enum/type_numbers.txt are checked against the catalogue.
set -e; unset PYTHONOPTIMIZE
SRC=$(cd "$(dirname "$0")" && pwd); OUT=$1; CC=${2:-cc}; CAT=$3
[ -z "$CAT" ] || { [ -f "$CAT" ] || { echo "catalogue file $CAT not found"; exit 1; }; CAT=$(cd "$(dirname "$CAT")" && pwd)/$(basename "$CAT"); }
[ -n "$OUT" ] && [ ! -e "$OUT" ] || { echo "give the name of a directory that does not exist yet"; exit 1; }
mkdir -p "$OUT/enum" "$OUT/linear" "$OUT/search" "$OUT/data"; OUT=$(cd "$OUT" && pwd)
cp "$SRC"/enum/*.py "$SRC"/enum/dd.c "$SRC"/enum/pc5395_vectors.json "$SRC"/enum/type_numbers.txt "$OUT/enum"; cp "$SRC"/linear/find_linear.py "$OUT/linear"; cp "$SRC"/search/*.py "$SRC"/search/*.c "$OUT/search"; cp "$SRC"/verify.py "$SRC"/solution.md "$OUT"
cd "$OUT/enum"; python3 gen_cone.py cone.txt; $CC -O3 -march=native -pthread -o dd dd.c; $CC -O3 -march=native -pthread -DD=25 -o dd25 dd.c; $CC -O3 -march=native -o ../search/simplest ../search/simplest.c
echo "== extreme rays (two programs) and inequality certificates, in parallel"
./dd cone.txt rays_dd.txt 8 > dd.log 2>&1 & A=$!
python3 run_normaliz.py cone.txt rays_normaliz.txt & B=$!
(cd ../search && python3 statements.py) & C=$!
wait $A; wait $B; wait $C; tail -1 dd.log; LC_ALL=C sort -o rays_dd.txt rays_dd.txt        # the row order of dd depends on the threads
python3 orbits.py rays_dd.txt orbits.json; [ -z "$CAT" ] || python3 -I map_catalogue.py "$CAT" orbits.json
echo "== violated instances";     cd ../search; python3 find_violations.py ../data/violations.json
echo "== linear representations"; python3 ../linear/find_linear.py ../data/violations.json ../linear/linear_reps.json
echo "== assemble and verify";    python3 assemble.py ../data/violations.json ../linear/linear_reps.json ../data; cd ..
python3 verify.py > verify.log 2>&1 & A=$!
echo "== completeness of the list of rays"; python3 enum/adjacency_check.py 14 --dd enum/dd25; wait $A && cat verify.log || { cat verify.log; exit 1; }

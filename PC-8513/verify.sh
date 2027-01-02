#!/bin/sh
# Checks of the PC-8513 census package (written for this submission; see README.md, "How to check").
#
#   sh verify.sh [RESIDUE]      RESIDUE: an order-16 generator residue, 0..2047 (default 1103)
#
# Needs Python 3.12 (standard library only; set PYTHON to choose the interpreter), a C compiler with signed
# 128-bit integers (set CC; default cc) and the nauty 2.8.8 source of the pynauty source distribution
# sources/pynauty-2.8.8.1.tar.gz. If that file is missing it is downloaded from PyPI; its SHA-256 is checked.
# Writes only into sources/ and work/ of this folder. About 10 minutes on one core (the residue is most of it).
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
CC=${CC:-cc}
R=${1:-1103}
SDIST=sources/pynauty-2.8.8.1.tar.gz
SDIST_SHA256=454d3b0e605d649d13478afb090daef4a152f15c4a337a391fe69fded7e683f2
SDIST_URL=https://files.pythonhosted.org/packages/a3/23/0f7ac6e39e60c8a7ae385cc8da372d7d1608c087f8d5fa9d99e6bb130466/pynauty-2.8.8.1.tar.gz
# -S: no site packages (the checks use the standard library only); the script folder stays on sys.path, because
# the scripts import their sibling modules (no module name there shadows the standard library). Assertions on.
run() { echo "\$ $*"; "$PY" -S -E -s "$@"; }

echo "== 1. File hashes (MANIFEST.sha256)"
"$PY" -S -E -s -c '
import hashlib, sys
bad = [p for h, p in (l.split("  ", 1) for l in open("MANIFEST.sha256").read().splitlines())
       if hashlib.sha256(open(p, "rb").read()).hexdigest() != h]
print("MANIFEST.sha256: every listed file matches" if not bad else "MISMATCH: " + " ".join(bad))
sys.exit(1 if bad else 0)'

echo "== 2. nauty 2.8.8 source (pynauty-2.8.8.1.tar.gz from PyPI)"
if [ ! -f "$SDIST" ]; then
  mkdir -p sources
  echo "downloading $SDIST_URL"
  "$PY" -S -E -s -c 'import sys, urllib.request; urllib.request.urlretrieve(sys.argv[1], sys.argv[2])' "$SDIST_URL" "$SDIST"
fi
"$PY" -S -E -s -c '
import hashlib, sys
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
print(sys.argv[1], "sha256", h, "OK" if h == sys.argv[2] else "WRONG")
sys.exit(h != sys.argv[2])' "$SDIST" "$SDIST_SHA256"

echo "== 3. Receipt audit: Burnside inventories, residue archives and all exceptional polynomials, orders 3-16, quartic 16-19"
run solution/finite_reference.py audit --quartic 19

echo "== 4. Order-16 dispositions and the low-branch replay"
run solution/finite_branch_reference.py

echo "== 5. Build geng, genbg, genquarticg (nauty 2.8.8) and the signed reference (chromatic.c, disks.c) from source"
mkdir -p work
echo "\$ solution/portable_census.py build --cc $CC"
if ! "$PY" -S -E -s solution/portable_census.py build --cc "$CC" > work/build.out 2>&1; then cat work/build.out; exit 1; fi
sed "s|$(pwd)|.|g" work/build.out

echo "== 6. Regenerate order-16 residue $R/2048 from source (a polynomial for every graph) and compare with its receipt"
run solution/portable_census.py residue all 16 "$R" --out "work/residue-16-$R"

echo "verify.sh: all checks passed"

#!/bin/bash
# PC-27: check Solution.lean against the task's unchanged Challenge.lean.
#
#   bash verify/run.sh          (from the package root; the output is ../check_output.txt)
#
# Needs the task's Lean environment: Lean v4.35.0 with the prebuilt Mathlib and PhysLean under /opt/lean-env, which
# lean/lakefile.toml and lean/lake-manifest.json point to (the environment of the task package; set LEAN_ENV if it
# lives elsewhere). No network access is needed. It takes about 3 minutes on 8 cores.
#
# Steps, in a fresh temporary copy of the project (the same layout and environment as the registered checker):
#   1. lake comparator with comparator.json (theorem name and permitted axioms from task.md): the theorem in
#      Solution.lean must have exactly the statement of Challenge.lean, use only propext, Quot.sound and
#      Classical.choice, and be accepted by the Lean kernel;
#   2. #print axioms for the registered theorem and the two force theorems it is derived from, and a check that the
#      proof of each theorem references the next one (ReportAxioms.lean, the run's own file).
# Exit code 0 only if both steps pass.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
LEAN_ENV=${LEAN_ENV:-/opt/lean-env}
TOOLCHAIN_BIN=$LEAN_ENV/elan/toolchains/leanprover--lean4---v4.35.0/bin
WORK=$(mktemp -d "${TMPDIR:-/tmp}/pc27-verify-XXXXXX")
cp "$HERE"/lean/Challenge.lean "$HERE"/lean/lakefile.toml "$HERE"/lean/lake-manifest.json "$HERE"/lean/lean-toolchain \
   "$HERE"/Solution.lean "$HERE"/comparator.json "$HERE"/ReportAxioms.lean "$WORK"/
cd "$WORK"
export PATH="$TOOLCHAIN_BIN:$LEAN_ENV/bin:/usr/bin:/bin" HOME="$WORK" TMPDIR="$WORK" ELAN_HOME="$LEAN_ENV/elan" \
       LANG=C.UTF-8 LC_ALL=C.UTF-8

echo "== inputs (sha256)"
sha256sum Challenge.lean lakefile.toml lake-manifest.json lean-toolchain Solution.lean comparator.json ReportAxioms.lean
cat comparator.json
lean --version
lake --version
date -u '+start %Y-%m-%dT%H:%M:%SZ'

echo
echo "== 1. lake comparator --config=comparator.json"
lake comparator --config=comparator.json
rc1=$?
echo "comparator exit code: $rc1"

echo
echo "== 2. axiom report (lake env lean ReportAxioms.lean)"
lake build Solution 2>&1 | tail -3
lake env lean ReportAxioms.lean > axioms.out 2>&1
rc2=$?
cat axioms.out
echo "axiom report exit code: $rc2"
n_ok=$(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]$" axioms.out)
n_all=$(grep -c "depends on axioms" axioms.out)
echo "theorems with exactly propext, Classical.choice, Quot.sound: $n_ok of $n_all"
grep -q "The registered proof uses the two-horizon and finite-rod force theorems." axioms.out
rc3=$?
date -u '+end %Y-%m-%dT%H:%M:%SZ'

echo
if [ "$rc1" = 0 ] && [ "$rc2" = 0 ] && [ "$rc3" = 0 ] && [ "$n_all" = 3 ] && [ "$n_ok" = 3 ]; then
  echo "RESULT: PASS (comparator accepted no_smooth_balanced_two_charged_rotating_black_holes; axioms as permitted)"
  status=0
else
  echo "RESULT: FAIL (comparator rc=$rc1, axiom report rc=$rc2, dependency check rc=$rc3, axiom lines $n_ok/$n_all)"
  status=1
fi
cd / && rm -rf "$WORK"
exit $status

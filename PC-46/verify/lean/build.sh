#!/bin/bash
# PC-46: build HartleQuadrupole.lean and report the axioms of its theorems.
#
# One-line build, in the task's Lean project (Lean v4.35.0 with the task's prebuilt Mathlib):
#     lake env lean HartleQuadrupole.lean
# This script runs exactly that, in a fresh temporary copy of this directory:
#     bash verify/lean/build.sh        (from the package root; its output is ../check_output_lean.txt)
#
# Environment: the task's Lean image, with Lean v4.35.0 and the prebuilt Mathlib and PhysLean packages under
# /opt/lean-env. lakefile.toml, lake-manifest.json and lean-toolchain are the task's own files (files/lean/ of the
# problem package), unchanged; they point to /opt/lean-env (set LEAN_ENV if it lives elsewhere). No network access is
# needed. HartleQuadrupole.lean is the run's file, unchanged. It imports only Mathlib, not the task's Challenge.lean.
#
# Scope. The file formalises the radial comparison for (23) of proof.md given the reduced ODE system; it does not prove
# exists_regularKerrSource. Its structure RadialBranch takes the TOV, frame-dragging and Hartle radial equations
# (24)-(25), their regular central limits and the matter bounds 0 <= z <= t <= 3c as hypotheses, with c, z, t
# continuous on the whole star (so continuous density profiles only; a positive surface density is allowed). Its
# theorem HartleQuadrupole.RadialBranch.matched_quadrupole concludes J1^2 < -M Q2 from the explicit Schwarzschild
# surface values. It does not cover (30a) or (30c). "Section 4 of the manuscript" in its header comment refers to the
# run's full manuscript (not included); the corresponding text is proof.md, Part II, "Machine-checked radial
# comparison".
#
# Exit code 0 only if Lean exits 0 with no error and no sorry, and the four #print axioms lines at the end of the file
# all report exactly [propext, Classical.choice, Quot.sound].
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
LEAN_ENV=${LEAN_ENV:-/opt/lean-env}
TOOLCHAIN_BIN=$LEAN_ENV/elan/toolchains/leanprover--lean4---v4.35.0/bin
WORK=$(mktemp -d "${TMPDIR:-/tmp}/pc46-lean-XXXXXX")
cp "$HERE"/HartleQuadrupole.lean "$HERE"/lakefile.toml "$HERE"/lake-manifest.json "$HERE"/lean-toolchain "$WORK"/
cd "$WORK"
export PATH="$TOOLCHAIN_BIN:$LEAN_ENV/bin:/usr/bin:/bin" HOME="$WORK" TMPDIR="$WORK" ELAN_HOME="$LEAN_ENV/elan" \
       LANG=C.UTF-8 LC_ALL=C.UTF-8

echo "== inputs (sha256)"
sha256sum HartleQuadrupole.lean lakefile.toml lake-manifest.json lean-toolchain
lean --version
lake --version
date -u '+start %Y-%m-%dT%H:%M:%SZ'

echo
echo "== lake env lean HartleQuadrupole.lean"
lake env lean HartleQuadrupole.lean > lean.out 2>&1
rc=$?
cat lean.out
echo "lean exit code: $rc"
date -u '+end %Y-%m-%dT%H:%M:%SZ'

echo
n_err=$(grep -c ": error" lean.out)
n_sorry=$(grep -c "declaration uses .sorry" lean.out)
n_all=$(grep -c "depends on axioms" lean.out)
n_ok=$(grep -c "^'HartleQuadrupole\.RadialBranch\.[A-Za-z_]*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" lean.out)
echo "error messages: $n_err; declarations using sorry: $n_sorry"
echo "theorems reported with exactly propext, Classical.choice, Quot.sound: $n_ok of $n_all"
grep -q "^'HartleQuadrupole.RadialBranch.matched_quadrupole' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" lean.out
rc_main=$?
if [ "$rc" = 0 ] && [ "$n_err" = 0 ] && [ "$n_sorry" = 0 ] && [ "$n_all" = 4 ] && [ "$n_ok" = 4 ] && [ "$rc_main" = 0 ]; then
  echo "RESULT: PASS (HartleQuadrupole.lean builds; matched_quadrupole and the three other reported theorems use only propext, Classical.choice, Quot.sound)"
  status=0
else
  echo "RESULT: FAIL (lean rc=$rc, error lines $n_err, sorry lines $n_sorry, axiom lines $n_ok/$n_all, matched_quadrupole rc=$rc_main)"
  status=1
fi
cd / && rm -rf "$WORK"
exit $status

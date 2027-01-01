#!/bin/bash
# check.sh OUT : compiles the test files of this directory against the compiled package.  OUT = output directory of ../check.sh (run that first).
# Takes about a minute.  Exit status 0 only if all files compile without error or warning, no forbidden word occurs, and all theorems use the
# three standard axioms only.
set -e -o pipefail
here=$(cd "$(dirname "$0")" && pwd); out=$(cd "${1:?usage: check.sh OUT}" && pwd)
MATHLIB=${MATHLIB:-$here/../../../lean/mathlib4}
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-3} HERE=$here OUT=$out
if [ -f "$here/../../../lean/env.sh" ]; then . "$here/../../../lean/env.sh"; fi      # environment of the run in which the files were written
[ -f "$out/PC4933/Check.olean" ] || { echo "FAILED: no compiled package in $out"; exit 1; }
files="B_restate C_sanity D_example E_controls XcubeAlg XcubePlanes XcubeCode XcubeSectors XcubeFinal XcubeCss GroundStateCss XcubeBFC XcubeBFC2 Ex1 Ex2 Ex3 Ex4 Ey1 Ey3 Ey4 Ey5 Ey6 Neg Neg2 Neg3 Neg4 Unique Basis XCheck XCheck2 CompX LinesX LinesNeg SymmExt Lit13 Lit86 Lit15 LitA2 LitA2conv NoCss GsBasics GsProjectors GsMatrices GsDropped GsPhases GsUniqueAlgebra GsEveryCode GsRealAlgebra GsIsing GsXcubeFinal"
[ "$(ls "$here"/*.lean | wc -l)" = "$(echo $files | wc -w)" ] || { echo "FAILED: the list of files is not complete"; exit 1; }
rm -f "$out/tests.log"; for f in $files; do rm -f "$out/$f.olean" "$out/$f.ilean" "$out/$f.log"; done
if grep -n -w -E 'sorry|sorryAx|admit|axiom|native_decide|unsafe|implemented_by|extern|csimp|opaque|macro|macro_rules|elab|elab_rules|syntax|notation|run_cmd|run_elab|initialize|run_meta|run_tac|by_elab|addDecl|notation3|infix|infixl|infixr|prefix|postfix|simproc|declare_syntax_cat|debug|skipKernelTC|#eval' "$here"/*.lean; then echo "FAILED: forbidden word"; exit 1; fi
cd "$MATHLIB"
lake env bash -c 'cd "$HERE"; export LEAN_PATH=$LEAN_PATH:$OUT
c() { for m in "$@"; do lean -DwarningAsError=true -R "$HERE" -o "$OUT/$m.olean" -i "$OUT/$m.ilean" "$m.lean" > "$OUT/$m.log" 2>&1 || return 1; done; }
# files on one line are compiled one after the other, because they import each other
c B_restate & a1=$!
c Lit13 Lit86 Lit15 & a7=$!
c LitA2 LitA2conv NoCss & a8=$!
( c GsBasics || exit 1; c GsProjectors GsPhases GsUniqueAlgebra & p=$!; c GsMatrices GsDropped && wait $p ) & a9=$!
c C_sanity Unique Basis & a2=$!
( c D_example || exit 1; c E_controls CompX SymmExt LinesX & p=$!; c XcubeAlg XcubePlanes XcubeCode XcubeSectors || exit 1; c XcubeFinal XcubeCss GroundStateCss & q=$!; c XcubeBFC XcubeBFC2 && wait $p && wait $q ) & a3=$!
( c Ey1 Ey3 Ey4 Ey5 ) & a4=$!
c Ex1 Ex2 || exit 1
c Ex3 Ex4 & a5=$!
c Neg Neg2 Neg3 Neg4 & a6=$!
wait $a1 && wait $a2 && wait $a3 && wait $a4 && wait $a5 && wait $a6 && wait $a7 && wait $a8 && wait $a9 || exit 1
c Ey6 & b1=$!
c XCheck & b2=$!
c LinesNeg & b3=$!
c GsEveryCode GsRealAlgebra GsIsing GsXcubeFinal & b4=$!
c XCheck2 && wait $b1 && wait $b2 && wait $b3 && wait $b4' || { for f in $files; do cat "$out/$f.log" 2>/dev/null || true; done; echo "FAILED: a file does not compile"; exit 1; }
for f in $files; do [ -f "$out/$f.olean" ] || { echo "FAILED: $f"; exit 1; }; echo "== $f"; cat "$out/$f.log"; done | tee "$out/tests.log"
n=$(cat "$here"/*.lean | grep -c '^#print axioms')
k=$(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$out/tests.log" || true)
[ "$n" -gt 0 ] && [ "$n" = "$k" ] && [ "$(grep -c 'depends on axioms' "$out/tests.log")" = "$n" ] || { echo "FAILED: unexpected axioms"; exit 1; }
echo "OK: $n theorems, standard axioms only"

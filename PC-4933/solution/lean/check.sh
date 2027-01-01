#!/bin/bash
# check.sh [output directory] : compiles all files of the package and checks the axioms that the main theorems use.
# MATHLIB = a built copy of mathlib4 v4.37.1 (see README.md).  Takes one to two minutes.  Exit status 0 only if every file compiles without
# error or warning, no suspicious word occurs, and the 22 theorems depend on the three standard axioms only.  This finds mistakes; it is no
# protection against a file that is made to deceive (kernel.sh is stronger).
set -e -o pipefail
here=$(cd "$(dirname "$0")" && pwd); out=${1:-$(mktemp -d)}
MATHLIB=${MATHLIB:-$here/../../lean/mathlib4}
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-8} HERE=$here
if [ -f "$here/../../lean/env.sh" ]; then . "$here/../../lean/env.sh"; fi      # environment of the run in which the files were written
mkdir -p "$out/PC4933"; out=$(cd "$out" && pwd); export OUT=$out; rm -f "$out"/PC4933/*.olean "$out"/PC4933/*.ilean "$out/check.log"
if grep -n -w -E 'sorry|sorryAx|admit|axiom|native_decide|unsafe|implemented_by|extern|csimp|opaque|macro|macro_rules|elab|elab_rules|syntax|notation|run_cmd|run_elab|initialize|run_meta|run_tac|by_elab|addDecl|notation3|infix|infixl|infixr|prefix|postfix|simproc|declare_syntax_cat|debug|skipKernelTC|#eval' "$here"/PC4933/*.lean | grep -v 'Check.lean:.*`sorryAx` would'; then echo "FAILED: forbidden word"; exit 1; fi
cd "$MATHLIB"
lake env bash -c 'set -e; cd "$HERE"; export LEAN_PATH=$LEAN_PATH:$OUT
for m in $(cat order.txt); do echo "== $m"; lean -DwarningAsError=true -R "$HERE" -o "$OUT/PC4933/$m.olean" -i "$OUT/PC4933/$m.ilean" "PC4933/$m.lean"; done' | tee "$out/check.log"
names="PTheory.constraint_group_dual PauliCode.selfDual PauliCode.constraint_group_dual PauliCode.constraint_group_dual_braiding PauliCode.braidingTheory_pair
NondegBFC.selfDual NondegBFC.selfDual_rational NondegBFC.constraint_group_dual NondegBFC.constraint_group_dual_rational PTheory.constraint_group_dual_of_compactification PTheory.constraint_group_dual_of_abelian PTheory.constraint_group_dual_of_bounded
LineGroup.sumTranslates_eq_zero_iff LineGroup.exists_sumTranslates_eq PTheory.constraint_group_dual_of_lines
PTheory.exists_pow_trivial_W₁ PTheory.constraint_group_dual_formula PauliCode.CSS.isCompl PTheory.split_parts PauliCode.css_constraint_group_dual PauliSystem.unique_groundState_iff PauliCode.constraint_group_dual_of_groundState"
for m in $names; do grep -q -x -F "'PC4933.$m' depends on axioms: [propext, Classical.choice, Quot.sound]" "$out/check.log" || { echo "FAILED: $m"; exit 1; }; done
n=$(grep -c '^#print axioms' "$here/PC4933/Check.lean")
k=$(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$out/check.log" || true)
[ "$n" -gt 0 ] && [ "$n" = "$k" ] && [ "$(grep -c 'depends on axioms' "$out/check.log")" = "$n" ] || { echo "FAILED: unexpected axioms"; exit 1; }
echo "OK: $n theorems, standard axioms only"

#!/bin/bash
# kernel.sh OUT : two further checks of the compiled package; OUT = output directory of check.sh (run that first).
# (1) leanchecker: Lean's kernel checks all proofs of the package once more.  (2) nanoda, an independent checker, checks the theorems of Check.lean with
# everything they use, down to the axioms (only the three standard ones are permitted).  Both programs are in the Lean 4.37.1 archive.
# Takes about one minute and 300 MB of disk space in OUT.  Exit status 0 only if both succeed.
set -e -o pipefail
here=$(cd "$(dirname "$0")" && pwd); out=$(cd "${1:?usage: kernel.sh OUT}" && pwd)
MATHLIB=${MATHLIB:-$here/../../lean/mathlib4}
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-8} OUT=$out
if [ -f "$here/../../lean/env.sh" ]; then . "$here/../../lean/env.sh"; fi      # environment of the run in which the files were written
[ -f "$out/PC4933/Check.olean" ] || { echo "FAILED: no compiled package in $out"; exit 1; }
names=$(grep '^#print axioms' "$here/PC4933/Check.lean" | sed 's/^#print axioms /PC4933./' | tr '\n' ' '); export names
cat > "$out/nanoda.json" <<JSON
{ "export_file_path": "$out/all.export", "use_stdin": false, "num_threads": 8, "stack_size_bytes": 1073741824,
  "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"], "unpermitted_axiom_hard_error": true,
  "nat_extension": true, "string_extension": true, "pp_declars": [], "pp_to_stdout": true, "print_success_message": true }
JSON
cd "$MATHLIB"
lake env bash -c 'LEAN_PATH=$LEAN_PATH:$OUT leanchecker PC4933' || { echo "FAILED: leanchecker"; exit 1; }
echo "leanchecker: OK"
lake env bash -c 'LEAN_PATH=$LEAN_PATH:$OUT leanexport PC4933.Check -- $names' > "$out/all.export" 2> "$out/export.err" || { cat "$out/export.err"; echo "FAILED: leanexport"; exit 1; }
# leanexport has exit status 0 even if a name does not exist; it then prints a message
[ ! -s "$out/export.err" ] || { cat "$out/export.err"; echo "FAILED: a theorem of Check.lean is not in the compiled package"; exit 1; }
lake env nanoda_bin "$out/nanoda.json"      # prints the axioms that occur, and the number of declarations
echo "nanoda: OK"

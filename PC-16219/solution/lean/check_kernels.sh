#!/bin/bash
# check_kernels.sh: independent check of the final theorems, after `lake build`.
# leanexport writes the theorems listed in ScalarCollapse.lean, with everything on which they depend (also in Mathlib), into one
# text file (about 410 MB); nanoda (a type checker written in Rust) and leanchecker (Lean's kernel) then check this file.
# All three programs are part of the Lean 4.37.1 distribution. Run it in the folder that contains ScalarCollapse.lean.
set -e
mkdir -p kernel_check
THMS=$(sed -n 's/^#print axioms //p' ScalarCollapse.lean)
lake env leanexport ScalarCollapse -- $THMS > kernel_check/final.export
python3 - $THMS <<'PY'
import json, sys
json.dump({"export_file_path": "kernel_check/final.export", "use_stdin": False,
           "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"], "unpermitted_axiom_hard_error": True,
           "num_threads": 4, "nat_extension": True, "string_extension": True, "pp_declars": sys.argv[1:], "pp_to_stdout": True,
           "print_success_message": True, "print_axioms": True}, open("kernel_check/nanoda.json", "w"), indent=1)
PY
nanoda_bin kernel_check/nanoda.json > kernel_check/nanoda.txt     # prints the theorems and the axioms, too
tail -n 1 kernel_check/nanoda.txt
leanchecker --from-export kernel_check/final.export

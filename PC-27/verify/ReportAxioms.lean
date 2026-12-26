import Solution

#print axioms no_smooth_balanced_two_charged_rotating_black_holes
#print axioms PC27.two_horizon_force_positive
#print axioms PC27.finite_rod_forces_positive

open Lean in
run_cmd do
  let dependencies := #[
    (``no_smooth_balanced_two_charged_rotating_black_holes, ``PC27.two_horizon_force_positive),
    (``PC27.two_horizon_force_positive, ``PC27.finite_rod_forces_positive),
    (``PC27.finite_rod_forces_positive, ``PC27.finite_axis_defects_negative)]
  let env ← getEnv
  for (caller, callee) in dependencies do
    let some (.thmInfo info) := env.find? caller | throwError "Missing theorem {caller}"
    unless info.value.getUsedConstants.contains callee do
      throwError "The proof of {caller} does not reference {callee}"
  IO.println "The registered proof uses the two-horizon and finite-rod force theorems."

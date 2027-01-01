import ScalarCollapse.LocMain
import ScalarCollapse.CorollaryC
import ScalarCollapse.General
import ScalarCollapse.TrappedMain
import ScalarCollapse.TrappedNaked
import ScalarCollapse.Naked
import ScalarCollapse.CauchyMain
import ScalarCollapse.CauchyPlain
import ScalarCollapse.CauchyCritMain
import ScalarCollapse.CauchyNaked
import ScalarCollapse.NullInfinity
import ScalarCollapse.NullInfinityAgree
import ScalarCollapse.CauchyFallOff
import ScalarCollapse.CauchyGeodesicComplete
import ScalarCollapse.CauchyEinsteinGeo
import ScalarCollapse.CauchyEinsteinPlain
import ScalarCollapse.EinsteinCurv

/-! For every final theorem: all definitions of this project on which its *statement* depends
(through types and through the values of definitions, never through proofs of theorems). -/

open Lean Elab Command

partial def visit (env : Environment) (n : Name) : StateM (NameSet × Array Name) Unit := do
  let (seen, _) ← get
  if seen.contains n then return
  modify fun (s, a) => (s.insert n, a)
  let some idx := env.getModuleIdxFor? n | return
  let mod := env.header.moduleNames[idx.toNat]!
  unless mod.getRoot == `ScalarCollapse do return
  let some ci := env.find? n | return
  let mut es : Array Expr := #[ci.type]
  match ci with
  | .defnInfo d => es := es.push d.value
  | .opaqueInfo d => es := es.push d.value
  | .inductInfo d =>
    for c in d.ctors do
      if let some cc := env.find? c then es := es.push cc.type
  | _ => pure ()
  for e in es do
    for c in e.getUsedConstants do visit env c
  match ci with
  | .thmInfo _ => pure ()
  | _ => modify fun (s, a) => (s, a.push n)

elab "#statement_deps " ids:ident* : command => do
  let env ← getEnv
  for id in ids do
    let n := id.getId
    let (_, _, defs) := (visit env n).run ({}, #[])
    let mut out := s!"{n}:"
    let mut thms := #[]
    let (seen, _) := ((visit env n).run ({}, #[])).2
    for d in defs do
      let some idx := env.getModuleIdxFor? d | continue
      let mod := env.header.moduleNames[idx.toNat]!
      let isProj := (env.isProjectionFn d)
      let isCtor := match env.find? d with | some (.ctorInfo _) => true | some (.recInfo _) => true | _ => false
      unless isProj || isCtor do out := out ++ s!"\n    {d}  ({mod})"
    for d in seen.toList do
      if let some (.thmInfo _) := env.find? d then
        if let some idx := env.getModuleIdxFor? d then
          let mod := env.header.moduleNames[idx.toNat]!
          if mod.getRoot == `ScalarCollapse && d != n then thms := thms.push d
    out := out ++ s!"\n    theorems used inside definitions or types: {thms}"
    logInfo out

#statement_deps ScalarCollapse.no_blow_up_at_infinity
  ScalarCollapse.complete_development_scatters
  ScalarCollapse.DevOm.complete_scatters
  ScalarCollapse.exists_maximal_development
  ScalarCollapse.unique_development
  ScalarCollapse.critical_naked_singularity_of_data
  ScalarCollapse.critical_data_naked_singularity
  ScalarCollapse.exists_naked_singularity
  ScalarCollapse.smooth_profile_naked_singularity
  ScalarCollapse.naked_singularity_sample
  ScalarCollapse.CauchyDev.complete_scatters
  ScalarCollapse.CauchyCheck.plain_statement
  ScalarCollapse.critical_naked_singularity
  ScalarCollapse.CauchyDev.critical_naked_singularity
  ScalarCollapse.Development.NakedSingularity.not_complete
  ScalarCollapse.Development.NakedSingularity.inextendible
  ScalarCollapse.Development.NakedSingularity.centre_time
  ScalarCollapse.Development.NakedSingularity.last_cone
  ScalarCollapse.Development.NakedSingularity.cones_complete
  ScalarCollapse.CauchyDev.NakedSingularity.not_complete
  ScalarCollapse.CauchyDev.NakedSingularity.inextendible
  ScalarCollapse.CauchyDev.NakedSingularity.centre_time
  ScalarCollapse.CauchyDev.NakedSingularity.centre_time_const
  ScalarCollapse.CauchyDev.NakedSingularity.last_cone
  ScalarCollapse.CauchyDev.NakedSingularity.outgoing_complete
  ScalarCollapse.DevOm.NakedSingularity.critical_data_consequences
  ScalarCollapse.Development.NakedSingularity.centre_time_const
  ScalarCollapse.interpolating_family_naked_singularity
  ScalarCollapse.CauchyDev.interpolating_family_naked_singularity
  ScalarCollapse.DevOm.complete_null_infinity
  ScalarCollapse.DevOm.black_hole_not_complete
  ScalarCollapse.DevOm.hasBlackHole_of_trapped
  ScalarCollapse.DevOm.NakedSingularity.no_black_hole
  ScalarCollapse.DevOm.NakedSingularity.null_infinity_incomplete
  ScalarCollapse.CauchyDev.complete_null_infinity
  ScalarCollapse.CauchyDev.black_hole_not_complete
  ScalarCollapse.CauchyDev.hasBlackHole_of_trapped
  ScalarCollapse.CauchyDev.NakedSingularity.no_black_hole
  ScalarCollapse.CauchyDev.NakedSingularity.null_infinity_incomplete
  ScalarCollapse.DevOm.christodoulou_of_complete
  ScalarCollapse.DevOm.NakedSingularity.not_christodoulou
  ScalarCollapse.CauchyDev.no_blow_up_at_infinity
  ScalarCollapse.CauchyDev.critical_solution_naked_singularity
  ScalarCollapse.CauchyDev.causallyComplete_iff
  ScalarCollapse.CauchyDev.alternative_b_excluded
  ScalarCollapse.CauchyDev.critical_solution_alternative_a
  ScalarCollapse.Einstein.einsteinScalar_iff
  ScalarCollapse.CauchyDev.of_einstein
  ScalarCollapse.CauchyDev.einsteinScalar
  ScalarCollapse.CauchyDev.causalGeodesic_of_geodesic
  ScalarCollapse.CauchyDev.geodesic_of_causalGeodesic
  ScalarCollapse.CauchyDev.alternative_b_excluded_of_einstein
  ScalarCollapse.CauchyCheck.plain_statement_einstein
  ScalarCollapse.Einstein.kretschmann_eq
  ScalarCollapse.CauchyDev.kretschmann_ge
  ScalarCollapse.CauchyDev.NakedSingularity.kretschmann_unbounded

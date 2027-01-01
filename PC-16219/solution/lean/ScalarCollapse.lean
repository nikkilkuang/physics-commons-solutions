import ScalarCollapse.Complete
import ScalarCollapse.General
import ScalarCollapse.Examples
import ScalarCollapse.CriticalMain
import ScalarCollapse.LocMain
import ScalarCollapse.CorollaryC
import ScalarCollapse.Naked
import ScalarCollapse.DataC1
import ScalarCollapse.DataUnique
import ScalarCollapse.DevCentre
import ScalarCollapse.Trapped
import ScalarCollapse.TrappedMax
import ScalarCollapse.DataFamily
import ScalarCollapse.NakedBondi
import ScalarCollapse.TrappedMain
import ScalarCollapse.NakedMax
import ScalarCollapse.TrappedNaked
import ScalarCollapse.CauchyMain
import ScalarCollapse.CauchyPlain
import ScalarCollapse.CauchyExamples
import ScalarCollapse.CauchyCritMain
import ScalarCollapse.CauchyNaked
import ScalarCollapse.NullInfinity
import ScalarCollapse.CheckDefs
import ScalarCollapse.CheckSolution
import ScalarCollapse.CheckConverse
import ScalarCollapse.CheckTests
import ScalarCollapse.CheckOutgoing
import ScalarCollapse.CheckCovered
import ScalarCollapse.CriticalCheckFlat
import ScalarCollapse.CriticalCheckFrw
import ScalarCollapse.CriticalCheckOutside
import ScalarCollapse.CriticalCheckBoundary
import ScalarCollapse.TrappedCheck
import ScalarCollapse.CauchyCheckC
import ScalarCollapse.CauchyCheckPart
import ScalarCollapse.CauchyCheckExamples
import ScalarCollapse.CauchyCheckCrunch
import ScalarCollapse.CauchyCheckSlices
import ScalarCollapse.CauchyCheckUsual
import ScalarCollapse.CauchyCheckIndep
import ScalarCollapse.CauchyCritCheckFlat
import ScalarCollapse.CauchyCritCheckFrw
import ScalarCollapse.CauchyCritCheckOutside
import ScalarCollapse.NullInfinityCheck
import ScalarCollapse.NullInfinityAgree
import ScalarCollapse.NullInfinityCauchy
import ScalarCollapse.CauchyFallOff
import ScalarCollapse.CauchyFallOffCheck
import ScalarCollapse.CauchyGeodesicComplete
import ScalarCollapse.CauchyGeodesicFacts
import ScalarCollapse.CauchyGeodesicCheck
import ScalarCollapse.EinsteinEq
import ScalarCollapse.EinsteinLog
import ScalarCollapse.CauchyEinstein
import ScalarCollapse.CauchyEinsteinConv
import ScalarCollapse.CauchyEinsteinGeo
import ScalarCollapse.CauchyEinsteinPlain
import ScalarCollapse.EinsteinCurv
import ScalarCollapse.EinsteinCheck
import ScalarCollapse.EinsteinCheckMore
import ScalarCollapse.EinsteinCheckSame

/-!
# Complete solutions do not blow up at infinity, and critical solutions are naked singularities

All names are in the namespace `ScalarCollapse`. `STATEMENTS.md` contains the statements of all these theorems
with all definitions on which they depend.

*The problem as posed: Cauchy data on `ℝ³` with the usual fall-off, and future causal geodesic completeness*
(`CauchyGeodesicComplete.lean`; explained in `PROBLEM.md`).
`CauchyDev.alternative_b_excluded`: a future causally geodesically complete solution does not blow up at infinity.
`CauchyDev.critical_solution_alternative_a`: the critical solution of a family that leads from a future causally geodesically
complete solution to a black hole is a naked singularity. Assumed are one fall-off bound for the whole family, and two
standard facts about the initial value problem.
They follow from `CauchyDev.causallyComplete_iff` (for such data completeness of the radial null geodesics is equivalent to
completeness of all future directed causal geodesics) and from the same two theorems for the first notion of completeness,
`CauchyDev.no_blow_up_at_infinity` and `CauchyDev.critical_solution_naked_singularity` (`CauchyFallOff.lean`). These are the
theorems `CauchyDev.complete_scatters` and `CauchyDev.interpolating_family_naked_singularity` below, whose condition on the
data follows from the usual fall-off (`CauchyDev.FallOff.asympFlatWith`).

*Einstein's equations.* The theorems are about functions `r`, `Ω²`, `φ` of two null coordinates that satisfy a reduced system.
`Einstein.einsteinScalar_iff` (`EinsteinEq.lean`): for `C²` functions, off the centre and off the axis of the angular coordinates,
this system, with the equation for `∂_u ∂_v log Ω`, is equivalent to Einstein's equations with a massless scalar field for the
metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)`. `CauchyDev.of_einstein`, `CauchyDev.einsteinScalar`: the two directions for the
developments of Cauchy data. `CauchyDev.causalGeodesic_of_geodesic`,
`CauchyDev.geodesic_of_causalGeodesic`: off the centre the curves in the definition of `CauchyDev.CausallyComplete` are, up to
rotations, the future directed causal geodesics of this metric. `CauchyDev.alternative_b_excluded_of_einstein`: the theorem
`CauchyDev.alternative_b_excluded` from Einstein's equations; `CauchyCheck.plain_statement_einstein`: the theorem on complete
solutions of Cauchy data from Einstein's equations, with all other hypotheses written out. `Einstein.kretschmann_eq`,
`CauchyDev.kretschmann_ge`, `CauchyDev.NakedSingularity.kretschmann_unbounded` (`EinsteinCurv.lean`): if `Ω²` is `C²`, the
Kretschmann scalar of this metric is at least `4 (2m/r³)²`, and so in type (N) it is unbounded near the end of the centre.

In all theorems below "complete", said of a solution, means that the radial null geodesics are complete.

*Complete solutions, `C¹` characteristic data.* `no_blow_up_at_infinity` (a `C¹` solution on all of
`{1 ≤ u ≤ v}`), `complete_development_scatters` (a development with complete ingoing radial null geodesics),
`DevOm.complete_scatters` (the same without assumptions on the signs of `∂_v r`, `∂_u r`, `1 - 2m/r`).

*Families of `C¹` characteristic data.* `exists_maximal_development`, `unique_development` (the maximal
development), `critical_naked_singularity_of_data` (the critical solution of a family is a naked singularity),
`critical_data_naked_singularity` (the same with trapped spheres allowed in all developments),
`exists_naked_singularity`, `smooth_profile_naked_singularity`, `naked_singularity_sample` (for every profile
`ψ ≢ 0` with fall-off of an order `ω > 1/2` there is an amplitude for which the solution is a naked
singularity; the same for smooth profiles with trapped spheres allowed; an explicit profile).

*Complete solutions, Cauchy data on `ℝ³`.* `CauchyDev.complete_scatters`, and `CauchyCheck.plain_statement`
with the hypotheses written out, for functions that are `C²` (`Ω²`: `C¹`) on an open set that contains the
domain, and without the gap in the conclusion.

*Critical solutions, with two standard facts about the initial value problem as hypotheses.*
`critical_naked_singularity` (characteristic data; the facts are proved in `LocMain.lean`),
`CauchyDev.critical_naked_singularity` (Cauchy data on `ℝ³`).

*What a naked singularity in the sense of these definitions is.* `Development.NakedSingularity.*`, `CauchyDev.NakedSingularity.*`: such a
solution is not complete and cannot be extended to the end of the centre; the centre has finite proper time;
the outgoing cones are complete, and the last one reaches infinity. `DevOm.NakedSingularity.critical_data_consequences`
states the same for the critical solution of `critical_data_naked_singularity`.

*In the words of Kehle–Unger* (`NullInfinity.lean`). `interpolating_family_naked_singularity` (characteristic data)
and `CauchyDev.interpolating_family_naked_singularity` (Cauchy data, with the two standard facts as hypotheses):
if the data depend continuously on `t` on compact sets and have a uniform fall-off, the data for `t = 0` have a
complete development, and the maximal development of the data for `t = 1` contains a black hole region
`𝓜 ∖ J⁻(𝓘⁺)`, then the critical solution is not complete, has no black hole region, has an incomplete null
infinity, and is a naked singularity. `*.complete_null_infinity`: a
complete solution with asymptotically flat data has no black hole region, and its null infinity is complete.
`*.black_hole_not_complete`, `*.hasBlackHole_of_trapped`, `*.no_black_hole`, `*.null_infinity_incomplete`: how the
notions are related. `DevOm.christodoulou_of_complete`, `DevOm.NakedSingularity.not_christodoulou`
(`NullInfinityAgree.lean`): the same statements about null infinity with Christodoulou's condition, which speaks of
the affine lengths of ingoing null geodesics.
-/

#print axioms ScalarCollapse.no_blow_up_at_infinity
#print axioms ScalarCollapse.complete_development_scatters
#print axioms ScalarCollapse.DevOm.complete_scatters
#print axioms ScalarCollapse.exists_maximal_development
#print axioms ScalarCollapse.unique_development
#print axioms ScalarCollapse.critical_naked_singularity_of_data
#print axioms ScalarCollapse.critical_data_naked_singularity
#print axioms ScalarCollapse.exists_naked_singularity
#print axioms ScalarCollapse.smooth_profile_naked_singularity
#print axioms ScalarCollapse.naked_singularity_sample
#print axioms ScalarCollapse.CauchyDev.complete_scatters
#print axioms ScalarCollapse.CauchyCheck.plain_statement
#print axioms ScalarCollapse.critical_naked_singularity
#print axioms ScalarCollapse.CauchyDev.critical_naked_singularity
#print axioms ScalarCollapse.Development.NakedSingularity.not_complete
#print axioms ScalarCollapse.Development.NakedSingularity.inextendible
#print axioms ScalarCollapse.Development.NakedSingularity.centre_time
#print axioms ScalarCollapse.Development.NakedSingularity.last_cone
#print axioms ScalarCollapse.Development.NakedSingularity.cones_complete
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.not_complete
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.inextendible
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.centre_time
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.centre_time_const
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.last_cone
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.outgoing_complete
#print axioms ScalarCollapse.DevOm.NakedSingularity.critical_data_consequences
#print axioms ScalarCollapse.Development.NakedSingularity.centre_time_const
#print axioms ScalarCollapse.interpolating_family_naked_singularity
#print axioms ScalarCollapse.CauchyDev.interpolating_family_naked_singularity
#print axioms ScalarCollapse.DevOm.complete_null_infinity
#print axioms ScalarCollapse.DevOm.black_hole_not_complete
#print axioms ScalarCollapse.DevOm.hasBlackHole_of_trapped
#print axioms ScalarCollapse.DevOm.NakedSingularity.no_black_hole
#print axioms ScalarCollapse.DevOm.NakedSingularity.null_infinity_incomplete
#print axioms ScalarCollapse.DevOm.christodoulou_of_complete
#print axioms ScalarCollapse.DevOm.NakedSingularity.not_christodoulou
#print axioms ScalarCollapse.CauchyDev.complete_null_infinity
#print axioms ScalarCollapse.CauchyDev.black_hole_not_complete
#print axioms ScalarCollapse.CauchyDev.hasBlackHole_of_trapped
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.no_black_hole
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.null_infinity_incomplete
#print axioms ScalarCollapse.CauchyDev.no_blow_up_at_infinity
#print axioms ScalarCollapse.CauchyDev.critical_solution_naked_singularity
#print axioms ScalarCollapse.CauchyDev.causallyComplete_iff
#print axioms ScalarCollapse.CauchyDev.alternative_b_excluded
#print axioms ScalarCollapse.CauchyDev.critical_solution_alternative_a
#print axioms ScalarCollapse.Einstein.einsteinScalar_iff
#print axioms ScalarCollapse.CauchyDev.of_einstein
#print axioms ScalarCollapse.CauchyDev.einsteinScalar
#print axioms ScalarCollapse.CauchyDev.causalGeodesic_of_geodesic
#print axioms ScalarCollapse.CauchyDev.geodesic_of_causalGeodesic
#print axioms ScalarCollapse.CauchyDev.alternative_b_excluded_of_einstein
#print axioms ScalarCollapse.CauchyCheck.plain_statement_einstein
#print axioms ScalarCollapse.Einstein.kretschmann_eq
#print axioms ScalarCollapse.CauchyDev.kretschmann_ge
#print axioms ScalarCollapse.CauchyDev.NakedSingularity.kretschmann_unbounded

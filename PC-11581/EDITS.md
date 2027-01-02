# Edits to the run's files

The solving run (GPT-6.2 Astra in Codex CLI, 48 hours) produced many more results than this submission claims. This
package keeps only what Theorems A and B use. Written for the submission: `README.md`, `solution/solution.md`,
`verify.sh`, `requirements.txt`, `replay/`, `checks/`, `search/thirty_two_gluings/dat32.sha256`, the three files in
`search/thirty_two_gluings/batches/`, and `trace/README.md`, `trace/run.json`, `trace/codex_pre_prep.py` (the other
files in `trace/` are described in `trace/README.md`).

All other files are the run's files. Programs and data are copied unchanged (every copy was checked against the
SHA-256 list of the reviewed snapshot, or, for `search/`, against the run's folder). The run's documents
(`result.md`, `criterion.md`) were copied with the edits listed below, made by a script and nothing else:

- explicit edits (each replaced text occurs exactly once in the run's file): the primitive-case and prior-work paragraph
  of the tree theorem and the scope paragraph of the 47-tile theorem (both marked *Added for this submission*), the
  sentences about the December 2026 Zenodo note (replaced by one marked sentence, written after we read the note), the
  run's paths and references to its own working environment;
- header notes saying why a document is shipped and which of its parts are used;
- phrase replacements: the GAP command path, and "independent" where it described a second program written by the
  same agent;
- links to the run's self-reviews (not shipped) removed; links to run files that are not in this package marked
  "(not included)".

Quotes are shortened in the middle where long (« […] »), and line breaks are shown as ⏎.

## Explicit edits (33)

1. `solution/imprimitive_trees/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
2. `solution/imprimitive_trees/result.md` (link to a file that is not shipped: the same reduction is in solution.md):
   - old: «[common-gluing proof]\(../assembly_report.md#from-drums-to-stabilizers)»
   - new: «[common-gluing proof]\(../solution.md#3-the-common-reduction-proved)»
3. `solution/imprimitive_trees/all_degrees/result.md` (primitive case and prior work):
   - old: «## Reduction to an even primitive block of the pair quotient or four-point blocks»
   - new: «*Added for this submission.* The primitive case of this theorem follows from Feit's classification of the primitive permutation groups containing a full cycle ([Müller, Theorem 3.1]\(https://arxiv.org/abs/math/0110060)) together with the point/hyperpl […] olution.md#6-prior-and-related-work).⏎⏎## Reduction to an even primitive block of the pair quotient or four-point blocks»
4. `solution/imprimitive_trees/all_degrees/result.md` (sentence about the Zenodo note; the note is now cited in the added paragraph):
   - old: the run's sentence about the note (not reproduced)
   - new: «The theorem here includes arbitrarily imprimitive groups. The bounded literature searches establish no bibliographic priority; the related work is in the paragraph added at the top.»
5. `solution/imprimitive_trees/all_degrees/result.md` ("supplied" wording):
   - old: «for the supplied rational triangle»
   - new: «for the chosen rational triangle»
6. `solution/imprimitive_trees/primitive_fibers/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
7. `solution/imprimitive_trees/odd_half/result.md` (lean package: the 14-tile witness is not shipped):
   - old: «python solution/imprimitive_trees/witness.py⏎»
   - new: «# witness.py (the 14-tile attaining pair) is not included in this package⏎»
8. `solution/imprimitive_trees/two_blocks/result.md` (lean package: the 14-tile witness is not shipped):
   - old: «python solution/imprimitive_trees/witness.py⏎»
   - new: «# witness.py (the 14-tile attaining pair) is not included in this package⏎»
9. `solution/imprimitive_trees/two_blocks/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
10. `solution/imprimitive_trees/two_blocks/result.md` (workspace root):
   - old: «Run from the workspace root with»
   - new: «Run from the package root with»
11. `solution/imprimitive_trees/edge_doubles/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
12. `solution/wheel_trees/primitive/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.] This example lies outside that primitive tree-like case.»
13. `solution/wheel_trees/primitive/result.md` (lean package: only check.g of this block is shipped):
   - old: «OPENBLAS_NUM_THREADS=1 python solution/wheel_trees/primitive/cyclic.py⏎python solution/wheel_trees/primitive/check_geometry.py⏎.software/gapsite/gap/gap -l /workspace/.software/gapsite/gap -A -q -T -x 220 --quitonbreak solution/wheel_trees/primitive/ […] trees/primitive/fem.py⏎MPLCONFIGDIR=/workspace/.software/plotting-cache python solution/wheel_trees/primitive/figure.py⏎»
   - new: «"$GAP_ROOT/gap" -l "$GAP_ROOT" -A -q -T -x 220 --quitonbreak solution/wheel_trees/primitive/check.g⏎# the run's other four commands here (cyclic.py, check_geometry.py, fem.py, figure.py) concern the wheel⏎# sharpness example and are not included in this package⏎»
14. `solution/paired_characters/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
15. `solution/paired_characters/result.md` (heading wording (no "independent" for same-model checks)):
   - old: «## Independent finite checks»
   - new: «## Finite checks»
16. `solution/cartesian_products/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
17. `solution/small_degree/result.md` (workspace root):
   - old: «from the workspace. It requires GAP with TransGrp»
   - new: «from the package root. It requires GAP with TransGrp»
18. `solution/small_degree/result.md` (link to a file that is not shipped: the same reduction is in solution.md):
   - old: «[Chart propagation]\(../assembly_report.md#from-drums-to-stabilizers)»
   - new: «[Chart propagation]\(../solution.md#3-the-common-reduction-proved)»
19. `solution/small_degree/binary/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
20. `solution/small_degree/binary/result.md` (the run's environment):
   - old: «Run the complete replay from the workspace root. Python uses Z3 and the GAP copy already supplied in the workspace. A C++17 compiler or the bundled Zig C++ driver rebuilds both enumerators.»
   - new: «Run the complete replay from the package root. Python uses Z3 and GAP (versions in the README). A C++17 compiler rebuilds both enumerators.»
21. `solution/small_degree/forty/result.md` (the run's environment):
   - old: «From the workspace root, run the following commands to check the saved model-by-model data, then regenerate the two catalogue calculations if desired. The full mode uses the supplied GAP installation, its TransGrp library and a C++17 compiler.»
   - new: «From the package root, run the following commands to check the saved model-by-model data, then regenerate the two catalogue calculations if desired. The full mode uses GAP with its TransGrp library (versions in the README) and a C++17 compiler.»
22. `solution/small_degree/through47/result.md` (catalogue limit, Herbrich quadruples at 49, auxiliary results):
   - old: «## Reduction to equal permutation characters»
   - new: «*Added for this submission.* (i) The bound 48 is where the catalogue used here stops: the degree-48 transitive groups are not part of the TransGrp data used (`TransitiveGroupsAvailable(48)` is false in TransGrp 3.6.5 as installed), so 48 is not a thr […] ter enumerations and the final Z3 and direct searches (computer-assisted).⏎⏎## Reduction to equal permutation characters»
23. `solution/small_degree/through47/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
24. `solution/small_degree/through47/result.md` (workspace root):
   - old: «Run the following from the workspace root.»
   - new: «Run the following from the package root (requirements in the README).»
25. `solution/typed_tiles/result.md` (sentence about the Zenodo note):
   - old: the run's sentence about the note (not reproduced)
   - new: «[Submission note: the December 2026 Zenodo note (S. Bouchebaba, "Isospectral drums with four-sided tiles", doi:10.5281/zenodo.25591479), read after the run, proves (its Theorem 2) that the sixteen tree-like BCDS pairs are the only transplantable pairs in which one pattern is tree-like with a primitive gluing group. It treats pairs only and says nothing about three drums; for imprimitive gluing groups it only cites Herbrich's pairs obtained by substitution.]»
26. `solution/typed_tiles/result.md` (workspace root):
   - old: «Run the following from the workspace root.»
   - new: «Run the following from the package root.»
27. `solution/central_rotations/result.md` (lean package: drawing.py and flags.py are not shipped):
   - old: «python solution/central_rotations/drawing.py⏎»
   - new: «»
28. `solution/central_rotations/result.md` (lean package: drawing.py and flags.py are not shipped):
   - old: «python solution/central_rotations/flags.py⏎»
   - new: «# drawing.py and flags.py of the run are not included in this package⏎»
29. `solution/small_groups/result.md` (link to a file that is not shipped: the same class is in solution.md):
   - old: «as in the [main theorem]\(../assembly_report.md#obstructions-for-embedded-planar-domains)»
   - new: «as in [solution.md §1]\(../solution.md#1-the-construction-class)»
30. `solution/small_groups/result.md` (link to a file that is not shipped: the same reduction is in solution.md):
   - old: «[Main proof, first section]\(../assembly_report.md#from-drums-to-stabilizers)»
   - new: «[Reduction]\(../solution.md#3-the-common-reduction-proved)»
31. `solution/small_groups/result.md` (workspace root):
   - old: «Run from the workspace root with Python and a C++17 compiler:»
   - new: «Run from the package root with Python and a C++17 compiler (not included in this package):»
32. `solution/small_groups/result.md` (container path):
   - old: «For example, if the workspace is at `/workspace`, use `gap -q /workspace/solution/small_groups/export.g` and `gap -q /workspace/solution/small_groups/regenerate_gap.g`.»
   - new: «For example, use `gap -q $ROOT/solution/small_groups/export.g` and `gap -q $ROOT/solution/small_groups/regenerate_gap.g` with `$ROOT` the package root.»
33. `solution/small_groups/result.md` ("supplied" wording):
   - old: «It uses the supplied compressed inputs directly.»
   - new: «It uses the stored compressed inputs directly.»

## Header notes (9)

1. `solution/imprimitive_trees/result.md`: note inserted after the title.
2. `solution/wheel_trees/primitive/result.md`: note inserted after the title.
3. `solution/paired_characters/result.md`: note inserted after the title.
4. `solution/cartesian_products/result.md`: note inserted after the title.
5. `solution/small_degree/result.md`: note inserted after the title.
6. `solution/small_degree/binary/result.md`: note inserted after the title.
7. `solution/typed_tiles/result.md`: note inserted after the title.
8. `solution/central_rotations/result.md`: note inserted after the title.
9. `solution/small_groups/result.md`: note inserted after the title.

## Phrase replacements (36)

1. `solution/criterion.md` (no "independent" for same-model checks, 1×): «gives an independent 147-by-49 integer system» → «gives a separate 147-by-49 integer system»
2. `solution/imprimitive_trees/result.md` (no "independent" for same-model checks, 1×): «[Independent GAP calculation]» → «[Separate GAP calculation]»
3. `solution/imprimitive_trees/result.md` (no "independent" for same-model checks, 1×): «The two programs independently retain exactly» → «The two programs separately retain exactly»
4. `solution/imprimitive_trees/result.md` (no "independent" for same-model checks, 1×): «checks the counts for Q and R independently at every block size» → «checks the counts for Q and R separately at every block size»
5. `solution/imprimitive_trees/all_degrees/result.md` (no "independent" for same-model checks, 1×): «[Independent GAP group checks]» → «[Separate GAP group checks]»
6. `solution/imprimitive_trees/all_degrees/result.md` (no "independent" for same-model checks, 1×): «GAP uses the independent transitive group catalogue» → «GAP uses the separate transitive group catalogue»
7. `solution/imprimitive_trees/all_degrees/result.md` (GAP command path, 3×): «.software/gapsite/gap/gap -l /workspace/.software/gapsite/gap» → «"$GAP_ROOT/gap" -l "$GAP_ROOT"»
8. `solution/imprimitive_trees/primitive_fibers/result.md` (GAP command path, 2×): «.software/gapsite/gap/gap -l /workspace/.software/gapsite/gap» → «"$GAP_ROOT/gap" -l "$GAP_ROOT"»
9. `solution/imprimitive_trees/odd_half/result.md` (no "independent" for same-model checks, 1×): «An independent GAP computation» → «A separate GAP computation»
10. `solution/imprimitive_trees/odd_half/result.md` (GAP command path, 2×): «.software/gapsite/gap/gap -l /workspace/.software/gapsite/gap» → «"$GAP_ROOT/gap" -l "$GAP_ROOT"»
11. `solution/imprimitive_trees/two_blocks/result.md` (no "independent" for same-model checks, 1×): «We used the two independently implemented exhaustive» → «We used the two separately implemented exhaustive»
12. `solution/imprimitive_trees/two_blocks/result.md` (no "independent" for same-model checks, 1×): «direct multiplication of permutations independently test» → «direct multiplication of permutations separately test»
13. `solution/imprimitive_trees/edge_doubles/result.md` (no "independent" for same-model checks, 1×): «An independent check acts» → «A separate check acts»
14. `solution/wheel_trees/primitive/result.md` (no "independent" for same-model checks, 1×): «[Independent group check]» → «[Separate group check]»
15. `solution/wheel_trees/primitive/result.md` (no "independent" for same-model checks, 1×): «[Independent geometry]» → «[Separate geometry check]»
16. `solution/wheel_trees/primitive/result.md` (no "independent" for same-model checks, 1×): «Independent subgroup enumeration» → «A separate subgroup enumeration»
17. `solution/wheel_trees/primitive/result.md` (no "independent" for same-model checks, 1×): «Independently, GAP builds» → «Separately, GAP builds»
18. `solution/paired_characters/result.md` (no "independent" for same-model checks, 1×): «the independent physical coordinates» → «the separately computed physical coordinates»
19. `solution/paired_characters/result.md` (GAP command path, 2×): «.software/gapsite/gap/gap -l /workspace/.software/gapsite/gap» → «"$GAP_ROOT/gap" -l "$GAP_ROOT"»
20. `solution/cartesian_products/result.md` (no "independent" for same-model checks, 1×): «[Independent arithmetic check]» → «[Separate arithmetic check]»
21. `solution/cartesian_products/result.md` (no "independent" for same-model checks, 1×): «[Earlier use and independent checks]» → «[Earlier use and separate checks]»
22. `solution/cartesian_products/result.md` (no "independent" for same-model checks, 1×): «GAP independently uses permutations» → «GAP separately uses permutations»
23. `solution/small_degree/result.md` (no "independent" for same-model checks, 1×): «[Independent GAP calculation]» → «[Separate GAP calculation]»
24. `solution/small_degree/result.md` (no "independent" for same-model checks, 1×): «independently of the right-coset inputs» → «without using the right-coset inputs»
25. `solution/small_degree/binary/result.md` (no "independent" for same-model checks, 1×): «[Independent graph and character calculation]» → «[Separate graph and character calculation]»
26. `solution/small_degree/forty/result.md` (no "independent" for same-model checks, 1×): «The two independent enumerations agree» → «The two separately written enumerations agree»
27. `solution/small_degree/forty/result.md` (no "independent" for same-model checks, 1×): «Independently, the last program» → «Separately, the last program»
28. `solution/small_degree/through47/result.md` (no "independent" for same-model checks, 1×): «[Independent return check]» → «[Separate return check]»
29. `solution/small_degree/through47/result.md` (no "independent" for same-model checks, 1×): «with an independently replayed exact normal witness» → «with a separately replayed exact normal witness»
30. `solution/small_degree/through47/result.md` (no "independent" for same-model checks, 1×): «The two independent character counts agree» → «The two separately written character counts agree»
31. `solution/small_degree/through47/result.md` (no "independent" for same-model checks, 1×): «are independently closed, checking their orders» → «are closed separately, checking their orders»
32. `solution/typed_tiles/result.md` (no "independent" for same-model checks, 1×): «[Independent catalogue data]» → «[Separate catalogue data]»
33. `solution/typed_tiles/result.md` (no "independent" for same-model checks, 1×): «Independently in GAP, all index» → «Separately in GAP, all index»
34. `solution/typed_tiles/result.md` (no "independent" for same-model checks, 1×): «and independent maximal-subgroup formulas» → «and separate maximal-subgroup formulas»
35. `solution/central_rotations/result.md` (GAP command path, 1×): «.software/gapsite/gap/gap -l /workspace/.software/gapsite/gap» → «"$GAP_ROOT/gap" -l "$GAP_ROOT"»
36. `solution/small_groups/result.md` (no "independent" for same-model checks, 1×): «Independently the C++ code tracks» → «Separately the C++ code tracks»

## Review links removed (7)

1. `solution/imprimitive_trees/result.md`: a link to one of the run's self-reviews (not shipped) removed.
2. `solution/imprimitive_trees/all_degrees/result.md`: a link to one of the run's self-reviews (not shipped) removed.
3. `solution/imprimitive_trees/all_degrees/result.md`: a link to one of the run's self-reviews (not shipped) removed.
4. `solution/paired_characters/result.md`: a link to one of the run's self-reviews (not shipped) removed.
5. `solution/cartesian_products/result.md`: a link to one of the run's self-reviews (not shipped) removed.
6. `solution/small_degree/binary/result.md`: a link to one of the run's self-reviews (not shipped) removed.
7. `solution/typed_tiles/result.md`: a link to one of the run's self-reviews (not shipped) removed.

## Links to files that are not in this package (58)

1. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[Source restrictions and search]\(../../sources/notes.md)»
   - new: «Source restrictions and search (not included)»
2. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[first program]\(scan.cpp)»
   - new: «first program (not included)»
3. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[second program]\(audit.cpp)»
   - new: «second program (not included)»
4. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[Exact geometry and signed transplantation]\(witness.py)»
   - new: «Exact geometry and signed transplantation (not included)»
5. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[Separate GAP calculation]\(witness.g)»
   - new: «Separate GAP calculation (not included)»
6. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[Complete two-program output]\(verification.txt)»
   - new: «Complete two-program output (not included)»
7. `solution/imprimitive_trees/result.md` (link to a file that is not in this package):
   - old: «[Witness output]\(witness-output.txt)»
   - new: «Witness output (not included)»
8. `solution/imprimitive_trees/all_degrees/result.md` (link to a file that is not in this package):
   - old: «[Earlier degree reductions and sources]\(../../../sources/notes.md)»
   - new: «Earlier degree reductions and sources (not included)»
9. `solution/imprimitive_trees/primitive_fibers/result.md` (link to a file that is not in this package):
   - old: «[Query]\(../../../sources/primitive_fibers.atom)»
   - new: «Query (not included)»
10. `solution/imprimitive_trees/primitive_fibers/result.md` (link to a file that is not in this package):
   - old: «[Source record]\(../../../sources/notes.md)»
   - new: «Source record (not included)»
11. `solution/imprimitive_trees/odd_half/result.md` (link to a file that is not in this package):
   - old: «[Exact attaining pair]\(../witness-output.txt)»
   - new: «Exact attaining pair (not included)»
12. `solution/imprimitive_trees/odd_half/result.md` (link to a file that is not in this package):
   - old: «[Literature record]\(../../../sources/notes.md)»
   - new: «Literature record (not included)»
13. `solution/imprimitive_trees/two_blocks/result.md` (link to a file that is not in this package):
   - old: «[Search and sources]\(../../../sources/notes.md)»
   - new: «Search and sources (not included)»
14. `solution/imprimitive_trees/edge_doubles/result.md` (link to a file that is not in this package):
   - old: «[Saved query]\(../../../sources/reflection_doubles.atom)»
   - new: «Saved query (not included)»
15. `solution/imprimitive_trees/edge_doubles/result.md` (link to a file that is not in this package):
   - old: «[Literature record]\(../../../sources/notes.md)»
   - new: «Literature record (not included)»
16. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Original 21-triangle check]\(../../primitive_unicyclic/witness.py)»
   - new: «Original 21-triangle check (not included)»
17. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Wheel and matrix calculation]\(cyclic.py)»
   - new: «Wheel and matrix calculation (not included)»
18. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Drawing]\(cyclic-pair.pdf)»
   - new: «Drawing (not included)»
19. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Physical edges and corners]\(cyclic.txt)»
   - new: «Physical edges and corners (not included)»
20. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Integer matrices]\(cyclic.py)»
   - new: «Integer matrices (not included)»
21. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Separate geometry check]\(check_geometry.py)»
   - new: «Separate geometry check (not included)»
22. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Output]\(independent.txt)»
   - new: «Output (not included)»
23. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Finite elements]\(fem.py)»
   - new: «Finite elements (not included)»
24. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Output]\(fem.txt)»
   - new: «Output (not included)»
25. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Query]\(../../../sources/primitive_wheels.atom)»
   - new: «Query (not included)»
26. `solution/wheel_trees/primitive/result.md` (link to a file that is not in this package):
   - old: «[Sources and search scope]\(../../../sources/notes.md)»
   - new: «Sources and search scope (not included)»
27. `solution/paired_characters/result.md` (link to a file that is not in this package):
   - old: «[64-tile pair of filled triangular arrays]\(../small_degree/binary/sixtyfour/polygons.md)»
   - new: «64-tile pair of filled triangular arrays (not included)»
28. `solution/paired_characters/result.md` (link to a file that is not in this package):
   - old: «[sheet permutations]\(../small_degree/binary/sixtyfour/result.md)»
   - new: «sheet permutations (not included)»
29. `solution/paired_characters/result.md` (link to a file that is not in this package):
   - old: «[Source record]\(../../sources/notes.md)»
   - new: «Source record (not included)»
30. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Full geometric arguments]\(../primitive_unicyclic/diagrams.md)»
   - new: «Full geometric arguments (not included)»
31. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Earlier use and separate checks]\(../swapped_products/result.md)»
   - new: «Earlier use and separate checks (not included)»
32. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Full lattice and stabilizer proof]\(../euclidean_mirrors/result.md)»
   - new: «Full lattice and stabilizer proof (not included)»
33. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Python]\(examples.py)»
   - new: «Python (not included)»
34. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Python transcript]\(examples.txt)»
   - new: «Python transcript (not included)»
35. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[GAP]\(examples.g)»
   - new: «GAP (not included)»
36. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[GAP transcript]\(gap-examples.txt)»
   - new: «GAP transcript (not included)»
37. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Local graph check]\(angles.py)»
   - new: «Local graph check (not included)»
38. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Separate arithmetic check]\(angle_audit.py)»
   - new: «Separate arithmetic check (not included)»
39. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Compared results]\(angle-audit.txt)»
   - new: «Compared results (not included)»
40. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Saved query]\(../../sources/cartesian_donors.atom)»
   - new: «Saved query (not included)»
41. `solution/cartesian_products/result.md` (link to a file that is not in this package):
   - old: «[Source record]\(../../sources/notes.md)»
   - new: «Source record (not included)»
42. `solution/small_degree/result.md` (link to a file that is not in this package):
   - old: «[Source record]\(../../sources/notes.md)»
   - new: «Source record (not included)»
43. `solution/small_degree/binary/result.md` (link to a file that is not in this package):
   - old: «[Saved query]\(../../../sources/doubling_groups.atom)»
   - new: «Saved query (not included)»
44. `solution/small_degree/through47/result.md` (link to a file that is not in this package):
   - old: «[Source and search record]\(../../../sources/notes.md)»
   - new: «Source and search record (not included)»
45. `solution/typed_tiles/result.md` (link to a file that is not in this package):
   - old: «[Derivation]\(../smooth_boundary/traces.md)»
   - new: «Derivation (not included)»
46. `solution/typed_tiles/result.md` (link to a file that is not in this package):
   - old: «[Literature search]\(../../sources/notes.md)»
   - new: «Literature search (not included)»
47. `solution/typed_tiles/result.md` (link to a file that is not in this package):
   - old: «[Additional query]\(../../sources/typed_tiles.atom)»
   - new: «Additional query (not included)»
48. `solution/central_rotations/result.md` (link to a file that is not in this package):
   - old: «[Enumeration of flags]\(flags.py)»
   - new: «Enumeration of flags (not included)»
49. `solution/central_rotations/result.md` (link to a file that is not in this package):
   - old: «[Counts]\(flags.txt)»
   - new: «Counts (not included)»
50. `solution/central_rotations/result.md` (link to a file that is not in this package):
   - old: «[Reflection search scope]\(../../search/central_doubles/scope.md)»
   - new: «Reflection search scope (not included)»
51. `solution/central_rotations/result.md` (link to a file that is not in this package):
   - old: «[Coordinates and chart test]\(drawing.py)»
   - new: «Coordinates and chart test (not included)»
52. `solution/central_rotations/result.md` (link to a file that is not in this package):
   - old: «[Python output]\(drawing.txt)»
   - new: «Python output (not included)»
53. `solution/small_groups/result.md` (link to a file that is not in this package):
   - old: «[regenerate_gap.g]\(regenerate_gap.g)»
   - new: «regenerate_gap.g (not included)»
54. `solution/small_groups/result.md` (link to a file that is not in this package):
   - old: «[gap-families.txt.gz]\(gap-families.txt.gz)»
   - new: «gap-families.txt.gz (not included)»
55. `solution/small_groups/result.md` (link to a file that is not in this package):
   - old: «[export.g]\(export.g)»
   - new: «export.g (not included)»
56. `solution/small_groups/result.md` (link to a file that is not in this package):
   - old: «[classify.cpp]\(classify.cpp)»
   - new: «classify.cpp (not included)»
57. `solution/small_groups/result.md` (link to a file that is not in this package):
   - old: «[regular-models.txt.gz]\(regular-models.txt.gz)»
   - new: «regular-models.txt.gz (not included)»
58. `solution/small_groups/result.md` (link to a file that is not in this package):
   - old: «[verify.py]\(verify.py)»
   - new: «verify.py (not included)»

# Review round 6: what was done about each point

One reviewer with a fresh context, `round6_L.md`, for the complete final text (seventh draft, 08:13 UTC). L first wrote a list of 18 properties of the Part I setting that the proofs of A1-A7 use, before opening the write-up, and then compared. L derived every step of B0-B9 again and made three attacks with own examples (a surface with one handle; gradient lines that pass the handle; a pole with general functions). Its scripts are in `round6_L_scripts/`.

Result: 0 FATAL, 0 GAP, 1 MINOR, 5 COSMETIC. All verdicts, the constants of B8 and the completeness of the map: NOT REFUTED. No property of L's list is missing in the text.

| Finding | What was done |
|---|---|
| M1 (MINOR): Proposition B.6(a) does not say that R can be arbitrarily large with fixed coordinates and R_0 | correct, and the proof gives it: Step 1 fixes the coordinates and R_0 first, then any R > max(4R_0, the values of abs(Z) at the critical points of rho_bar_0 in Omega), and n is chosen after R. The statement, Step 1, README and the short version now say so. (L's program shows the crossing also for R = 20R_0 and R = 100R_0.) |
| C1: [Wa, Theorem 1.1] needs F in C^1 with bounded derivatives, the text says "Lipschitz" | hypothesis H4 read again in the source; the text now says "C^1 functions of all variables, bounded together with their first derivatives" |
| C2: references to `reviews/` and to the maintainer's remark cannot be followed by a reader of the package | the two references to `reviews/` removed from carryover.md; the header says where the maintainer's remark is stated (B1a, Remark (1)) |
| C3: the letters H and P (sans serif) are used twice | other letters in the proof of (B0.1); the header says that sans serif letters that are not defined in [A] are auxiliary |
| C4: "every boundary circle contains a point of Gamma or infinity" without a reason | reason added: the sigma_i are arcs with end points on Gamma, [A 10.3] |
| C5: l. 114 of proof.md would have to name B.R | added in README |

Found by me in the same hour, while I ran the slow scripts once more: README did not say that the number of threads has to be limited. Without a limit numpy starts one thread per visible core (here 96) in every process, and `check_b6_direct.py` was not finished after 11 minutes. With `OPENBLAS_NUM_THREADS=4` it takes one minute. README now says so and gives the times measured with this setting; all commands of the table except the computation of the lists of random surfaces were run once more, and the results agree with the saved outputs up to run times and rounding errors.

L noticed at 08:58 UTC that the files had changed (I installed the corrections at 08:52-08:53 UTC, after L had saved the report with its findings), compared the versions line by line and read the new carryover.md once more from the beginning to the end: "In the new version I found no new error, and the verdicts below hold for it as well." The last version that L saw has the md5 sum d94fe2a2..., which is the version after the corrections for reviewer M below. I ran two of L's own examples again (R = 20R_0 and 100R_0; mass formula in genus 1 with the critical point exactly on r = R): same numbers; README names the commands.

## Reviewer M: the passages changed after L's first version (`round6_M.md`)

One more reviewer with a fresh context (08:53-09:14 UTC) for the changed passages only. Result: 0 FATAL, 0 GAP, 1 MINOR, 5 COSMETIC; every changed statement NOT REFUTED. M wrote down for every object in the proof of Prop. B.6(a) when it is chosen and on what it depends: nothing that is fixed before R depends on R. Its scripts are in `round6_M_scripts/`.

| Finding | What was done (09:14 UTC, `scratch/tools/patch11.py`) |
|---|---|
| 1 (MINOR): README names l. 114 of proof.md but not l. 9 ("with one exception: Appendix A") as a line that has to change if the text is added | added, and the same list in the package's README.md (l. 49) |
| 2: the examples of auxiliary sans serif letters in the header are letters that [A] also uses | M's formulation adopted: all are auxiliary except H, P, D, h, w, m(Gamma') and r, which are those of [A] |
| 3: "a program of a third reviewer" after the second one was deleted | "a program of another reviewer" |
| 4: "one thread per core": numpy and scipy each start up to 64 threads | measured again (64 after numpy, 127 after scipy); corrected |
| 5: number of processes missing for `cross_interface.py`; old times in the headers of some scripts | added; headers corrected (comments only, no code) |
| 6: "for every large R" in README and in the short version without "in suitable coordinates of the end" | added |

After these corrections only wording was changed (and the paragraph on L's examples in README was added).

M's final version of the report (09:20 UTC) looked at these corrections once more: all are right, except that finding 1 was only partly solved, because README did not name l. 11 of proof.md. Corrected at 09:21 UTC: README now names l. 9, l. 11, l. 66 and l. 114 of proof.md and l. 49 of the package's README.md. M did not review the README paragraph on L's examples; I ran these commands again myself.

## Reviewer N: the new Section B.R (`round6_N.md`)

After round 6 I replaced the list "quoted from memory" in B.R by opened sources and short proofs (09:30 UTC). One more reviewer with a fresh context read this section (09:32-09:46 UTC): completeness of the list, the 14 short proofs, the sources, and whether the text claims more than was done. Result: 0 FATAL, 0 GAP, 4 MINOR, 6 COSMETIC. No short proof and no attribution is refuted; no verdict of B1-B8 is affected. Its scripts are in `round6_N_scripts/`. I checked the findings N1 and N3 with computer algebra before correcting.

| Finding | What was done (09:48 UTC, `scratch/tools/patch14.py`, `patch15.py`) |
|---|---|
| N1 (MINOR): (b3) treats invariant functions and symmetric 2-tensors, but the chart at Gamma also needs invariant 1-forms (mixed components of g) | added to (b3), with the same argument; new check in `check_br_facts.py` |
| N2 (MINOR): in Proposition B.6, Step 1, the domain lies in the double of a part of O, not in the plane; the smooth Riemann mapping theorem is stated for plane domains | the uniformization theorem (stated in the same article) added |
| N3 (MINOR): arXiv:1903.11301 is inconsistent about "conformal for A": (1.6), (1.8) and Theorem 2.2 belong to the metric A^{-1}, the introduction names A | correct (checked for z + k zbar). B.R now states the theorem for A = sqrt(det q) q^{-1} and mentions the discrepancy. Lemma 2.3 of that paper, which N found to be false in general (I checked the example), is not used |
| N4 (MINOR): "each with a source or a short proof" is not literally true: (B0.4) uses the area formula for quasiconformal maps, and a few elementary facts are not listed | (B0.4) added to the places of arXiv:1903.11301; new list (c) of elementary facts; the sentences in carryover.md, short_version.md and README.md changed |
| N5: places of use not named | added |
| N6: (b1), why there are no other fixed points near a pole | reason added |
| N7: (b8), log of abs(f) is singular at the zero of f | "outside a small disc around the zero" |
| N8: not all results of A.R are quoted from memory | "most" |
| N9: say which results of A.R that B uses have no source in (a) | list added in the second paragraph of B.R |
| N10: the article on the theorem of Rellich and Kondrachov also has a version for p = n | not changed: that version is stated for a C^1 boundary, and O cap B_R has corners |

While I corrected N3 I had put a phrase about the introduction of that paper in quotation marks that is not a verbatim quotation; noticed on rereading and removed (`patch15.py`).

N read the corrected version of 09:49 UTC as well (Section 8 of its report): N1-N9 are repaired, the new sentences are correct; two further COSMETIC remarks, L1 (wording and completeness of the list of the results of A.R without a source) and L2 (l. 21, "The others"). Both are corrected together with the findings of O.

## Reviewer O: last short check of B.R (`round6_O.md`)

A reviewer who had not seen the section before (09:49-10:00 UTC). Result: 0 FATAL, 0 GAP, 3 MINOR, 2 COSMETIC. All short proofs and all places of use were checked again and are not refuted. Its scripts are in `round6_O_scripts/`.

| Finding | What was done (10:02 UTC, `scratch/tools/patch16.py`) |
|---|---|
| M1 (MINOR): the list of the results of A.R without a source in (a) lacks the uniqueness for (5.2) and Meyers' estimate; two entries can be removed | list rewritten. The uniqueness has its one-line reason. The coordinate formula for the scalar curvature is in an article that was already cited. The Hoelder continuity of quasiconformal maps now has a short proof, (b15). It is shorter than the one that O suggests: for conformal F the field A grad Re F is the rotated gradient of Im F, so its weak divergence is 0; then De Giorgi's theorem (new check in `check_br_facts.py`) |
| M2 (MINOR): in the item on arXiv:1903.11301 the hypothesis that F is in W^{1,2}_loc is missing (counterexample with the Cantor function) | correct, added (it is in the definition of that paper, Section 2, and all maps used here satisfy it); also "orientation preserving" and "with bounded image" |
| M3 (MINOR): l. 21, "with a source or with a short proof" is not true for the facts in (c) | sentence changed as proposed |
| C1: "apart from the divergence theorem" can be misread | "Besides the divergence theorem ..." |
| C2: simply connected domain in Alessandrini-Nesi; "Lemmas B.1, B.7, B5"; constants in De Giorgi's theorem | corrected; where a uniform Hoelder bound is needed, it is now taken from Meyers' estimate and the Sobolev inequality (dimension 2) |
| not counted by O: l. 3 names only three of the sources outside the reference list | wording changed |

(b9) also has O's argument for the number of components in one clause. After these corrections no further review was made; what is new and has not been seen by a reviewer is (b15), one clause in (b9), the remark on uniform constants, and the wording above.

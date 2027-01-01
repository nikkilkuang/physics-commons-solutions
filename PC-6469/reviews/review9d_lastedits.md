> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 9d: short check of the last edits

Date 2027-01-01. Start 11:33:45 UTC (`date -u`). End: see last line.

## Verdict
No fatal error and no must-fix item found. All numbers in the edited sentences that I compared agree with the stored outputs, and my own recomputation of the three colder K103b solutions reproduces them. Two sentences are wider than what is proved (S1, S2), a definition has a gap (S3), status.json counts the lines differently from the text (S4), and the word "slightly" in Sec. 0 item 2 is wrong (m4).

## FATAL
None found.

## MUST FIX
None found.

## SHOULD FIX
**S1. Sec. 5.1, Prop. 5, last clause: "so no thin Saturn is in thermal equilibrium with abs(Omega_i) <= 1".** Too wide. The proof treats only orbits of d_phi1 in the plane theta=pi/2 (circles in a rotation plane). For off-plane and helical orbits around a hole Sec. 5.1 itself has only a random scan [N], and for non-circular shapes around a hole nothing. README and Sec. 0 item 3 are restricted correctly; the proposition is not. The same holds for "no thin Saturn is a local entropy maximum" in the paragraph "Local maxima" and for "any Kerr-AdS5 hole" (the set-up says non-extremal).
Replacement: "**Proposition 5.** A thin circular ring in equilibrium in a rotation plane around any non-extremal Kerr-AdS5 hole has abs(Omega_ring)>1. In particular the conditions 'common T, common Omega_i' and 'abs(Omega_i) <= 1' cannot be met together by a thin Saturn of this kind." In "Local maxima": "... Lemma 1(c) applies and no thin Saturn of this kind is a local entropy maximum".

**S2. Sec. 2, summary sentence after (ii): "a horizon component with abs(Omega_i)>1 is never a local entropy maximum is [P] for regular members".** With the new definition of *regular* this no longer follows from Lemma 1 as written: if J_{c,1}=0 on the whole family, a regular member contains a hole that is dragged by the ring, in general with Omega_{c,1} != 0, and for this component (c) is void (whether abs(Omega_{c,1})>1 occurs there I did not check). Lemma 1 itself carries the restriction, this sentence does not.
Replacement: "... is [P] for regular members and components whose J_{I,i} varies in the family, and [A] at folds ...".
The same restriction is missing in Sec. 0 item 1 ("A maximum at a regular member has common T, Omega_i and abs(Omega_i) <= 1 for all components"); add "(for Omega_i: all components whose J_i varies in the family)".

**S3. Sec. 2, families with common T and Omega_i: "*regular* means that the map to the totals (S,J1,J2) has full rank".** The left-out rule is given only for J_{I,i}. For the equilibrium Saturns with Omega_2=0 (188 of the 308 solutions) J_2=0 on the whole family, so this map never has full rank and no member would be regular.
Replacement: "... the map to the totals (S,J1,J2) has full rank, a J_i that vanishes on the whole family again being left out; ...".

**S4. status.json, open issue "Cold ends".** It says 17 two-spin ring lines and "13 ... of them" continued; Sec. 6.4 and cold_weak.txt say 18 lines and 14 continued. The difference is the line (1.03,0.7), but at the coldest solution inside the cut S/S* rises there too (0.670 at kappa=0.742, 0.676 at 0.699), so the sentence in status.json is wrong as worded.
Replacement: "on 18 two-spin ring lines and 14 Saturn lines the largest S/S* is at the coldest solution inside the accuracy cut (...). Less accurate solutions continue 14 and 10 of them to lower kappa (by up to 20 % and 35 %) and raise S/S* by at most 0.013; on (1.03,0.7) they show the maximum; beyond that ...".

## MINOR
**m1. cold_weak.py docstring and Sec. 6.4 "less accurate solutions (0.01<z<0.1, cold_weak.py)".** The script uses `weak=True` of tables6.py, which also cuts at a surface-gravity error of 1e-3 and at a conical defect and follows a path only up to the first failure. So it does not list all solutions with z<0.1: the third colder solution of K103b (kappa=0.6004, xi^2=0.0855, error of kappa 2.6e-3, z=0.088) is missing in cold_weak.txt, while the text quotes it, so a reader finds only two of the three. Add to docstring and text: "and error of the surface gravity below 10^-3"; and for (1.03,0.7): "three colder solutions of run K103b (xi^2=0.01-0.09; the third has an error of the surface gravity of 2.6e-3 and is not in cold_weak.txt)".

**m2. Sec. 5.2, "check_prop6.py checks the formulas".** Part (a) checks them only in pure AdS (sympy), not around a hole. Replacement: "checks the formulas in pure AdS and, ...". The count is right: the printed minimum of (S*-S_c-S_r)/S_r leaves out 2418 of the 285265 equilibria with delta_r<1e-9 E_c, but I find no violation among these either.

**m3. Sec. 6.4, "because S and J1 bend over near the maximum of the ratio".** On (1.03,0.7) S has a maximum (26.95 at kappa=0.666) and J2 has one (1.283 at 0.699), but J1 goes on growing to the coldest stored solution (153.7, 158.9, 164.7, 168.6, 170.1, 170.5 at kappa=0.699, 0.666, 0.629, 0.600, 0.592, 0.585); only its slope stops increasing. A reader could take the sentence as a turn of J1, which would contradict the growth of J1 assumed elsewhere (Lemma 5). Replacement: "because S and J2 pass a maximum near the maximum of the ratio (J1 keeps growing) and low degrees overshoot".

**m4. Sec. 0 item 2, "(a helical one can have the other abs(Omega_i) slightly below 1)".** "Slightly" is taken from the single example (0.99678, -1.00650) of Sec. 4.1 and is not true in general. With the functions of check_helical.py I find, in 362 random helical equilibria (R_i from 0.03 to 30), 30 % with one abs(Omega_i)<1 and values down to 0.78, e.g. winding (1,1), R=(0.138,0.706): Omega=(0.817,-1.464); winding (1,5), R=(2.06,0.032): Omega=(1.073,-0.777) (both confirmed with exact derivatives, h/v.py). max abs(Omega_i)>1 holds in all of them, so the main statement is not touched. Replacement: "(a helical one can have the other abs(Omega_i) below 1; down to 0.78 in a random sample)", or simply delete "slightly".


## Checked
1. README "Claim type" bullet 2, both table rows, Sec. 0 items 2 and 3 against Secs. 4.1, 4.2, 5.1, 5.2 (read, dilation argument and dominant-energy argument followed by hand). "Other shapes in AdS5: at least one abs(Omega_i)>1" is supported by "Strings of any shape" in 4.1 (closed C^2 string, rigid rotation, leading order, no hole); "S<S* for any fixed shape in the limit of zero thickness" by the last paragraph of 4.2 (leading order).
2. Sec. 6.4: every number of the named sentences against cold_weak.txt and cold_extrap.txt (14 of 18, 2-20 %, 0.013, the 6 and the 4 lines, 17 lines, 0.709/0.702/0.695, 0.741/0.719/0.696, 16 and 5 back tests, +0.032/-0.0002, the (1.03,0.7) numbers): agree. 18 marks counted in the table of 6.4. K103b recomputed from the jsonl file with Phi=4.6583 at kappa=0.6988 and three interpolations of S(kappa): S/S*=0.6702, 0.6558, 0.6406 at kappa=0.6660, 0.6287, 0.6004 (text: 0.670, 0.656, 0.641), E=172.2, 178.1, 182.0; 0.6758 at 0.6988. Agree.
3. Sec. 6.5: 10 of 14, 6-35 %, 0.010, 5 lines with 0.002-0.008, 4 lines without solutions, (vii): agree with cold_weak.txt and cold_extrap.txt; 13 lines marked ">=" in the table plus the extra line = 14. Extra line (1.1198-1.1200, kappa 1.334-3.000, 0.494, E=9.88, 0.486): agrees with tables6.txt.
4. Lemma 1 (a), (b), (c) and proof with the new definition: correct, also with J_{c,1}=0 on the whole family (T: exchange of energy; Omega_2: exchange of J_2; Omega_1: ring and gas only). The sentences around it need S2 and S3.
5. check_prop6.py read and rerun in a copy with counters: 142654+142611=285265 equilibria, 149500 with r_+<0.7, both signs of J_2r (random), no violation. Agrees with the text except m2.

## Not checked
Accuracy of the stored solutions; cold_weak.py was read but not rerun, cold_extrap.py was not read, only its stored output was compared; the code of review 9c for abs(Omega_c,i)>1; the first two estimates in "The cold ends" (linear continuation, holes with similar charges); Secs. 6.1-6.3, 6.6, 6.7; the references.

Scripts: scratch/r9d (k/k.py, p6/cp6.py, lin.py, h/h.py).
End: Fri Jan  1 11:38:33 UTC 2027

# Review F_2: Theorem F and Corollary F1 (sections F.1, F.3-F.6)

Reviewed text: `solution/parts/F_global_rings.md`, version with md5 `6e5ff0a3a65ea3086f327929d22d04c8` (2026-12-30 11:52). Proposition F2 and Lemma F4 were taken as given, as instructed.
I did not read log.md, plan.md or the other reviews. My tests are in `scratch/review_F1/` (nothing else was modified).

## (a) Verdict

**Correct after minor fixes.** Given F2 and F4, I found no gap in the proof of Theorem F (both parts) or of Corollary F1. There is one wrong number in the table of F.5 (the conclusion drawn from the table survives), and there are several
inaccurate or incomplete statements about scope. The assumption (R2) can be weakened a lot in part 1, and Corollary F1 (I) can be made stronger with a second reflection.

## (b) The eight items

### 1. Definition (R1)-(R3), and tests against known solutions

*Is it fair?* Yes for a single U(1)^2-symmetric ring with a C^infinity horizon. Remarks:
 * "At finite distance" in (R3) has to be read as "from a point of A_- \ H". From the horizon itself the distance is infinite (the text says so in F.3 (iii)), so a literal reading makes the definition empty (issue 1).
 * The strong restriction is C^infinity at the horizon. For BTZ x S^2 with Lambda<0 the mode (P2) with l=2 satisfies (n+1)(n+2)=12/H-3, so 0<n<1 for all H<2.4 (B^2/|Lambda|>15/8). Unless the amplitude of this (even) mode happens to vanish, a ring with such a throat is not even C^1 at the horizon, so the theorem is silent about the generic case. F.6 (f) says this only vaguely.
 * (R2) is an unproved assumption for AdS5. The text says so, but the sentence "there is none in global AdS5" does not (issue 2).

*Is it empty or trivial?* Not as far as I can see. The hypothesis excludes nothing by itself: at Lambda=0 rings with all these properties exist.

*Tests against exact solutions (Lambda=0, where the argument must not give a contradiction):*
 * BTZ x S^2 at Lambda=0 (H=4/3), own code (`t_lambda0.py`): at n=2 there are non-gauge odd modes, for lambda=0 and for lambda=1 with both signs of h. So dipole/BPS rings are allowed. At n=1 the odd sector contains only gauge modes, except for lambda=1 and one sign of h, where modes of the CS sector occur too.
 * Extreme Kerr string (horizon of the extremal Pomeransky-Sen'kov ring), with the author's code switched to Lambda=0: all exponents found in (0.4,5.6) are 1,2,3,4,5 to 4 digits, in both parities. So the vacuum ring is no contradiction. This is also a good test of the code on an inhomogeneous background with k parallel to v; I recommend adding it to F.5.
 * Mechanism of step (iii) on the supersymmetric ring of Elvang-Emparan-Mateos-Reall, exact rational arithmetic (`t_bps_ring2.py`; that the metric and field I used solve the 5D equations for |lambda|=1 is checked in `t_bps_fieldeqs.py`). Normal form -N=E^2(1+a_1E+a_2E^2+...), E proportional to exp(2 sigma/q). For (R,q,Q)=(1,1,4): disc axis a=(-6, 213/8, ...), outer axis a=(-6, 285/8, ...). The
   first coefficients agree (at n=1 there is no non-gauge odd mode of the metric sector, and CS-sector modes do not contribute to N_± at first order because S_A vanishes at the poles), and the second ones differ (odd metric mode at n=2). The same happens for (1,2,10) and (2,1,7). This is exactly what the proof predicts.
 * Extremal BTZ x S^2: both axes go to infinity, (R3) fails, part 1 is silent. Part 2 applies, and its key step holds explicitly: |d_z-(c/h)d_v|^2=1 for (C5). The string of Theorem A: (R3) fails, and the l=0, n=1 mode violates the hypothesis of part 2. No conflict.

### 2. Reflections, sign s, covering

 * The rule s=+1 (orientation preserving) / s=-1 (reversing) is right. Checked for generic off-shell 2-jets with CS term (`t_sign.py`): the equations are covariant exactly for these two combinations and not for the other two.
 * The covering argument is sound: all fields depend on (r,x) only, F2 is local in the orbit space, and only the invariant determinant N_± is transported back to M. rho-hat need not be compatible with the identification of phi^2, and this is not used.
 * One line is missing: R must map d_1 to ±d_1 (it exchanges the zeros of d_1), so phi^2∘R=±phi^2 without a phi^1 term. This is why f∘R is again of the form f_0+c phi^2.
 * BTZ x S^2 has a second reflection that the text does not use; see item 6 and issue 7.

### 3. Induction, F.3 part 1 (i)

Correct. I checked: (C7) for both solutions; R G(f)=G(f∘R); that the first-order data are exactly linear in f (weight argument); that after the change of section the near-horizon data, hence R-hat, are unchanged in the new coordinates; that the fields in the helical gauge depend on (r',x) only, so (C6), (C7) and F2
apply with d_2' instead of d_2; that the higher coefficients change but only the new ones enter the induction; that sR-hat*A^[0]-A^[0] is a constant combination of dphi^i and does not enter the equations. The sign of the section is wrong/undetermined in the text although F.1 fixes it (issue 8).

### 4. Steps (ii)-(iii)

Correct. The alignment is fixed because rho-hat maps orbits to orbits and both curves have the end sigma -> -infinity at H. The determinant is invariant under d_2 -> ±d_2+b xi+m d_1. The first zero of N_- lies at finite sigma, and analytic continuation carries it to A_+. Nothing outside (R1)-(R3) is used. Conversely, (R2) is used
*only on the two axes*, see issue 2.

### 5. Part 2

Correct.
 * Continuation of the isometry of orbit spaces: rho is bounded because Gamma>=Gamma_min; Q is bounded below because W=C^2 rho^2 Q; so the image curve stays in a compact set. The Gram matrices agree by analyticity. |G_ij|<=max|gamma_ij| follows for every orbit in M°.
 * Conformal boundary: two null orthogonal vectors in Lorentzian signature are proportional; the rank argument gives dkappa=0; the footnote in C.5 is right (I rederived it) and needs only an open subset of scri. C^3 is the natural class (rho^4 log rho terms).
 * Small omissions: issue 11.

### 6. F.4

 * *Table C.4.* I re-ran `deform_spectrum.py` for all 12 cases; the output agrees with the table and with (C3), (C4), and in every case that enters the corollary one maximal minor is a non-vanishing factor times the characteristic polynomial. Independently I wrote my own linearisation (`indep_lin.py`: other curvature formula, explicit polynomials in x, no
   harmonic decomposition). For five parameter sets (type I with lambda=1, both signs of h; lambda=0.37; lambda=2.3; type II) all real exponents in (0.05,7) with l<=5 are those of (C3)/(C4) or l=0, and none is missing. For four of them (all but lambda=2.3) I also checked that the kernel is zero at n=2,3,4.
 * *Parity.* All 14 amplitudes have parity (-1)^l under the rotation by pi. Confirmed: at every root the kernel lies in the sector (-1)^l and the other sector has no kernel.
 * *n=1.* Correct. Odd kernel at n=1 = gauge modes only, except at the exceptional values. I checked that it jumps at H=28/9 (P3, l=1), H=2 (P2, l=3), three roots of q(-2h)=0 (l=3), and w=6, 5/2, 15/7 (type II, l=3).
 * *(CS0)* is irrelevant for the rotation (l=0 is even). It is relevant for the second reflection.
 * *Countability.* Lemma C1 is right (I redid the l=1 factorisations by hand), and B^2/|Lambda|=2/(H-4/3), resp. 3/(2(w-1)), is a bijective change of variable; the two signs of h do no harm. The exceptional set with odd l is **dense** (already (P1) with odd l), which F.1 and F.6 should say.

### 7. F.5

All commands of the table were run; the printed numbers are reproduced. I then recomputed all six rows with an independent discretisation (`indep_modes.py`: own residual, Legendre polynomials instead of nodal values, regularity at the poles built in, exponents refined by minimising the smallest singular value):

| horizon | parity | my values next to 1..5 | table |
|---|---|---|---|
| zero dipole 0.30 | odd | 0.9980, 2.0260, 3.0551, 3.8913, 5.0418 | agrees |
| zero dipole 0.35 | odd | 0.9681, 2.0301, 2.9837, 4.0816, 4.9986 | agrees |
| lambda=1, T=-0.4 | odd | 1.0286, 1.9390, 2.9131, 4.1009, 5.0127 | agrees |
| lambda=1, T=-0.4 | even | 1.1306, 1.9889, 2.9910, 3.9783, 5.0274 | 3.9779 is off by 4e-4 |
| lambda=1/2, T=+0.4 | odd | 1.0737, 1.8948, 2.9915, **4.0660**, 4.9976 | **4.0978 is wrong** |
| lambda=1/2, T=+0.4 | even | 1.0873, 1.9352, 3.0119, 3.9194, 4.9794 | agrees (3e-4) |

 * The entry 4.0978 is an exponent, but not the one next to 4: 4.0660 (and 3.8642) are missing in the output (issue 5). The author's own scan `thmF_modes.py sq 0.4 0.5 -1 3.8 4.15` shows a minimum at 4.066 (listed as "unresolved").
 * The conclusion survives: at n=2,3,4,5 the smallest singular value is well above the noise in all six cases, and a fine scan between each integer and the tabulated value finds nothing else.
 * The statements about n=1 are correct (own code, after gauge fixing: zero dipole 1 even + 1 odd; with dipole 1 even + 0 odd). 0.9980 is a genuine exponent and not a split gauge mode (the smallest singular value has a separate zero at 0.99795), and the other entries next to 1 are confirmed too (`t_near1.py`). The gauge condition is legitimate, but no reason is given (issue 9).
 * "Cross integers at isolated parameter values" is right: along the zero-dipole family an odd exponent passes n=5 at Gamma(0)=0.3502 and n=3 at Gamma(0)=0.3546. The sample 0.35 is thus very close to an exceptional value; a sample such as 0.33 would be a cleaner illustration.
 * The reduced equations for Phi=beta=0 and the bifurcation condition were rederived by hand and are correct; the 5D residual with my routine is <=1e-10.
 * The wording ("numerical evidence for sample values and n<=5, not a proof") is adequate.

### 8. Claims in F.1 and F.6

Mostly accurate. Not accurate: issues 2, 3, 4, 6, 10. The quotation from arXiv:0812.3424 is verbatim correct (Theorem "TdocA" in the TeX source).

## (c) Issues

No fatal issue and no gap in the proofs.

1. **Minor. (R3), "at finite distance".** Measured from H the distance is infinite, so the literal definition is empty. *Repair:* "at finite distance from a point of A_- \ H"; the same for "arbitrarily large distance" on A_+.

2. **Minor (overstatement), with a useful improvement. Corollary F1, last sentence: "in particular there is none in global AdS5".** This holds only for rings with (R2), which is not proved for AdS. *Repair:* say so there. *Improvement:* part 1 uses (R2) only on A_- and A_+, because Lemma F4 is local. On A_- it is not
   needed at all if N_+ does not tend to 0 at infinity: take the first zero of N_- (at the centre or before it); up to there the orbits are timelike and F4 applies; if it lies at finite sigma, N_+ vanishes there; if it lies at infinite distance, N_+ -> 0 at infinity, which is impossible for AdS5 or flat asymptotics. So for
   global AdS5 it is enough to assume that *the orbits of span(xi,d_2) on the outer axis are timelike*. This makes the theorem much less dependent on an unproved assumption.

3. **Minor. F.1, "only countably many members can have a C^infinity horizon".** Wrong for families with more than one parameter, or if B^2/|Lambda| is constant on an interval. *Repair:* "only for countably many values of B^2/|Lambda|". Add in F.1 and F.6 (a) that the exceptional set is dense.

4. **Minor (overclaim). F.6 "Covered: all lambda; ... for homogeneous near-horizon geometry all but countably many parameters", and F.1 "This holds for every lambda".** Type II exists for lambda^2<3/4 (C.1), but C.4 and F1 (II) treat only lambda=0. Type II with 0<lambda^2<3/4 has to be listed under "Not covered", or its spectrum has to be
   computed. (`code/` contains new files `deform_typeII*.py` that the text does not mention; I did not review them.)

5. **Minor (wrong number). F.5, table, row "lambda=1/2, T=+0.4, odd".** 4.0978 -> 4.0660. *Cause:* `exponents_eig` silently drops eigenvalues for which the two random compressions differ by more than 2e-3 (here 6e-3 with N=44). So its docstring "all exponents in (0.4,5.6)" is wrong, and agreement of the listed numbers says nothing about
   completeness. *Repair:* refine by minimising the smallest singular value, and test the claim directly by giving the smallest singular value at n=2,...,5 next to its size at, say, n+0.05. Also correct 3.9779 -> 3.9783.

6. **Minor (inaccurate). F.6 (d), "exteriors in which the inner axis ends in another way (bubbles)".** If A_- ends at a corner with another axis on which p d_1+q d_2=0, smoothness gives q=±1, so d_2=0 there and (R3) holds. Bubble exteriors in which one of the two axes goes to infinity are therefore *covered*. Not covered are exteriors in which
   both axes are finite, and axes that end at another horizon. *Extension:* the proof only needs that N_- has a zero at finite distance and N_+ has none, so the same argument covers a ring around a non-extremal central black hole ("black Saturn": N_- vanishes at the central horizon, at finite distance) if M is allowed to have that second boundary.

7. **Suggestion (stronger result). F.4, type I.** R''(x,phi,z)=(-x,phi,z) reverses the orientation and satisfies R''*g_0=g_0, R''*F=-F. So it is a reflection in the sense of F.1 with s=-1, *for every lambda*. Under R'' the metric sector (P1)-(P3) has parity (-1)^l but the CS sector (X3,X6,X9,X10,X11,X12) has parity -(-1)^l (checked for every
   family with l<=4, `t_second_reflection.py`). Part 1 applied to both reflections gives: *either (P1), (P2) or (P3) holds with an odd l, or (CS) holds with an odd l and at the same time (CS) with an even l or (CS0) holds (with integers n, n').* The second alternative is a double coincidence: for lambda=1 and lambda=1/2 there is none with n,l<=40; for
   lambda=0 there are some, e.g. H=2 and H=3/2. The magnetic horizons of F.5 with T≠0 have the same second reflection.

8. **Typo. F.3 (i), "{v=½f} (or {v=-½f}, depending on the sign convention in G)", and part 2 (i), "{v=±f}".** F.1 defines G(f) as the change for {v=0} -> {v=f}; so the sections are {v=-½f} and {v=-f}.

9. **Minor (missing reason). F.5, "after the section has been fixed by Gamma^{1/2}(first-order expansion)=const".** Add: in the radial variable of (D1), S_1[G(f)]=-div(Gamma grad f_0)+c k^{phi^2} (checked numerically to 1e-13). So for any positive weight the condition fixes f_0 up to a constant, and for k parallel to v every
   gauge mode has zero mean expansion; this is why the even mode with non-zero mean is not gauge. Say also that the expansion is taken with respect to r of (D1), not the affine r.

10. **Minor (unsupported statement). F.6 (b), "We found such horizons numerically (dipole charge, lambda=1/2, Phi≠0)".** No code or number is given, so I could not check it. A solution without reflection must also have equal periods of d_1 at the two poles, which is no longer automatic: on the l0=3 branch of `squashed` the solutions have no reflection, but the
    periods differ by 5% (T=0.1) and 14% (T=0.25), i.e. they are singular. *Repair:* give data including this check, or weaken the statement.

11. **Minor (small omissions in part 2 (ii)).** (a) That the complement of M° has codimension 2 needs that a field of the algebra that vanishes somewhere lies in span(d_1,d_2): otherwise its flow would have compact closure (it fixes a point and a timelike vector there), but near H it shifts v without returning. (b) If there are orbits with finite isotropy, M°/G is an
    orbifold; continue psi along a curve in M° instead.

12. **Typos.** The letter G (calligraphic) denotes both the group and the gauge map. The docstring of `thmF_modes.py` says "part F.4" instead of F.5. In F.5, L=1 gives H=4/3, i.e. Lambda=0; for Lambda<0 the bifurcations start at L=2.

## (d) What I did not check

Proposition F2 and Lemma F4 (taken as given); section D.1 (the form (D1)); that (R2) holds for AdS; exponents with n>5 for inhomogeneous horizons, other values of the parameters, and the zero-dipole family for |lambda|<1; the claim that horizons without reflection exist (issue 10); novelty; the type II spectrum for lambda≠0; literature other than the
quotation from arXiv:0812.3424. The numerical tests are floating-point computations for sample parameters; the statement for all parameters rests on the exact elimination of part C.

> **Header note (added for the submission).** This is the report of a referee of the mathematics of the run: a subagent
> of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it
> is not an independent review. The report is unchanged below the line, except that the container path of the run folder
> is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what
> it asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Mathematical review of `solution/solution.md` (PC-2878)

Date: 2026-12-31. Version reviewed: `solution.md`, 247 lines, md5 `4f2eca98d728c822298e02e1f740907c`.
Scope: the statement, the logic, and every hand-made step. Theorem 4 is treated as a list of inequalities to be certified by programs. The C++ code was not audited
(I looked at `inner.cpp`/`outer.cpp` only to see whether they test the inequalities that the text lists; they do).
I did not read log.md, plan.md, status.json, README.md or other reviews.

## 0. Verdict in brief

**I found no fatal gap and no wrong step.** Given correct programs, the text proves Theorem 1, and Theorem 1 answers the question of `task.md` (yes to both parts) for all 0<mu<1, all E<L1 and both
components. Two things have to be repaired before submission:

1. the results of the programs are missing from the text (§8 "table to be filled in"), so as it stands Theorem 4 is asserted, not supported;
2. §9 uses two facts that are not in the list of Theorem 4 (strict positivity in the limit t=0 on B, and |u_B'|<0.1k). The inner program tests both, so a completed run certifies them and it is a matter of stating them.

Everything else is minor.

Everything numerical below is ordinary high-precision or floating-point computation, not interval arithmetic. It is evidence that the inequalities are true, not a proof of them.

## 1. What I did (scripts in `reviews/scratch_math/`)

| script | what it checks | result |
|---|---|---|
| `ident.py` | 46 identities/formulas of §§1,3,5,6,7 at 60 random points (60 digits). X is obtained by numerical differentiation of (1.1), all X-derivatives by differencing the primitive objects. Independent of `algebra.py` | all agree to 1e-19 or better |
| `orb.py`, `tb.py` | B by Fourier-Newton, 80 parameter points; its action against direct integration of the flow, 24 points | (E), (T) true with room, see §7 |
| `direct.py` | 0 < X phi < omega*lambda(X) **directly from the Hamiltonian** with the glued W_* and an actual cut-off, 50 digits | 5012 points, no violation |
| `scan2.py`, `scan3.py`, `kern.py` | worst cases of (O), (I), (A): random scan + local refinement, 40 values of D from 1e-6 to 1-1e-7, energies from (1+1e-12)k_c to 2000 k_c | all true, table in §3 |
| `neck.py`, `l2end.py` | Lemma 5, neck criterion at L1, at the L2 end (mu->0) and on the critical circle R=1 (mu->1) | true, strict |
| `bounds.py` | bounds of §§1,5, x<4, k>4, formula (7.2), continuity remark of §1.4 | bounds true; continuity remark false (issue 4) |
| `closed.py`, `closed2.py` | closed orbits other than B, by shooting and by Newton from near-returns without symmetry assumption; action, linking number (crossing count in S^3) | A > lk*T_B always |
| `index.py` | linearised flow along B in the global frame of §9, 24 parameter points | rotation in (1,2) turns, index 3 |

## 2. Section by section

### §0 Statement: correct
* *Coverage.* mu is the mass of the primary that is circled, arbitrary in (0,1); rotation by pi exchanges the primaries and preserves the sense of rotation. So both components are covered. E<L1 is C>C_L1.
* *Normalisation.* Compared with the posing paper (arXiv:2407.19159, q+mu=2z^2, p=w/conj z, action form w dz - z dw, frame turning clockwise): the substitution is linear, multiplies lambda by a constant,
  and the mirror image preserves lambda. No effect on the statement.
* *"Of this kind".* B is symmetric, embedded, collision-free, goes once around, clockwise. It is also retrograde in the sense of the posing paper (axes of fixed direction): with dt=R d(tau) one gets
  d(phi)/dt = -1-(k-Im u)/(2R) in the rotating frame and -(k-Im u)/(2R) in fixed directions, both negative because |u_B|<0.03k. The text could say this in one line.
* *Closed orbits.* Collision orbits and multiple covers are included, because the argument integrates over an arbitrary closed orbit of X on the regularised S^3.
* *Trivialisation.* The global frame of §9 is, on S^3, the one that extends over a spanning disk.
* The orientation behind "lk >= 1" is stated only inside the proof of Proposition 2 (issue 3).

### §1 Coordinates and region: correct (one inaccurate remark)
* (1.1) rederived from the barycentric Hamiltonian by hand. (1.2): the sums are sum r^(n-2)=1/(1-r), sum n r^(n-2)=(2-r)/(1-r)^2.
* (1.4) is the standard L1 equation mu/d^2=(1-mu)/(1-d)^2-(1-mu)+d. (1.5), (1.6) rederived by hand and checked numerically; the bounds in (1.6) are attained.
* Lemma 1 (a), (b): correct. (b): |u-i kbar|-y has derivative 2(kbar-u_2)/|u-i kbar| - y' > 0, tends to -infinity at R=0, and is positive at y=0; simple zero, hence smooth coordinates.
* Lemma 1 (c): correct. Numerically inf k_c = 4 (D->0) and sup k sqrt(R) = 4, so the bounds cannot be improved but are strict for actual parameters.
* The box [0,1]x[0,1/4] contains every actual (D,p): each mu gives one L1, hence one D in (0,1), and k>4. Surjectivity onto the box is not needed.
* The last sentence of §1.4 is not true as written (issue 4), but nothing depends on it.

### §2 Proposition 2: correct
* H_1(L\B)=Z, the change of arg W_* is 2 pi eps lk; F>0 gives omega A(gamma) > 2 pi n >= n omega A(B), strict. Multiple covers only multiply n. gamma and B are disjoint by uniqueness of solutions.
* Sign: (X,v1,v2) is positive for lambda^dlambda iff dlambda(v1,v2)>0, and dlambda=(1/2)(dR/du_2)du_1^du_2 on theta=const with dR/du_2>0. So eps=+1. Independent check: the crossing count of the
  stereographically projected curves in S^3, oriented by lambda^dlambda, gives lk(meridian,B)=+1 and lk(gamma,B)=+1,+2,+3,... equal to the change of arg W_*/2pi for every closed orbit found.
* A(B)>0 is needed for the last inequality of Theorem 1(a); it follows from lambda(X)>0 on B (issue 2).

### §3 Identities: correct
* (3.1)-(3.4), Lambda, XS, the form lambda=R(k-u_2)ds-(1/2)R du_1: rederived by hand and confirmed by `ident.py`.
* (3.5): rederived. The linear and quadratic terms of N give k/2-(1/4)Im(u+u_B), which with -Omega(u) gives (k-2R)/4-(1/4)Im u_B; the rest is as stated. Only the ODE at the point u_B is used, not the
  periodicity. Confirmed numerically for random u_B with u_B'=N/Omega.
* Collision: Lambda=1, XS=2, X arg=k/4, F=8p^2(1/2-3P/4), (4/k)G=1-16P. Correct.

### §4 Gluing and the list: correct, the list is the right one
* (4.1) is exact: X(psi f)=psi(X arg W_g - X arg Zu)+f psi' Re(Xu/u), and F_*=(1-psi)F_W+psi F_g-f X psi, G_*=(1-psi)G_W+psi G_g+f X psi.
* (O),(I),(A) cover L\B: Z=0 and |u|>=0.6k by (O); the annulus including both circles by (A); |u|<=0.3k by (I). Near B the bound is uniform because (5.5),(5.6) extend continuously to t=0.
  W_* is well defined (u_B has period pi, 1-u_B/u lies in the right half-plane), smooth, and vanishes only on B. (T) is used only for omega A(B) <= 2 pi.
* Symmetry: (Z,w)->(conj Z,-conj w) maps lambda to -lambda, X to -X, S to -S, W_g to -conj W_g. So F, G are invariant and phi in [0,pi], s in [0,pi/2] suffice. `direct.py` did not use the symmetry.
* (E) and (I) should be stated slightly stronger, see issue 2.

### §5 Scaled forms: correct
* (5.1)-(5.7) rederived by hand (including the cancellations -delta/(32P)=-3P/4 in `com` and 2 rho P in `gcom`) and confirmed. (5.8) rederived from (5.4); confirmed by differentiation along segments.
* (5.9), (5.10): all five functions, including Q_2 and E_2, rederived and confirmed.
* Bounds |a|<=gD^2, |b|,|e|<=2gD: true. The -0.35 g bound: correct; tau^(3/2)(2.75-3.75 tau) has maximum 0.32105 at tau=0.44; the true supremum for r>=0.8 is about 0.308.
* p=0: minimum 3/8 of F_W/(8p^2) is right (max of sqrt(w(8-w))|4-w| is 8).

### §6 Outer region and neck: correct
* (6.1), (6.2), Lambda=R(q-Rv_2/2), XS=2R(-q+Rv_2+y^2/4): confirmed.
* Lemma 5: correct, including strictness and y=0. It needs q>=0 at R_L, which Lemma 1(a) gives for every phi. It is nearly sharp: min q/(sqrt(m_g)y/2)=1.0007 on 60000 points, no violation.
* Neck criterion: signs correct; R(y^2+v_2^2)<=2Ry^2 is used in the right direction. It never contradicted the true sign.
* Strictness: relative slack at L1 at least 0.40 (F) and 0.62 (G) for all D. The text mentions only L1, but for mu->0 the L2 end and for mu->1 the whole circle R=1 become critical too. The criterion is
  formulated for all phi and is strict there as well (slack 0.40 and 0.18, the latter with the -0.35 g bound). See issue 7.
* The list of reasons to discard a box is complete and correct.

### §7 The orbit: correct
* (7.1), the formula for rho-4, (7.2) and (7.3) rederived and confirmed. (7.2) was also tested by integrating the ODE for arbitrary alpha (error 1e-15).
* Reversibility: N(-phi,-conj u)=conj N(phi,u), Omega invariant. With the period pi in s this gives both reflections, hence period pi if u(0) and u(pi/2) are imaginary.
* Intermediate value theorem: valid for each parameter separately, because the run with alpha in [alpha_-,alpha_+] shows that the solution exists up to pi/2 for every such alpha (issue 9). No continuity in the
  parameters is needed, and P>0 for actual parameters.
* The Picard step as described is the standard one and is correct.
* Numerically, on 80 parameter points: max|u_B|/k=0.0157 (allowed 0.03), max|u_B'|/k=0.0511 (tested <0.1), (kT_B/8pi-1)k^6 <= 16.0003 (allowed 24). T_B from direct integration of Hamilton's equations agrees with
  the formula to a relative 4e-14 at 24 parameter points.

### §8 Programs: logic correct, results missing
* The acceptance rules imply (I) and (A). The scaled cost is right: m/(8p^2) has the factor Pk/(8p^2)=1/8, and (4/k)m is 32P times that. Boxes across |u|=t_1k and |u|=t_2k are treated on the safe side.
* t in [0,0.7] covers |u|<=0.6k. The a-priori interval for rho is Lemma 1.
* "Results. (table to be filled in from the final logs)": see issue 1.

### §9 Index: correct, with two unstated inputs
* Rotation in the u-plane: the integral of X(theta+arg zeta) is Delta arg zeta - 2pi, so Delta arg zeta lies in (2pi, 2pi+omega T_B), inside (2pi,4pi). Correct, given strict positivity at t=0.
* Frame: I^2=J^2=-1, IJ=-JI, both orthogonal; ker lambda_p=span(p,Jp,IJp); du(Jp)=-2iu-2k; adding dB/ds gives -2k(1+i uh_B-uh_B'/2). Correct; winding 0.
* Index 3: correct. In (2pi,4pi) no transverse vector returns to its direction, so B is nondegenerate and the lower semicontinuous extension plays no role.
* Direct check: rotation in the global frame between 1.6627 and 2.0000 turns (below 2), in the u-plane between 1.778 and 2.000 (below 2), winding of e_1 equal to 0, determinant of the return map 1.
* The step from the u-plane to the frame deserves a sentence (issue 8).

### §10, §11: not part of the proof
* `algebra.py` runs and prints ALL OK, but covers less than the text says (issue 6). Two quoted numbers are grid values (issue 10).
* The citations of arXiv:2612.30195 (Lemmas 2.2, 3.2, Theorems 4.1, 6.1, C, cut-off radii 0.1k, 0.2k), 2612.41346 (Theorem 1.2 there, same orientation of S^3) and 2612.32098 are accurate.

## 3. Numerical evaluation of the inequalities

**Direct evaluation** (`direct.py`, X, lambda(X), X phi all from (1.1) by differencing; q = X phi/(omega lambda(X)); D from 1e-7 to 1-1e-10, k/k_c-1 from 1e-12 to 300):

| region | points | min q | min (1-q) for k<=1.3k_c | remark |
|---|---|---|---|---|
| generic | 620 | 0.475 | 0.055 | |
| near collision (R down to 1e-14 R_0), and Z=0 | 1292 | 0.729 | 0.071 | |
| near B, distance k*10^(-0.6...-9) | 620 | 0.753 | 0.063 | |
| annulus, and the circles 0.3k, 0.6k | 1240 | 0.656 | 0.058 | |
| L1 end (R/R_0 up to 1-1e-12, phi up to pi-1e-8), zero velocity | 1240 | 0.483 | 0.068 | lambda(X) down to 5e-6 |

For k up to 300 k_c, 1-q stays positive and behaves like 12/k^3.

**Refined worst cases** (closed formulas, after they had been verified). These may help to compare with the slacks that the programs print.

| inequality | minimum | near |
|---|---|---|
| (A) (min(F_W,F_g)-m)/(8p^2) | 0.193 | D=0.93...0.98, C->C_L1, s=pi/2, \|u\|=0.3k |
| (A) 4(min(G_W,G_g)-m)/k | 0.625 | D=0.93, C->C_L1, \|u\|=0.6k |
| (I) F_g/(8p^2) | 0.264 | D->1, C->C_L1, s=0.785 |
| (I) 4G_g/k | 0.747 | D->1, C->C_L1, s=0 or pi/2 |
| (O) F_W/(omega Lambda) * k^3/12 | 0.490 | D=0.93, C->C_L1, \|u\|=0.3k |
| (O) F_W/(omega Lambda), k<=1.1k_c | 0.0599 | D=0.85, k=1.1k_c |
| (O) G_W/(omega Lambda) | 0.472 | D->0, C->C_L1, R->R_L |

**Closed orbits** (`closed2.py`, no symmetry assumed). Lowest A/T_B among orbits other than B, all with lk=1:

| D | k/k_c-1 | lowest A/T_B | D | k/k_c-1 | lowest A/T_B |
|---|---|---|---|---|---|
| 0.05 | 0.001 | 1.6101 | 0.8 | 0.05 | 1.2016 |
| 0.3 | 0.001 | 1.3947 | 0.9 | 0.001 | 1.2677 |
| 0.5 | 0.05 | 1.2135 | 0.9 | 3 | 1.0026 |
| 0.6 | 0.001 | 1.2511 | 0.98 | 0.3 | 1.0911 |
| | | | 0.999 | 0.0001 | 1.2801 |

42 closed orbits different from B were found (multiple covers counted separately), with lk up to 4, several with near-collisions (min R about 1e-5). All satisfy lk>=1 and A>lk*T_B. All of them turned out to be symmetric, so non-symmetric
closed orbits were searched for but not actually tested. The search is a sanity check, not exhaustive.

## 4. Issues

**Fatal:** none.

**Gaps that need an argument or evidence**

1. *§8 "Results. (table to be filled in...)", §6 "Result: see §8", header "draft".* The text nowhere says that the programs ended with PROVED, on which boxes and with which slack. Without this Theorem 4 has no
   support in the text. **Fix:** insert the final logs (command lines, box counts, minimal slacks, maximal |u_B|/k, |u_B'|/k, delta_T/p^6, checksums of the sources).

2. *§9, first lines, versus the list in §4.* The index argument uses (i) |uh_B|+|uh_B'|/2<1 and (ii) F_g>0 and G_g>0 also **at t=0**, for every point of B and every direction chi. Neither is in Theorem 4: (E) bounds only
   |u_B|, and (I) excludes B. From (I) as stated one gets only Delta arg zeta >= 2pi in the limit, and with equality the index could be 2. (ii) is also what gives lambda(X)>0 on B, hence A(B)>0 and the contact
   property. `inner.cpp` tests |u_B'|<0.1k and uses closed boxes that start at t=0, so a completed run certifies both. **Fix:** add "|u_B'|<0.1k" to (E), and to (I) "also for t=0, where DQ is the derivative (5.8)".

**Minor**

3. *Theorem 1(a).* State the convention: L oriented by lambda^dlambda, closed orbits by the flow.
4. *§1.4, last sentence.* "All quantities below are continuous functions of (D,p) on the closed box" is false for Q_2, E_2 and c/Delta^(3/2) at D=0, r=1, phi=pi. Example: Q_2 at phi=pi tends to 0, 0.75 or 6 along
   r=0.9, r=1-2D, r=1-D. What is needed, and true, is that the closed boxes contain all actual parameters and that the bounds (1.6) are uniform. **Fix:** say this instead.
5. *§0, "Two inequalities between explicit functions of at most five real variables".* F_g and G_g contain the orbit u_B, which is enclosed by a validated integration, and (E), (T) are certified by computer too. **Fix:** say so.
6. *§0 and §10, coverage of `algebra.py`.* It does not contain (5.10), (7.1), (7.2), the formula for rho-4 or the final form (7.3); the third formula of (5.7) is there only through N/k^2; the tide formulas (5.9) are tested at 12
   numerical points, not "exactly". All of them are true (`ident.py`, `bounds.py`, and by hand). **Fix:** extend the script or weaken the sentences "all algebraic identities" and "every identity ..., exactly".
7. *§6, "These conditions stay strict at L1".* Only an explanation why the program stops, so logically harmless. But the critical set of the closed parameter box is larger: L2 at mu=0 and the circle R=1 at mu=1. **Fix:** mention them; the criterion is
   strict there too.
8. *§9, last paragraph.* Individual rotation angles differ in the two frames (for example 1.66...1.94 against 1.80...1.87 turns). The property "in (2pi,4pi)" is preserved because the change of frame is a loop of orientation-preserving linear maps with winding
   number 0: its lift to angles is increasing, commutes with +2pi, and is the same at both ends. **Fix:** add this sentence.
9. *§7, intermediate value theorem.* Say that the run with alpha in [alpha_-,alpha_+] proves existence up to s=pi/2 for every such alpha, so that f is defined and continuous on the whole interval.
10. *§10, quoted numbers.* 0.0728 and 0.50 are minima on a grid. Local refinement gives 0.0719 (D=0.82, k=1.1k_c) and 0.472 (D->0, C->C_L1). The lower end 1.0103 of the range for the second orbit depends on the energies chosen: I find 1.0026 at
    D=0.9, k=18.4, about 1+16/k^3.
11. *§0.* One line that B is retrograde also in axes of fixed direction (the definition in arXiv:2407.19159).

**Typo level**

12. Letters with two meanings that are not flagged: C (Jacobi constant, cos phi), S (Re(conj Z w), sin phi), P (momentum, p^3, Legendre P_n). The clashes of psi and b are flagged.

## 5. What I could not verify

* The programs, their interval arithmetic and their output. I have seen no log. (E), (T), (O), (I), (A) are confirmed here only in floating-point/high-precision arithmetic at finitely many points.
* The claims of §10 about the files in `data/`, except where I recomputed the same quantity.
* The theorem of Albers-Frauenfelder-van Koert-Paternain that L is star-shaped (source not opened). It is not needed once issue 2 is repaired: lambda(X)>0 on all of L makes the radial field transverse, and compactness
  makes the radial projection L -> S^3 a covering.
* The characterisation of the index by rotation intervals (Hofer-Wysocki-Zehnder) was used from memory as a standard fact.
* Novelty and priority were not examined.

## 6. Overall verdict

**Does the text, given correct programs, prove Theorem 1? Yes.** The inequalities listed are the right ones; together with Proposition 2 they imply part (a) for every closed orbit, and with the two additions of issue 2, which the program already
tests, they imply part (b). All hand-made steps were rederived and are correct. The text is not yet complete as a document, because the results of the programs (issue 1) are missing.

# Referee report 1: Theorem 2 of /workspace/solution/solution.md

Read: solution.md lines 6-44 (Section 1) and 153-188 (Section 3), and code/check_orbit.py. Of the rest of
solution.md I saw only the section headings (to find the line ranges). No web sites were used.
My scripts and their outputs are in /workspace/reviews/work2/ (tN below means tN_*.py and tN_*.out).

## Overall verdict: PROOF STANDS AFTER LISTED REPAIRS

- Fatal problems: none.
- Wrong formulas, factors or signs: none. (3.1)-(3.4) are all correct.
- Two small gaps in the written text: R1 (LCF at points of the axis, one sentence) and R2 (what
  "circle-symmetric" means in the closing sentence, a definition or a short lemma). Neither touches the main argument.
- Everything else (R3-R9) is presentation.

| # | Item | Verdict | Problem found | Support |
|---|------|---------|---------------|---------|
| 1 | Isometries preserve u | correct | none | by hand |
| 2 | Reduction to (3.1), factor 6 | correct | wrong attribution in a parenthesis; N equation never displayed (R4) | by hand; t2, t5, t5b, t6 |
| 3 | (3.2) | correct | none | by hand; t3 |
| 4 | (3.3), smoothness of Z, hidden conditions | correct | text offers only a computer check (R5) | hand proof below; t4, t4b, t5, t5b, t6, t11 |
| 5 | (3.4) | correct | none | by hand; t5, t9, t11 |
| 6 | kappa = -1 on the axis, continuity | correct | regularity up to the axis used but not stated (R3) | t7 |
| 7 | LCF iff kappa = -1 | statement correct, small gap in the written proof | axis points not treated (R1); script does not test the Cotton claim (R7) | t7, t12 |
| 8 | Part 2, maximum principle, signs | correct | "det Hess u" ambiguous (R6) | by hand; t9, t12 |
| 9 | Statement = what is proved? | theorem proper: yes. Closing sentence: gap if read in its natural generality | R2; the sentence also appears to be vacuous (R9) | t8, t10 |

## Details

### 1. Isometries preserve u (line 155): correct
The trace of (E_2) is u(R-3 lam) = 2 Lap u, so u and u∘psi are positive elements of the kernel of -Lap+(R-3 lam)/2.
A positive kernel element is a ground state, the ground state is simple on a closed connected manifold, and equal maxima give c = 1.

### 2. Reduction to (3.1) (lines 157-161): correct
By hand, with n = log N and dn = -dF-2dL: the D-components of (E_2) become
Hess F + dF⊗dF = (2²+2) dL⊗dL - [N²(K_h-lam)+<dn,dF>] hhat, and the theta-theta equation turns the bracket into kappa.
t2 repeats this from the full 3x3 Ricci tensor and Hessian in Fermi coordinates (the author's script is isothermal), with the
coefficient left free: it is forced to be m(m+1), which is 6 at m = 2. The identity Z_ij = E_ij - E_N h_ij holds off shell.
t5 and t5b go the other way: exact rational power-series solutions of (3.1) plus the N equation, with random data, satisfy the
full 3D equation (E_2) (to degree 9).

Problems, presentation only (R4):
- Line 161 says the difference of the two sides is "an explicit combination of the components of (E_2)". That is true for the
  first equation of (3.1), not for the second. The second equation is N²/u² times (1.1), a first integral of (E_2).
  This does no harm: (1.1) is correct (t3 proves d mu = (2u/m)[u d(tr E)/2-(m-1)E(grad u)-div(uE)], E = Ric-lam g-(m/u)Hess u),
  and Part 2 does not need the second equation at all (item 4).
- "The N equation" is never written down. Given (3.1) it is kappa = 3q - |dF|² + N²(mu/u² - 3 lam/2). It is not a consequence of
  (3.1): the defect is an arbitrary constant times N²u⁴ (t5b). The proof never uses it.

### 3. Formula (3.2) (line 165): correct
By hand: div(6f dL⊗dL - kappa f hhat) = d(6fq-2 kappa f) + kappa df gives
f dkappa = 6q df + 3f dq - 6<df,dL>dL - 6f LapL dL, which is (3.2) after inserting Lap L.
t3 verifies the corresponding off-shell identity for arbitrary functions, so nothing is hidden in a substitution.

### 4. Formula (3.3) (lines 167-171): correct
**A proof without computer algebra.** Where dL ≠ 0 let sigma = <dF,dL>/q, e1 = grad L/|grad L|, e2 = J e1, om(X) = <D_X e1,e2>.
- (A) (3.2) with S = LapL - sigma q reads dkappa/(6q) = *om + dF - sigma dL. S has dropped out.
- (B) The Gauss equation d om = -kappa dA is div(*om) = kappa.
- (C) From (3.1), LapF = 6q-2kappa-|dF|² and <dsigma,dL> = 6q-kappa-sigma²q+<dlog q,dF>/2-sigma<dlog q,dL>.
- Adding: div(dkappa/(6q)) = kappa+LapF-<dsigma,dL>-sigma LapL
  = -|dF|² - <dlog q,dF>/2 + sigma<dlog q,dL> - sigma S = <2 sigma dL-dF, dkappa/(6q)>. This is (3.3).

t4 checks every step. Independent checks: exact random formal solutions (t5, t5b), and an exact non-LCF solution, the circle
reduction of 5D Schwarzschild-de Sitter with u = r sin chi (t6). Reversing the sign of dF in (3.3) makes the tests fail, so they have power.

**Is Z smooth where dL ≠ 0?** Yes. Z = grad log q + (2<dF,dL>/q) grad L - grad F, and N > 0, q > 0 there.
Near a nondegenerate critical point |Z| ~ 2/distance, so the exception made in Part 2 is genuine.

**Hidden integrability conditions?** None. On shell d(dkappa/6) = -(dS+2S dF)∧dL (t4b), which vanishes because
S e^{2F} = mu e^{-6L} - lam e^{-4L} depends on L only. In the formal solutions all 36 compatibility conditions up to degree 9 vanish.
The N equation only fixes kappa(p) from the 1-jet. Critical points with det Hess L > 0, < 0 and = 0 all occur in local formal
solutions, so the statement is not locally vacuous. Whether any non-LCF solution exists on S^3 is of course the open question.

**What is really used.** (3.3) and (3.4) follow from Hess f + kappa f hhat = 6f dL⊗dL alone, with S := LapL-<dF,dL>.

### 5. Formula (3.4) (lines 171-176): correct
At dL = 0: Hess q = 2H², S = tr H, so Hess kappa = 6(H²-(tr H)H) = -6 det(H) hhat. Exact on formal solutions for all three
signs of det (t5). On numerically integrated T²-symmetric solutions kappa_tt(p) = -0.90731, -2.97474, -0.87883
against predicted -0.90741, -2.97490, -0.87883 (t9).

### 6. Boundary values (line 178): correct
The formula for kappa is right (t2) and gives -1 on Gamma. It needs h and N to be C² up to Gamma, which follows from smoothness of g
but is not said (R3). A cleaner route (t7): with xi = d/dtheta,
kappa = |xi|²R/2 - 2Ric(xi,xi) - |D xi|²/2. The right side is smooth on all of S^3 and equals -|D xi|²/2 = -1 where xi = 0.
In fact kappa = -1 + O(r⁴) at the axis.

### 7. LCF iff kappa = -1 (line 180): statement correct, one sentence missing
t7 computes all 27 components of the Cotton tensor of g itself: C_{a theta theta} = -d_a kappa/2,
C_{abc} = (d_a kappa hhat_bc - d_b kappa hhat_ac)/2, all others zero. So Cotton = 0 iff dkappa = 0 on {N > 0}.
**Gap (R1):** line 180 argues only on N > 0. For "kappa = -1 implies g LCF" the points of Gamma need: the Cotton tensor of g is
smooth on S^3 and S^3 minus Gamma is dense.
**Script (R7):** check_orbit.py line 46 prints a sentence about the Cotton tensor; nothing is computed. Its docstring (line 5) lists this
and "k -> -1 at N=0" among the checks. Both claims are true (t7), but that script does not test them.

### 8. Part 2 (lines 182-184): correct
- s is attained, C is nonempty and compact in int D. Near a point with dL ≠ 0 the drift is bounded and there is no zeroth-order term,
  so the strong maximum principle applies. C is then open and closed in the connected set int D, and continuity up to Gamma gives the contradiction.
- At p in C with dL(p) = 0, Hess kappa ≤ 0 and (3.4) give det ≥ 0. For the infimum the signs reverse. Both signs in the theorem are right.
- At a critical point Hess_hhat L = Hess_h u / u, and det_hhat Hess L = N⁴u^{-2} det_h Hess_h u (t12). The sign is the same for h and hhat.
- Presentation (R6): on S^3 the 3x3 determinant of Hess_g u is zero at such a point (the theta-theta entry is N<dN,du>), so
  "det Hess u(p)" in line 37 must be declared to be the 2x2 Hessian of u on D.

### 9. Is the statement what is proved?
The theorem as stated for g = h + N² dtheta² is proved. Hypotheses:

| Hypothesis | Status |
|---|---|
| D orthogonal to the orbits | contained in the form of g; needed; not mentioned in the closing sentence |
| Smoothness of h, N up to Gamma | used in line 178, not stated |
| Effective action, period 2 pi | encoded in "period 2 pi" and N > 0 inside D; used for norm of dN equal to 1 on Gamma |
| Topology | S^3 is not used beyond: D connected, boundary of D = Gamma nonempty |
| lam > 0, (1.1), u nonconstant | not needed for Part 2 |

**Closing sentence (line 39), gap R2.** "Every circle-symmetric solution" is undefined. For isometric circle actions without fixed points there is
no axis. For actions with a fixed point the sentence is true, but the proof covers only metrics already of the form h + N² dtheta².
The missing step is this lemma.

> Lemma. If (g,u) solves (E_m) on S^3 and a circle acts effectively by isometries with a fixed point, then g = h + N² dtheta² as in Theorem 2.
> Proof. u is invariant (item 1). Let xi generate the action and w = *(xi♭∧dxi♭), a smooth function. For a Killing field dw = ±2 *(xi♭∧Ric xi).
> By (E_m), Ric xi = lam xi♭ + (m/u) Hess u(xi,.), and Hess u(xi,.) = (1/2) i_{grad u} dxi♭. Since xi u = 0 this gives d(w u^m) = 0.
> At a fixed point w = 0, so w = 0 everywhere and the planes orthogonal to xi are integrable. By Smith theory the fixed set is one circle Gamma
> and the action is free elsewhere; the quotient is a simply connected surface with boundary Gamma, a disk. Its interior is simply connected,
> so the flat connection has a global section orthogonal to the orbits. Near Gamma the section consists of normal geodesics of Gamma,
> so h and N are smooth up to Gamma.

t8 verifies the key step for the general metric h + N²(dtheta+A)²: the mixed components of (E_m) are exactly d(w u^m) = 0.

**The closing sentence seems to be vacuous (R9, floating point, not a proof).** A solution covered by it is LCF, hence g = dt²+a²gamma, u = b(t)
with b' ≠ 0 on (0,T). With mu = 1, lam = 2 and b' > 0 the only parameter is b(0) in (0, 1/sqrt 2). For all 799 values tried in
[1e-5, 1/sqrt2 - 1e-4], b' vanishes while a ≥ 0.766, before a returns to 0 (t10); the linearised limit at 1/sqrt 2 agrees. So the sentence is
logically correct but probably describes no solution. The content is in the first sentence of Part 2.

**Remark (lines 186-187).** The logic is sound but conditional on the numerical solutions being genuine; "cannot prove uniqueness" should say so.
Independent support (t9 B): perturbing the round S^3 with cone angle 2 pi/K, K = sqrt5-1, gives kappa(p) = -1 - 3K eps² + O(eps³) at the
cone point, so kappa is not constant. "The argument is local near interior critical circles" is misleading: the argument is global, and
interior critical circles are the only places where it can fail.

## Repairs

Small gaps, needed for completeness:
- **R1** (line 180). Add: "The Cotton tensor of g is smooth on S^3 and {N > 0} is dense, so it also vanishes on Gamma."
- **R2** (line 39). Define "circle-symmetric" as "of the form in this theorem", or add the lemma above.

Presentation:
- **R3** (line 33 or 178). State that h and N are smooth up to Gamma, or use the formula with xi from item 6.
- **R4** (line 161). Say that the second equation of (3.1) is (1.1), and display the N equation.
- **R5** (line 171). Replace or supplement the script reference by the short proof in item 4.
- **R6** (lines 37-38). Say that Hess u is the Hessian of u as a function on D.
- **R7** (check_orbit.py lines 5 and 46). Compute the Cotton tensor or remove the claim.
- **R8** (lines 186-187). Reword the Remark as above.
- **R9** (line 39). Consider dropping the closing sentence or noting that no example is known.

## Optional strengthenings (checked)
- Theorem 2 holds for every real m > 0, with 6 replaced by m(m+1) (t2 symbolically in m; t11 for m = 3/2, 7/3, 5/2, 3; the hand proof is
  independent of the constant). This would cover the range 1 < m <= 3 of Theorem 1.
- By (3.4), a nondegenerate interior local extremum of u is a strict local maximum of kappa, and a nondegenerate interior saddle a strict local minimum.

## Limits of this review
- Sections 2, 4, 5 and the novelty claims in lines 41-43 were not checked. The [HPW] citations were not opened. (1.1) was proved independently;
  [HPW, Theorem 1.5] is not used in the proof of Theorem 2 (it is used in my comment R9).
- The verdicts rest on hand derivations and exact symbolic or rational computation. Floating point enters only in t9(A) and t10,
  which are sanity checks and comments. The formal power series are not claimed to converge; this is not needed for identities between jets.
- t6-t12 were run twice with identical output. t0-t5b were run once in final form: a repeat run was refused by the permission system and
  not retried. The output of t0 (self-test of my tensor code, all passed) was not saved to a file.
- check_orbit.py was run once; it prints zero residuals as the text says (work2/author_script_output.txt).

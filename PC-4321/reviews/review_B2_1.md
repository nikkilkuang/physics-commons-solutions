# Review of Theorem B2 (part B, section B.4): |λ|=1, Λ=−1, computer-assisted proof

Time: Wed Dec 30 13:28:27 UTC 2026 (start of the review: Wed Dec 30 12:49 UTC 2026)
Files reviewed: parts/B_zero_dipole.md (md5 9e7b69fe…), code/thmB_lambda1_proof.py (md5 348c6191…), code/thmB_lambda1_numerics.py (md5 5bfb3f19…). None of them was changed. Software: Python 3.12, python-flint 0.9.0, sympy 1.14.0, mpmath 1.3.0.

## Verdict: correct after minor fixes

I found no gap in the existence proof. The argument is right as written, the program does what the text says, and the error of the earlier version (coefficients that are not final) is not there any more.
All remaining points concern the text or the `eqs` option. In addition I certified the same four solutions with a second rigorous program of my own that uses another method (see 8d).

## What I computed and what I only read

*Computed myself* (scripts and logs in `scratch/review_B2/`): everything in answers 1–8 that is marked with a script name. My ODE integrator, pole series, 5D test and second certificate share no code with the
reviewed program (the second certificate shares only the library Arb).
*Only read / checked by hand:* the logic of steps 1–6, the Cauchy estimates, the smoothness argument and the scaling in B.1, the implicit function theorem.
*Not checked:* B.2–B.3 (except (B5), which I re-derived), the other scripts named in B.1 and D.1, and the last sentence of B.4 about `thmF_modes.py` (my own 5D test, 5b, replaces it).

## Answers

**1. Is T correct? Yes.**
 - The function `rhs()` that the proof really uses equals (B2)–(B4): I ran it on sympy symbols (`check_rhs.py`, three times 0). The option `eqs` does *not* test this function, see issue 1.
 - A fixed point of T solves (B1)–(B4) with the prescribed data. I took the formal series of the code for random complex data on all three kinds of pieces and put it into (B1)–(B4), multiplied by powers of Q, with my own
   series arithmetic: residuals below 5·10⁻¹¹⁹, initial data correct (`check_fixedpoint.py`).
 - Signs at the pole: the system is invariant under x→1−y, because every term contains an even number of derivatives. Only Q',𝑎,𝑏,𝑚 change sign, and this is what `SG` does. Q=yθ, Φ−Φ*=yδ₁, 𝑎=yâ, 𝑏=yb̂ are used consistently; only 1/θ occurs.

**2. Final coefficients and tail bound: yes, both.**
 - Coefficient n≥1 of T(u) uses only coefficients <n of u, because the new Φ_y=𝑚/(ΓF) is formed with the *new* Γ,F. All coefficients n≤N of the 8 functions agree with those from my own recurrences (|difference|·ρⁿ<10⁻⁹⁹, `check_tails.py`).
 - The class `TS`: I read every operation (product, reciprocal, integral, average, multiplication by y, evaluation). No truncated term is dropped. Adversarial test with explicit tails: 0 violations in 150 random cases per operation. The bounds are sharp
   (true tail/bound up to 1.000, for the reciprocal up to 0.9985), so the test would detect a missing term (`check_TS.py`).
 - Floating point: `float` occurs only in the choice of N, in the Newton iteration and in printing. All decisive comparisons (`e<=r`, `eps<1`, `kap<1`, `Y+kap*r<r`, `p0>r`) are Arb comparisons, which are true only if they hold for the whole ball; NaN gives False.
   `upper()`, `arb(mid,rad)`, `arb.max`, `abs(acb)` round in the safe direction (`flint_semantics.py`). The precision is set before the first constant is created.
 - True tails: Σ_{N<n≤3N}|u_n|ρⁿ from my own coefficients is below the proved bound for all 16 pieces. For F on the centre pieces the ratio is 0.38–0.40, so the test is not trivial.
 - Soundness: if a radius r_i smaller than the true tail is prescribed, the self-map test must fail. 432 such tests, 0 wrongly accepted (`check_soundness.py`).

**3. "T(𝔹_r)⊂𝔹_r ⇒ the formal solution lies in 𝔹_r and converges": correct.** The iterates T^j(u_{≤N}) stay in 𝔹_r, their coefficients up to order j are final, so all partial sums of the tail norm are ≤r. The evaluation bound (tail norm)·(|y|/ρ)^{N+1} is correct for |y|≤ρ.
 The values of the true solution at all matching points lie in the enclosures (`check_tails.py`). For the solution at p* (not only at p⁰) convergence follows from the run on the whole polydisc.

**4. Newton–Kantorovich: correct.**
 - With g(t)=G_i(p⁰+te_j)−G_i(p⁰), |g|≤M on |t|<R: the error of the central difference is ≤(M/R)Σ_{m≥1}(h/R)^{2m}. For the variation of DG: |∂_j∂_kG|≤M/(R−r)² for j≠k and ≤2M/(R−r)² for j=k; the sum over k gives n+1. The factor n·‖A‖ and the contraction argument are right.
   κ<1 makes A and DG(p*) invertible.
 - M bounds |G(p)−G(p⁰)| for all parameters moved simultaneously: the program evaluates all pieces on the product of the squares p_i⁰+[−R,R]+i[−R,R]. Test: 2304 complex values at random points with all |p_i−p_i⁰| up to R, 0 outside the enclosures; the sampled maximum of |G(p)−G(p⁰)| is
   ≤2.2·10⁻¹¹, M is 2.7–8.3·10⁻¹⁰ (`check_polydisc.py`). For g=0.30 my own DG (finite differences) agrees with the program's to 2·10⁻³⁶; det DG≈0.099.
 - Negative controls: the certificate refuses p⁰ shifted by 10⁻³⁸ or 10⁻³⁹ and μ² changed by 10⁻³⁶ (`negative_controls.py`).

**5. From a zero of G to the geometry: correct.**
 - (a) Matching, evenness and positivity follow as stated. The constraint is automatic: I verified (Q𝒞)'=0 symbolically for general μ² (`identity_check.py`), and |Q𝒞|<10⁻⁴⁰ on the solutions.
 - (b) Direct test of the 5D equations of D.1 (Einstein, Maxwell–Chern–Simons, all components) for the metric (D1) built from my own solutions, at 5 points for each g: residuals <10⁻⁵⁰ (`fivedim.py`; for one of the two orientations, as it must be).
   This also confirms (B1)–(B4) and the first integrals for ω', a₂'.
 - (c) Φ*≠0 gives F_rv=Φ≠0. Poles: p=κ²s²(1+O(s²)), κ=|Q'|/(2Γ√F), equal at both ends; δ, ω, a₂ are smooth in s². So the geometry and the potential are smooth on S¹×S², and q=0.

**6. Families in Γ(0) and λ: true; the justification needs one more sentence** (issue 2). The computation in step 5 treats only p as complex. I repeated it with complex balls of radius 10⁻¹² around g and μ²=4/3 as well: all self-maps are verified (`check_gmu.py`).
 So G is holomorphic in (p,g,μ²) there, and the implicit function theorem applies because DG(p*) is invertible.

**7. The identity: true.** It is the integral of a total derivative (sympy, `identity_check.py`; the constraint is not needed). With

    K := QΦ' + Φ(𝑏+𝑎−Q') + Φ*(𝑎+Q') − (4/3)(Φ−Φ*)(Φ+2Φ*)𝑚
    K' = −2lΓΦ + 8lΦ*Γ − 2Φ* − 2(μ²−4/3)Φ(Φ²−Φ*²)/Γ         modulo (B1)–(B4),   K(±1)=0.

 For μ²=4/3, integration over [−1,1] and (B1) give exactly the quoted identity; for other μ² it is false without the last term. Numerically both sides agree to 25 digits. The sentence after it is right: if Λ<0 then Φ*≠0 by (B5), and ∫Γ(Φ−Φ*) has the sign opposite to Φ*.

**8. Runs and independent checks.**
 - (a) `eqs`: True, True, True. The program prints PROVED for 0.28, 0.30, 0.32, 0.35 (17, 16, 19, 39 s). All 24 numbers of the first table are correctly rounded and all entries of the second table agree (`compare_table.py`).
 - (b) `thmB_lambda1_numerics.py`: the digits printed for 0.30 and 0.35 agree with the table; the identity agrees to 10 digits; the constraint is ≤3·10⁻¹⁴ for these two (≤7·10⁻¹² for all, worst case N=28).
 - (c) Own integration from x=0 with the 15 digits of the table (50-digit Taylor method, other variables) for all four members: at x=1−10⁻⁷ one has QΓ'/Γ, QF'/F=O(y), and Q/y, Γ, (Φ−Φ*)/y reproduce the pole values (`indep_ivp.py`). My own Newton solution of the boundary value problem
   agrees with all 30 printed digits of all 8 numbers for all four members (`indep_newton.py`).
 - (d) Second rigorous proof (`rigcheck.py`): single shooting with 8 equations, sup-norm Picard enclosures on complex discs, Cauchy bounds for the tails, a differently written pole operator. Result: exactly one zero within 10⁻⁴⁴ of my solution for 0.28, 0.30, 0.32, 0.35
   (κ<4·10⁻²¹). It also certifies Γ(0)=0.25 (κ=8·10⁻¹⁷) and 0.40 (κ=3·10⁻²⁰), which B.4 lists as "numerical only".
 - (e) The remarks on the radius of convergence are right: about 0.10–0.16 at the pole for g=0.25 and 0.46 at the centre for g=0.40. The ρ used in the proof on the centre and pole pieces are smaller than the true radii (`radius_check.py`; fits of the coefficients, not rigorous).

## Issues

**1. Minor (code and text).** *Place:* `thmB_lambda1_proof.py`, line 4 and `eqs()` (lines 186–196); B.4 step 2, line 116 ("`… eqs` checks them symbolically").
 `eqs()` compares (B2)–(B4) with formulas that are typed a second time inside `eqs()`; it never calls `rhs()`. An error in `rhs()` would not be found. (`rhs()` is correct, see 1.)
 *Fix:* call the real function in `eqs()`: `global acb,MU2,L; acb,MU2,L=sp.Integer,mu**2,l; R2,R3,R4=rhs(Ga,Q,Ph,1/Ga,1/F,sig,tau,m)`, and compare these with B2, B3, B4. I tested this form in `check_rhs.py`.

**2. Minor (missing justification).** *Place:* B.4 step 6, line 136, "G depends analytically on (p,g,μ²)".
 Step 5 shows holomorphy in p only. The pole piece is a singular initial value problem, so the standard theorem on parameters does not apply there directly.
 *Fix:* add: "Steps 2–3 also work with g and μ² as complex parameters: the coefficients are rational functions of (p,g,μ²), and the self-map property was verified for complex balls of radius 10⁻¹² in all of p, g, μ²; so G is holomorphic in (p,g,μ²)."
 For this make g and MU2 balls in the polydisc run of `certificate()` (this is what `check_gmu.py` does; it succeeds for all four members).

**3. Minor (statement can be proved).** *Place:* B.4, line 94, "numerically Λ=0 along this whole branch".
 I confirm it numerically (Λ and Φ* below 10⁻⁴⁸ for ε=0.1,…,0.6, `check_branch.py`), but there is a short proof. Let I₅ be the integral in (B5), J:=∫Γ(Φ−Φ*)dx, c:=|Q'(−1)|+|Q'(1)|>0. (B5) says 2l∫Γdx=Φ*I₅, the identity says −2lJ=Φ*c; hence Φ*(c+I₅J/∫Γdx)=0.
 On the branch I₅=(4/3)ε+O(ε³) and J=(4/3)ε+O(ε³), so the bracket is positive for small ε≠0. Hence Φ*=0 and Λ=0, and by analyticity this holds along the whole branch. *Fix:* replace "numerically" by this argument.

**4. Minor (wording).** *Place:* B.4, line 94, "a different branch, on which Φ changes sign or stays close to Φ*".
 This is not true for the member 0.28 of the table: there −0.334≤Φ≤−0.0166, no sign change and Φ(0) is not close to Φ*. *Fix:* "on which Φ−Φ* and Φ* have opposite signs" (true for all members that I checked).

**5. Minor (missing derivation).** *Place:* B.4, line 94, the identity in brackets. No proof or script is given. *Fix:* quote K from answer 7.

**6. Typo.** *Place:* B.4 step 3, line 121, "the polynomial plus r(|y|/ρ)^{N+1}". The r_i belong to the three functions Γ,F,Φ_y; for the eight components of 𝒰 the program uses their own tail bounds. *Fix:* "plus e(|y|/ρ)^{N+1}, e the tail bound of the function in question".

**7. Typo.** *Place:* B.4 step 1, line 112, "For Q>0 the equations are a regular analytic first-order system": it needs Q,Γ,F>0.

**8. Optional.** The table column "orders N" refers to G(p⁰) and the difference quotients; the polydisc run uses smaller orders (`orders(g,12,…)`). This is harmless, because the bounds are rigorous for every N, but one could say it. The members 0.25 and 0.40 could be added to the theorem with more pieces.

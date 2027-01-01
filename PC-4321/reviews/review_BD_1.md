# Referee report 1 on parts B (Theorem B) and D (Theorem D)

Files read: `solution/parts/D_zero_dipole_nogo.md`, `solution/parts/B_zero_dipole.md`, `solution/code/{thmD_identities,thmB_perturbation,nh_vframe_check,nh_reduction_check}.py`. Nothing else in the run folder was read (section B.4 ignored as instructed). Own scripts: `scratch/review_BD/r1 ... r10`, outputs in `scratch/review_BD/out/`. Line numbers refer to the .md files.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem D (zero dipole charge forces k != 0, k parallel to v; all lambda) | **Correct after minor fixes.** I found no wrong step. One justification is missing (issue 1); I closed it. |
| Theorem B (existence of zero-dipole S^1xS^2 near-horizon geometries, \|lambda\|<1) | **Correct after minor fixes.** I found no wrong step. Fixes concern the wording of the statement and of the comment after it (issues 2, 3) and small omissions in the proof (6, 7, 8). |

I could not break either proof. The first step not justified as written is the reduction "field equations => ODEs" in D.1 (issue 1).

## 2. Issues

**1. Gap (closed here) - D.1, lines 20-21, and docstring of `nh_reduction_check.py`.**
Theorem D is a non-existence statement, so it needs: field equations => (D3)-(D6), (D7)-(D9). The two quoted scripts check only the opposite direction (reduced ODEs + constraint => field equations), although the docstring says "equivalent". The needed direction is true. The six components E_vr, E_11, E_12, E_22 (Einstein) and M_1, M_2 (Maxwell) are affine in (Q'',Gamma'',p'',omega'',a_1'',a_2''), with determinant exactly **-Q^5/(16 Gamma^6)**, non-zero wherever Q, Gamma > 0. They vanish on the reduced system without using the constraint. So these six equations are equivalent to the six ODEs. Symbolic proof in 4 s: `r9_necessity_symbolic.py`. Fix: add this sentence and the check.

**2. Minor (statement misleading as written) - B, lines 5-9, (B0).**
The theorem is stated "for every Lambda<0", and then the curve is said to "start at the extreme Kerr string throat". At fixed Lambda this is not true: g = eps^4(1-lambda^2)/(9|Lambda|)(1+O(eps^2)) -> 0, so Gamma -> 0 and F -> infinity as eps -> 0. The curve starts at the Kerr string throat only at fixed g (then Lambda = -l(eps)/g -> 0), or after rescaling by 1/g. Also:
- g and eps are not defined in the statement for eps != 0. The proof uses F(0)=1/(4g^2), Phi(0)=eps sqrt(g).
- The error term of Phi in (B0) should be sqrt(g) O(eps^3).

**3. Minor (overstatement) - B, lines 11-12, and D, line 26.**
- "...is false even if the dipole charge is required to vanish" is proved only for |lambda|<1. For |lambda|=1 (minimal gauged supergravity) nothing with q=0 is proved in this file, and for |lambda|>1 this branch has Lambda>0 (numerically l = -4.85e-6 at lambda=1.2, eps=0.1). Add "for |lambda|<1". The same qualifier is missing in D, line 26 ("Part B shows that this remaining case does occur").
- The conjecture is not stated in either file, so "the key lemma one would need" cannot be verified from them. A safe formulation: for |lambda|<1, no argument using only the near-horizon equations, the topology S^1xS^2, Lambda<0 and q=0 can exclude such horizons. It should also say that a near-horizon geometry is not yet a black hole with AdS_5 asymptotics.
- The second half of the sentence (BTZxS^2, q != 0, all lambda) is correct; I verified it directly (section 3.1).

**4. Minor - D, line 24, statement (1).**
v is defined only "up to scale" (line 15), but 2|Lambda| int Gamma dx < (8/3) c q is not invariant under rescaling v. The normalisation v = d_2 - omega_0 k, with (k,d_2) the frame in which det gamma = Q/Gamma, appears only inside the proof (line 38). It belongs in the statement.

**5. Minor (statement weaker than the proof, possibly misleading) - D, line 24, statement (2), and D.3.**
For lambda != 0 the case k=0 cannot occur at all, whatever q is. Z vanishes at both poles, so 0 = [Z] = 2 mu e q. If q=0, D.3 gives the contradiction. If e=0, then Z=T=0 and the integral of (D8) reads 0 = 2lI + (4/3) int Q a_1'^2/p > 0. For lambda=0, statement (2) is sharp: the dyonic AdS_2xS^2xS^1 has k=0, q != 0, Lambda<0 (exact example in `r10`). Suggested statement: "if k=0 then lambda=0 and q != 0". Both D.2 and D.3 use only l >= 0, so Theorem D also holds for Lambda=0.

**6. Minor - B.1, lines 27-28.**
"C is bounded there" needs one line. The terms (p'/p)Q' and Q(p'/p)^2 each diverge like 1/Q. They combine to (p'/p)(Q' - Q p'/p) = (p'/p) Q (Gamma'/Gamma + F'/F), which is bounded.

**7. Minor - B.2, line 40.**
The domain is written as R x C^1_ev x C^1_ev x C^1_ev, but the codomain (line 54) contains {zeta(0)=0} and {phi(0)=0}. The normalisations zeta(0)=0, phi(0)=1 must be part of the (affine) domain. Otherwise F_2 and F_4 do not map into the stated space and D_X F is not an isomorphism.

**8. Minor - B.2, line 67 (smoothness).**
The bootstrap also needs the regularity of theta: Gamma in C^m => Q in C^{m+2} => theta in C^{m+1}. This is true but not mentioned.

**9. Minor - D, line 26, "the horizon can rotate only along the S^2".**
k is the near-horizon rotation vector, not the angular velocity or the angular momentum of a black hole. For lambda != 0 the solutions of Theorem B have non-constant omega (omega(1)-omega(0) = -2.0e-4 at eps=0.2, lambda=0.5), so no choice of the S^1 generator is orthogonal to v. Say "the vector k points along the S^2".

**10. Minor - D, line 76, and `thmD_identities.py`, lines 32-33.**
"All algebraic identities of D.2 and D.3 are verified" is slightly too strong. The script announces that (D4) follows from E6 but contains no check of it (J2, D2 are unused), and it does not check the integration by parts for q (line 39). Both are correct by hand and in my tests.

**11. Remark (no error) - D.1, lines 8-15, class of geometries.**
The class is stated correctly and is not restrictive; see 3.1. Worth adding: C^2>0 is not an extra assumption, since for Lambda<=0 it follows from Q'' = -2C^2+6l Gamma and Q>0 between two zeros.

**12. Typos.**
- B line 54: "polynomial expression" should be "polynomial in eps, divisible by eps^2, with coefficients analytic in X" (it contains 1/theta, e^eta, e^zeta).
- B line 88 refers to a section B.5 that does not exist.
- `nh_reduction_check.py` docstring mentions (E1)-(E8); only E1-E6 exist.
- F denotes both the Maxwell field and a metric function; A denotes both the potential and an integral.

## 3. What I checked independently

The four author scripts run and pass (1.5, 5.6, 3.8, 10.4 s).

### 3.1 Equations and class (`r1`, `r2`, `r9`, `r10`)
- Own evaluator of the 5D equations in exact rational arithmetic (random 2-jets, Ricci tensor from dg and ddg, no symbolic algebra). At 8 random points, with general k, k=(1,0) and k=0: the reduced system plus constraint kills all 15+5 components exactly, and conversely the 20 equations have rank 6 in the second derivatives with the reduced system as unique solution. If the constraint is violated, only E_xx fails.
- Action => field equations, including the coefficient lambda/(2 sqrt3), redone by hand.
- Class (D1): I started from Gamma(-C2(x) r^2dv^2+2dvdr)+Gamma dx^2/Q+gamma_ij(dphi^i+k^i(x) r dv)(dphi^j+k^j(x) r dv) and A = A_v(x) r dv + a_i dphi^i. E_xi is proportional to gamma_ij k^j', so k is constant. M^x = -(Q/Gamma^2)(A_v'-k^i a_i'), so A_v = e+k^i a_i. Then E_vx = -r C2', so C2 is constant. The only global input is F(d_1,d_2)=0, which follows from the zeros of v.
- BTZxS^2: exact solution for lambda != 0 (Gamma=1, P=4, l=1/2, c=3, C^2=4, mu=11/5); 2lI = 2 < (8/3) c q = 12.

### 3.2 Theorem D
- Every identity in D.2 and D.3 re-derived by hand: (D3)-(D10), ring condition, formula for q, elimination of C^2 and A, the X_2, X_4 bookkeeping, the case mu e=0.
- Boundary terms: P>0 on [x-,x+] when k is not parallel to v; Q P'/P, Q Gamma'/Gamma, Phi Q Phi'/P -> 0; f>0 at the poles; Z,T -> 0; W = Gamma f a_1' bounded, so delta W -> 0. All correct.
- Numerical test with all boundary terms kept (`r6`): general second-order system integrated from random interior data, 5 runs for D.2 and 5 for D.3. The integrated identities hold with errors between 1e-15 and 5e-11.

### 3.3 Theorem B, analysis
- (B1)-(B4) agree with the general system for k1=1, k2=0. The constraint is E_xx = C/(2Q). Along solutions of (B1)-(B4) that violate it, Q*C (read off from the 5D E_xx) is constant to better than 12 digits (`r10`).
- (O1)-(O3), analyticity of F, compactness of the perturbation in the Gamma-block, the even/odd kernel functions, the Volterra block, the bootstrap, the period formula, smoothness of omega, a_2 and of the potential at the poles, and the scaling argument: checked by hand, all correct.
- The printed map F implemented literally (`r5`): it vanishes on my numerical solutions to 5e-16. D_X F(X_0,0) has exactly zero entries above the block diagonal, dF_1/dl = 2.666666666667, and det of the eta-block = -2.086, -2.058, -2.044 for N=32, 48, 64 (non-zero limit, close to -2).

### 3.4 Expansion (`r7` and by hand, with x=tan(u/2))
- Explicit third-order solution: phi_3(u) = 1/6 - mu^2/4 + (3mu^2-10)cos(2u)/36 + (3mu^2+2)cos(u)/18, hence **phi_3(1) = 4/9 - mu^2/3**.
- **l_4 = (1-lambda^2)/9** from the solvability of (B2) at O(eps^4), without using (B5).
- f_2 and gamma_2 confirmed.

### 3.5 Independent numerical solution of (B1)-(B4), g=1
Method 1 (`r3`): Chebyshev collocation, residual in 45-digit arithmetic. Method 2 (`r4`): 34-term Taylor series at the singular pole, then DOP853 shooting on six pole parameters.

| lambda | eps | \|Lambda\| collocation | \|Lambda\| shooting | eps^4(1-lambda^2)/9 | ratio - 1 |
|---|---|---|---|---|---|
| 0 | 0.1 | 1.1046354359243522e-5 | 1.1046354359243e-5 | 1.1111111e-5 | -0.00583 |
| 0 | 0.2 | 1.7368422736813537e-4 | 1.7368422736812e-4 | 1.7777778e-4 | -0.02303 |
| 0.5 | 0.1 | 8.2827953933883538e-6 | 8.2827953933861e-6 | 8.3333333e-6 | -0.00606 |
| 0.5 | 0.2 | 1.3013001103234476e-4 | 1.3013001103234e-4 | 1.3333333e-4 | -0.02402 |
| 0.9 | 0.1 | 2.0971813051421680e-6 | 2.0971813051403e-6 | 2.1111111e-6 | -0.00660 |
| 0.9 | 0.2 | 3.2888676048013769e-5 | 3.2888676048012e-5 | 3.3777778e-5 | -0.02632 |

- The deviation scales as eps^2, as claimed. Richardson extrapolation of l/eps^4 gives 0.1111110993, 0.0833333221, 0.0211111097 for lambda = 0, 0.5, 0.9, against (1-lambda^2)/9 = 0.1111111111, 0.0833333333, 0.0211111111.
- A regular even solution with Gamma, F, theta > 0 exists in every case tried with |lambda|<1 (also lambda=0.99, and eps=0.05 and 0.4). Chebyshev coefficients of Gamma, F, Phi, Q decay exponentially, to below 1e-25 at order 64 (checked for eps=0.2, lambda=0.5), consistent with smoothness up to the poles.
- Full 5D test (`r5`): metric and gauge field rebuilt including omega and a_2, derivatives taken from the interpolant and not from the ODEs. Einstein and Maxwell-CS residuals are at most 3e-22 at six points per solution, including x=-0.999. The solution rescaled with sigma=1.7 and Lambda/sigma^2 also passes (1e-23) (`r8`).
- The constraint, which was not imposed, holds to 2e-14 (relative). (B5) holds to 12 digits. Phi*/eps^3 = 0.4442 (lambda=0) and 0.3331 (lambda=0.5) at eps=0.05, against 0.4444 and 0.3333.
- Conical condition (eps=0.2, lambda=0.5): p/s^2 = 0.998748 at 1-x=1e-4, extrapolating linearly in 1-x to 0.998685, equal to (Q'/(2 Gamma sqrt F))^2 = 0.998685 from the text.
- Sign structure: for lambda=1 this branch has |l| < 1e-28; for lambda=1.2, l<0.

## 4. What I could not check
- The cited papers (arXiv:1808.02727, 2606.26263, 1308.6461) and what they state: no network access, and I was told not to read other files. The mathematical content used from them (form (D1), existence of BTZxS^2) I verified directly.
- The precise wording of "the conjecture", novelty, and compatibility with theorems claimed in the literature.
- Section B.4 (|lambda|=1, second branch).
- Large eps. A coarse continuation at N=48 converged up to eps=2.0 (lambda=0), 1.2 (lambda=0.5) and 0.8 (lambda=0.9) and then failed. I did not investigate whether this is a fold or only the step size. It does not affect Theorem B, which is a small-eps statement.

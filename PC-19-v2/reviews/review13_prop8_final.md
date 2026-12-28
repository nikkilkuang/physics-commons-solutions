# Review 13: Proposition 8 and its proof, subsection 3.9 (FINAL)

Start: Sun Dec 27 12:49:53 UTC 2026.  End: Sun Dec 27 12:58:04 UTC 2026.
Object: /workspace/reviews/work14/solution_snapshot.md (copy of /workspace/solution/solution.md),
sha256 0c1f8a8f6d2cb3f15012e700eabfacb60983a82e8acf0b51b287bf1a7b2b77c4
Taken as proved, as instructed: Theorem 2 part 0 (3.1), (3.6), Lemma 4. Earlier reviews were not read. Own scripts: work14/sym_check.py, sym_check2.py, sym_check3.py, num_check.py.

## Verdicts
 (a) Step 1: CORRECT.   (b) Step 3 from "The end point R": CORRECT.   (c) the rest of 3.9: CORRECT.
No gap found. Required changes: NONE. Three optional clarifications of wording are at the end.

## (a) Step 1
- Existence: T = u(x)/4 < u(x)/2 <= d(x,Gamma), so {d(.,x) <= T} is a compact subset of int D and the geodesic exists for |t| <= T. The text only says "It does not meet Gamma" (see O1).
- Sign: Hess_h N(X,X) = -N sec(X,xi), recomputed for g = e^{2a}(dx^2+dy^2)+N^2 dtheta^2, residual 0. Size: u >= (3/4)u(x), so |sec| <= C0/u^2 <= (16/9)C0/u(x)^2 = k^2, k = 4 sqrt(C0)/(3u(x)). Only y'' <= k^2 y is used.
- Backward: if v(0) = k coth(kT') with T' < T, then v(t) >= k coth(k(t+T')) for t < 0, infinite at -T' in (-T,0). Forward: v(t) <= -k coth(k(T'-t)). But v is bounded on [-T,T], since y is smooth and > 0 there. Contradiction in both cases.
- Constant: kT = sqrt(C0)/3 and k u(x) coth(kT) = (4 sqrt(C0)/3) coth(sqrt(C0)/3) = C1. All X in T_xD are covered, so the bound is for |dN|. Test on the sine-cone: C1 = 4.32, actual maximum of |dN|u/N on {d >= u/2} is 1.88.

## (b) End point R to the end of Step 3
- First integral: (u^2 f N')' = -4u^2 fN = (u^2 N f')' and (u^2(fN'-Nf'))' = 0 on solutions, residuals 0. Value at r = 0: f = 1, N = 0, N' = 1, so u(0)^2, and u(0) >= eps0/2 > 0.
- u_R = 0: (f/N)' = -u(0)^2/(u^2N^2), with u <= R-r and N <= 1 (limit of N_i <= 1). So f/N -> -infinity. Correct; nothing on f or N at R is needed.
- u_R > 0: |Rm| <= C0/u^2 passes to the limit on every [0,r'], r' < R, so f'' = -Kf, N'' = -K'N are bounded on the bounded interval, and u'' by the rr-part of (E_2). C^1 extension: correct. f(R), N(R) > 0 contradicts maximality, as the system is regular there. N(R) = 0 gives u_R^2 f(R)N'(R) <= 0 < u(0)^2; this also covers f(R) = N(R) = 0. So f(R) = 0 < N(R) and f'(R) = -u(0)^2/(u_R^2 N(R)) < 0. (This case is not void: u = 1/2, f = cos(sqrt2 r), N = sin(sqrt2 r)/sqrt2 is an instance, so the Gauss-Bonnet step is needed.)
- Zero of f_i: with a = |f'(R)|, |f''|, |f_i''| <= B and closeness s^2 at R-s one gets f_i(R-s) >= as - O(s^2) > 0 and f_i(R+s) <= -as + s^2(9B/2+1) + 2s^3 < 0. u_i >= 2c-2s >= c up to R+s for s <= c/2. N_i stays >= N(R)/2, so the geodesic does not reach Gamma_i before R+s.
- Covering: Gamma_i is a geodesic, so the derivative of E_i in z is a Gamma_i-Jacobi field of length |f_i|, and r_i(z) is the first focal point. A shortest curve from x to Gamma_i meets Gamma_i only at its foot, orthogonally, so it is some E_i(.,z) with length d(x,Gamma_i) <= r_i(z). The varied curves stay in D_i. Correct.
- Area: Jacobian f_i >= 0 on 0 <= r <= r_i(z), f_i bounded, r_i(z) < R+s, so area <= C L_i. Gauss-Bonnet: k_g = 0 on Gamma_i, chi = 1, so the integral of K is 2 pi, while |integral| <= (C0/c^2) C L_i -> 0. Contradiction. Correct.

## (c) The rest
- (3.18): both formulas recomputed for general h, N, u, residual 0. (3.19): boundary terms are 0 and -int u^2 ds. Check on the round solution u = 1/2, radius 1/sqrt2: Vol = pi^2/sqrt2 on both sides.
- Step 2: phi vanishes near Gamma since eps < delta. d(x,Gamma) >= u(x)-eps >= u(x)/2 needs u(x) >= 2 eps, true as u >= delta >= 2 eps. The factor 1-16 delta^2 >= 3/4. The sum gives k1+1 <= 8C2/3 <= 3C2, and 2^{-k1-1}/8 < 2 eps gives eps > 2^{-3C2}/16. If eps >= 1/16 the claim is trivial. k1 >= 0 because eps < 1/16.
- r1: r1 = min(eps0/4, eps0/(4 sqrt(C0))) works (cos 1 > 1/2, cosh 1 < 2, sin 1 > 1/2).
- The limit: volume element f_iN_i >= r/4, curvature bounded, so the argument of 3.8, Step 1 applies to relatively compact balls. theta = const is totally geodesic, so (r,theta,z) are normal coordinates of the axis with a parallel frame and converge. Periods L_i -> 0 give independence of z.
- ODE system solved for f'', N'', u'': denominators only f, N, u. mu is conserved. The 5-dimensional metric has Ric = 4 in all components for mu = 1. H = 4h, h' <= -1-h^2, so R <= pi.
- Continuation: R* >= r1; s is small also against r1/2. f_i, f_i', N_i, N_i' are bounded on [R*-s,R*+s] by Gronwall, so f_i, N_i >= c. If R*+s >= R, the limit would extend the solution beyond R, so the contradiction holds in any case. Correct.
- Conclusion: the arc has half length <= eps0/2 and fits in Gamma as L(Gamma) >= L0. v0 is universal, not explicit. Lens space remark: D = hemisphere/Z_p, integral of K = 2 pi/p. Correct.
- The last sentence of the proposition (volume condition can be omitted) follows for solutions whose action has a fixed point, as stated.

## Optional wording (the verdicts do not depend on it)
 O1, Step 1: replace "It does not meet Γ, and u ≥ ¾u(x) along it, because |du| ≤ 1." by "It exists for |t| ≤ T and does not meet Γ, because D is compact and T < u(x)/2 ≤ d(x,Γ); and u ≥ ¾u(x) along it, because |du| ≤ 1."
 O2, Step 3, case u_R > 0: replace "At r = R − s the functions" by "On [0,R−s] the functions". "No zero in [0,R−s]" and u_i ≥ c there use the closeness on the whole interval, which the paragraph "For every r' < R" gives.
 O3, after (3.20): "f_i is the length of a Jacobi field" → "f_i is the signed length of a Jacobi field" (f_i < 0 beyond r_i(z)).

## Note on the live file
While this report was being written, /workspace/solution/solution.md was changed (12:57:35 UTC, sha256 b80c4b4d5df96e2ff9e87856f5f25aab57f64dab0ef425b8165790fd6e4af53b, copy in work14/solution_later.md). The diff against the snapshot is three lines, all in 3.9, and is exactly O1, O2 and O3 (O3 with the addition "it changes sign at its zeros", true because zeros of a nontrivial solution of f'' = -Kf are simple). I read the three new sentences in place: they are correct, and the verdicts hold for that version too. The statement of Proposition 8 is unchanged.

## Not checked
Theorem 2 part 0. Of (3.6) and Lemma 4 I only recomputed the identities (3.5) and (3.15) (by hand for lambda = 4 in general, by sympy on z-independent data: they hold) and read the blow-up part of Lemma 4 without finding an error. Quoted standard facts: injectivity radius estimate, elliptic regularity and convergence in harmonic coordinates, focal point theorem. The proofs of Theorem 7 and Corollary 3, and all other sections. The author's scripts were not run; check_link.py (8) was only read, to see that the references point to the right formulas.

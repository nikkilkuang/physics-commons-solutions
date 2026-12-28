# Review 12: Proposition 8 and its proof (subsection 3.9)

Start: Sun Dec 27 12:36:02 UTC 2026. End: see last line.
Object (version A): copy /workspace/reviews/work13/solution_snapshot.md, sha256
b8eac2f28d71d6c4eb9444e839bd57f8fe5ebb3aad9a88271f7932145fe589ae. All sections up to "Not checked" refer to it, except where version B is named.
While I was finishing, solution.md was changed with proposals of this report (12:49 UTC). Version B: copy solution_snapshot2.md, sha256
0c1f8a8f6d2cb3f15012e700eabfacb60983a82e8acf0b51b287bf1a7b2b77c4. Its changed passages are checked in "Second reading" below.
Read: Section 1, 3.1-3.5, Lemma 4, 3.8, 3.9. Own scripts: /workspace/reviews/work13/c1 ... c12 (*.py). No verdict relies on the author's scripts.

## Result
Version A: no gap found. Every step of 3.9 follows from the written text, up to three short repairs (R1-R3). None of them changes a statement or a constant.
Version B: correct, R1-R3 are done, no required change is left.

## Verdicts

**1. (3.18), (3.19): correct.**
- (3.18) recomputed for h = e^{2a(x,y)}(dx²+dy²), general N(x,y), u(x,y): residual 0 for both formulas (c1).
- Signs: the outward derivative of N on Γ is −1, so ∫_D div(u²∇N) = −∫_Γ u² ds; the boundary term of the second formula contains the factor N = 0.
- Round metric (K = 2, u = 1/2): ∫N = 4∫u²N = ∫_Γu² = √2π/4, and Vol = π²/√2 on both sides.
- Sine-cone (Γ is two arcs of length π): all three integrals are π/3, and Vol = 2π²/3 on both sides (c2).
- Three Böhm solutions, own shooting, u(pole) = 0.11779, 0.02357, 0.00466: (3.19) becomes ∫a²dt = ∫b²dt. The values are 0.5239429/0.5239429, 0.5236015/0.5236021, 0.5235988/0.5236144 (c4). The last difference falls from 1.6·10⁻⁵ to 1.5·10⁻⁸ when the integration starts at t = 3·10⁻⁶ instead of 10⁻⁴ (c10).

**2. Step 1: correct as written.**
- The ball of radius u(x)/4 stays in int D, and D is compact, so exp_x is defined there. On it u ≥ ¾u(x), so |K| ≤ (16/9)C₀ < 2C₀, 2|d log u| ≤ 8/3 < 4 and 4u(x)² ≤ 4.
- After the pull-back by exp_x only C₀ enters, so C₁ is universal.
- Harnack's inequality is not needed; see S1 for a proof in three lines with an explicit C₁.
- Test: on the round metric and on the three Böhm solutions sup |∇N|u/N over {a·α ≥ u/2}, which contains {d(x,Γ) ≥ u/2}, is between 2.97 and 3.09 (c6). S1 with C₀ = 1 gives 4.15.

**3. Step 2: correct.**
- φ is Lipschitz and 0 near Γ (u ≤ ε < δ there), so there is no boundary term, and the sign is right.
- On {δ ≤ u ≤ 2δ}: d(x,Γ) ≥ u − ε ≥ u/2, so Step 1 applies.
- 4∫_{u<2δ}u²N ≤ 16δ²∫N ≤ ¼∫N. The closed dyadic sets overlap at most twice. Hence k₁+1 ≤ (8/3)C₂.
- Since 2^{−k₁−1}/8 < 2ε, this gives ε ≥ 2^{−3C₂}/16. The text says only "bounds ε from below"; this value can be inserted.

**4. Step 3: correct after the small repairs R1-R3.** Checked separately:
- (3.20): sec(X,ξ) = −Hess_hN(X,X)/(N|X|²), symbolically (c1). f_i(0) = 1 and f_i'(0) = 0 because Γ_i is a geodesic.
- Convergence although L_i → 0: it is applied to the metrics dr² + f_i²dz² + N_i²dθ² on (disk)×R, not on S³. For r ≤ r₁ they are uniformly bi-Lipschitz to the flat metric, so small balls do not collapse. θ is the global coordinate of 3.1, so the period L_i in z involves no rotation in θ. A smooth limit with periods L_i → 0 does not depend on z.
- ODE system: rr, zz and θθ give f'', N'', u'' as smooth functions of (f,f',N,N',u,u') for f, N, u > 0 (c1).
- H' = −|A|² − 4 with |A|² ≥ H²/4 in four directions, so arccot(H/4) has derivative ≥ 1 and R ≤ π.
- Continuation: R* < R, so f, N, u ≥ 3c on [r₁/2,R*]. u_i ≥ c up to R*+s follows from |du_i| ≤ 1 alone, and then f_i, N_i ≥ c from (3.20). This also shows that the geodesic does not reach Γ_i before R*+s. No circular argument.
- u_R = 0: (u²Nf')' = −4u²Nf is the zz-equation (c1). u²N ≤ (R−r)² uses N ≤ 1 for the limit, which is available because convergence holds for every r' < R.
- u_R > 0: with b = |y'(R)| for the function y that vanishes at R, y_i(R+s) ≤ −bs + O(s³) + o(1), so a zero before R+s exists for every z, uniformly.
- Covering: a shortest curve from x to Γ_i is a geodesic, orthogonal to Γ_i, meets Γ_i only at its end and has no focal point before x. So its length is ≤ r_i(z).
- Area ≤ C·L_i, |K| ≤ C₀/c², geodesic boundary, Euler characteristic 1: ∫K = 2π is contradicted.

**5. Conclusion and use: correct, for actions with a fixed point only.**
- The arc has length ≤ L₀ ≤ L(Γ), and on it u ≥ ε₀ − ε₀/2.
- The volume enters Theorem 7 and Corollary 3 only through "Vol ≥ v", so v = v₀ may be used for sequences whose actions have fixed points. The constant c in Corollary 3 then does not depend on v for these actions.
- For circle actions without fixed point (3.19) is not available, and the condition in the last sentence of Theorem 7 must stay. The text says this correctly ("for these solutions").

## Required changes (all in 3.9, wording only)
R1. "C₁, C₂ and all other constants below are universal" is false for Step 3. Replace by: "C₁, C₂, ε₀, r₁ and L₀ are universal; the numbers c, c₁, s and C in Step 3 depend on the limit solution (f,N,u), but not on i and z."
R2. Case u_R > 0: maximality of R also needs a limit of u' at R. Replace "f and N extend to R in C¹." by: "f and N extend to R in C¹, and so does u, because |Hess u| = ½u|Ric − 4g| is bounded there."
R3. "let r_i(z) be the first one": N_i also vanishes at r = 0. Write: "one of the two functions has a zero in (R−s,R+s), and for large i neither has one in (0,R−s]; let r_i(z) be the first zero with r > 0".

## Recommended changes
S1. *Elementary Step 1.* Let c(t), |t| ≤ u(x)/4, be a unit speed geodesic of D with c(0) = x; it does not meet Γ. By Hess_hN(X,X) = −N sec(X,ξ) the function y = N∘c > 0 satisfies |y''| ≤ k²y with k = 4√C₀/(3u(x)). So v = y'/y satisfies v' ≤ k² − v², hence |v(0)| ≤ k coth(k u(x)/4), since otherwise y would have a zero on the interval.
 Therefore C₁ = (4√C₀/3)·coth(√C₀/3). No harmonic coordinates and no Harnack inequality; ε₀ becomes an explicit function of C₀.
S2. *Shorter end of Step 3.* (3.18) for ∂_θ and ∂_z gives the first integral u²(fN' − Nf') = u(0)² (c8: derivative 0). If u_R = 0, then (f/N)' = −u(0)²/(u²N²) ≤ −u(0)²/(R−r)², so f/N → −∞: contradiction. If u_R > 0, then N(R) = 0 would give f(R)N'(R) > 0, impossible; so f(R) = 0 < N(R), and r_i(z) is always a focal point.
S3. In "the pull-backs converge" add: "every subsequence has a further subsequence that converges to this same limit, so the chosen sequence converges."
S4. κ in (3.20) is already the Gauss curvature of ĥ (Theorem 2, (3.1)-(3.7)), and it differs for the two functions: use another letter. Say that E_i is extended to θ by the circle action where E_i^*g_i is used.
S5. Section 5, standard facts: add Harnack's inequality (unless S1 is used), the theorem of Gauss and Bonnet, focal points of a geodesic.
S6. Section 1: replace the status remark in Proposition 8; add Proposition 8 to "What is new". "the last kind can occur only if the volume tends to 0": add "so, by Proposition 8, not for circle actions with a fixed point". Section 4, R9: "a volume that stays bounded below" can become "a circle action that has a fixed point".
S7. The last remark of 3.9 can be made complete. If M is any closed 3-manifold with such a solution and action, then π₁(M) is finite (Myers for g + u²dΩ²) and the action lifts to S³ with a fixed point. With Bishop's inequality this gives v₀/|π₁(M)| ≤ Vol(M,g) ≤ π²/|π₁(M)|.

## Attempts to break the statement (λ = 4, μ = 1, circle action with a fixed point)
- *Lens spaces, round metric, u = 1/2:* exact family, Vol = π²/(√2 p) → 0. Steps 1 and 2 and (3.19) hold. Only the last line of Step 3 fails: D has a cone point and ∫K = 2π/p.
- *S³ with a cone angle √2·L along the dual circle:* dr² + cos²(√2r)dz² + ½sin²(√2r)dθ², u = 1/2, period L of z arbitrary. Exact, Vol = πL/2 → 0, ∫K = √2·L (c7). Every other line of 3.9 holds for it; on smooth S³ only the line with Gauss and Bonnet excludes it.
- *Other z-independent limits:* I integrated the ODE system of Step 3 for u(0) between 0.01 and 0.999. At 134 values other than 1/2 at least one of the bounds |du|² + u² ≤ 1, |∇N|² + N² ≤ 1 is violated before the end (c5). At 120 values the exponent of u at the end, divided by u(0) − 1/2, is ≥ 0.37, so the end is singular (c8). So the round solution is the only collapsed limit seen (floating point, not a proof).
- *max_Γ u → 0:* no candidate found. Among the z-independent solutions those with small u(0) violate |du| ≤ 1 before their end (c5). Excluded by Step 2.
- *LCF solutions:* Vol = 6.9789 (round) and 6.5841, 6.5798, 6.5797 for the three Böhm solutions above; limit 2π²/3 = 6.5797. No other one with u(pole) in (0.004, 0.75) was found, with or without reflection symmetry (c11). No collapse.
- *Other closed 3-manifolds:* S²×S¹ and all M with infinite π₁ carry no solution. With such an action M is S³ or a lens space (the deck group acts freely on the lifted axis and is cyclic), so by S7 the volume tends to 0 exactly when |π₁(M)| → ∞.
- *Circle actions on S³ without fixed point:* not covered by Proposition 8. For weights (p,q) the same integration gives Vol = 2π²·|w|u²/(pq) with w of 3.1, wu² constant (local formula and round metric checked in c10); this gives no lower bound by itself. No collapsing example found, but I did not search systematically.

## Second reading: version B (changed passages of 3.9 and Section 1)
- *Constants:* the new sentence is right (R1 done). c₁ no longer occurs.
- *New Step 1 (= S1): correct.* k² = C₀/(¾u(x))², kT = √C₀/3 and k coth(kT) = C₁/u(x) hold exactly. The extremal function sinh(k(T−t)) and its mirror image give equality, so both directions of the comparison are right (c12). In the second direction v tends to −∞, not to ∞; "the same happens" is acceptable.
- *Step 2:* 2ε > 2^{−k₁−1}/8 and k₁+1 ≤ 3C₂ give ε ≥ 2^{−3C₂}/16. As this number is ≤ 1/16, it also covers ε ≥ 1/16. Correct.
- *Subsequences, extension of E_i to θ, K_y instead of κ:* done, correct (S3, S4).
- *End point R (= S2 and R2): correct.* The value of u²(fN' − Nf') at 0 is u(0)², because f = N' = 1 and N = 0 there. u'' is bounded by the rr-part of (E_2). N(R) = 0 is excluded also if f(R) = 0. f'(R) = −u(0)²/(u_R²N(R)) < 0; on the round solution both sides are −√2 (c12).
- *Last bullet (R3): correct.* s must also be small compared with N(R) and |f'(R)|; "small" covers this. In 500 random perturbations of the round solution with |K_y| ≤ 4, N_i stayed positive and f_i had its zero in (R−s,R+s) (c12).
- *Section 1 and R9:* the sentence "so by Proposition 8 not if they have a circle action with a fixed point" follows from 3.8, Step 4, with v = v₀. The new wording of R9 is right.
- Not taken over: S7 (optional).

## Not checked
- Theorem 2 part 0, and Theorem 7 with its proof (read, not refereed). For Lemma 4 and (3.6) I checked only the identities (3.15) and (3.5) and read the arguments (c9 and by hand); no error seen.
- The standard convergence theory (harmonic coordinates, C^{1,α} compactness) is used as known.
- The author's script check_link.py: I ran it once and looked only at item (8) (version B, all seven lines ZERO), to see that the reference is right.
- All statements marked c3-c6, c8 (scan), c11, and the perturbation test in c12 are floating point.

End: first reading 12:49:56 UTC, second reading Sun Dec 27 12:51:46 UTC 2026

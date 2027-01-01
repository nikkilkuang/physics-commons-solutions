> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 1 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report 1: Theorem 2.1 (upper bound, both admissibility rules)

Files read: `task.md`, `solution/solution.md` (sections 0, 1, 2; the file ends there, line 144), `solution/checks/*.py`.
No other file and no source was consulted, so agreement of the definitions with the literature is checked only against the wording of `task.md`.

## Verdict: correct after minor fixes

I re-derived every step and found **no mathematical gap or error**. There is no step that I could not follow.
The fixes in section 2 are one missing convention, two inaccurate or incomplete sentences, and notation. None of them changes the statement or the construction.
The independent end-to-end numerical test (section 3) agrees with all claims, including the exact values of E and P.

What is proved is only `limsup m_B(S_r)/Vol <= sqrt(mu^2-|J|^2)`. The reviewed file contains no lower bound, so convergence and the value of the limit are not established by it, except when mu(p) = |J(p)| (limit 0).

## 1. Re-derivation, step by step

**Scaling (point 5).** With g = r^2 g_r, K = r K_r: H and tr_S K scale by r, mu and |J| by r^2, E, P and m by 1/r. OK.

**Section 1.** L(df⊗df) = d_i(f_i Δf − f_ij f_j) = (Δf)^2 − |Hess f|^2. OK. For (1.3), with X = h(n,.)^T:
H'_h = ½ ∂_s tr_S h − h_nn/s − div_S X and flux = 2h_nn/s + div_S X − tr_S h/s − ∂_s tr_S h, so flux = −2H'_h − <II,h^T> − div_S X. OK.
For (1.4): R(N^2 ds^2 + s^2 σ) = 2s^-2(1−N^-2) + 4N'/(N^3 s) − 2s^-2 N^-1 Δ_{S^2} N; linearise at N^2 = 1+εu. OK.

**Step 1.**
* The equation for w = su is right, and with τ = ½ log s it is ∂_τ w = Δ_{S^2} w + s^3(16πη_δ − L(ζh_2^T)): a *forward* heat equation in the outward direction. Smooth initial value and source on a closed manifold give smoothness up to s = 1; there are no compatibility conditions.
* Asymptotics: the mean is w̄_∞ − 16πδ s^{-1/2}; the rest decays like e^{-2τ} = 1/s (first eigenvalue 2). OK, with all derivatives.
* Energy: ∫_E δ s^{-7/2} = 8πδ and ∮ 2u/s → 16πE_δ, so E_δ = (V+c_δ)a + 8πδ. OK.
* Matching only h^T and H' is enough. The flux through S_1 depends only on these two (that is (1.3)), and so do γ and H at order r^2. The other components of h̃ on S_1 are not boundary data.

**Step 2.** (2.1), (2.2) and (2.3) are right (the l=1 torque term vanishes because ∫_{B_1} y = 0).
* Orthogonality: ω_1' ⊥ c^T by the choice of β, ω_1' ⊥ c×n by the torque identity. In V the gradient terms are D_A of functions without first harmonics, and div X is 0 or −2c·n for conformal Killing X; hence V ⊥ all six fields for every s. OK.
* D^B on trace-free symmetric 2-tensors of S^2 is elliptic, injective, with cokernel = conformal Killing fields. OK. k̂' is smooth in s and vanishes for s ≥ 3/2.
* First-harmonic family. Normal part: −2B/s + 2C/s − A/s − A' = 8πζ_δ b. Tangential part: 3B + sB' − C − ½A = 8πsζ_δ b, using Φ' = 32π^2 s^2 ζ_δ b. Both hold.
* At s = 1: A = α, B = ½α + 3Vb = β by (2.3). For s ≥ 3/2: A = −3P_δ/s^2, B = 3P_δ/(2s^2), C = 3P_δ/s^2, i.e. k_{P_δ}. OK.

**Step 3.**
* At s = 1, N, X and ν̃ do not involve β_r, and H is affine in β_r with slope ≈ 1, so β_r, λ_r, θ_r are uniquely determined. They are O(r^3) because the pre-correction mismatch is. The formula for θ_r (with the ½λ_r γ_r(X,.) term) is exact.
* 1 ≤ s ≤ 2: all order-r^2 terms cancel except 16πη_δ and 8πζ_δ b. The cross terms (r Hess f)·(r^2 k̃) and (r^2 h)·(r ∂Hess f) are O(r^3). So μ̃−|J̃| ≥ r^2[ζ_δ(a−|b|)+δ s^{-7/2}] − Cr^3, which is positive also at s = 1 and for |b| = a (including a = b = 0).
* s ≥ 3/2: the data are exactly δ + r^2 u ds⊗ds and r^2 k_P. The remainder is O(r^4 s^-4), and s^-4 ≤ s^{-7/2}, so the estimate is uniform up to infinity.
* ADM: ∮k_P(n) = 8πP, E_δ − |P_δ| = (V+c_δ)(a−|b|) + 8πδ > 0, μ̃ = O(s^{-7/2}) is integrable. OK.

**Step 4.**
* H_{S_s} > |tr_{S_s} K̃| uniformly in s. OK.
* At a maximum point z of s on S, write S locally as s = s_0 − φ with φ ≥ 0, φ(z) = 0, dφ(z) = 0. With the normal on the ∇s side, H_S(z) = H_{S_{s_0}}(z) + |∇s|^{-1} tr D²φ(z) ≥ H_{S_{s_0}}(z). The tangent planes agree, so the traces of K̃ agree.
* H^2 does not see the choice of normal, so non-orientable or immersed S is covered (apply it to the local sheet through z). For disconnected S one point is enough. If s_0 = 1 then S ⊂ S_1. If S only touches S_1 elsewhere, z is still an interior point. All cases are covered.
* Outer-minimising: correct, also when the competitor overlaps S_1 (see issue 3).

**Step 5.** m_B(S_r) ≤ r·r^2 sqrt(E_δ^2−|P_δ|^2); first r → 0 for fixed δ, then δ → 0 (c_δ → 0). The limsup statement follows. X_{r,δ} satisfies *both* rules at once.

## 2. Issues

1. **Minor. Lines 9–10 and 48 (definition of m(X); "the limit is 0 if μ = |J|").** m(X) = sqrt(E²−|P|²) is real only if E ≥ |P|, and "the limit is 0" uses m_B ≥ 0. *Fix:* say that 𝒳_r contains only exteriors with E ≥ |P|, or state that this follows from a positive mass theorem with corners applied to B_r(p) ∪ X. The upper bound itself does not need this, since E_δ > |P_δ| is explicit.
2. **Minor. Line 32 ("All checked in `check_expansions.py`").** Overstated. The script checks the coefficients of H_r, the Gauss lemma, π(ν,.) = −Pn + ω and the fluxes. It does not check the lines for γ_r, P_r, ω_r, nor any remainder. The `checks/` scripts also do not cover the torque identity in (2.3), the tensor k', the value B(1) = β, or Step 3. *Fix:* reword, or refer to a test like the one in section 3, which covers all of these.
3. **Minor. Lines 141–142 (outer-minimising).** "F ⊃ S_1" and "∂F" are not defined when the competitor touches S_1. *Fix:* let Σ be the reduced boundary of (hole ∪ F). The divergence theorem on F gives |Σ∖S_1| ≥ |S_1∖Σ| + ∫_F div ν; add |Σ∩S_1| to both sides.
4. **Cosmetic. Lines 50–58 and 110–130: δ has two meanings** (Euclidean metric and small parameter), both in the same formulas (e.g. "g̃ = δ + r²u ds⊗ds" next to "δs^{-7/2}"). *Fix:* call the parameter ε.
5. **Cosmetic. Other clashes:** E (domain/energy), β (vector) and β_r (function), P_r/P/P_δ, V (volume) and V_A, X (exterior/shift). γ^♯ (line 116) is never defined; it is the tangential part of g^♯ on S_1.
6. **Cosmetic. Line 108: "with a second cutoff ζ of the same type"** uses the same letter for two functions. *Fix:* the same ζ works; delete the parenthesis.
7. **Cosmetic. Lines 127, 130:** say that C depends on δ and on the data. Line 55: write "on which H² = (tr K)² identically". Line 62: define O_k. Line 50: 𝒳_r is meant for the rescaled data.

*Optional remark (not needed, not proved here).* The constraints contain neither ∂_s² of g_ss nor ∂_s of K(n,n), so ζ_δ' never enters and C should be uniform in δ. Numerically the DEC margin is δ − Cr with C ≈ 1.1·10³ for all δ from 0.2 to 0.003 (seed 2). Then δ = 2Cr would give a rate: error O(r) in m_B/Vol if μ > |J|, and O(√r) if μ = |J| > 0.

## 3. Independent numerical test (`reviews/upper_bound_numeric/`)

**Method.** Random Ric, ∇Ric (contracted Bianchi imposed), K, ∇K plus random higher-order terms; the metric satisfies g_ij(y)y^j = y^i exactly, so |y| = 1 is the geodesic sphere. h̃ comes from the heat equation and k̃ from the divergence equation, both solved in spherical harmonics; then g^♯, K^♯, the correction step and (g̃,K̃) are formed. All tests use exact Taylor arithmetic in Cartesian coordinates and only the general definitions of R, div, H and the four data, not the identities (1.3), (1.4), (2.1), (2.2). Constraint values are sampled at 40 directions and 55–66 radii in [1, 10^6].

**Linear steps:** L(h̃) = 16πη_δ to 10^-12, D(k̃) = 8πζ_δ b to 3·10^-14, all matching conditions on S_1 to 5·10^-14.

**(a), (b): sup-norm errors, seed 1, |J|/μ = 0.7, δ = 0.2**

| r | 0.1 | 0.025 | 6.25e-3 | 7.8e-4 | observed order (claim) |
|---|---|---|---|---|---|
| (a) 16πμ̃ − 16πr²η_δ, s ≤ 2 | 2.5e-1 | 3.2e-3 | 4.9e-5 | 9.6e-8 | 3.00 (3) |
| (a) 8πJ̃ − 8πr²ζ_δ b, s ≤ 2 | 4.0e-1 | 5.9e-3 | 9.2e-5 | 1.8e-7 | 3.00 (3) |
| (a) s ≥ 3/2, weight s^4: μ̃ | 3.2e-2 | 1.3e-4 | 4.9e-7 | 1.2e-10 | 4.00 (4) |
| (a) s ≥ 3/2, weight s^4: J̃ | 7.2e-3 | 2.8e-5 | 1.1e-7 | 2.7e-11 | 4.00 (4) |
| (b) γ, before correction | 2.8e-4 | 4.3e-6 | 6.7e-8 | 1.3e-10 | 3.00 (3) |
| (b) H | 4.3e-4 | 5.7e-6 | 8.6e-8 | 1.7e-10 | 3.00 (3) |
| (b) tr_S K | 1.8e-3 | 2.9e-5 | 4.5e-7 | 8.9e-10 | 3.00 (3) |
| (b) K(ν,.)^T | 9.9e-4 | 1.6e-5 | 2.5e-7 | 4.8e-10 | 3.00 (3) |
| all four data, after correction | 7e-16 | 7e-16 | 4e-16 | 4e-16 | exact |

Sixteen random data sets in total (|J|/μ from 0.3 to 1, and a = b = 0; δ from 0.02 to 0.2) give the same orders. For the two sets with large K the order 3 of the μ̃ error is reached only for small r (below about 3·10^-3 for seed 3 and 3·10^-4 for seed 2), because the r^4 coefficient is large; there error/r^3 is constant to about 3% down to r = 2^-16 (`mutation_check.py`).

**(c) E and P.** Seed 1: claimed E_δ = 6.3751577556; from the heat equation 6.3751577556; ADM flux of the nonlinear data at |y| = 10^8, with the known tail 8πδR^{-1/2} added, 6.37515776. |P_flux − P_δ| = 6·10^-12. In the 12 further data sets of `many_seeds.py`: E to 3·10^-15, P to 4·10^-13 at |y| = 10^6.

**DEC.** min (μ̃−|J̃|)/(r²s^{-7/2}) tends to δ. On S_1 it tends to a−|b|+δ: 0.26774 against 0.2677 (seed 1), 0.19999 against 0.2 (seed 2, |b| = a).

| δ | 0.2 | 0.05 | 0.0125 | 0.003125 | limit sqrt(μ²−\|J\|²) |
|---|---|---|---|---|---|
| seed 1 (0.7): largest tested r with strict DEC | 3.9e-3 | 4.9e-4 | 1.2e-4 | 3.1e-5 | |
| seed 1: m(X)/(V r³) | 1.505 | 0.519 | 0.260 | 0.188 | 0.161 |
| seed 2 (\|b\| = a): largest tested r with strict DEC | 1.2e-4 | 3.1e-5 | 7.6e-6 | 1.9e-6 | |
| seed 2: m(X)/(V r³) | 1.353 | 0.406 | 0.152 | 0.068 | 0 |

The DEC fails for larger r (for example at r = 0.1 in all four sets run through `run_test.py`). This is consistent with the proof, which only claims r < r_δ; r_δ is small in practice.

**Step 4.** 160 random surfaces: H_S ≥ H_{S_{s_0}} > |tr K̃| at the maximum point (smallest differences 0.117 and 0.545). 24 random enclosing surfaces, half of them coinciding with S_1 on an open set: |S| − |S_1| − ∫_F H ≥ 0.26.

**Reliability of the test.** (i) Constraints recomputed by 8th-order finite differences agree to 3·10^-6 (μ̃) and 1.3·10^-5 (J̃) relative; the boundary data recomputed in polar coordinates with the (N,X,g_AB) formula of Step 3 agree to 4·10^-12. (ii) Six deliberately wrong constructions (gauge term dropped or with wrong sign, H' not matched, l=3 part of tr K dropped, toroidal part of ω dropped, α = 0) are all detected: the order drops from 3 to 2.

**Reproduce** (each at most 50 s, at most 8 processes; outputs in `out/`): `run_test.py [seed] [ratio|vac] [δ]`, `many_seeds.py 100`, `dec_scan.py 2 1.0`, `dec_scan.py 1 0.7`, `fd_check.py`, `step4_check.py`, `mutation_check.py`.

## 4. Limits of this review

* The numerical test samples points; it supports the DEC and Step 4 but does not prove them. The proof does.
* The definitions were compared only with `task.md`, not with the cited papers.
* The lower bound, and hence the full answer to the problem, is outside the reviewed text.

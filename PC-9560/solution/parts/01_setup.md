# Leading small-sphere limit of the spacetime Bartnik mass (PC-009560)

**Status: partial result.** (Notation: Sections 0 and 4.1.) *Proved:*
(1) for both admissibility rules, limsup_{r→0} m_B(S_r)/Vol_g(B_r(p)) ≤ √(μ(p)²−|J(p)|²) (Theorem 2.1);
(2) for rule (a), ∂X area outer-minimizing, the limit exists and has this value (Corollary 3.2);
(3) for rule (b), no closed generalized apparent horizon strictly encloses ∂X (the rule of the problem), the limit has this value if one admits only the exteriors in 𝒜_r(c), c > 0 fixed, or only those in ℬ_r(Λ,h(r)), Λ ≥ 3 fixed, h(r) ≤ r/4, h(r)/r⁵ → ∞ (Theorem 4.1, Corollary 4.2).
*Open:* the lower bound for rule (b) without such a restriction, if μ(p) > |J(p)| (Section 4.1, "What is not covered"; Section 4.6, Remarks 1, 2 and 4–6). If μ(p) = |J(p)|, the limit is 0 for both rules.
The lower bounds for μ(p) > |J(p)| use seven modules from the solution of Physics Commons PC-9558 (issue #6081, not refereed; Section 3.3, condensed proofs in Appendix A).
Earlier submissions on this problem, both accepted: Physics Commons #14836 (H.-M. Yu, accepted 2026-12-30) proves (1), the limit 0 if μ(p) = |J(p)|, and (2) conditionally on an unverified preprint proof of a sharp spacetime Penrose inequality; #15207 (T. Chen, accepted 2026-12-31) proves (1) again and, for rule (a), unconditionally liminf ≥ √(16π/𝒞)·√(μ(p)²−|J(p)|²) ≈ 7·10⁻⁹·√(μ(p)²−|J(p)|²), from the spacetime Penrose inequality with a suboptimal constant 𝒞 of Allen–Bryden–Kazaras–Khuri (arXiv:2504.10641); it lists (2), and any lower bound under rule (b) alone, as open. New here are (2) without any Penrose-type inequality (with no rate) and (3). (Added in the preparation of this submission; the run did not see #15207.)
The mass is the one of S. McCormick, arXiv:2401.05128 (definition by the four boundary data of Section 0; the survey writes the mass as E²−|p|², without the root; we use √(E²−|P|²), as in the statement of the problem). The time-symmetric case of the limit is due to D. Wiygul, arXiv:1609.09460 (Commun. Math. Phys. 358 (2018) 269–293; we read the abstract and the account in McCormick's survey); the later paper arXiv:2110.12771 by the same author has m_B(S_r) = R_g(p)r³/12 + O(r⁵) and a new upper bound to fifth order. Further prior work is listed in `README.md` and `solution/novelty.md`.
Files: `checks/` means `solution/checks/`; `reviews/` is the directory next to `solution/`.

## 0. Conventions

* Initial data (M^3,g,K): 16πμ = R_g + (tr K)² − |K|², 8πJ = div(K − (tr K)g). DEC: μ ≥ |J|_g.
* p ∈ M is fixed, the data are smooth near p and satisfy the DEC there. a := μ(p), b := J(p) (a vector of T_pM ≅ R³), V := 4π/3.
* S_r = ∂B_r(p), ν the unit normal pointing away from p. Boundary data: γ_r (induced metric), H_r = div_{S_r} ν,
  P_r = tr_{S_r} K, ω_r = K(ν,·)|_{TS_r}.
* 𝒳_r: all smooth connected complete one-ended asymptotically flat data (X,g_X,K_X), g_X−δ = O_2(|x|^{-q}), K_X = O_1(|x|^{-q-1}),
  q > 1/2, μ, J ∈ L¹ (under the DEC this only says that E is finite: the energy flux has a limit in (−∞,∞], which is finite if and only if μ ∈ L¹, and |J| ≤ μ), with the DEC, ∂X ≅ S_r and the same four data (normal pointing into X). Here O_k(|x|^{-m}) means that the derivatives of order j ≤ k are O(|x|^{-m-j}).
  The ADM energy-momentum is E = (1/16π) lim_{ϱ→∞} ∮_{|x|=ϱ} (∂_jg_ij − ∂_ig_jj)n^i, P_i = (1/8π) lim_{ϱ→∞} ∮_{|x|=ϱ} (K_ij − (tr K)g_ij)n^j, and m(X) := sqrt(max(E² − |P|², 0));
  in fact E ≥ |P| for every X ∈ 𝒳_r when r is small (Section 3), so the maximum is only a convention.
* "Closed surface strictly enclosing ∂X": compact embedded C² surface without boundary in the interior of X (disjoint from ∂X) that
  separates ∂X from infinity. It is not assumed connected (as in Eichmair arXiv:0805.4454, Definition 1.1; see Section 4.1).
* Rule (b) (the rule of the problem): X contains no closed surface S strictly enclosing ∂X with H_S² − (tr_S K)² ≡ 0.
  Rule (a): ∂X is area outer-minimizing in X, that is, every closed surface in X that separates ∂X from infinity (it may touch ∂X) has area ≥ |∂X|.
  m_B^{(a)}(S_r), m_B^{(b)}(S_r) are the infima of m(X).

**Rescaling.** Let x be normal coordinates at p and y = x/r. Put g_r := g_ij(ry)dy^i dy^j and K_r := r K_ij(ry) dy^i dy^j.
(g_r,K_r) is (g,K) with all lengths divided by r; masses are divided by r as well. S_r becomes the unit sphere
S_1 = {|y|=1}. We write s=|y|, n=y/|y|, σ for the round metric of S_1, and all statements below are about the rescaled data.
O(r^k) means: bounded by C r^k in every C^m norm on compact sets of y, with C depending on (g,K) near p and on m only.

## 1. Expansions of the four data and the linear identities

g_r = δ + r² g_2 + O(r³), g_2(y) = −(1/3) R_{ikjl}(p) y^k y^l;  K_r = r K_0 + r² K_1(y) + O(r³), K_0 = K(p), K_1(y) = y^m ∇_m K(p).

On the unit sphere (n = unit vector), in rescaled units:

    γ_r = σ − (r²/3) R(p)(·,n,·,n) + O(r³),
    H_r = 2 − (r²/3) Ric(n,n) − (r³/4)(∇_n Ric)(n,n) + O(r⁴),
    P_r = r (tr K_0 − K_0(n,n)) + r² (tr K_1 − K_1(n,n))(n) + O(r³),
    ω_r = r K_0(n,·)^T + r² K_1(n)(n,·)^T + O(r³).

(The formulas for γ_r, P_r, ω_r are the Taylor expansion of g_r and K_r, because in normal coordinates the unit normal of S_1 is n exactly (Gauss lemma).
The formula for H_r, the Gauss lemma, the fluxes, (1.2), and (1.1) for f = q are checked in `checks/check_expansions.py` with free symbols for Ric, ∇Ric, K, ∇K; the first identity in (1.1) for every f is item (1) of `checks/check_quadratic_form.py`, because L(df⊗df) = −div(Hess f(∇f,·) − Δf df); (1.3), (1.4), (2.1), (2.2)
are checked in `checks/check_upper_linear.py`. An independent end-to-end numerical test of Section 2 is in `reviews/upper_bound_numeric/`.)

For symmetric 2-tensors on flat space put L(h) := ∂_i∂_j h_ij − Δ tr h and D(k)_i := ∂_j k_ij − ∂_i tr k. L is the linearization of
the scalar curvature at δ. Let q(y) := ½ K_0(y,y) and h_2 := g_2 + dq⊗dq. Then, for every function f,

    (1.1)  L(df⊗df) = (Δf)² − |Hess f|²,      D(Hess f) = 0,
    (1.2)  L(h_2) = R_g(p) + (tr K_0)² − |K_0|² = 16πa,      D(K_1) = 8πb,
    (1.3)  ∮_{S_s} [(div h)(n) − ∂_n tr h] = ∮_{S_s} [−2H'_h − ⟨II,h^T⟩],   H'_h := d/dt H_{δ+th}(S_s) at t=0,
    (1.4)  L(u ds⊗ds) = 2 s^{-2} ∂_s(su) − s^{-2} Δ_{S²} u,    H'_{u ds⊗ds} = −u/s.

The constant part K_0 of K is therefore pure gauge at the order that matters: it can be written as Hess q, and its contribution to the
Hamiltonian constraint is compensated by the metric term −dq⊗dq (the slice t = r q(y) of Minkowski space). What is left has energy
density a and momentum density b. This is why √(a²−|b|²) is the candidate limit.


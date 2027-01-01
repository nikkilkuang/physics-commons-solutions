# M1: definitions, where the assumptions enter, siblings, direction, novelty
Source: A. Gadde, S. Jain, arXiv:2502.18033v1 (= JHEP 05 (2026) 027), LaTeX source and PDF read in full. Numbers below are those of the arXiv PDF.

## 1. Definitions (verbatim where in quotes)
- **Def. 1** (physical S-matrix): "1. (Reality) M(s,t)=M*(s*,t*). 2. (Crossing) M(s,t)=M(t,s)." and, as functions M_t(s) of s at fixed t:
  "3. (Classical) M_t(s) is meromorphic, with (possibly infinitely many) poles on the real axis that are independent of t and bounded from below."
  4. (Unitarity) residue = finite positive sum of Gegenbauers. (Regge growth is property 5, explicitly *not* imposed: "We will forego the Regge growth condition".)
- **Def. 3** (positive S-matrix): 1,2,3 and "4. (Positivity) The residue at any pole is a polynomial in t that is strictly positive for t > 4m_phi^2."
- Accumulating poles (after Thm 3): "we impose the milder condition that the S-matrix is meromorphic except at the accumulation point".
- **Zero functions** (sec. 2.3): "By zeros of the S-matrix, we mean the zeros in the complex s-plane for a fixed value of t"; f_i(t) "is defined as values of a function on a given sheet
  of a multi-valued function". Constant zeros are divided out. f_j(f_i(t))=t for some j (Remark 9).
- **Def. 5** (IE/PIE): "An S-matrix is called intrinsically extremal (IE) in a domain D if |f_i'(t)| is bounded within D for all i. If D is the entire complex plane (excluding branch
  points), the S-matrix is called IE. If D is an open, connected region containing all the real segments [m_i^2,m_{i+1}^2] for all i, then the S-matrix is referred to as partially
  intrinsically extremal (PIE)." "The exclusion of branch points ... allows ... f(t)=(t-t_0)^alpha where alpha is a rational number".
  *Our reading (strongest):* one constant C for all i and all of D; near finite-order branch points inside D the bound is |f'| <= C(1+dist^{-1/2}).
- **Sec. 6.1**: "To define the canonical form of the S-matrix we need to assume that Assumption 1: all singularities of f_n(t) are isolated. Assumption 2: f_n(t) does not have a
  branch point of infinite order." Remark 16: infinitely many sheets => singular there (a finite common value f_0 would give an essential singularity of M_{t0}(s));
  "if f_n(t) does diverge at t_0, e.g. as log(t-t_0) then infinitely many s-zeros go off to infinity at t=t_0. This, by itself does not contradict the meromorphic property".
  Remark 17: no essential singularities (Picard + crossing).
- **Canonical form**: (6.4) M=N/(prod(1-s/m_n^2)C_n(s) prod(1-t/m_n^2)C_n(t)); (6.5) N=prod(1-s/f_n(t))B_n(s,t); (6.6) N=prod(s-f_n(t))\hat B_n;
  **(6.7) N(s,t)=prod_n (s-f_n(t)) A_n(t) \tilde B_n(s,t)**, \tilde B_n without zeros or singularities in s and t, A_n(t)=prod(t-t_i)^{alpha_i}, alpha_i rational, t_i = singularities of f_n;
  A_n=1 for IE. (6.8) = EC (Def. 6): lim prod \tilde B_n(s,t)/\tilde B_n(t,s)=1.
- **Where the assumptions are used**: only in the construction of A_n in (6.7) ("A_n(t) can be chosen to have the form prod(t-t_i)^{alpha_i}"), and through (6.7) in Theorem 4
  ("Assumption 1 has a bearing only on the proof of theorem 4 which applies for the S-matrix that is partially IE"). The proof of Theorem 4 evaluates (6.34)-(6.40) only at
  s,t in {m_i^2} and at s near m_i^2, i.e. inside D (relevant for the fallback).

## 2. Sibling results (Physics Commons)
- **#5652 (PC-3685)**: N_c(s,t)=sum_k c_k (1-s)_k(1-t)_k/Gamma(2+2k-s-t), c_k<=q^{k^2}, q=1e-14; M_c=-Gamma(1-s)Gamma(1-t)N_c. IE on all of C minus branch points, |f'|<=2+delta^{-1/2},
  infinitely many *ordinary* square-root branch points forming a closed discrete set; every zero component infinite-sheeted. Kernel form: int_0^1 z^{-s}(1-z)^{-t}Phi_c(z(1-z))dz with
  Phi_c(x)=sum c_k x^k *entire*. REUSED: the series/kernel form of such "diagonal Khuri series" (our example has c_k=1, i.e. Phi=1/(1-x), whose singularities sit at |z|=|1-z|=1),
  and the reading of Def. 5 with a uniform constant. Its zero functions satisfy both assumptions (discrete, finite-order), so it is not a counterexample here.
- **#5044 (PC-3684)**: V times an infinite product of symmetric polynomials that equal 1 at s=j: all moving zeros algebraic -> assumptions hold; shows only that EC fails. Not PIE-tested.
- **#1761 (PC-1976)** (Einstein four-graviton uniqueness) and **#12814 (PC-3686)** (gravity classification) only cite 2502.18033 for context; no zero-function construction to reuse.

## 3. Local analysis and expected direction
(a) N is entire, so near a point with f_n(t_0) finite Z(N) is an analytic set: Puiseux => finite order, and branch points can only accumulate at t_0 if s -> infinity along them.
(b) So violations must come from infinitely many s-zeros escaping to infinity at t_0 outside D.
(c) Dressing M_0 by an entire factor B (suggested route) cannot do it: B has a bounded number of zeros on D, hence (scarcity theorem) algebraic zero functions.
(d) Additive mechanism: two contributions with the same poles whose large-s growth exponents are ordered on D but exchange dominance on a curve outside D.
**Decision: both assumptions are expected to be FALSE.** Candidate for Assumption 1:
   M_eps(s,t) = Gamma(1-s)Gamma(1-t)/Gamma(1-s-t) - eps*int_0^1 z^{-s}(1-z)^{-t} dz/(1-z+z^2),   exchange line Re t=0, D = neighbourhood of [1,infinity).
Assumption 2: needs an additional Borel-type construction (see plan.md, step 8).

## 4. Novelty check (2026-12-31 12:42 UTC)
- physics-commons issues: search "003687": 0 hits; "3687": 1 false hit (PC-90468); "2502.18033": #5044, #5652, #12814, #1761 only.
- QingyunQian/OpenProblemHunter (HEAD 2026-12-31T12:31Z, 1676 problem folders): PC-001976, PC-003680, PC-003681, PC-003684; none for PC-3687.
- Citers: INSPIRE 7 (2508.09246, 2510.07991, 2511.16280, 2605.11084, 2610.02124, 2612.00152, 2612.35453); abstracts read; none treats zero-function singularities.
- arXiv searches (zeros+amplitude+natural boundary; Veneziano+zeros; intrinsic extremality; Regge+zeros+dual): closest is 2612.21148 (Guilleminot-Tourkine, 2026-12-13), limit curves of zeros of
  *Regge residue polynomials* of the Veneziano amplitude; does not cite Gadde-Jain and does not treat PIE or the assumptions.
To be repeated before any claim.

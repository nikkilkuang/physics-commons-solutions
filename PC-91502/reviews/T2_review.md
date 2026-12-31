# Referee report on `solution/T2_exactly_two.md` (version of 2026-12-31 03:53, md5 dcb32e6e…)

**Overall verdict: PASS WITH FIXES.** I found no gap that breaks Theorem 2(a) or (b).

Must be fixed: F1 (one overstated sentence), F2 (inputs from [WY, Thm 4.6] that its statement does not contain), F3 (one false intermediate estimate in the Remark). Should be fixed: F4 (list of
standard facts). F5–F8 are small or optional. Theorem 1 of M2 was taken as given, as instructed; I checked that Theorem 1(c) is applied correctly and re-read its case C<0, the only one used here.

## 1. Findings

**F1 (must be fixed; statement).** *Line 18: "In particular the mechanism of [WY] never yields a third domain near spheres of comparable size."* The proof does not give this.
 - *Hypothesis (H).* For d=3, lambda>1 the theorem needs (H), and (H) does not follow from mu_1(s)<0 / M>s^d. Example: n=2, s=6.626754863391, lambda=1.503678330299 gives G_{0,2}(s)=G_{+,3}(s)=0 with mu_1(s)<0 and
   M/s^3=1.628 (s is non-resonant: mu_n(s) != 0 for n<30, growing like (1+lambda)n). There kappa=Y_{2,±2} satisfies B_0(kappa,.)=B_1(kappa,.)=0, so (I_s) is false and Lemma C does not apply. I found 137 such points (s,lambda) with s<=40, n<30. None of them has a matched partner radius
   (smallest mismatch of (A,C), scaled: 1.5e-4; the three closest cases confirmed with 40 digits), so this is not a counterexample to the theorem; it shows that (H) cannot simply be dropped from the proof.
 - *Asymptotic result.* delta, tau_0, eps_0 depend on S, the pair, lambda and alpha, and come from a compactness argument without explicit values. Nothing is claimed for a given q>Q(d,lambda) of [WY, Thm 1.1] or for a
   given interval I of [WY, Thm 4.6]; I has to be taken inside (-tau_0,tau_0).
 - *"Near", "comparable".* Near means delta-close in C^{2,alpha}; comparable means radius in [1/S,S] with S fixed *before* delta, tau_0, eps_0.
 - *Which configurations.* Only admissible pairs (C=-M<-R^d). Matched triples of balls with lambda<1, C>0 exist (M2, Theorem 1(b) and `data/`) and are not covered.

 *Repair (suggested text):* "Hence, for a fixed admissible pair (satisfying (H) if d=3, lambda>1) and fixed S, there is no third domain with the same pattern whose boundary is C^{2,alpha}-close to a sphere of radius
 in [1/S,S], provided q is large and tau is small, depending on S and the pair." The title and the summary line in `log.md` need the same qualifiers.

**F2 (must be fixed; missing justification, the facts are true).** *Lines 7–8, used in Section 3.* The statement of [WY, Thm 4.6] gives continuity of the radial functions only in C^2(S^{d-1}), and equality and
 nonvanishing of the far fields only on I x (0,eps_0). The document needs these properties for all small (tau,eps), and convergence in C^{2,alpha}, because Lemmas A and C are applied to D_1^k and D_2^k. *Repair:*
 - (i) The fixed point z(tau,eps) tends to 0 in the space with weights (1+|n|)^4 omega^{|n|}, omega>1, so both boundary curves converge in every C^k in the angle. For d=3 add that an even C^3 function f of the polar
   angle satisfies |f|_{C^{2,1}(S^2)} <= C|f|_{C^3} (at the poles f''-f' cot(theta)=O(theta)|f|_{C^3}). The words "C^2 with bounded C^3 norms" do not cover the poles.
 - (ii) Equality of the far fields for *every* small (tau,eps), eps>0, follows from [WY, Lemma 3.10] and the paragraph "For eps>0 the two pieces …" in the proof of Thm 4.6; neither uses I.
 - (iii) Nonvanishing: [WY] prove u^inf/C_eps -> b_* != 0 as (tau,eps)->(0,0), also without I. A direct argument is shorter, since Section 3 only needs "not identically zero". If the far field of D_1^k were 0, then
   U=e^{i eps x} outside D_1^k. For d=2 this gives a_{00}=Q_{00}=0, against a_{00}=1/beta != 0 in Lemma A. For d=3 it gives Q_{00}=0, against Q_{00} -> A(r) != 0.

**F3 (must be fixed; small).** *Line 103: "(8) forces n = lambda r^2/(3 eta)+O(1)".* False as written. The error contains -lambda r^2 y(r)/(9 eta), and r^2 y(r) ~ 3r^5/R^3 ~ N^{1/2} -> infinity (computed for actual matched pairs,
 lambda=3: r^2 y(r) = 80, 150, 261 for N = 300, 1000, 3000). What (8) gives is n=(1+o(1)) lambda r^2/(3 eta). This suffices: n>>r, so d_n(r)=n-O(1) is unbounded, while lambda d_n=-2+y/eta is bounded.
 The part "At R" is correct (R^2/n against R^2/(2n) re-derived). A shorter argument there: n>>R^2 gives d_{n+1}(R) ~ n, so eta[lambda d_1d_{n+1}+n+2]=eta[-(y+2)d_{n+1}+n+2]<0<lambda R^2, against G_{+,n+1}(R)=0.

**F4 (should be fixed).** *Lines 21–22, standard facts.* What is quoted is standard and true, but the list is incomplete and one entry is too vague.
 - (i) *Line 78.* "Mapping properties of the Dirichlet-to-Neumann map" does not say what is used. For lambda != 1, (7) needs |d_nu w^- - Lambda_s phi|_{L^2} <= o(1)|phi|_{H^1}, i.e. *norm convergence in L(H^1,L^2)*, because phi
   is controlled by |kappa|_{L^2} only in H^1. Proof in two lines: pull back to B_s, where A_k -> Id in C^1; the difference is o(1) from H^{1/2} to H^{-1/2} (weak form; 1 is not a Dirichlet eigenvalue of B_s) and from
   H^{3/2} to H^{1/2} (H^2 regularity); interpolate.
 - (ii) *Line 82.* |phi|_{C^{2,alpha}} <= C|kappa|_{C^{1,alpha}} uses the Schauder estimate for the *Robin* problem on the ball and a bound of |w|_{C^0} by interpolation with |w|_{L^2}. The zero-order term need not have the good sign, so
   uniqueness must come from g_n != 0 off Z. Only the Dirichlet problem is listed.
 - (iii) *Line 77.* A C^{2,alpha} function with trace in C^{2,alpha} and normal derivative in C^{1,alpha} on a C^{2,alpha} surface exists, but normal coordinates are only C^{1,alpha} and do not give it. Use Whitney with the gradient field
   grad w^- + eta(d_nu w^-)nu in C^{1,alpha}, or t·(mollification of the datum at scale t) in a C^{2,alpha} chart.
 - (iv) *Topology.* The boundary of a bounded domain with connected exterior is connected (used in B2). The complement of two disjoint compact sets with connected complements is connected (used in Section 3).
 - (v) *Line 100.* C^{2,alpha'} limits of domains in K(S,eta_0) are again *domains* (connected, connected exterior), since D^k is the image of D^* under a diffeomorphism of R^d for large k. Lemma B needs this.

**F5 (minor).** *Line 50:* "outside D_1^k u D^k they equal …" holds only in the unbounded component of the complement; harmless, since only a neighbourhood of |x|=T is used. *Line 69:* "U=U' outside D u D'" is right because both
 domains are star-shaped about 0; say so. *Line 98:* say that a graph over a sphere with centre a_k -> 0 and radius s_k -> s is a C^{2,alpha}-small graph over |x|=s, since Lemma C is stated for centre 0.

**F6 (minor).** *Line 37:* if only sum (1+n)T^{2n}|a_{nm}|^2<inf, the series need not converge for |x|>T. Replace "restriction of a solution in R^d" by "solution in B_T whose Cauchy data on |x|=T are those of the series". The data
 actually used decay faster than any geometric rate, so nothing changes. For d=2, n=0 the first multiplier tends to 0; its error is absolute (O(eps^2)), not relative.

**F7 (optional; strengthens (H)).** For d=3, (H) can fail only for *countably many* lambda>1: G_{0,n}(s)=0 forces lambda=1+s^2/(d_0(s)d_n(s)); inserted into G_{+,n+1}(s)=0 this gives one equation f_n(s)=0 with f_n meromorphic on
 (0,inf) and f_n(0+)=6-9/n^2 != 0 for n>=2. So each n gives a discrete set of points (s,lambda). Hence Theorem 2 holds for d=3, every admissible pair and all lambda outside a countable subset of (1,inf). I recommend adding this.

**F8 (keep in every summary).** Part (b) is not an unconditional statement for lambda=1: the distance eta_0 of 1 from the Dirichlet spectrum and the geometric bounds S are assumptions on the unknown third domain, and tau_0, eps_0
 depend on them. For lambda != 1 nothing is said about domains away from spheres. So Theorem 2 does not settle the question of PC-91502 in either direction.

## 2. Verdict per step

| Step | Verdict | Precise reason |
|---|---|---|
| 1. Section 1 | correct | gamma_n=eps^{2n+1}/((2n-1)!!(2n+1)!!) (d=3), pi eps^{2n}/(4^n n!(n-1)!) (d=2), real and within the stated bound; q_0+(l-i pi/2)p_0 for d=2, n=0; i_{11}=i eps in both dimensions. E_i^D is determined by U_D near infinity, i.e. by the far field; it exists near the ball by Lemma A, and for the D^k of Lemma B because their far field is that of D_1^k |
| 2. Lemma A | correct | kernel trivial also if b_n(s)=0 (c=0, then c'b_n'(s)=0 with b_n'(s) != 0). Multipliers converge uniformly in n, so the forms converge in norm. The systems of d=3 and d=2 (logarithm) are solved correctly. For non-symmetric D the extra data a_{1m}, m != 1, are only O(eps^{2+p}) (times 1+\|a_{00}\| for d=2) |
| 3. Lemma B | correct | the normalized fields tend to 0 near \|x\|=T, so the sup is attained inside and the limit is not 0. No non-resonance of D^* is needed. 0 is not in the closure of the exterior, because E_0^* is bounded and log\|x\|-A, 1+A/\|x\| (A(r) != 0) are not |
| 3. Lemma B1 | correct | \|a\|<s, so the re-expansion converges on \|y\|=s; every order n>=1 has a non-zero coefficient; mu_n(s)=0 is impossible for large n |
| 3. Lemma B2 | correct | E_0^* has the Cauchy data of a radial function, so w=LE_0^* is C^{1,alpha'} up to the boundary with zero trace, hence in H^1_0(D^*). The boundary is connected (F4(iv)). The origin is in D^* by Lemma B. c=0 is excluded by E_0'(rho) != 0 |
| 4. Lemma C | correct | (6) and its sign are right, also when D and D' cross. On D\D' the product is grad E^-·grad w^+, on D'\D it is grad E^+·grad w^-; both normal parts equal d_nu E^+ d_nu w^-, and the sign of a-a' is absorbed by kappa. Expansions are along rays, so no derivative of kappa enters Err_1. Both choices of phi and the step with Z are right; \|phi\|_{C^{2,alpha}} -> 0 is needed without a rate. See F4(i)–(iii) |
| 5. Lemma D | correct | 2div(psi grad cos theta)=Delta(psi cos theta)-cos theta Delta psi+psi Delta cos theta holds for every harmonic psi, so the multipliers do not depend on m. In d=2 the rows n>=1 involve only indices >=0, so the two families decouple (they share kappa_0). The cases (i)–(iii) are exhaustive for s=r and s=R. (8) and the signs for -1<eta<0 are right |
| 5. Remark | conclusion correct, one estimate wrong | F3 |
| 6. Section 3 | correct once F2 is added | Theorem 1(c) is applied to the right object: "compatible" is what Lemma B1 delivers, also for a resonant limit s. The centres are bounded because the closures intersect. Uniformity in (tau,eps) is built into the sequences |
| 7. Statement | (a), (b): exactly what is proved. "In particular …": not | F1, F8 |

On M2: I worked with the version of 04:06 (md5 f462c8b4…, now `reviews/M2_reviewed_version.md`). In the version of 04:34 the definition of compatibility and Theorem 1 are unchanged. Its new caveat (at a radius with mu_n(s)=0, n>=2, the limit
fields may contain an extra multipole) does not affect Theorem 2: in Lemma B the exterior limit is fixed by D_1^k, so no such multipole can appear, whatever s is.

On Theorem 1(c): it is essential to use compatibility and not only the scalar equations (2)/(4) of M2. For lambda>1 these had a third root for all 2350 pairs I tested; it lies below sigma_d and has the wrong (A,C).

## 3. What I checked independently (scripts in `reviews/scratch_T2/`)

- `s1_basis.py`: normalizations, outgoing combinations, incident coefficients (40 digits); errors of the multipliers for n<60, T=9: at most 2.1e-2 (eps=1e-2) and 4e-4 (eps=1e-3).
- `tr2d.py` (own transmission solver, d=2, no symmetry) and `a_d3.py` (d=3, ball with off-axis centre): E_0^D, E_1^D built from the far-field data converge to the static fields. The remaining data have the sizes claimed in Lemma A for d=2;
  for d=3 the errors of both fields are O(eps^2).
- `c_identity.py`: (6) in the general form (W not zero outside), crossing D and D', lambda in {0.6,1,2.5}, eps in {0,1e-3}, i=0,1: relative difference of the two sides at most 1.1e-6 (at most 6e-12 for lambda=1). At eps=0,
  LHS - s B_i(kappa,phi) and int_{D\D'} W r_w are O(t^2) for perturbations of size t.
- `c_osc.py`: kappa=t cos(N theta), N<=24, phi as in the proof: |LHS - s B_0|/|kappa|^2 tends to 0 with the size of the perturbation for every N tested, without growth in N. `c_dtn.py`: the L(H^1,L^2) norm in F4(i) is 0.77 times the amplitude of h',
  independent of the truncation.
- `d_nonaxi.py`: B_0, B_1 against (4.3) of [WY] for m=0..4, n<=7 (d=3) and both exponential families (d=2): error < 3e-14. (`code/check_H.py` tests only m=0 and cosines.)
- `d_kernel.py`: truncated (B_0,B_1) has no kernel for 40 pairs with M>R^d from `data/` (25 in d=2, 15 in d=3 with m=0..7); smallest relative singular value 3e-6. `d_H.py`: over all pairs with M>R^d, d=3, the normalized distance to a
  violation of (H) is >= 0.39 for lambda<1, but only >= 0.046 for lambda>1.
- `d_H_root.py`, `h_kernel_example.py`, `h_partner.py`, `h_partner_hp.py`, `h_countable.py`: the points where (H) fails, the kernel element Y_{2,2}, both sides of (8) equal at these points, no matched partner, and f_n(0+) for n=2,3,5,9.
- `remark_check.py`: matched pairs of the type of [WY, Section 5], N=300, 1000, 3000, lambda=1.3 and 3 (F3); no near-violation of (H) for n up to 4·10^6. This covers the critical order at r in all six runs, but the critical order y/(eta lambda)
  at R only for lambda=3, N=300; elsewhere the part "At R" rests on the analytic argument.
- `t1_apply.py`, `t1_apply2.py`: roots of the scalar equations of M2 for all 5663 pairs in `data/` with M>R^d (last paragraph of section 2).
- `nl_pair.py`, `nl_search.py`: a numerical Wu–Yang pair (d=2, lambda=0.1007, eps=1e-3), re-verified with my own solver; Gauss–Newton from two random non-symmetric starts (one near r, one near R) returns D_1 and D_2. `nl_third.py`
  (nine other starting radii) found nothing further, but the runs were short and stopped at large residuals, so they are uninformative.
- `eqnum.py`: the equation and theorem numbers quoted from [WY] v2 are right.

The numerics are floating-point consistency checks, not proofs. The verdict rests on the hand check of every step.

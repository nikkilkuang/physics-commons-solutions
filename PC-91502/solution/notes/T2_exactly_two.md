> **Working note, superseded by `solution/solution.md`.** Statements and numbering of the final document differ.

# T2 — For q large and tau small, a Wu–Yang far field comes from exactly two near-spherical domains

(Fresh-context review: reviews/T2_review.md, verdict PASS WITH FIXES; the fixes F1–F8 are incorporated below. Reviewed text: reviews/T2_reviewed_version.md.)

Notation as in solution/M2_count_and_linear_map.md (rescaled problem, eps=q^{-1/2}, p=d-2, eta=lambda-1). [WY] = arXiv:2612.38270v2.
A *domain* is a bounded open connected set with C^{2,alpha} boundary (0<alpha<1 fixed) and connected exterior; U_D is its total field for the incident wave e^{i eps x}.
D is *delta-close to the sphere of radius s and centre a* if its boundary is {a+(s+h(w))w : w in S^{d-1}} with |h|_{C^{2,alpha}}<delta.
(r,R) is an admissible pair of [WY] (non-resonant (2.6), A(r)=A(R), C(r)=C(R)=-M, M>R^d, and the conditions of Lemma 4.3 / 4.4), and
D_1(tau,eps), D_2(tau,eps) is the branch of [WY, Theorem 4.6]. We use three facts for all small (tau,eps), eps>0; they follow from the proof (not from the statement) of that theorem:
 (B-i) the radial functions tend to r,R in C^{2,alpha}(S^{d-1}) as (tau,eps)->(0,0): the fixed point tends to 0 in the space with weights (1+|n|)^4 omega^{|n|}, omega>1, so the boundary curves converge in every C^k in the angle; for d=3 an even C^3 function f of the polar angle satisfies |f|_{C^{2,1}(S^2)}<=C|f|_{C^3};
 (B-ii) the two far fields are equal: [WY, Lemma 3.10] and the paragraph "For eps>0 the two pieces ..." in the proof of Theorem 4.6 do not use the interval I of tau;
 (B-iii) the far field is not 0: otherwise U=e^{i eps x} outside D_1, so the order-0 decaying coefficient of U would vanish, against Lemma A (d=2: a_00=1/beta != 0; d=3: Q_00 -> A(r) != 0).

(H) [only needed for d=3, lambda>1]: for s in {r,R} and n>=2, G_{0,n}(s) and G_{+,n+1}(s) are not both zero. (This can fail at special (lambda,s), e.g. n=2, s=6.626754863, lambda=1.503678330; it fails for at most countably many lambda, see Lemma 3.4 in T3.)

**Theorem 2.** Let d in {2,3}, lambda>0, (r,R) an admissible pair (with (H) if d=3 and lambda>1).
(a) For every S>1 there are delta,tau_0,eps_0>0 such that for |tau|<tau_0, 0<eps<eps_0: if D is delta-close to a sphere of some radius in [1/S,S] with any centre and D has the same far field as
    D_1(tau,eps), then D=D_1(tau,eps) or D=D_2(tau,eps).
(b) Let lambda=1. For S>1, eta_0>0 let K(S,eta_0) be the class of domains that contain a ball of radius 1/S, lie in a ball of radius S, whose boundary is in every ball of radius 1/S around a boundary
    point the graph of a function with C^{2,alpha} norm <= S, and for which 1 has distance >= eta_0 from the Dirichlet spectrum of -Delta in D. Then (a) holds with "D delta-close to a sphere of radius in [1/S,S]"
    replaced by "D in K(S,eta_0)" (no closeness to a sphere is assumed).
Hence, for a fixed admissible pair (with (H) if d=3, lambda>1) and a fixed S, there is no third domain with the same far field whose boundary is C^{2,alpha}-close to a sphere of radius in [1/S,S], provided q is large and tau is small depending on S and the pair.
The thresholds delta,tau_0,eps_0 come from a compactness argument; no explicit values are claimed. In (b) the bounds S and the distance eta_0 of 1 from the Dirichlet spectrum are assumptions on the third domain. By Lemma 3.4 of T3 the condition (H) holds for every admissible pair if lambda is outside a countable subset of (1,inf).
D need not have any symmetry. (H) holds automatically if lambda<=1 (Lemma D), and for lambda>1 for the pairs constructed in [WY, Section 5] when their parameter N is large (Remark at the end).

Standard facts used without proof: Rellich's lemma and unique continuation; existence and uniqueness for the direct problem; Schauder estimates up to the interface for two-phase (transmission) problems with C^{1,alpha}
coefficients and C^{2,alpha} interface, for the Dirichlet problem, and for the Robin problem in a ball (with sup norms controlled by L^2 norms when the problem is uniquely solvable); continuity of Dirichlet eigenvalues under C^2 convergence of domains; Whitney extension;
the boundary of a bounded domain with connected exterior is connected, and the complement of two disjoint closed sets of this kind is connected (Alexander duality).
(DN) If D' -> B_s in C^{2,alpha} and 1 is not a Dirichlet eigenvalue of B_s, the Dirichlet-to-Neumann maps, pulled back to the sphere, converge in L(H^1,L^2): after pulling back to B_s the coefficients converge in C^1, so the difference is o(1) from H^{1/2} to H^{-1/2} (weak form) and from H^{3/2} to H^{1/2} (H^2 regularity); interpolate.

## 1. Real fields attached to a far field
Let p_n(rho), q_n(rho) (n>=0) be the real radial solutions of (Delta+eps^2)u=0 of angular order n, regular resp. singular at 0, normalized by p_n -> rho^n, q_n -> rho^{-(n+p)} as eps->0, except q_0 -> log rho for d=2:
 d=3: p_n=(2n+1)!! eps^{-n} j_n(eps rho), q_n=-eps^{n+1} y_n(eps rho)/(2n-1)!!;
 d=2: p_n=2^n n! eps^{-n}J_n(eps rho), q_n=-(pi/(2^n (n-1)!)) eps^n Y_n(eps rho) (n>=1), q_0=(pi/2)Y_0(eps rho)-l p_0, l:=log(eps/2)+gamma_E.
Let Y_{nm} be real spherical harmonics (circular: cos, sin), Y_{00}=1, Y_{11}=x/|x|. A solution u of (Delta+eps^2)u=0 outside a ball is u=sum (P_{nm}p_n+Q_{nm}q_n)Y_{nm}. Put
 a_{00}(u)=P_{00} (d=3), Q_{00} (d=2);   a_{nm}(u)=P_{nm} for n>=1.   ("data"; the other coefficients are the "response")
For a domain D let E_0^D, E_1^D be the real linear combinations of Re U_D, Im U_D with (a_{00},a_{11})=(1,0) and (0,1), respectively, whenever they exist and are unique. They solve the transmission problem of D with real values.
If D,D' have the same far field, then U_D=U_{D'} in the unbounded component of the complement of D u D' (Rellich), so E_i^D=E_i^{D'} there.

**Lemma A (static limit).** Let s>0 with mu_n(s) != 0 for all n>=0 (mu_n=infinity allowed when b_n(s)=0), eps_k -> 0, and let D^k have boundary {(s+h_k(w))w}, |h_k|_{C^{2,alpha}} -> 0. Then for large k the fields E_i^k:=E_i^{D^k} exist and
converge to the static fields E_i^{(s)} of B_s (parameters A(s),C(s)): locally uniformly, and, after pulling back by diffeomorphisms Theta_k -> id (C^{2,alpha}) with Theta_k(B_s)=D^k, in C^2 on each closed side of the interface; the C^{2,alpha} norms on each side stay bounded.
*Proof.* (1) Fix T>s+1. For data a=(a_{nm}) with |a|^2=sum(1+n)T^{2n}|a_{nm}|^2<inf consider in B_T the real problem div(a_D grad Psi)+b_D Psi=0 (a_D=lambda, b_D=lambda in D; 1, eps^2 outside) with
 d_rho Psi = N_eps Psi + J_eps a on |x|=T, where N_eps multiplies order n by q_n'(T)/q_n(T) (by p_0'(T)/p_0(T) if d=2,n=0) and J_eps a has the coefficients a_{nm}(p_n'q_n-p_nq_n')(T)/q_n(T) (a_{00}(q_0'p_0-q_0p_0')(T)/p_0(T) if d=2,n=0).
 A solution is a solution in B_T whose Cauchy data on |x|=T are those of the series with data a (for the data used below, which decay faster than any geometric sequence, it is the restriction of a solution in R^d). For eps->0 the multipliers tend to -(n+p)/T and (2n+p)T^{n-1} (1/T if d=2,n=0) with error o(1)(1+n), resp. relative error o(1), uniformly in n. The weak form on H^1(B_T) satisfies a Garding inequality; for D=B_s, eps=0 its kernel is
 trivial: an order-n element is c rho^{-(n+p)} outside and c'b_n inside; if b_n(s) != 0 then mu_n(s)c=0; if b_n(s)=0 then c=0, and then c'b_n'(s)=0, c'=0. Pulled back by Theta_k (identity near |x|=T) the forms converge in operator norm. So the problem is uniquely solvable for large k and
 Psi^k_{a^k} o Theta_k -> Psi_a in H^1(B_T) if a^k -> a. Schauder estimates on both sides of the fixed interface dB_s bound the C^{2,alpha} norms, so convergence holds in C^2 on each side.
(2) Outgoing solutions are q_n+i gamma_n p_n with real gamma_n=gamma_n(eps), |gamma_n|<=C^n eps^{2n+p}/(n!)^2 (n>=1, or n=0,d=3 with gamma_0=eps), and q_0+(l-i pi/2)p_0 for d=2,n=0. The incident wave has P_{nm}=i_{nm}, i_{00}=1, i_{11}=i eps, |i_{nm}|<=C^n eps^n/n!. Hence U_{D^k}=Psi_a with
 a_{nm}=i_{nm}+i gamma_n Q_{nm} (n>=1 or d=3), and for d=2: P_{00}=1+(l-i pi/2)a_{00}. The response depends linearly, boundedly and with real coefficients on a.
 *d=3.* So |a-i|<=C eps|a|, hence a_{00}=1+i eps(A(s)+o(1)), a_{11}=i eps+O(eps^3), all other a_{nm}=O(eps^2). The matrix with rows (Re a_{00},Re a_{11}),(Im a_{00},Im a_{11}) is ((1+o(1),O(eps^3)),(eps A+o(eps),eps+O(eps^3))), determinant eps(1+o(1)). Solving,
 E_0 = (1+o(1))Re U+O(eps^2)Im U has data (1,0;O(eps^2)), E_1=(-A+o(1))Re U+eps^{-1}(1+o(1))Im U has data (0,1;O(eps)).
 *d=2.* For the static ball P_{00}=-A(s)a_{00}; so P_{00}=(-A(s)+o(1))a_{00}+O(eps(1+|a_{00}|)), while a_{11}=i eps+O(eps^2(1+|a_{00}|)), other a_{nm}=O(eps^2(1+|a_{00}|)). Therefore beta:=1/a_{00}=(|l|-A(s)+i pi/2+o(1))(1+O(eps)). The field beta U has data (1, i eps beta+O(eps^2|l|); O(eps^2|l|)), so
 Im(a_{11})=eps|l|(1+o(1)), Re(a_{11})=O(eps). Hence E_1=Im(beta U)/Im(a_{11}) has data (0,1;O(eps)) and E_0=Re(beta U)-(Re a_{11}/Im a_{11})Im(beta U) has data (1,0;O(eps^2|l|)).
 In both cases the data converge to those of the static fields, and (1) gives the claim. QED

**Lemma B (limits of a further domain).** Let D_1^k be as in Lemma A with s=r non-resonant, eps_k->0, and let D^k have the same far field as D_1^k and converge in C^{2,alpha'} (0<alpha'<alpha) to a domain D^*. Then 0 in D^*, and, along a subsequence, E_i^{D^k} converges uniformly to a static transmission solution of D^* (harmonic outside,
(Delta+1)v=0 inside, u=v, d_nu u=lambda d_nu v) whose exterior part is the explicit field E_i with the parameters A=A(r), C=C(r).
*Proof.* Let N_k=max_i sup_{B_T}|E_i^{D^k}|, T large. Suppose N_k -> inf along a subsequence. E_i^{D^k}/N_k solve the transmission problem of D^k, are bounded by 1 in B_T, and near |x|=T they equal E_i^{D_1^k}/N_k -> 0. By the Schauder estimates they converge uniformly (subsequence) to static transmission solutions Psi_i for D^*, not both 0,
that vanish near |x|=T, hence in the connected exterior of D^*; so their Cauchy data on dD^* vanish from outside, hence from inside, and Psi_i=0 also in D^*: contradiction. So N_k is bounded and the same argument without division gives limits E_i^* that are static transmission solutions of D^*, equal to the explicit fields E_i for large |x|, hence on
(R^d\cl D^*)\{0}, which is connected. E_0^* is continuous on R^d; E_0 is unbounded at 0 (for d=3, A(r)=-lambda r d_0(r)F_r != 0 because b_1(r) != 0). So 0 is not in the closure of the exterior, i.e. 0 in D^*. QED

**Lemma B1.** If moreover D^*=B_s(a), then a=0 and s is compatible with (A(r),C(r)) in the sense of the definition before Theorem 1.
*Proof.* |a|<s. In coordinates y=x-a, for |y|>|a|: log|y+a| = log|y|+sum_{n>=1}((-1)^{n+1}/n)Re(a^n/y^n) (complex notation), 1/|y+a|=sum_n(-1)^n|a|^n|y|^{-n-1}P_n(cos angle(y,a)). If a != 0, for every n>=1 the decaying multipole of order n of E_0 at centre a has a coefficient Q_n != 0 and there is no growing part. The interior field has order-n part
c_nb_n(|y|). The transmission conditions give Q_ns^{-(n+p)}=c_nb_n(s), -(n+p)Q_ns^{-(n+p)}=lambda c_n s b_n'(s), so b_n(s) != 0 and mu_n(s)=0. This is impossible for large n, since d_n(s)=n+O(1/n)>0. So a=0, and the order-0 part of E_0^* and the order-1 part of E_1^* are the definition of compatibility. QED

**Lemma B2.** Let lambda=1 and suppose that 1 is not a Dirichlet eigenvalue of -Delta in D^*. Then D^* is a ball centred at 0.
*Proof.* Now E_0^* and its gradient are continuous across dD^*, and E_0^* in W^{2,2}_loc. Let L=x_i d_j-x_j d_i. L commutes with Delta, and w:=LE_0^*|_{D^*} in H^1(D^*) solves (Delta+1)w=0 with w=LE_0=0 on dD^*. So w=0 for every L: E_0^* is radial near 0 in D^*, hence equal to c b_0(|x|) near 0 and, by analyticity, in D^*. On dD^* we get
c b_0(rho)=E_0(rho) and c b_0'(rho)=E_0'(rho) for all rho in I={|x|: x in dD^*}. dD^* is connected (D^* and its exterior are connected), so I is an interval or a point. If I contained an interval, then c b_0=E_0 on (0,inf) and (Delta+1)E_0=E_0=0, absurd. So |x|=s on dD^*, and D^* contains 0; hence D^*=B_s. QED

## 2. Two different domains near the same ball have different far fields
For s>0 let Lambda_s be the Dirichlet-to-Neumann map of Delta+1 in B_s (order n: d_n(s)/s), E_i=E_i^{(s)}, and for kappa in L^2(S^{d-1}), phi in C^inf(S^{d-1})
 B_i(kappa,phi) = int_{S^{d-1}} kappa { eta [ d_rho E_i^+ Lambda_s phi + grad_t E_i . grad_t phi ] - lambda E_i phi } dw     (values on |x|=s).
(I_s): B_0(kappa,.)=B_1(kappa,.)=0 implies kappa=0.
For an order-n harmonic Y: B_i(kappa,Y)=-(mu_n(s)/s) times the Y-coefficient of the first-order response of E_i to the radial displacement kappa [WY, (4.2)]; (checked by quadrature, code/check_H.py). In particular B_0(kappa,Y)=-(mu_n/s)G_{0,n}(s)(kappa,Y).

**Lemma C.** Let b_n(s) != 0, mu_n(s) != 0 for all n>=0 and (I_s). There are delta,eps_0>0 such that for 0<eps<eps_0 two domains that are delta-close to the sphere |x|=s and have the same far field are equal.
*Proof.* Otherwise there are eps_k->0 and D^k != D'^k with boundaries s+h_k, s+h'_k, |h_k|,|h'_k| -> 0 in C^{2,alpha}, and the same far field. Drop k. Put kappa=h-h' != 0, U=E_i^D, U'=E_i^{D'}, a=1+eta chi_D, b=eps^2+(lambda-eps^2)chi_D, a',b' similarly. D and D' are star-shaped about 0, so the complement of D u D' is connected and U=U' there; W:=U-U'.
 *Identity.* Let w be continuous near cl(D u D'), C^2 up to dD' on both sides, with (Delta+1)w=0 in D', lambda d_nu w^- = d_nu w^+ on dD', and put r_w=(Delta+eps^2)w outside D'. Subtracting the weak equations of U and U' tested with w (cut off outside a neighbourhood of D u D', where W=0) and integrating by parts on both sides of dD',
   (6)  int (a-a')grad U.grad w-(b-b')Uw = -int(a'grad W.grad w-b'Ww) = int_{D\D'} W r_w .
 *Main term.* On the ray through w in S^{d-1} the set D\D' (kappa>0) or D'\D (kappa<0) has length |kappa(w)| and touches the point x'=(s+h'(w))w of dD'. By Lemma A, grad U at x' equals grad E_i^-(sw)+o(1) if kappa>0 (interior side) and grad E_i^+(sw)+o(1) if kappa<0, second derivatives are bounded, and
 d_nu E^- d_nu w^+ = d_nu E^+ d_nu w^- , d_nu E^+ d_nu w^- for the two cases (because lambda d_nu E^-=d_nu E^+, d_nu w^+=lambda d_nu w^-). So with phi(w)=w(x')
   left side of (6) = s^{d-1} int kappa { eta[ d_rho E_i^+ d_nu w^- + grad_tE_i.grad_t phi ]-lambda E_i phi } dw + Err_1,
   |Err_1| <= o(1) int|kappa|(|phi|+|eta||grad w|) + C int kappa^2 |w|_{C^2}.
 W vanishes on dD, its gradient is bounded, so |W|<=C|kappa| in D\D' and |right side of (6)| <= C int kappa^2 |w|_{C^2}.
 *Choice of w.* Given phi in C^{2,alpha}(S^{d-1}), let w^- in D' be the solution of (Delta+1)w^-=0 with w^-(x')=phi(w) (unique for small h' since b_n(s) != 0), and w^+ a C^{2,alpha} extension with w^+=w^-, d_nu w^+=lambda d_nu w^- on dD' (Whitney extension of the trace with the C^{1,alpha} gradient field grad w^-+eta(d_nu w^-)nu). Then |w|_{C^2}<=C|phi|_{C^{2,alpha}} and
 |d_nu w^- - Lambda_s phi|_{L^2}<=o(1)|phi|_{H^1} by (DN). Hence
   (7)  | B_i(kappa,phi) | <= o(1)|kappa|_{L^2}( |phi|_{L^2}+|eta||phi|_{H^1} ) + C|kappa|^2_{L^2}|phi|_{C^{2,alpha}}.
 *Case lambda=1.* B_0(kappa,phi)=-F_s int kappa phi, F_s=1/mu_0(s) != 0 (b_0(s) != 0). Take phi=-kappa/F_s; |phi|_{C^{2,alpha}} -> 0. (7) gives |kappa|^2<=o(1)|kappa|^2, so kappa=0, contradiction.
 *Case lambda != 1.* On order n, B_0(kappa,Y)=g_n(kappa,Y), g_n=eta Y_0d_n(s)/s^2-lambda F_s, |g_n|>=c(1+n) for large n because Y_0=lambda d_0F_s != 0. Let Z={n: g_n=0} (finite), Pi_Z the projection onto these orders. The function phi with order-n part (kappa)_n/g_n (n not in Z), 0 (n in Z) is the trace of the solution of the Robin problem
 (Delta+1)w=0 in B_s, eta(Y_0/s)d_rho w-lambda F_sw=kappa-Pi_Z kappa, so |phi|_{H^1}<=C|kappa|_{L^2}, |phi|_{C^{2,alpha}}<=C|kappa|_{C^{1,alpha}} -> 0. (7) with i=0 gives |kappa-Pi_Z kappa|^2<=o(1)|kappa|^2. So kappa/|kappa| converges (subsequence) in L^2 to some kappa_* in the range of Pi_Z, |kappa_*|=1.
 Dividing (7) by |kappa| for fixed smooth phi, i=0,1, gives B_0(kappa_*,.)=B_1(kappa_*,.)=0, so kappa_*=0 by (I_s), contradiction. QED

**Lemma D.** For an admissible pair (with (H) if d=3, lambda>1), (I_r) and (I_R) hold. Moreover (H) holds automatically if lambda<=1.
*Proof.* lambda=1: G_{0,n}(s)=F_s s/mu_n(s) != 0 for all n, so B_0(kappa,.)=0 already gives kappa=0. Let lambda != 1, s in {r,R}, B_0(kappa,.)=B_1(kappa,.)=0. Decompose kappa into the harmonics with fixed azimuthal index m (d=3), or into the two families e^{+-in theta}, n>=0 (d=2); each family has entries kappa_n, n>=n_m (n_m=|m|, resp. 0). Then
 G_{0,n}(s)kappa_n=0, and for n>=max(1,n_m): alpha_n G_{+,n}(s)kappa_{n-1}+alpha'_n G_{-,n}(s)kappa_{n+1}=0 with alpha'_n != 0, and alpha_n != 0 if n-1>=n_m (multiplication by cos theta couples neighbouring orders; the projected surface divergence in [WY, Lemma 4.1] uses only the eigenvalues of the spherical Laplacian). G_{0,1}(s)=-Y_0/s != 0 ([WY], proof of Lemma 4.3).
 Suppose kappa_n are not all 0 and let n' be the smallest index with kappa_{n'} != 0; so G_{0,n'}(s)=0 and n' != 1.
 (i) n'>=2 and n'>n_m: row n'-1 gives G_{-,n'-1}(s)=0; then T_{n'}=0, against [WY, (4.7)].
 (ii) n'=0: for s=R excluded by G_{0,0}(R) != 0 [WY, (4.8)]. For s=r: G_{0,2}(r) != 0 gives kappa_2=0, row 1 gives G_{+,1}(r)=0; with G_{0,0}(r)=0 this contradicts [WY, (4.9)].
 (iii) n'=n_m=|m|>=2 (d=3): kappa has only finitely many entries (G_{0,n}(s) has a non-zero limit); for the largest index N with kappa_N != 0, row N+1 gives G_{+,N+1}(s)=0 and G_{0,N}(s)=0, against (H).
 *(H) for lambda<1.* Suppose G_{0,n}(s)=0=G_{+,n+1}(s), and put y=-mu_1(s); since X_s=ds/mu_1<0 (M>s^d), y>0. From G_{0,n}=0, s^2=eta d_0d_n, and -d_0(d_1+d-1)=s^2, we get d_n=-(d_1+d-1)/eta, i.e. lambda d_n=-(d-1)+y/eta. G_{+,n+1}=0 means lambda s^2=eta[lambda d_1d_{n+1}+n+d-1]. With (n-d_n)(d_{n+1}+n+d-1)=s^2 this becomes
   (8)  s^2[ lambda(n+d-1)+y(eta^2-1)/eta ] = eta(n+d-1)(y+d)(n-d_n)       (sympy: code/check_H.py).
 For -1<eta<0: d_n<0, so n-d_n>0 and the right side is negative, while (eta^2-1)/eta>0 makes the left side positive. Contradiction. QED

## 3. Proof of Theorem 2
(a) Suppose not. Then there are delta_k,tau_k,eps_k -> 0 and D^k, delta_k-close to spheres of radius s_k in [1/S,S] and centre a_k, with the far field of D_1^k:=D_1(tau_k,eps_k), different from D_1^k and D_2^k:=D_2(tau_k,eps_k). The closures of D^k and D_1^k intersect: otherwise the scattered field extends to an entire radiating solution and the far field is 0.
So a_k is bounded; pass to a subsequence with s_k->s, a_k->a. D^k -> B_s(a). By Lemmas B and B1, a=0 and s is compatible with (A(r),C(r)), C(r)=-M<0. r and R are compatible as well. By Theorem 1(c), s=r or s=R. Then D^k and D_1^k (if s=r) or D_2^k (if s=R) are both close to the sphere |x|=s in C^{2,alpha} (a C^{2,alpha}-small graph over a sphere with centre a_k -> 0 is one over |x|=s) and have the same far field.
By Lemma D and Lemma C they are equal for large k: contradiction.
(b) Suppose not: tau_k,eps_k -> 0 and D^k in K(S,eta_0) with the far field of D_1^k, different from D_1^k,D_2^k. As before the D^k stay in a bounded set; by compactness a subsequence converges in C^{2,alpha'} to a domain D^*, whose Dirichlet spectrum has distance >= eta_0 from 1 (D^* is again a domain with connected exterior, since D^k is the image of D^* under a diffeomorphism of R^d for large k). By Lemma B, Lemma B2 and Lemma B1, D^* = B_s(0) with s compatible, so s in {r,R}, and Lemma C (with alpha' instead of alpha) gives the
contradiction. QED

**Remark ((H) for lambda>1, d=3).** For the pairs of [WY, Section 5]: r ~ N^{7/10}, R ~ N, y(r)=-mu_1(r) -> 0, y(R)=z_R -> infinity with R^2/y(R) -> 0 (there: z_R=lambda R^2/theta_R+2 eta, theta_R ~ rho). *At r:* lambda d_n=-2+y/eta is bounded and (8) forces n = (1+o(1))lambda r^2/(3 eta), n>>r, for which d_n(r)=n-O(r^2/n) is unbounded: contradiction.
*At R:* (8) divided by y(n+2) reads eta(1+3/y)(n-d_n)=(R^2/y)[lambda+(y/(n+2))(eta^2-1)/eta], so |n-d_n|<=C(R^2/y+R^2/(n+2)), while d_n=-2/lambda+y/(eta lambda)>>R^2. Hence n>>R^2, so d_{n+1}(R)=n+O(1)>0, and with y+2>1
 eta[lambda d_1d_{n+1}+n+2]=eta[-(y+2)d_{n+1}+n+2]<0<lambda R^2, against G_{+,n+1}(R)=0. So (H) holds for N large.

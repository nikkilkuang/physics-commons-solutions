> **Working note, superseded by `solution/solution.md`.** Statements and numbering of the final document differ.

> Known correction (found by the author and by the reviewer): Theorem 4 needs lambda=1 for all pairs or lambda!=1 for all pairs in the compact set RR. Known gap closed in the final document: Lemma 5.3 there shows that matched triples exist only for countably many lambda.

# T3 — No three domains near three matched balls, and no near-spherical triple at all for large q

Notation as in M2 and T2: rescaled problem, eps=q^{-1/2}, p=d-2, eta=lambda-1, b_n=J_n or j_n, d_n=s b_n'/b_n, mu_n=n+p+lambda d_n, static fields with parameters (A,C),
F=1/mu_0, X=ds/mu_1, Y_0=lambda d_0F, Y_1=lambda d_1X, L=log(eps/2)+gamma_E, radial functions p_n,q_n, canonical real fields E_0^D,E_1^D (T2, section 1). H_n = spherical harmonics of order n (d=2: span of e^{+-in theta}),
|.| on H_n is the L^2(S^{d-1}) norm, Pi_n the projection onto H_n, cos theta = first coordinate on the sphere. "Zonal" = invariant under rotations about the incident direction (d=2: even in theta).
Multipliers at a radius s (all are functions of (lambda,s)):
  G_n = s^{n+p-1}[lambda s^2F-eta Y_0d_n]/mu_n,  K_n^- = s^{n+p-1}[lambda s^2X-eta(Y_1d_n+(n+p)X)]/mu_n,  K_n^+ = s^{n+p-1}[lambda s^2X-eta(Y_1d_n-nX)]/mu_n,  D_n = s^{2n+p}(n-lambda d_n)/mu_n,
  U_n = K_n^-/G_{n-1},   V_n = K_n^+/G_{n+1}.          (M2 uses the same symbols with the extra positive factors c_n^-, c_n^+, which are irrelevant for all conditions below.)
s is *non-resonant* if b_n(s) != 0 and mu_n(s) != 0 for all n>=0 ([WY, (2.6)]), and *regular* (for lambda) if moreover (I_s) of T2 holds: B_0(kappa,.)=B_1(kappa,.)=0 implies kappa=0.
(I_s) holds if G_n(s) != 0 for all n>=0, because B_0(kappa,Y)=-(mu_n/s)G_n s^{-(n+p)}(kappa,Y) for Y in H_n. See Lemma 3.4 for how restrictive this is.

## 3.1 Results

**Theorem 3 (local obstruction).** Let 0<lambda_*<1 and let r_1<r_2<r_3 be non-resonant and compatible with the same (A,C) for lambda_* (so C>0, and A<0 if d=3, by Theorem 1). Assume at lambda_*:
 (N2) G_n(r_2) != 0 and G_n(r_3) != 0 for all n>=0;
 (N3) U_n(r_2) != U_n(r_3) for n=1 and for all n>=3;
 (N4) D_2(r_2) != D_2(r_3);
 (N5) g>r_1, where g^2 = r_2^2r_3^2/C for d=2 and g^2=(2/3) r_2^2r_3^2(r_2^2+r_2r_3+r_3^2)/(C(r_2+r_3)) for d=3.
Let lambda_k -> lambda_*, eps_k -> 0 (eps_k>0) and let D_1^k,D_2^k,D_3^k be domains whose boundaries converge in C^{2,alpha} to the spheres |x|=r_1,r_2,r_3. Then for all large k the three domains (material lambda_k, q=eps_k^{-2},
incident wave e^{i eps_k x}) do not all have the same far field.

**Proposition 3 (computer-assisted).** Let z_m be the m-th positive zero of b_1. For every lambda in (0,1) and all r_1<r_2<r_3<z_16 compatible with the same (A,C), all three radii are non-resonant with G_n != 0 (n>=0), and (N3), (N4), (N5) hold.
(z_16=51.04.. for d=2, 51.81.. for d=3.)

**Theorem 4 (no near-spherical triple).** Let d in {2,3}, 0<alpha<1, and let RR be a compact set of pairs (lambda,s), lambda>0, s regular for lambda, with s<=51 whenever lambda<1. There are delta>0 and q_0 such that for all q>=q_0, k>0, lambda>0 and every
incident direction the following holds. If D_1,D_2,D_3 are domains such that k sqrt(q) D_j is delta-close (in C^{2,alpha}) to a sphere of radius s_j with (lambda,s_j) in RR and arbitrary centre, and the three domains have the same far field for the material (q,lambda)
and the same incident plane wave, then two of them are equal.

## 3.2 Proof of Theorem 4 from Theorem 1, Lemmas A and C, Theorem 3 and Proposition 3
Rescale by k sqrt q and rotate the incident direction to e_1. If the claim fails there are eps_k -> 0, lambda_k and pairwise different D_1^k,D_2^k,D_3^k with the same far field, 1/k-close to spheres of radius s_j^k and centre a_j^k, (lambda_k,s_j^k) in RR.
Pass to a subsequence: lambda_k -> lambda_*, s_j^k -> s_j, s_j regular for lambda_*. Lemmas A and C hold with lambda_k -> lambda_* instead of a fixed lambda (the forms in their proofs depend continuously on lambda).
*The far fields are not 0:* by Lemma A applied to D_j^k-a_j^k, the order-0 decaying coefficient of the total field is A(s_j)+o(1) with A(s_j) != 0 (d=3), resp. a_00 != 0 (d=2). So the closures of D_i^k and D_j^k intersect (otherwise the common scattered field extends to an entire
radiating solution, i.e. 0) and the centres have bounded mutual distances. Translate (this multiplies the total field by a phase) and pass to a subsequence: a_1^k=0, a_j^k -> a_j.
*Same centre, same A.* For d=3, Lemma A gives U -> 1+A(s_j)/|x-a_j| for large |x| and each j; hence A(s_1)=A(s_2)=A(s_3) != 0 and a_1=a_2=a_3=0. For d=2, U/a_00^{(j)} -> log|x-a_j|-A(s_j) with a_00^{(j)}=1/(|L|-A(s_j)+i pi/2+o(1)), so the ratios of the a_00^{(j)} tend to 1 and again a_j=0 and
A(s_j)=A is independent of j.
*Same C.* The canonical fields E_1^{D_j^k} are the same function near infinity, so by Lemma A their limits (rho+C(s_j)rho^{1-d})cos theta coincide: C(s_j)=C. So all s_j are compatible with (A,C).
If s_i=s_j for some i != j, Lemma C gives D_i^k=D_j^k for large k, a contradiction. So the s_j are different; order them. By Theorem 1, lambda_*<1 and C>0, so s_j<=51<z_16, and by Proposition 3 and Theorem 3 we get a contradiction. QED
(For lambda_*>=1 neither Theorem 3 nor Proposition 3 is used: the proof is then free of computer assistance and there is no bound on the radii.)

## 3.3 Proof of Theorem 3
Suppose that the far fields are equal for a sequence k -> infinity. Drop k; o(1), O(.) refer to k -> infinity; C also denotes constants that do not depend on k and n. For large k the closure of D_j lies in D_{j+1}. By Rellich's lemma and unique continuation the total field of D_1 coincides with that of D_2 outside D_2 and
with that of D_3 outside D_3. So there is one field U outside D_1, and E_i:=E_i^{D_1} (i=0,1) are common real fields outside D_1: D_j solves the transmission problem with exterior fields E_0,E_1 for j=1,2,3. We only use D_2 and D_3, and the fact that E_0,E_1 are defined outside D_1.
By Lemma A, E_i -> E_i^{(r_1)} uniformly on compact subsets of {|x|>r_1}. Write, for |x|>r_1+o(1),
   E_i = sum_n [ p_n(rho) P_n^{(i)}(w)+q_n(rho) Q_n^{(i)}(w) ],  P_n^{(i)},Q_n^{(i)} in H_n.

**Step 0 (gauge).** *After translating the three domains by a common vector o(1) we have Q_1^{(0)}=0.* The total field of D-b is e^{-i eps b.e_1}U(.+b), so the canonical fields of D_1-b are the elements E_i^b with data (1,0),(0,1) of the real span of E_0(.+b),E_1(.+b). For the static fields, E_0(.+b) has data (1,0) and
E_1(.+b) has data (b_1,1) (d=3) or (0,1) (d=2). So E_0^b=E_0(.+b)+o(1) uniformly for |b|<=beta_0 (beta_0 small) on compact subsets of |x|>r_1+beta_0, and the order-1 decaying coefficient of E_0^b, as a vector of R^d, is b+o(1) (d=2), -Ab+o(1) (d=3), uniformly and continuously in b. By Brouwer's theorem
it vanishes for some b=o(1). The translated domains still converge to the spheres |x|=r_j. From now on Q_1^{(0)}=0.

**Step 1 (data).** Put varpi=eps^2 (d=3), varpi=eps/|log eps| (d=2). By definition P_0^{(0)}=1, P_0^{(1)}=0 (d=3), Q_0^{(0)}=1, Q_0^{(1)}=0 (d=2), and the cos theta-components of P_1^{(0)},P_1^{(1)} are 0 and 1. Let P_n'^{(i)}=P_n^{(i)} for n>=1, except that P_1'^{(1)}=P_1^{(1)}-cos theta. *For every T>1, n>=1:*
   (3.1)  |P_n'^{(i)}| <= C_T varpi T^{-n};   zonal part of P_2^{(1)} = varpi (kappa_*+o(1)) Z_2,  kappa_*=A/3 != 0 (d=3), kappa_*=-pi/8 (d=2),   Z_2=P_2(cos theta) resp. cos 2theta;
   (3.2)  |P_n^{(1)}| <= o(1)varpi T^{-n} for even n>=4,   |P_n^{(0)}| <= o(1)varpi T^{-n} for odd n>=1.
*d=3.* U=a_00E_0+a_11E_1 with a_00=1+O(eps), a_11=i eps+O(eps^3); E_0=(1+o(1))Re U+O(eps^2)Im U, E_1=(-A+o(1))Re U+eps^{-1}(1+o(1))Im U (proof of Lemma A). The growing part of U is P_n(U)=i_n+i gamma_nQ_n(U), i_n=i^n eps^n Z_n/(2n-1)!!, gamma_n=eps^{2n+1}/((2n-1)!!(2n+1)!!), |Q_n(U)|<=C t^n for a fixed t>r_1.
 Re i_n=0 for odd n, Im i_n=0 for even n. So P_2^{(1)}=(-A+o(1))(-eps^2/3)Z_2+O(eps^4); P_n^{(1)}=O(eps^4) for even n>=4, P_n^{(1)}=O(eps^{n-1}) for odd n>=3; P_n^{(0)}=O(eps^5) for odd n>=3, O(eps^n) for even n. For n=1 the components orthogonal to cos theta come from gamma_1Q_1(U) only: in E_1 the
 term eps^{-1}gamma_1Re Q_1(U)=O(eps^2)|Re Q_1(U)| has Re Q_1(U)=(1+o(1))Q_1^{(0)}+O(eps^3)=O(eps^3), the other terms are O(eps^4). The factors 1/(2n-1)!! give T^{-n}.
*d=2.* Let zeta=1/a_00=(|L|-A+i pi/2+o(1))(1+O(eps)). Then zeta U=E_0+(rho_*+i)nu E_1 with nu=Im a_11(zeta U), rho_*=Re a_11/Im a_11. P_n(zeta U)=zeta i_n+i gamma_n[Q_n^{(0)}+(rho_*+i)nu Q_n^{(1)}], i_n=2i^n eps^n cos(n theta)/(2^n n!), gamma_n=pi eps^{2n}/(4^n n!(n-1)!). With Q_1^{(0)}=0: nu=eps|L|(1+o(1)), rho_*=O(1/|L|).
 P_n^{(1)}=[Im(zeta i_n)+gamma_n(Q_n^{(0)}+rho_*nu Q_n^{(1)})]/nu; for n=2 this is -(eps^2/4)(pi/2+o(1))/(eps|L|) cos 2theta+O(eps^3)=-(pi/8)(eps/|L|)(1+o(1))cos 2theta+O(eps^3), and |L|=|log eps|(1+o(1)). For n>=3 it is O(eps^{n-1}), for n=1 (component sin theta) O(eps^2).
 P_n^{(0)}=Re P_n(zeta U)-rho_*Im P_n(zeta U)=O(|L|eps^n) for n>=2, O(eps^3|L|) for n=1 (component sin theta). So for d=2 all data except P_2^{(1)} are o(varpi)T^{-n}.

**Reference radii.** A(s),C(s) depend on lambda, and A'(s)=-G_0(s) (d=2), A'(s)=G_0(s) (d=3), C'(s)=c K_1^-(s) with a constant c>0 (response to a change of the radius). So the Jacobian of (a,b)->(A(a)-A(b),C(a)-C(b)) at (r_2,r_3) is a non-zero multiple of G_0(r_2)G_0(r_3)(U_1(r_2)-U_1(r_3)) != 0. By the implicit function theorem there are,
for lambda near lambda_*, radii r_2(lambda),r_3(lambda), continuous, equal to r_2,r_3 at lambda_*, that are compatible (for lambda) with common parameters (A_lambda,C_lambda) -> (A,C). From now on r_2,r_3 denote r_2(lambda_k),r_3(lambda_k), and E_i^0 the static fields with parameters (A_{lambda_k},C_{lambda_k}). As n -> infinity
   (3.3)  (r^{-(n+p)}G_n)(r_j) -> (1-lambda)Y_0/((1+lambda)r_j) != 0,   U_n -> s(Y_1+X)/Y_0,  V_n -> (Y_1-X)/(sY_0)   at s=r_j,
locally uniformly in lambda. With Y_0=1 (d=2), -A/s (d=3), Y_1+X=2s-(d-2)C s^{1-d}, Y_1-X=-dC s^{1-d}: the limits of DU_n:=U_n(r_2)-U_n(r_3) and DV_n:=V_n(r_2)-V_n(r_3) are 2(r_2^2-r_3^2), -2C(r_2^{-2}-r_3^{-2}) (d=2) and -2(r_2^3-r_3^3)/A, (3C/A)(r_2^{-2}-r_3^{-2}) (d=3), so |DV_n/DU_n| -> 1/g^2. Hence (N2)-(N5) hold for large k with
bounds that do not depend on k: |DU_n|>=c for n=1 and n>=3, and limsup_n sup_k |DV_n/DU_n|=g^{-2}.
Fix r_1<t_0<t_1<t_2<t_3<min(r_2,g) with t_1=t_0^{1/4}t_3^{3/4}.

**Unknowns.** Let x_n^{(i)} in H_n be the deviation of the response coefficients from those of E_i^0: x_n^{(i)}=Q_n^{(i)} except x_0^{(0)}=Q_0^{(0)}-A_lambda (d=3), x_0^{(0)}=P_0^{(0)}+A_lambda, x_0^{(1)}=P_0^{(1)} (d=2), x_1^{(1)}=Q_1^{(1)}-C_lambda cos theta. Put |x|_t=sup_{n,i}t^{-n}|x_n^{(i)}|.
Since e_i:=E_i-E_i^0 -> 0 uniformly on |x|=t_0, we have |x|_{t_0} -> 0. x_1^{(0)}=0 by Step 0.

**Step 2 (compatibility maps).** Let s in {r_2,r_3}, sigma>0 small, Z the space of bounded holomorphic functions on the neighbourhood UU={z in C^d: dist(z,{|x|=s})<sigma}, sup norm. For h in C^{2,alpha}(S^{d-1};C) small let Theta_h(y)=y+chi(|y|)h(y/|y|)y/|y| on cl B_s (chi a cut-off, chi=1 near s, chi=0 near 0). For real h it maps B_s onto
D_h={rho<s+h(w)}. The problem (Delta+1)v=0 in D_h, v=E on dD_h becomes L_hw+w=0 in B_s, w=E o Theta_h on dB_s, for w=v o Theta_h, where the coefficients of L_h are analytic in (h,h',h''); this makes sense for complex small h. L_h-Delta is small from C^{2,alpha} to C^{0,alpha} and Delta+1 is an isomorphism (Dirichlet, b_n(s) != 0),
so w is an analytic function of (E,h) in Z x C^{2,alpha}, linear in E. Let
   NN(E,h)=[ (grad E) o Theta_h-lambda (D Theta_h)^{-T}grad w ].(D Theta_h)^{-T}w_0  on |y|=s  (w_0=y/|y|),   NN: Z x {|h|<c} -> C^{1,alpha}(S^{d-1};C),
analytic, linear in E, equivariant under rotations; for real h it is 0 iff D_h solves the transmission problem with exterior field E. For a field e with order-n part e_n(rho)Y put qh_n[e]=-(s^{n+p+1}/mu_n)(e_n'(s)-lambda d_n e_n(s)/s)Y; then NN(e,0) has order-n part -(mu_n/s^{n+p+1})qh_n[e], and
qh_n=Q-D_nP for e=(P rho^n+Q rho^{-(n+p)})Y. Moreover [WY, Lemma 4.1]
   (3.4)  d_hNN(E_0^0,0)kappa = lambda F kappa-eta(Y_0/s)Lambda_s kappa, order-n multiplier (mu_n/s^{n+p+1})G_n;   order-n part of d_hNN(E_1^0,0)kappa = (mu_n/s^{n+p+1})[K_n^-Pi_n(cos theta kappa_{n-1})+K_n^+Pi_n(cos theta kappa_{n+1})].
Lambda_s is a first-order elliptic operator (Dirichlet-to-Neumann map), eta Y_0 != 0 and G_n(s) != 0, so d_hNN(E_0^0,0): C^{2,alpha} -> C^{1,alpha} is an isomorphism. By the analytic implicit function theorem there is an analytic map HH from a ball |E-E_0^0|_Z<c_0 to C^{2,alpha} with: NN(E,h)=0, h small, iff h=HH(E).
Define KK(E,E')=NN(E',HH(E)) for |E-E_0^0|_Z<c_0, E' in Z arbitrary (KK is linear in E'). For s=r_j, j=2,3, the domain D_j has boundary {s+h_j} with h_j -> 0 in C^{2,alpha}, and E_0,E_1 in Z because their expansions converge for |x|>r_1+o(1). Hence h_j=HH(E_0) and KK(E_0,E_1)=0. Expanding,
   (3.5)  0=KK(E_0,E_1) = NN(e_1,0)+d_hNN(E_1^0,0)kappa+RR_s,  kappa_n=qh_n[e_0]/G_n,   |RR_s|_{C^{1,alpha}} <= C(|E_1^0|_Z|e_0|_Z^2+|e_0|_Z|e_1|_Z),   where
          RR_s = NN(E_1^0,HH(E_0^0+e_0))-d_hNN(E_1^0,0)kappa+NN(e_1,HH(E_0^0+e_0))-NN(e_1,0).

**Lemma 3.1 (analytic remainder).** For tau>0 let GG_tau be the set of complex rotations exp(i tau' L), |tau'|<=tau, L a unit generator (rotation in a 2-plane with angular speed 1), and let EE=max_i sup_{g in GG_tau}|e_i o g|_Z. If EE<=c_0, then |Pi_nRR_s| <= C(n+1)^{1/2}e^{-n tau}EE^2, C independent of n and e.
*Proof.* Fix L. For real t the equivariance and E_0^0 o e^{tL}=E_0^0 give RR_s o e^{tL}=Phi(t), Phi(t) being the expression RR_s with e_i replaced by e_i o e^{tL} and E_1^0 by E_1^0 o e^{tL}. Phi extends holomorphically to |Im t|<tau with values in C^{1,alpha}(S^{d-1};C) and |Phi|<=C EE^2 there (KK is linear in its second argument, so
E_1^0 o e^{tL} need not be close to E_1^0; it is bounded). Pi_nPhi(t)=(Pi_nRR_s) o e^{tL} for real t; both sides are holomorphic, so this holds for |Im t|<tau. So f:=Pi_nRR_s in H_n satisfies |f o e^{i tau'L}|<=C EE^2 for all L and |tau'|<tau. On H_n, f o e^{i tau'L}=exp(i tau'L)f where iL is self-adjoint with eigenvalues -n,...,n
(d=2: +-n), so |f o e^{i tau'L}|^2=<exp(2i tau'L)f,f>. The average of exp(2i tau'L) over all unit generators L commutes with rotations, hence it is a multiple of the identity on H_n (d=2: average over +-L), and by taking traces the multiple is (2n+1)^{-1}sum_{|m|<=n}e^{2m tau'} (d=3), cosh(2n tau') (d=2). Both are >= e^{2n tau'}/(2n+1). Let tau' -> tau. QED

**Lemma 3.2 (size of EE).** With tau=log(s/t_2) and sigma small, EE <= C(|x|_{t_1}+varpi).
*Proof.* e_i=sum_n[p_nP_n'^{(i)}+q_nx_n^{(i)}]+s_i (for d=2 and n=0 the response term is p_0x_0^{(i)}), where s_i comes from replacing the static radial functions of E_i^0 by p_n,q_n, n=i: |s_i|+|s_i'|<=C eps^2 (d=3), C eps^2|log eps| (d=2), also at complex points. Let z in UU, g in GG_tau. z.z=(gz).(gz)=rho^2 is close to s^2, and gz/rho=cosh M u+i sinh M v with
orthonormal u,v in R^d, i.e. gz/rho=exp(iML)u, cosh 2M=|gz|^2/|z.z|. For real z, |gz|^2<=cosh(2 tau)|z|^2, so M<=tau; by continuity M<=tau+kappa(sigma) on UU with kappa(sigma) -> 0. For f in H_n: |f(exp(iML)u)|<=C(n+1)^{1/2}|f o exp(iML)|<=C(n+1)^{1/2}e^{nM}|f|. Also |q_n(rho)|<=C(e^{kappa}/s)^n. So
|q_nx_n o g|<=C(n+1)^{1/2}(e^{2kappa}/t_2)^n|x_n|<=C(n+1)^{1/2}(e^{2kappa}t_1/t_2)^n|x|_{t_1}, which is summable for sigma small. The terms p_nP_n' are treated with (3.1), T large. QED

**Step 3 (linear estimate): |x|_{t_3}=O(varpi).** Divide the order-n part of (3.5) by -(mu_n/s^{n+p+1}), s=r_j. Since qh_n[e_i]=(1+O(eps^2|log eps|/(n+1)))x_n^{(i)}-D_n(r_j)(1+O(eps^2))P_n'^{(i)}+(contribution of s_i, only for n=i, O(varpi)) and |D_n(r_j)P_n'|<=C varpi t_2^n (T large), Lemmas 3.1, 3.2 (e^{-n tau}s^n=t_2^n) give for n>=0, j=2,3
   (3.6)  x_n^{(1)}-U_n(r_j)Pi_n(cos theta x_{n-1}^{(0)})-V_n(r_j)Pi_n(cos theta x_{n+1}^{(0)}) = f_{n,j},   |f_{n,j}| <= C(n+1)^{1/2}t_2^n(varpi+|x|_{t_1}^2)+C(n+1)^{-1}t_3^n eps^2|log eps||x|_{t_3}
(no U-term for n=0). Subtract the equations for j=2 and j=3. Decompose into azimuthal components (d=3: Y_{nm}, m fixed; d=2: e^{in theta}, n>=0, and e^{-in theta}, n>=0): multiplication by cos theta gives the coefficients a_{n}=((n^2-m^2)/(4n^2-1))^{1/2} between n-1 and n (d=2: 1/2). So
   (3.7)  a_nDU_nx_{n-1}^{(0)}+a_{n+1}DV_nx_{n+1}^{(0)}=f_{n,3}-f_{n,2}  (components).
For n-1>=|m|, a_n>=c(n+1)^{-1/2}, and a_{n+1}/a_n<=(j+1)/j with j=n-|m|>=1, so the products of these quotients along n,n+2,n+4,... (K factors) are <=C(1+K)^{1/2}. For n=1 and n>=3 solve (3.7) for x_{n-1}^{(0)} and iterate upwards in n (n -> n+2). By (3.3) and t_3<g the factors |DV_n/DU_n| are eventually <=gamma<t_3^{-2}, while
|x_{n+1}^{(0)}|<=|x|_{t_3}t_3^{n+1} with |x|_{t_3}<=|x|_{t_0}<inf, so the remainder of the iteration tends to 0 and
   |x_{l}^{(0)}| <= C t_3^l( varpi+|x|_{t_1}^2+eps^2|log eps||x|_{t_3} )   for all l=n-1>=0, l != 1;   x_1^{(0)}=0.
Then (3.6) with j=2 gives the same bound for x_n^{(1)}, n>=0. So |x|_{t_3}<=C(varpi+|x|_{t_1}^2)+o(1)|x|_{t_3}. Since t_1=t_0^{1/4}t_3^{3/4}, |x|_{t_1}<=|x|_{t_0}^{1/4}|x|_{t_3}^{3/4}, hence |x|_{t_1}^2<=(|x|_{t_0}|x|_{t_3})^{1/2}|x|_{t_3}=o(1)|x|_{t_3}. Therefore |x|_{t_3}<=C varpi, and |x|_{t_1}^2=o(varpi).

**Step 4 (contradiction).** Consider zonal components. For even n>=4 the right side of (3.7) is o(varpi)(n+1)^{1/2}t_2^n+o(varpi)(n+1)^{-1}t_3^n: the quadratic terms are O(varpi^2+|x|_{t_1}^2)=o(varpi), the corrections eps^2|log eps|O(varpi)=o(varpi), there are no contributions of s_i, and only the data P_n^{(1)} (even n>=4) and P_{n+-1}^{(0)} (odd)
enter, which are o(varpi)T^{-n} by (3.2). The iteration of Step 3 starting at n=4 (it uses only n=4,6,8,...) gives x_3^{(0)}=o(varpi) (zonal part). Now take n=2 in (3.5), zonal part, for j=2,3. With x_1^{(0)}=0, x_3^{(0)}=o(varpi), P_1^{(0)},P_3^{(0)}=o(varpi):
   x_2^{(1)}-D_2(r_j)P_2^{(1)}=o(varpi),  j=2,3,  so  (D_2(r_2)-D_2(r_3))(kappa_*+o(1))varpi Z_2=o(varpi).
This contradicts (N4) and kappa_* != 0. QED

**What the proof shows.** For C>0 already the two equations of the outer pair (D_2,D_3) are overdetermined once the common field is defined slightly inside D_2 (that is where D_1 enters). (Comment, not used: in the regime C=-M<-R^d of [WY] the same quantity g is smaller than the inner radius, the iteration in Step 3 is not available, and x_3^{(0)} is a free parameter that can absorb the forcing varpi in order 2.)
Numerical illustration (code/run_pair23.py): near (r_2,r_3) of the smallest triples the best two-domain least-squares residual is proportional to varpi and not smaller.

## 3.4 Proof of Proposition 3 (computer-assisted)
Let 0<lambda<1, C>0 and let r_1<r_2<r_3 be compatible with the same (A,C). By Lemma 3 of M2, b_1(r_j) != 0 and m_j-quantities mu(r_j)=mu_1(r_j)=d r_j^d/(r_j^d+C) lie in (0,d). In each interval (z_{m-1},z_m) (z_0=0) there is exactly one radius sigma_m=sigma_m(lambda,C) with lambda d_1(sigma_m)=w(sigma_m), w(s)=d s^d/(s^d+C)-(d-1):
the function lambda d_1-w is strictly decreasing there (Lemma 2; w increases) from +infinity (m>=2), or lambda+d-1>0 (m=1), to -infinity. So r_j=sigma_{m_j} with m_1<m_2<m_3, and conversely the value of A at sigma_m is Psi_m:=psi(sigma_m^2) (d=2, (2) of M2), resp. -1/A=Psi_m:=H(sigma_m) (d=3, (4) of M2). Matched triples <=> solutions (lambda,C) of
Psi_{m_1}=Psi_{m_2}=Psi_{m_3}: two equations in two unknowns for each of the 560 index triples m_1<m_2<m_3<=16.

**Lemma 3.3 (a priori bounds).** For a matched triple with r_3<z_16:
 (i) d=2: lambda^2z_{m_2-1}^2<2(1+lambda) and C<z_{m_1}^2(1+lambda)/(1-lambda);   d=3: lambda^2z_{m_2-1}^2<3(1+2lambda) and C<z_{m_1}^3(1+2lambda)/(2(1-lambda));
 (ii) d=2: lambda>0.63/r_3;   d=3: lambda>1/r_3 or lambda^2>0.708(1-lambda)(1-(z_14/z_15)^3)/r_3^2;
 (iii) if m_1=1 then C>0.3.
*Proof.* Put mu_j=mu(r_j), x_j=r_j^2. Subtracting the equations Psi=const for r_i<r_j gives (sympy: code/check_T3.py (d2),(d3))
   (3.8)  d=2: mu_imu_j=2(1-lambda)+lambda^2x_ix_j/L_ij, L_ij=(x_j-x_i)/log(x_j/x_i);     d=3: mu_imu_j/3=2(1-lambda)+lambda^2Lambda_ij, Lambda_ij=r_i^2r_j^2/(r_i^2+r_ir_j+r_j^2).
(i) i=2,j=3: mu_2mu_3<d^2, L_23<=x_3, Lambda_23>=r_2^2/3 and r_2>z_{m_2-1} give the bound for lambda; in particular lambda<0.4435 (d=2), lambda<0.5618 (d=3). i=1,j=2: mu_1mu_2>2(1-lambda), resp. 6(1-lambda), and mu_2<d give mu_1>1-lambda, resp. 2(1-lambda), which is the bound for C with r_1^d<z_{m_1}^d in place of z_{m_1}^d.
(ii) d=2: psi' has two zeros p_1 in (x_1,x_2), p_2 in (x_2,x_3); its numerator lambda^2x^3+(2lambda^2C-2-2lambda)x^2+...+2(1-lambda)C^2 has at most two positive zeros and positive constant term, so the third root is negative and p_1+p_2>(2+2lambda)/lambda^2-2C. So x_3+C>(1+lambda)/lambda^2, and with C<x_3(1+lambda)/(1-lambda):
lambda^2>(1-lambda^2)/(2x_3)>=0.4016/x_3. d=3: with y_j=mu_j/3, (3.8) gives 3y_2(y_3-y_1)=lambda^2(Lambda_23-Lambda_12), and y_3-y_1=y_3(1-y_1)(1-r_1^3/r_3^3), 3y_2y_3>2(1-lambda), Lambda_23<=r_2r_3/3<r_3^2/3. If lambda<=1/r_3, then lambda^2Lambda_12<=1/3, so y_1^2<y_1y_2<=(2+1/3)/3 and 1-y_1>0.118.
So lambda^2r_3^2/3>2(1-lambda)0.118(1-(r_1/r_3)^3), and r_1/r_3<z_{m_1}/z_{m_1+1}<=z_14/z_15 (m_1<=14, r_3>z_{m_3-1}>=z_{m_1+1}; z_m/z_{m+1} increases with m, checked for m<=15).
(iii) Let m_1=1 and suppose C<=0.3. Then b_1>0 on (0,r_1], d_1(r_1)=1-u_1, u_1=r_1b_2(r_1)/b_1(r_1)>0.
 d=2: mu_1<1+lambda gives C>x_1(1-lambda)/(1+lambda), so x_1<0.3*2.595=0.779, and u_1<x_1/3.84 [u_n=s^2/(2n+d-u_{n+1})]. (3.8) for i=1,j=3 with mu_1=1+lambda-lambda u_1, mu_3>=2(1-C/x_3) gives 4<=2u_1+2(1+lambda)C/(lambda x_3)+lambda x_1log(x_3/x_1)/(1-x_1/x_3). By (ii) and r_3>z_2 the second term is <=0.6*1.4435/(0.63*7.01)<0.20;
 the third is <=0.4435*0.779*log(2606/0.779)/0.984<2.86 (x_1log(x_3/x_1) increases in x_1<x_3/e, x_3<z_16^2<2606); 2u_1<0.41. The sum is <3.5: contradiction.
 d=3: mu_1<2+lambda gives C>r_1^3(1-lambda)/(2+lambda), so r_1^3<0.3*5.85, r_1^2<1.46, u_1<r_1^2/4.7<0.32. (3.8) with mu_1=2+lambda-lambda u_1, mu_3/3>=1-C/r_3^3, Lambda_13<=r_1^2 gives 3<=u_1+(2+lambda)C/(lambda r_3^3)+lambda r_1^2<0.32+0.05+0.83 (lambda>=0.33/r_3 by (ii), r_3>z_2>7.7): contradiction. QED

**The certificate (code/cert_triples.py; python-flint/Arb ball arithmetic, 90 bits).** (1) The numbers z_1,...,z_16 are verified to be all zeros of b_1 in (0,z_16], with error <=1e-9. (2) For every index triple the parameter set of Lemma 3.3 is covered by boxes in the (lambda,C)-plane. On a box the enclosures of sigma_{m_j} come from a sign change of
b_1(s^d+C)(lambda d_1-w) at the centre and a mean value argument: sigma_lambda, sigma_C are given by implicit differentiation, where lambda d_1 can be replaced by w, so they are algebraic in (sigma,lambda,C). Psi_{m_i}-Psi_{m_j} is enclosed by its value at the centre and the gradient on the box. (3) A box on which one of the three differences is non-zero contains no
matched triple. All other boxes are bisected until their size is about 1e-6; then the conditions are verified for all (lambda,C) in the box: F, Y_0, X, Y_1 are algebraic in (s,lambda,C); d_n=n-u_n with u_n=s^2/(2n+d-u_{n+1}) computed downwards from the enclosure 0<u_N<=2s^2/(2N+d) (valid if 4s^2<=(2N+d)(2N+d+2), by downward induction from n=infinity);
non-resonance and G_n != 0 for r_1,r_2,r_3 and U_n(r_2) != U_n(r_3) order by order for n<=N_0 (N_0=572 for d=2, 581 for d=3), and for all n>=N_0 at once by treating nu=1/n in [0,1/N_0] as an interval variable; (N4), (N5) directly. No box remained undecided.
Result: every one of the 560 index triples (for each d) was decided; the boxes that survive form one small cluster per index triple (lists with enclosures: final run: data/cert_final/cert16_d*_*.txt). Over all 560 triples the smallest relative gap |U_n(r_2)-U_n(r_3)|/(|U_n(r_2)|+|U_n(r_3)|), n != 2, is 3.2e-4 for d=2 (triple 6,12,13, n=5); the smallest relative gap of D_2 is 0.18 for d=2; the smallest g/r_1 is 2.7 for d=2. For d=3 see the summary printed by code/cert_summary.py.

**Lemma 3.4 (regular versus non-resonant).** For lambda=1 every non-resonant radius is regular. There is a countable set of lambda != 1 outside of which every non-resonant radius is regular.
*Proof.* lambda=1: G_n=s^{n+p+1}F/mu_n != 0. Let lambda != 1, s non-resonant and suppose (I_s) fails. By the decomposition in the proof of Lemma D (T2) there is a family (kappa_n), not all 0, with G_n(s)kappa_n=0 for all n and rows alpha_nK_n^-kappa_{n-1}+alpha_n'K_n^+kappa_{n+1}=0 (n>=max(1,n_m)), alpha_n != 0. s^{-(n+p)}G_n(s) has a non-zero limit ((3.3); b_1(s) != 0), so
only finitely many kappa_n are non-zero. Let N be the largest index with kappa_N != 0; the row N+1 gives G_N(s)=0=K_{N+1}^-(s). N != 1, since G_1(s) is a non-zero multiple of Y_0. As F != 0, G_N(s)=0 means eta d_0d_N=s^2, i.e. lambda=1+s^2/(d_0(s)d_N(s)), and then K_{N+1}^-(s)=0 becomes f_N(s):=lambda s^2-(lambda-1)(lambda d_1d_{N+1}+N+1+p)=0 with this
lambda. f_N is meromorphic on (0,inf). As s->0, d_0 ~ -s^2/d, d_n -> n, so f_N -> d(2N^2-d)/N^2 != 0 for N>=2, and f_0 -> -infinity. So f_N has countably many zeros, and the exceptional pairs (lambda,s) are countable. QED (code/check_T3.py (f).)

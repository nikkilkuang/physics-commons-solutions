> **Working note, superseded by `solution/solution.md`.** Statements and numbering of the final document differ.

# M2 — Why the Wu–Yang mechanism does not supply a third nested domain: static count, linearized triple map, cokernel

(Fresh-context review: reviews/M2_review.md, verdict PASS WITH FIXES; the fixes F1–F11 of that report are incorporated below. The reviewed text is kept in reviews/M2_reviewed_version.md.)

Notation (as in Wu–Yang, arXiv:2612.38270v2, "[WY]"): lengths are multiplied by k sqrt(q), eps = q^{-1/2}, p = d-2, d in {2,3}, lambda > 0.
Inside (Delta+1)v=0, outside (Delta+eps^2)u=0, u=v, d_nu u = lambda d_nu v. b_n = J_n (d=2) or j_n (d=3), d_n(s) = s b_n'(s)/b_n(s),
mu_n = n+p+lambda d_n. Recurrences used: b_0' = -b_1,  b_1' = b_0 - ((d-1)/s) b_1.
The static exterior fields with parameters (A,C) are
  E_0(rho) = log rho - A (d=2),  1 + A/rho (d=3);     E_1 = X(rho) cos(theta),  X(rho) = rho + C rho^{1-d}.

**Definition.** s>0 is *compatible* with (A,C) if both fields, restricted to rho >= s, extend into B_s as solutions of the static
transmission problem: there are real c_0,c_1 with
  E_0(s)=c_0 b_0(s), E_0'(s)=lambda c_0 b_0'(s);   X(s)=c_1 b_1(s), X'(s)=lambda c_1 b_1'(s).
(For non-resonant s this is A(s)=A, C(s)=C in the notation of [WY, Lemma 2.1]. The degenerate static fields without the normalized growing part are treated in 1.6. A Wu–Yang pair is built on two radii r<R compatible with
the same (A,C), with C=-M, M>R^d. A nested triple built in the same way needs three compatible radii.)
At a radius with mu_n(s)=0 for some n>=2 the fields E_0,E_1 exist but are not unique (an order-n multipole can be added). Sharing the fields still forces the same (A,C), but for such radii the limit eps->0 of the actual
scattering field can contain, or be dominated by, that multipole; Theorem 1 does not describe those limits.

---------------------------------------------------------------------------------------------------------------------------
## 1. Theorem 1 (number of compatible radii)
Let d in {2,3}, lambda>0, (A,C) in R^2 and let S(A,C) be the set of compatible radii.
(a) S(A,C) has at most 3 elements.
(b) If it has 3 elements, then lambda<1 and C>0 (and A<0 when d=3).
(c) Hence in the Wu–Yang regime (C=-M<0) the two radii r,R are the only compatible ones, for every lambda>0; and for lambda>=1
    three compatible radii never exist, whatever the sign of C.

### 1.1 Lemma 1 (algebraic equation)
Let s be compatible, F=E_0(s), Y_0=sE_0'(s), X=X(s), Y_1=sX'(s). Then
  (1)   Y_0 ( Y_1 + lambda(d-1) X ) = - lambda^2 s^2 F X.
Proof. F=c_0b_0, Y_0=-lambda c_0 s b_1, X=c_1b_1, Y_1=lambda c_1 s b_1' = lambda c_1 (s b_0-(d-1)b_1). So Y_1+lambda(d-1)X = lambda c_1 s b_0 and
the left side is -lambda^2 s^2 c_0c_1 b_0b_1 = -lambda^2 s^2 F X. QED
Insert the explicit fields.

*d=2* (F=log s-A, Y_0=1, X=s+C/s, Y_1=s-C/s; x=s^2). (1) times s reads (1+lambda)x-(1-lambda)C = -lambda^2 x (x+C)(½log x-A). If x=-C the left side
is 2x>0, contradiction; so x != -C and, by partial fractions,
  (2)   psi(x)=A,   psi(x) := ½ log x + lambda^{-2}[ 2/(x+C) + (lambda-1)/x ].

*d=3* (F=1+A/s, Y_0=-A/s, X=s+C/s^2, Y_1=s-2C/s^2). (1) times s^3 reads
  (3)   P(s) := lambda^2 s^6 + lambda^2 A s^5 + [lambda^2 C-(1+2lambda)A] s^3 + lambda^2 A C s^2 + 2(1-lambda) A C = 0.
If A=0 this gives s^3=-C (at most one radius). If A != 0, then s^3 != -C (otherwise P(s) = -3As^3 != 0) and (3) is equivalent to
  (4)   H(s) = -1/A,   H(s) := 1/s - lambda^{-2}[ 3/(s^3+C) + 2(lambda-1)/s^3 ].
(Identities (2),(3),(4) checked with sympy: code/check_T1.py.)

### 1.2 Lemma 2 (d_1 is strictly decreasing)
On every interval of (0,inf) where b_1 != 0:  d_1'(s) = - 2 s^{1-d} b_1(s)^{-2} int_0^s t^{d-1} b_1(t)^2 dt < 0.
Proof. Put R(s)=s^p[ (s^2-d+1)b_1^2+p s b_1b_1'+s^2b_1'^2 ], a smooth function on (0,inf), equal to s^{p}b_1^2 [ s^2-(d-1)+p d_1+d_1^2 ] where b_1 != 0. The radial equation gives s d_1' = (d-1)-s^2-p d_1-d_1^2 =: -W, so R=s^p b_1^2 W and
  R' = p s^{p-1}b_1^2 W + 2 s^{p-1} b_1^2 d_1 W + s^p b_1^2 (2s + (p+2d_1) d_1') = s^{p-1}b_1^2 W (p+2d_1) + 2 s^{p+1}b_1^2 - s^{p-1}b_1^2 (p+2d_1) W = 2 s^{d-1} b_1^2.
By continuity R'=2s^{d-1}b_1^2 also at the zeros of b_1. Since b_1(s) ~ const*s and d_1 -> 1 as s->0, R(0+)=0. So R = 2 int_0^s t^{d-1}b_1^2 and d_1' = -W/s = -R/(s^{d-1}b_1^2). QED

### 1.3 Lemma 3 (two sign facts). Let s be compatible with (A,C).
(i) If s^d+C<0 then s>sigma_d, where sigma_2=1, sigma_3=sqrt 3.
(ii) If C>=0 then b_1(s) != 0 and mu(s):=d-1+lambda d_1(s) = d s^d/(s^d+C) lies in (0,d]. On an interval (0,s_0] on which b_1>0 there is at most
     one radius compatible with a given C>=0.
Proof. (i) X=s^{1-d}(s^d+C)<0 so c_1 != 0 and b_1(s) != 0. Y_1 = s-(d-1)C s^{1-d}>0 because C<0. Hence b_1'(s)/b_1(s)=X'(s)/(lambda X(s))<0.
On (0,sigma_d] both b_1 and b_1' are positive: J_1'(s) = 1/2 - 3s^2/16 + 5s^4/384 - ... >= 1/2-3/16 > 0 for s<=1 and
j_1'(s) = 1/3 - s^2/10 + s^4/168 - ... >= 1/3-3/10>0 for s^2<=3 (alternating series with decreasing terms). So s>sigma_d.
(ii) X>0, so b_1(s) != 0 and lambda d_1(s)=Y_1/X=(s^d-(d-1)C)/(s^d+C), which gives the formula for mu and
C=s^d(d/mu(s)-1). If s<s' in (0,s_0] were both compatible with C, then 0<mu(s')<mu(s)<=d by Lemma 2, so d/mu(s')-1 > d/mu(s)-1 >= 0 and
s'^d(d/mu(s')-1) > s^d(d/mu(s)-1), i.e. C>C. QED

### 1.4 Proof of Theorem 1, d=2
Radii are s with x=s^2 != -C and psi(x)=A.
**C<0, M=-C.** Set phi(x)=½log x+(lambda-1)/(lambda^2 x); psi=phi-2lambda^{-2}/(M-x). Note (lambda-1)/lambda^2<=1/4.
*Inner radii (x<M).* By Lemma 3(i), x>1. psi''(x) = -1/(2x^2) + 2(lambda-1)/(lambda^2x^3) - 4lambda^{-2}/(M-x)^3. For lambda<=1 it is <0; for lambda>1 and x>1,
2(lambda-1)/(lambda^2x^3) <= 1/(2x^3) < 1/(2x^2), so again psi''<0. psi is strictly concave on (1,M): at most two inner radii.
*Outer radii (x>M).* x^2psi'(x) = x/2 - lambda^{-2}[2x^2/(x-M)^2+lambda-1] is strictly increasing, so psi' has at most one zero: at most two outer radii.
*Not both kinds.* phi'(x) = 1/(2x)-(lambda-1)/(lambda^2x^2) > 0 for x>=1. If x<M<y both solve psi=A, then x>1 and A=psi(x)<phi(x)<phi(y)<psi(y)=A, absurd.
So at most two radii.
**C=0.** psi=½log x+(lambda+1)/(lambda^2x), one critical point: at most two radii.
**C>0, lambda>=1.** 2lambda^2x^2(x+C)^2psi'(x) = (x+C)^2[lambda^2x-2(lambda-1)]-4x^2. For x>x_c:=2(lambda+1)/lambda^2 the bracket exceeds 4, so the expression is
>= x^2[lambda^2x-2(lambda+1)]>0. So at most one radius has s^2>=x_c. The others have s^2<x_c<=4; since J_1(s) >= (s/2)(1-s^2/8)>0 on (0,2],
Lemma 3(ii) allows at most one of them. Total at most two.
**C>0, lambda<1.** 2lambda^2x^2(x+C)^2psi'(x) = lambda^2x^3+[2lambda^2C-2-2lambda]x^2+[lambda^2C^2+4(1-lambda)C]x+2(1-lambda)C^2 has at most two sign changes in its
coefficients, hence at most two positive zeros (Descartes): at most three radii. QED (d=2)

### 1.5 Proof of Theorem 1, d=3
A=0 gives at most one radius. Let A != 0.
**C<0, M=-C, lambda<=1.** Coefficients of P in decreasing degree (6,5,3,2,0): lambda^2, lambda^2A, -(lambda^2M+(1+2lambda)A), -lambda^2AM, -2(1-lambda)AM.
A>0: signs + + - - (- or 0): one change. A<0: + - ? + (+ or 0): two changes for either sign of "?". So at most two radii.
**C<0, lambda>1.** *Inner (s^3<M):* s>sqrt3 by Lemma 3(i). Here -3/(s^3+C)=3/(M-s^3) is convex (increasing convex function of the convex s^3), and
(1/s-2(lambda-1)/(lambda^2s^3))'' = (2/s^5)(s^2-12(lambda-1)/lambda^2) >= (2/s^5)(s^2-3) > 0. So H is strictly convex: at most two inner radii.
*Outer (s^3>M):* s^4H'(s) = -s^2+lambda^{-2}[9s^6/(s^3-M)^2+6(lambda-1)] is strictly decreasing: at most two outer radii.
*Not both kinds.* Let chi(s)=1/s-2(lambda-1)/(lambda^2s^3); chi'<0 for s^2>3/2 because 6(lambda-1)/lambda^2<=3/2. If r is inner and s>r outer, then r>sqrt3 and
-1/A=H(r)>chi(r)>chi(s)>H(s)=-1/A, absurd. So at most two radii.
**C=0.** P/s^3=lambda^2s^3+lambda^2As^2-(1+2lambda)A has one (A>0) or two (A<0) sign changes: at most two radii.
**C>0, lambda>=1.** s^4H'(s) = -s^2+lambda^{-2}[9s^6/(s^3+C)^2+6(lambda-1)] < -s^2+s_c^2 with s_c^2:=(6lambda+3)/lambda^2<=9. So at most one radius has s>=s_c, and
the others have s<3, where j_1(s)=(sin s-s cos s)/s^2>0; Lemma 3(ii) allows at most one of them. Total at most two.
**C>0, lambda<1.** A>0: signs + + ? + +: at most two. A<0: + - + - -: at most three. QED

### 1.6 Degenerate static fields
For completeness allow also E_0 = 1 (d=2) or E_0 = 1/rho (d=3), written "A=inf", and E_1 = rho^{1-d}cos(theta), written "C=inf" (these occur at radii with mu_0(s)=0 or mu_1(s)=0). Identity (1) holds for them with the same proof,
and there are again **at most two** compatible radii, for every lambda>0. So three radii occur only for lambda<1, 0<C<inf and finite A.
*A=inf, C finite.* d=2: (1) is lambda^2 s(s^2+C)=0: at most one radius. d=3: (1) is lambda^2s^5-(1+2lambda)s^3+lambda^2Cs^2+2(1-lambda)C=0; s^3=-C is impossible (the left side is then -3s^3), and the equation is equivalent to H(s)=0.
 For lambda<=1 the coefficients have at most two sign changes. For lambda>=1, C>=0 and for lambda>1, C<0 the arguments of 1.5 use only that H takes the same prescribed value at the radii, so they apply with -1/A replaced by 0.
*C=inf, A finite.* d=2: (1) is ½log x+(lambda-1)/(lambda^2x)=A, whose left side has at most one critical point. d=3: (1) is lambda^2s^3+lambda^2As^2-2(lambda-1)A=0, at most two sign changes.
*A=C=inf.* d=2: (1) is lambda^2 s=0, no radius; d=3: lambda^2s^2=2(lambda-1), at most one. (sympy: code/check_T1_degenerate.py.) QED

Numerical test on 20,000 random (lambda,C), C != 0: turning-point counts and inner/outer separation (code/check_T1_shape.py, all pass); it does not test Lemmas 2, 3 or section 1.6. The referee tested about 204,000 further pairs with true Bessel radii.
Three compatible radii do occur for lambda<1, C>0 (interval-arithmetic proof of existence for the two examples: reviews/scratch_M2b/v10_certify_triple.py; list of all of them with r_3<22.7: data/btriples_d2.txt, data/btriples_d3.txt), e.g.
d=2: (1.6594698, 4.7100691, 8.0801), lambda=0.23033462, C=2.49295;  d=3: (2.4808696, 5.4868415, 8.8702075), lambda=0.30584616, C=9.66171.

---------------------------------------------------------------------------------------------------------------------------
## 2. Condition count for N domains
Fix the common exterior field; it is complex, i.e. two real functions. For a domain D_j near a sphere of radius r_j the unknown is one real function h_j
of the direction. Compatibility of D_j with the exterior field = equality of the Neumann traces of the interior solutions with the prescribed ones, for
the real and for the imaginary part = two real function equations. Unknowns: N shapes + 2 (real functions in the decaying part of the exterior field). Equations: 2N.
Deficit = 2N-(N+2) = N-2. N=2 is balanced ([WY] is a contraction for exactly this balanced system). **N=3 is short of one real function.**
A finite symmetry group G of the incident wave does not repair this: if D has stabilizer H in G, an orbit costs 1/|H| net equation-functions while the G-invariant
exterior field has 2/|G| functions, so the total deficit is (N-2)/|G|, N = number of domains; it vanishes only for N=2. (For d=3 the full group O(2) of rotations about the incident direction is infinite; a domain that is not invariant
then costs 1/|H| while the invariant field has no free function of all variables, which is worse.)

The next section turns the count into a theorem about the linearized map.

## 3. The linearized triple map
Let r_1<r_2<r_3 be compatible with the same (A,C), non-resonant (b_n(r_j) != 0, mu_n(r_j) != 0 for all n>=0). By Theorem 1, 0<lambda<1 and C>0.
For s=r_j let F, X, Y_0=lambda d_0F, Y_1=lambda d_1X be as above and
  G_n(s)   = s^{n+p-1}[ lambda s^2F-(lambda-1)Y_0d_n ]/mu_n,
  K_n^-(s) = s^{n+p-1}[ lambda s^2X-(lambda-1)(Y_1d_n+(n+p)X) ]/mu_n,    K_n^+(s) = s^{n+p-1}[ lambda s^2X-(lambda-1)(Y_1d_n-nX) ]/mu_n
(these are s^{n+p} times the multipliers G_{0,n},G_{+,n},G_{-,n} of [WY, Lemma 4.1]; c_n^-+ as there). An axisymmetric radial displacement h of B_s changes the coefficients of
the decaying exterior multipoles rho^{-(n+p)} (order n) of (E_0,E_1) to first order by
  L_s h = (q^0,q^1),   q^0_n = G_n(s)h_n (n>=0),    q^1_n = c_n^-K_n^-(s)h_{n-1}+c_n^+K_n^+(s)h_{n+1} (n>=1).      [WY, Lemma 4.1]
(q^1_0 is omitted, as in [WY]. This is harmless: exactly, q^1_0=2q^0_1 for d=2 and q^1_0=q^0_1 for d=3, because K_0^+=-2, G_1=-1 resp. K_0^+=3A, G_1=A at every radius. So the omitted equations follow from the kept ones.)
**Spaces.** Fix t in (0,r_1), a>=0. Y = {(q^0,q^1): sum_n (1+n)^a t^{-n}(|q^0_n|+|q^1_n|) < inf}, X_j = {h: sum_n (1+n)^a (r_j/t)^n |h_n| < inf}
(for the two outer/inner domains these are the weights of [WY]: H_n=(r/R)^n Ht_n, omega=r_1/t).
**Triple map.** Three domains have the same exterior field to first order iff
  LL(h_1,h_2,h_3) := ( L_{r_1}h_1-L_{r_2}h_2 , L_{r_1}h_1-L_{r_3}h_3 ) equals the (given) first-order data;  LL : X_1 x X_2 x X_3 -> Y x Y.
This is the map a fixed-point construction of a triple would have to invert.

**Dimension count (needs no hypothesis on G_n).** The components of order <=N of LL h are 4N+2 numbers and depend only on h_{j,n} with n<=N+1, that is, on 3(N+2) numbers. Hence the closure of the range of LL has codimension >= N-4 for every N,
so it is infinite. (This remains true for non-axisymmetric shapes, order by order in the azimuthal index.) The next proposition describes the missing conditions exactly.

**Proposition 2.** Assume in addition G_n(r_j) != 0 for all n,j. Put U_n(s)=c_n^-K_n^-(s)/G_{n-1}(s), V_n(s)=c_n^+K_n^+(s)/G_{n+1}(s) and let M_n be the 3x3 matrix
with rows (1,U_n(r_j),V_n(r_j)), j=1,2,3.
(i) lim det M_n != 0; so there is n_0 with det M_n != 0 for n>=n_0.
(ii) ker LL is finite-dimensional. It contains the translation, and if U_n(r_1),U_n(r_2),U_n(r_3) are not all equal for n=1 and for every n>=3,
     it consists of the translation only.
(iii) The range of LL is closed and has infinite codimension: for every order m>=n_0+1 there is one non-trivial continuous linear functional Lambda_m on YxY that vanishes on
     the range, and these functionals are linearly independent. Conversely, data satisfying Lambda_m=0 for all m>=n_0+1 and finitely many further linear conditions are in the range.
Consequently, for any finite-dimensional space P of extra parameters (q, k, lambda, the free mean radius tau, translations, ...) and any
linear B:P->YxY, the map (h,pi)->LL h+B pi still has infinite-dimensional cokernel. What is missing is one real number at every angular order, i.e. **one real function**.

*Proof.* (i) For fixed s: d_n(s)=n+O(1/n), mu_n=(1+lambda)n+O(1). Hence
 s^{-n-p}G_n -> (1-lambda)Y_0/((1+lambda)s), which is non-zero: lambda != 1 and Y_0=-lambda s F b_1/b_0 != 0 (F=1/mu_0 != 0; b_1 != 0). Similarly
 U_n -> u = s(Y_1+X)/(2Y_0),   V_n -> v = (Y_1-X)/(2sY_0)    (c_n^-+ -> 1/2).
 d=2: Y_0=1, Y_1=s-C/s, X=s+C/s: u=s^2, v=-C/s^2. d=3: Y_0=-A/s, Y_1=s-2C/s^2, X=s+C/s^2: u=(C/2-s^3)/A, v=3C/(2As^2).
 A,C are common to the three radii and C != 0. So lim det M_n is a non-zero multiple of det(1,s_j^2,s_j^{-2}) (d=2) or det(1,s_j^3,s_j^{-2}) (d=3), s_j=r_j. A function
 a+bs^2+cs^{-2} or a+bs^3+cs^{-2} with (a,b,c) != 0 has at most two positive zeros (multiply by s^2 and use Descartes), so these determinants are non-zero.
(ii),(iii) Since G_n(r_j) != 0 and r_j^{-n}G_n(r_j) has a non-zero limit, h_j -> q^0=(G_n(r_j)h_{j,n})_n is an isomorphism of X_j onto Y^0, and the range of L_{r_j} is the graph
 {(q^0,T_jq^0)}, (T_jq^0)_n=U_n(r_j)q^0_{n-1}+V_n(r_j)q^0_{n+1}, T_j bounded.
 LL(h)=(y,z) iff q:=L_{r_1}h_1 satisfies q in graph T_1, q-y in graph T_2, q-z in graph T_3, that is, for every n>=1
   (5)  M_n (q^1_n, -q^0_{n-1}, -q^0_{n+1})^T = (0, eta_n, zeta_n)^T,
        eta_n = y^1_n-U_n(r_2)y^0_{n-1}-V_n(r_2)y^0_{n+1},   zeta_n = z^1_n-U_n(r_3)z^0_{n-1}-V_n(r_3)z^0_{n+1}.
 Kernel: y=z=0. For n>=n_0 (5) gives q^0_{n-1}=q^0_{n+1}=q^1_n=0, so q^0 has finitely many non-zero entries. If q^0 is not zero, let N be its largest index with q^0_N != 0. Row n=N+1 of (5)
 reads q^1_{N+1}=U_{N+1}(r_j)q^0_N for j=1,2,3, so U_{N+1} takes the same value at the three radii. Under the hypothesis of (ii), N+1=2, N=1, and q^0_0 = 0 by the same argument with N replaced by the
 largest even index. So the kernel is at most one-dimensional; h_j=cos(theta) for all j is in it, since translating the three balls together translates the common static field.
 Range: for n>=n_0 Cramer's rule gives from (5)
   q^0_{n-1} = -[ (V_n(r_3)-V_n(r_1))eta_n-(V_n(r_2)-V_n(r_1))zeta_n ]/det M_n =: B_n(eta_n,zeta_n),
   q^0_{n+1} = -[ (U_n(r_2)-U_n(r_1))zeta_n-(U_n(r_3)-U_n(r_1))eta_n ]/det M_n =: A_n(eta_n,zeta_n).
 So q^0_m is determined twice, and Lambda_m(y,z) := B_{m+1}(eta_{m+1},zeta_{m+1})-A_{m-1}(eta_{m-1},zeta_{m-1}) must vanish for every m>=n_0+1. V_{m+1}(r_j) are not all equal (det M_{m+1} != 0), so
 Lambda_m depends non-trivially on (y^1_{m+1},z^1_{m+1}) and on no (y^1_l,z^1_l) with l>m+1; hence the Lambda_m are linearly independent. They are continuous.
 Conversely, if Lambda_m=0 for all m>=n_0+1, define q^0_m (m>=n_0-1) by these formulas; |q^0_{n+-1}|<=C(|eta_n|+|zeta_n|) because M_n converges to an invertible matrix, so the tail lies in Y^0. The
 remaining finitely many equations (5), n<n_0, for the finitely many remaining unknowns are solvable iff finitely many linear functionals of (y,z) vanish. So the range is closed. QED

The hypotheses of (ii) hold for all 35+35 matched triples with r_3<22.7 (data/btriples_d*.txt; floating point: orders n<70, reviews/scratch_M2b/v5_triples_all.py).

**Remarks.** (1) The same computation for two domains gives one equation for (q^0_{n-1},q^0_{n+1}) at every order: a two-term recurrence. For lambda != 1 and a weight t different from the critical value t_*=lim |(U_n(r_1)-U_n(r_2))/(V_n(r_1)-V_n(r_2))|^{1/2}
 (d=2: t_*=r_1r_2/sqrt|C|) kernel and cokernel are finite-dimensional; at t=t_* the range is not closed. For lambda=1 see [WY, Lemma 4.4]. This is the balanced case of [WY].
(2) If G_n(r_j)=0 for finitely many n, only finitely many conditions change; the codimension stays infinite.
(3) Non-axisymmetric shapes: the spherical-harmonic index m decouples, and for n>|m| the matrix of order n is M_n up to non-zero factors of its last two columns, so nothing is gained.

## 4. Sources of extra freedom that were considered
| source | what it adds | verdict |
|---|---|---|
| q, k, lambda, tau, translations | finitely many numbers | cannot remove infinitely many Lambda_m |
| second (static) resonance mu_n(r_j)=0, n>=2 | one amplitude per resonance | same by the dimension count of section 3 (finitely many extra unknowns); the exact description (Prop. 2) is not worked out for it |
| shape of D_1 | already used: h_1 is a full function | – |
| temporary corner (github.com/jma02/schiffers-problem) | finitely many independent field variations, and a common reflector | same; no reflector in our class |
| stream-function multiplier (2612.41111) | a function, but it changes the contrast inside | not allowed: homogeneous medium |
| finite symmetry group, orbits | deficit (N-2)/|G| | zero only for N=2 |

## 5. What this does and does not prove
Theorem 1 is a proof that a Wu–Yang pair (C=-M<0) has no third matched radius, for all lambda>0, and that for lambda>=1 no three concentric balls share the static fields.
Proposition 2 is a proof that the linearized triple map at any remaining non-resonant configuration (lambda<1, C>0) has infinite-dimensional cokernel. So the scheme of [WY], which inverts this linearization at concentric balls,
cannot be carried out there for three domains, even with finitely many extra parameters. This is a statement about that scheme only: it does not treat other (non-spherical) reference configurations, moderate contrast q, or
resonant radii of order n>=2, and by itself it does not exclude that a triple exists by coincidence. The non-existence near balls for small eps is the subject of solution/T3_no_triple_near_balls.md.

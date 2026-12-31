# Working notes: the "double eye" (k = 12)   [saved so that nothing is lost at context changes]

## Class
weights (1,2), quasi-homogeneous principal part of degree 3:  x' = P4, y' = Q5, invariant parabolas y=c_i x^2 (i=1,2,3),
residues l_i>0 (first integral prod |y-c_i x^2|^{l_i}). Lower terms: 15 monomials - 3 (x->x+a, y->y+bx+c) = 12 = k.
v_0 has 6 hyperbolic sectors (index -2), multiplicity 10.

## T (rigid stratum, codim 11)
two singular points p1,p2 of index -2 (=> zero 1-jet), joined by three connections, consecutive separatrices, no other separatrices in the 2 bounded faces.
Normal form: p1=(0,0), p2=(1,0), Z=X(X-1), c=Y/Z.  P=Z^2 G(c), Q=Z^2 (X H(c)+S(c)),
 Y' - c(2X-1)X' = Z^2 [ (X-1/2) F3(c) + e(c) ], F3 = -2 alpha prod(c-c_i), e = free quadratic polynomial (3 parameters).
e=0  <=> three parabolas Y=c_i Z invariant (standard).  e!=0 => some e(c_i)!=0 => Y=c_i Z is without contact => excluded (code/check_T_combos.py, 108 cases).
Transversality of the three connections: Melnikov derivative = diag(nonzero) * (e(c_1),e(c_2),e(c_3)) => invertible.
So T is one smooth curve germ alpha(r), r>0, for every transversal family.

## Strands and vertices (strands 1,2,3 bottom to top between p1 (left) and p2 (right); 1,3 flow ->, 2 flows <-)
eye12, eye23. a=ln l_1, b=ln l_2, c=ln l_3; exponent of turning i->j is ln(l_i/l_j).
p1 split into Darboux triangle: (a) triangle opposite to eye23 through gate 23: 23:2->3 (b-c), 13:3->1 (c-a), 12:1->2 (a-b)
                                (b) triangle opposite to eye12 through gate 12: 12:2->1 (b-a), 13:1->3 (a-c), 23:3->2 (c-b)
p2: (a') triangle opposite to eye23 : 23:3->2 (c-b), 12:2->1 (b-a), 13:1->3 (a-c);  (b') opp. to eye12: 12:1->2 (a-b), 23:2->3 (b-c), 13:3->1 (c-a)
Outer polycycle of eye U triangle through gate I passes I twice.
Gating condition (no forced limit cycle between separatrix of gate and polycycle, W=vertices on the level):
  sign A(W) = sign( - sum_{v notin W, v != I} (1-theta_v) a_v ), theta_v in [0,1].
IKS pair with shared strand-2 edge in [(a),(b')]: needs 13@p1,13@p2 in both W's -> all 4 choices violate the sign conditions (re-checked by hand 14:50).

## CORRECTED GATING (15:0x UTC) -> chi works
Levels: on strand i write eta = l_i * (-ln distance). Darboux: every passage is the identity in eta (up to O(1)), a vertex v that is missed by offset level eta_v
acts as eta -> eta_v + (eta-eta_v) e^{-a_v} (eta>eta_v), identity for eta<eta_v (then the orbit is on the other side/unaffected).
Vertices ON the level (in W): identity. Total product over cell with gate twice = 1, so slope at infinity = e^{A(W)}.
Taking all offsets on the same level eta_0 (differences K large but fixed) gives R(eta)-eta_0 = e^{A(W)}(eta-eta_0): no intermediate cycle.
Earlier "gating obstruction" assumed the other skipped vertices are opened much wider than the gate; that is not necessary.

## The hidden pair (option X = p1 in case (a), p2 in case (b'))
Saddles: p1: 13@p1=:S1, 12@p1=:M, 23@p1=:I (gate of eye23), antisaddle N1.  p2: 13@p2=:S2, 23@p2=:M', 12@p2=:I' (gate of eye12), antisaddle N2.
Connections in Sigma (5): E: S2->S1 (via strand 2, passing I' and I) [the shared edge, broken by epsilon];
  S1->M (line 1), M->S2 (passing I, strand 3)          : gamma_23 = {S2,S1,M},  ln lambda = 2c-a-b
  S1->M' (strand 1, passing I'), M'->S2 (line 3)        : gamma_12 = {S2,S1,M'}, ln lambda = b+c-2a
Conditions: (2c-a-b)(b+c-2a)<0 and winding of separatrices of I (in gamma_23) and I' (in gamma_12):
  region R+: b<a, b<c, 2c>a+b, 2a>b+c  (gamma_23 attracting, gamma_12 repelling); region R-: reversed inequalities.
chi = -(b+c-2a)/(2c-a-b) = -ln(l2 l3/l1^2)/ln(l3^2/(l1 l2))  = lim_{r->0} lim_{T' -> T} lim_{Sigma -> T'} (IKS ratio).
T' = {both p1,p2 split into Darboux triangles: 6 saddles, all 9 edges connections} (codim 9), contained in closure of Sigma.
Invariance scheme: h(T)=T~, h(T')=T'~, h(Sigma)=Sigma~, IKS ratio invariant on Sigma, limits.
Rigidity of T: contact function of Y=c_i Z is Z^2 (e(c_i)+O(r)) also for the full field => e=O(r) => IFT => unique curve.

## Proof plan (15:1x UTC)
(1) class E, transversality, normal form v = v_prin + sum alpha_j m_j + h.o.t.; chart x=rX, y=r^2Y.
(2) T: existence, uniqueness (contact function of Y=c_i Z), smooth curve.  Localisation: v_0 has only hyperbolic sectors => connections stay in a compact part of the chart.
(3) T' near T: p1 of type (a) [triangle opposite eye23], p2 of type (b') [opposite eye12] (=X) or mirrored (=X*): rigidity (all T' points near T have p1,p2 close to Darboux triangles), transversality of 9 edges.
    T'_X graph: I->S1, S1->M, M->I, I'->M', M'->S2, S2->I', S1->I', I->S2, I'->I (trivial automorphism group).
(4) exponents at T' -> residue ratios as T' -> T.
(5) Sigma near T': free offsets x1,x2 (E passes I', I), y1 (E2 passes I), z1 (E3 passes I'); choose log-levels eta_1=eta_2=eta, eta_1'=eta_2'=kappa*eta (kappa<1): R(eta)-eta >= delta*eta >0, robust against O(1) errors => all separatrices of I, I' wind.
(6) IKS ratio on Sigma invariant under weak equivalence: in Sigma_E={E1..E4 unbroken}: B = extra connection to S1 (unique saddle with 2 outgoing persistent connections), B' = extra connection from S2. 
(7) X gives phi=A1/|A2|, X* gives |A2|/A1 (mirror) => modulus m = |ln(A1/|A2|)|, no orientation assumption needed.
A1 = ln(l3^2/(l1 l2)), A2 = ln(l2 l3/l1^2), region R+ : A1>0>A2, l2<l1, l2<l3 (R-: all reversed).

## Details derived 15:0x-15:4x UTC (to be turned into solution.md)
Orientation: between p1 and p2 z=x(x-d)<0, so strand c_1 is the TOP one, c_3 the bottom one. residues: G(c)=sum l_i prod_{j!=i}(c-c_j), H-2cG=-2L prod(c-c_j), L=sum l_i.
Localisation lemma: weighted blow-up of v_0: 6 saddles on the circle, radial rate a(theta_i) and angular rate g'(theta_i) of opposite sign; orbits through points with N>=R0*rho exit U_0 in one time direction.
Counting: total multiplicity <=10 (Malgrange preparation), total index -2. index -2 point => zero 1-jet => mult >=4. In T: two index -2 points + 2 simple antisaddles, 2-jets nondegenerate.
T rigidity by hand: P=z^2 a(x)+z y b(x)+y^2 A, Q same with small coefficients S; contact on y=c_i z: z^2 (E_i+O(rho^2)), E_i=S(c_i)+d c_i G(c_i).
 E_i>0 (flow crosses upward): i=1: p1: R1,L2,L3 above, R2,R3,L1 below; p2: L1,L2,L3 below, R1,R2,R3 above. i=2: p1 same; p2: L1,L2,R3 above; L3,R1,R2 below. out p1: R1,R3,L2; in p1: R2,L1,L3; in p2: L1,L3,R2; out p2: L2,R1,R3.
 above->above only. All consecutive triples excluded. Symmetries: (x->d-x, t->-t): E->-E, p1<->p2; y->-y: E_i -> -E_{4-i}.
 => |E_i|<=K rho^2, then IFT with Melnikov  gap_j = -(e_j/G_j)|Z(1/2)|^{-k_j} int_0^1 |Z|^{k_j-1} dX, k_j=L/l_j>1.
 Winding connections excluded: Jordan curve argument (orbit p1->p2 must cross the segment against the flow).
T' rigidity: faces f1 (near p1), f12, f23, f2 contain N1,N12,N23,N2; winding numbers => f1, f2 local => triangle of 3 saddles near p1.
 Quadratic lemma: polycycle with 3 saddles in a quadratic field is a straight triangle: region D convex (lines have <=2 contacts), chord not invariant => region K_k between chord and edge is invariant => contains N, but N in open triangle by Euler-Jacobi (weights 1/J). Contradiction.
 Degenerate limits: two saddles + N merge -> 2-cycle without equilibrium inside, contradiction.
 barycentric form: u_k' = sum_{i<j} a^k_ij u_i u_j, contact on u_k=0: w_k u_i u_j.
Labeling in Sigma near T'_X: closed coherent curves enclose sets of faces of equal orientation => gamma ~ f1+f23 (I inside), gamma' ~ f12+f2 (I' inside).
Levels: I' skipped by E at level eta, I skipped first time (E) at level eta, second pass (E2) at level kappa*eta, kappa<1; E3 passes I' at level kappa*eta.
 eta_g - eta_a = (1-kappa) eta (l3/l2 - 1) + (e^{A1}-1)(eta_a-eta) > 0. Only ONE unstable separatrix of I (the one towards S1) winds onto gamma; the other one (towards S2) returns at level kappa*eta < eta, i.e. is trapped in a positively invariant disc around N23 (robust topological property RT).
Sets: D = {diamond s1->m->s2, s1->m'->s2} (codim 4), Sigma = D + (s2->s1), B = D + (i->s1), B' = D + (s2->i').  All are patterns of the connection graph.
Counting function n(alpha)= layer index w.r.t. B; |n(alpha)-n~(h(alpha))|<=C; ln(-ln eps)=n ln lambda(gamma)+O(1)= n' |ln lambda(gamma')|+O(1).

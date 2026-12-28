"""Exact checks of the algebra behind Lemmas 8.1 and 8.2 (difference structure) of solution.md, in polynomial jet variables:
(1) 2D identity  tf nabla_(a nabla^e N_{b)e} = 1/2 Delta N_ab - K N_ab  for tracefree symmetric N (normal coordinates, K = Gauss curvature);
(2) conformal divergence  nabla_b T^b_a = S^-2 hat-nabla_b(S^2 T^b_a), mu=S^2 mu_hat, T tracefree mu-symmetric;
(3) matrix identity  M1^-1 dM1 - M2^-1 dM2 = dN - d(M1^-1)(M1-M2) + (M1^-1-M2^-1) dM2 , N=1-M1^-1 M2 ;
(4) (R1),(R2),(R3) <=> (8.3),(8.4),(8.5) (scalar identities with H=2 dS/S);
(5) 2D conformally invariant form of the trace law of a change of cut: Delta f - h.grad f = (1/B)(p0 f')' for the data (0.1)."""
import sympy as sp
x,y=sp.symbols('x y'); ok=[]; R=range(2); X=(x,y); Q=sp.Rational; P0={x:0,y:0}
# (1) metric in normal coordinates to second order (Gauss curvature K at the origin); everything polynomial/rational, evaluated at the origin
K=Q(7,5); g=sp.Matrix([[1-K*y**2/3,K*x*y/3],[K*x*y/3,1-K*x**2/3]]); det=g.det(); gi=sp.Matrix([[g[1,1],-g[0,1]],[-g[0,1],g[0,0]]])/det
co=sp.symbols('n0:12'); mon=[1,x,y,x**2,x*y,y**2]; u=sum(c*m for c,m in zip(co[:6],mon)); v=sum(c*m for c,m in zip(co[6:],mon))
w=-(g[1,1]*u-2*g[0,1]*v)/g[0,0]                                       # tracefree w.r.t. g : g^{11}u+2g^{12}v+g^{22}w=0
w=sum(sp.diff(sp.diff(w,x,i),y,k).subs(P0)*x**i*y**k/sp.factorial(i)/sp.factorial(k) for i in range(3) for k in range(3-i))   # 2-jet
N=sp.Matrix([[u,v],[v,w]]); dg=[g.diff(c) for c in X]
G1=[[[(dg[c][e,b]+dg[b][e,c]-dg[e][b,c])/2 for c in R] for b in R] for e in R]  # lower Christoffel; at order needed gi=1+O(2), Gamma=O(1) => Gamma^a=lower to first order
D1=[[[sp.diff(N[a,b],X[c])-sum(G1[e][c][a]*N[e,b]+G1[e][c][b]*N[a,e] for e in R) for b in R] for a in R] for c in R]
at=lambda e: sp.expand(e.subs(P0)); d2=lambda c,e,a,b: at(sp.diff(D1[e][a][b],X[c]))              # nabla_c nabla_e N_ab at the origin (Gamma=0 there)
L=[[sum(d2(a,e,e,b) for e in R) for b in R] for a in R]; LN=[[sum(d2(c,c,a,b) for c in R) for b in R] for a in R]
S=[[(L[a][b]+L[b][a])/2 for b in R] for a in R]; tr=(S[0][0]+S[1][1])/2
ok.append(('(1) tf nabla_(a nabla^e N_b)e = Delta N/2 - K N',all(sp.expand(S[a][b]-(tr if a==b else 0)-(LN[a][b]/2-K*at(N[a,b])))==0 for a in R for b in R)))
ok.append(('    Gauss curvature at the origin = K',at(-(sp.diff(g[0,0],y,2)+sp.diff(g[1,1],x,2)-2*sp.diff(g[0,1],x,y))/2)==K))
# (2) exact at a rational point, polynomial fields
mh=sp.Matrix([[Q(3,2)+x/3+y**2,x/5-y/7],[x/5-y/7,2+y/2-x*y/3]]); Sf=1+x/4+y/3+x*y; t1=x+2*y-1; t2=Q(1,3)+x*y-y; pt={x:Q(1,5),y:-Q(1,4)}
adj=lambda M: sp.Matrix([[M[1,1],-M[0,1]],[-M[0,1],M[0,0]]])
Tl=sp.Matrix([[t1,t2],[t2,-(mh[1,1]*t1-2*mh[0,1]*t2)/mh[0,0]]]); T=adj(mh)*Tl/mh.det()
def divm(M,T):
    dt=M.det(); Tu=T*adj(M)/dt; return [sum((sp.diff(T[b,a],X[b])+T[b,a]*sp.diff(dt,X[b])/dt/2).subs(pt) for b in R)-sum((Tu[b,c]*sp.diff(M[b,c],X[a])).subs(pt) for b in R for c in R)/2 for a in R]
A=divm(Sf**2*mh,T); Bq=divm(mh,Sf**2*T); ok.append(('(2) conformal divergence (exact at a rational point)',all(A[a]==Bq[a]/Sf.subs(pt)**2 for a in R)))
# (3) exact with random rational matrices
import random; random.seed(5); rm=lambda: sp.Matrix(2,2,[Q(random.randint(-9,9),random.randint(1,7)) for _ in range(4)])+4*sp.eye(2); good=True
for _ in range(20):
    M1,M2,d1,dd=rm(),rm(),rm(),rm(); i1,i2=M1.inv(),M2.inv(); di1=-i1*d1*i1; dN=-(di1*M2+i1*dd); good&=(i1*d1-i2*dd-(dN-di1*(M1-M2)+(i1-i2)*dd))==sp.zeros(2)
ok.append(('(3) matrix identity (20 random rational cases)',good))
# (4)
S0,S1,S2,bh=sp.symbols('S0 S1 S2 bh'); H=2*S1/S0; dH=2*(S2/S0-S1**2/S0**2)          # S1=delta S, S2=delta^2 S, bh=|B^|^2
ok.append(('(4) (R1) <=> delta(delta-1)S=-1/2|B^|^2 S',sp.expand((-(dH-H)-H**2/2-bh)*(-S0/2)-((S2-S1)+bh*S0/2))==0))
Sx,S1x=sp.symbols('Sx S1x'); dHx=2*(S1x/S0-S1*Sx/S0**2); ok.append(('    S^2 d_a H = delta d_a S^2 - H d_a S^2',sp.expand(S0**2*dHx-(2*(S1*Sx+S0*S1x)-H*2*S0*Sx))==0))
# (5)
z,q,f1,f2=sp.symbols('z q f1 f2'); B=1+z*x**2; p0=(1-x**2)*(1+q*x**2); p=p0/B
ok.append(('(5) Delta f - h.grad f = (1/B)(p0 f_x)_x',sp.cancel(sp.together(p*f2+sp.diff(p,x)*f1+sp.diff(B,x)/B*p*f1-(p0*f2+sp.diff(p0,x)*f1)/B))==0))
for n_,v_ in ok: print(n_,v_)

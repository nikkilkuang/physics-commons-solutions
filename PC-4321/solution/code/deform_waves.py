#!/usr/bin/env python3
"""Remark at the end of C.5: exact solutions with the near-horizon geometry BTZ x S^2 at the exceptional values (P1).
g = g0 + Psi(r,theta) xi xi, xi = d_v (lower index: dr + h r dz), F = B a^2 vol unchanged.  Exact computer algebra (sympy), about 10 s."""
import sympy as sp
v,r,z,th,ph=X=sp.symbols('v r z theta phi'); h,B,c,L,n=sp.symbols('h B c L n',positive=True); s=sp.sin(th); ok=True
def rep(name,val):
    global ok; val=bool(val); ok&=val; print('  %-6s%s'%('True' if val else 'FALSE',name),flush=True)
Lam=(sp.Rational(4,3)*B**2-h**2)/2; k2=sp.Rational(4,3)*B**2+Lam; a2=1/k2                       # type I: (C2) with E=0, Lambda=-l
def residual(Psi):
    k=[0,1,h*r,0,0]; g=sp.zeros(5); g[0,1]=g[1,0]=1; g[0,2]=g[2,0]=h*r; g[2,2]=1; g[3,3]=a2; g[4,4]=a2*s**2; g0=g.copy(); g=g+sp.Matrix(5,5,lambda i,j: Psi*k[i]*k[j])
    gi=g.inv().applyfunc(sp.simplify); A=[0,0,0,0,-B*a2*sp.cos(th)]; D=sp.diff
    G=[[[sum(gi[a,d]*(D(g[d,b],X[e])+D(g[d,e],X[b])-D(g[b,e],X[d])) for d in range(5))/2 for e in range(5)] for b in range(5)] for a in range(5)]
    F=sp.Matrix(5,5,lambda i,j: D(A[j],X[i])-D(A[i],X[j])); Fuu=gi*F*gi.T; F2=sp.simplify(sum(F[i,j]*Fuu[i,j] for i in range(5) for j in range(5))); FF=F*gi*F.T; E={}
    for b in range(5):
        for e in range(b,5):
            R=sum(D(G[a][b][e],X[a])-D(G[a][b][a],X[e])+sum(G[a][a][d]*G[d][b][e]-G[a][e][d]*G[d][b][a] for d in range(5)) for a in range(5)); E[b,e]=sp.simplify(R-Lam*g[b,e]-2*(FF[b,e]-g[b,e]*F2/6))
    sq=a2*s; M=[sp.simplify(sum(D(sq*Fuu[m,j],X[m]) for m in range(5))/sq) for j in range(5)]
    FwF=[F[i,j]*F[k_,l] for i,j,k_,l in ((0,1,2,3),(0,1,2,4),(0,1,3,4),(0,2,3,4),(1,2,3,4),(0,2,1,3),(0,3,1,2),(0,3,1,4),(0,4,1,3),(1,3,2,4),(1,4,2,3),(0,3,2,4),(0,4,2,3),(0,2,1,4),(0,4,1,2))]
    return g,g0,E,M,FwF,F2
P=sp.Function('Psi')(r,th); g,g0,E,M,FwF,F2=residual(P)
lin=(4*B**2-h**2)*(sp.diff(P,th,2)+sp.cot(th)*sp.diff(P,th))+2*h**2*(r**2*sp.diff(P,r,2)+4*r*sp.diff(P,r)+2*P); k=[0,1,h*r,0,0]
rep('Maxwell equation; F^F=0, so the Chern-Simons term does not contribute (every lambda)',all(m==0 for m in M) and all(f==0 for f in FwF))
rep('Einstein equations: all components are -(1/4) xi_a xi_b [(4B^2-h^2) Lap_S2 + 2h^2(r^2 d_r^2+4r d_r+2)] Psi',all(sp.simplify((e+k[a]*k[b]*lin/4).rewrite(sp.cos))==0 for (a,b),e in E.items()))
rep('det g = det g0; g(xi,xi)=0; det Gram(xi,d_z) = -h^2 r^2; |d_z|^2 = 1+h^2 r^2 Psi; F^2=2B^2',sp.simplify(g.det()-g0.det())==0 and g[0,0]==0 and sp.simplify(g[0,0]*g[2,2]-g[0,2]**2+h**2*r**2)==0 and sp.simplify(g[2,2]-1-h**2*r**2*P)==0 and sp.simplify(F2-2*B**2)==0)
def nablaF(gg):
    gi=gg.inv().applyfunc(sp.simplify); D=sp.diff; f=B*a2*s; F=sp.zeros(5); F[3,4]=f; F[4,3]=-f
    G=[[[sum(gi[a,d]*(D(gg[d,b],X[e])+D(gg[d,e],X[b])-D(gg[b,e],X[d])) for d in range(5))/2 for e in range(5)] for b in range(5)] for a in range(5)]
    return {(e,a,b):sp.simplify(D(F[a,b],X[e])-sum(G[d][e][a]*F[d,b]+G[d][e][b]*F[a,d] for d in range(5))) for a in range(5) for b in range(5) for e in range(5)}
y=r+c*r**2/2; g5=sp.zeros(5); g5[0,1]=g5[1,0]=1; g5[0,2]=g5[2,0]=h*y; g5[2,2]=(1+c*r)**2; g5[3,3]=a2; g5[4,4]=a2*s**2
rep('nabla_r F_{r phi}=(B/2) sin(theta) d_theta Psi, but nabla F=0 for the solutions (C5)',sp.simplify(nablaF(g)[1,1,4]-B*s*sp.diff(P,th)/2)==0 and all(q==0 for q in nablaF(g5).values()))
Y=sp.Function('Y')(th); q=lin.subs(P,c*r**(n-2)*Y).doit(); q=sp.simplify(q.subs(sp.diff(Y,th,2),-sp.cot(th)*sp.diff(Y,th)-L*Y)/(c*r**(n-2)*Y))      # Legendre equation, L=l(l+1)
rep('Psi=c r^(n-2) P_l solves this equation if and only if (P1): H n(n-1)=(2-H/2) l(l+1), H=h^2/B^2',sp.simplify(q-2*B**2*(h**2/B**2*n*(n-1)-(2-h**2/(2*B**2))*L))==0)
for nn,l in ((2,3),(3,5)):
    H=sp.Rational(2*l*(l+1),1)/(nn*(nn-1)+sp.Rational(l*(l+1),2)); _,_,E1,M1,_,_=residual(c*r**(nn-2)*sp.legendre(l,sp.cos(th))); u={h:sp.sqrt(H),B:1}
    rep('explicit example n=%d, l=%d, H=%s: all field equations'%(nn,l,H),4/sp.Integer(3)<H<4 and all(sp.simplify(e.subs(u))==0 for e in E1.values()) and all(sp.simplify(m.subs(u))==0 for m in M1))
rep('(P1) at order n is (P2) at order n-2',sp.expand((L*0+h**2*n*(n-1))-(h**2*(n+1)*(n+2)).subs(n,n-2))==0)
print('ALL TRUE' if ok else 'SOMETHING FAILED')

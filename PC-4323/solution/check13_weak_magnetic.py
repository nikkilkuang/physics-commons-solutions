"""Section 13.5 (no symmetry assumed): Bochner formula with weight Gamma, exact rational jets in three variables.
(a) for an arbitrary metric gam, arbitrary Gam>0 and a closed 1-form om=dz with div(Gam om)=0:
      (1/2)( nabla^2+<dphi,d.> )|om|^2 = |nabla om|^2 + Ric(om,om) - (nabla nabla phi)(om,om) ,      phi=ln Gam ;
(b) with (1.9) for Ric:  Ric-nabla nabla phi = dphi dphi/2+(e^2/2Gam^2)((1+8u)gam-12 A A), trace  R=nabla^2 phi+|dphi|^2/2+(3+12u)e^2/(2Gam^2);
(c) on members of D: values of 4u=4|A|^2 on the axes and its maximum (both cases |b|<=|Delta| and |b|>|Delta| occur).
Controls: weight exponent changed (div(Gam^2 om)=0 instead) must be detected."""
from jets import *
import sys
R3=range(3); bad=0
def setc(j,k,val):
    c=dict(j.c); c[k]=Fr(val); return J(j.n,j.d,{a:b for a,b in c.items() if b!=0})
def lin(f,n):
    """solve f(x)=0 for an affine map f: Q^n -> Q^n (exact)"""
    z=[Fr(0)]*n; f0=f(z); M=[]
    for j in range(n):
        e=list(z); e[j]=Fr(1); fj=f(e); M.append([fj[i]-f0[i] for i in range(n)])
    A=[[M[j][i] for j in range(n)]+[-f0[i]] for i in range(n)]
    for i in range(n):
        p=next(k for k in range(i,n) if A[k][i]!=0); A[i],A[p]=A[p],A[i]; q=A[i][i]; A[i]=[a/q for a in A[i]]
        for k in range(n):
            if k!=i: h=A[k][i]; A[k]=[a-h*b for a,b in zip(A[k],A[i])]
    return [A[i][n] for i in range(n)]
def bochner(seed,wt=1):
    rng=random.Random(seed); g=[[None]*3 for _ in R3]
    for i in R3:
        for j in range(i,3): g[i][j]=g[j][i]=rnd_jet(rng,3,3,c0=(rng.randint(3,5) if i==j else Fr(rng.randint(-2,2),3)))
    G=rnd_jet(rng,3,3,c0=2); z=rnd_jet(rng,3,3); geo=Geo(g); w=G if wt==1 else G*G; ks=[(3,0,0),(2,1,0),(2,0,1)]
    dv=lambda zz: geo.div([w*zz.D(i) for i in R3])
    z=setc(z,(2,0,0),lin(lambda t:[dv(setc(z,(2,0,0),t[0])).v()],1)[0])
    def put(t):
        q=z
        for k,v in zip(ks,t): q=setc(q,k,v)
        return q
    z=put(lin(lambda t:[dv(put(t)).D(i).v() for i in R3],3)); d=dv(z); assert d.v()==0 and all(d.D(i).v()==0 for i in R3)
    om=[z.D(i) for i in R3]; ph=[G.D(i)/G for i in R3]; n2=geo.dot(om,om); dn=[n2.D(i) for i in R3]; nw=geo.cov1(om); H=geo.cov1(ph); Ric=geo.ricci(); up=geo.up(om)
    q=sum((geo.gi[a][c]*geo.gi[b][e]*nw[a][b]*nw[c][e] for a in R3 for b in R3 for c in R3 for e in R3),nw[0][0]*0)
    lhs=(geo.div(dn)+geo.dot(ph,dn))/2; rhs=q+sum((up[a]*up[b]*(Ric[a][b]-H[a][b]) for a in R3 for b in R3),q*0)
    return (lhs-rhs).v(),rhs.v()
for s in range(1,7):
    d,v=bochner(s); bad+=(d!=0); print('(a) seed',s,': difference',d,' (value %.4g)'%float(v))
c=[bochner(s,2)[0] for s in (1,2)]; bad+=any(x==0 for x in c); print('(a) control, div(Gam^2 om)=0: differences',[float(x) for x in c])
import sympy as sp
lap,pp,u,e,G=sp.symbols('lap pp u e Gam',positive=True)
# trace of (1.9): nabla^2 Gam/Gam - |dGam|^2/(2 Gam^2)+..., nabla^2 Gam/Gam = nabla^2 phi+|dphi|^2
t=sp.expand((lap+pp)-pp/2+3*e**2/(2*G**2)*(1+8*u)-6*e**2/G**2*u-(lap+pp/2+(3+12*u)*e**2/(2*G**2))); bad+=(t!=0); print('(b) trace of (1.9) minus the formula for R:',t)
def second_line(seed):
    """S=Ric-Hess phi with Ric:=right side of (1.9) (random metric jet, Gam, A, e): S(om,om) against the second line of (13.11), and against the lower bound"""
    rng=random.Random(100+seed); g=[[None]*3 for _ in R3]
    for i in R3:
        for j in range(i,3): g[i][j]=g[j][i]=rnd_jet(rng,3,3,c0=(rng.randint(3,5) if i==j else Fr(rng.randint(-2,2),3)))
    G=rnd_jet(rng,3,3,c0=2); geo=Geo(g); ec=Fr(rng.randint(1,5),2); A=[Fr(rng.randint(-5,5),3) for _ in R3]; w=[Fr(rng.randint(-5,5),2) for _ in R3]
    if seed%3==0: w=[a*Fr(7,3) for a in A]                                      # om parallel to A
    gi=[[geo.gi[a][b].v() for b in R3] for a in R3]; g0=[[g[a][b].v() for b in R3] for a in R3]; G0=G.v(); dG=[G.D(i).v() for i in R3]
    HG=[[t.v() for t in r] for r in geo.hess(G)]; Hp=[[t.v() for t in r] for r in geo.cov1([G.D(i)/G for i in R3])]
    dot=lambda p,q: sum(gi[a][b]*p[a]*q[b] for a in R3 for b in R3); up=[sum(gi[a][b]*w[b] for b in R3) for a in R3]; u=dot(A,A); k=ec**2/(2*G0**2)
    S=[[HG[a][b]/G0-dG[a]*dG[b]/(2*G0**2)+k*(1+8*u)*g0[a][b]-6*ec**2/G0**2*A[a]*A[b]-Hp[a][b] for b in R3] for a in R3]
    v=sum(up[a]*up[b]*S[a][b] for a in R3 for b in R3); dp=[t/G0 for t in dG]
    return v-(dot(dp,w)**2/2+k*((1+8*u)*dot(w,w)-12*dot(A,w)**2)), v-dot(dp,w)**2/2-k*(1-4*u)*dot(w,w)
for s in range(1,7):
    d,m=second_line(s); ok=(d==0 and m>=0 and (m==0)==(s%3==0)); bad+=not ok
    print('(b) second line of (13.11), seed',s,': difference',d,'; minus (1/2)<dphi,om>^2 minus the lower bound: %.4g (0 iff om parallel to A) ok=%s'%(float(m),ok))
def u_D(Gp,Gm,E,x):
    y=1-x; g2=Gp*Gm; s2=(g2-E*E)/E; GG=Gp*x*x+Gm*y*y+(4*g2/E-2*E)*x*y
    a1=2*y*(2*Gp*x-E*y)/GG; a2=2*x*(2*Gm*y-E*x)/GG                       # A=sqrt(s2)(a1 dphi1+a2 dphi2)
    l11=4*y*(Gp**3*x**3+3*E*Gp**2*x*x*y+3*Gp*(3*g2-2*E*E)*x*y*y+E**3*y**3)/GG**2; l22=4*x*(Gm**3*y**3+3*E*Gm**2*y*y*x+3*Gm*(3*g2-2*E*E)*y*x*x+E**3*x**3)/GG**2
    l12=12*x*y*(g2-E*E)*(Gp*x*x+Gm*y*y-E*x*y)/GG**2; det=l11*l22-l12**2
    return s2*(l22*a1*a1-2*l12*a1*a2+l11*a2*a2)/det
cases=set()
for Gp,Gm,E in ((Fr(2),Fr(3),Fr(24,10)),(Fr(2),Fr(3),Fr(22,10)),(Fr(2),Fr(3),Fr(2)),(Fr(1),Fr(1),Fr(1,3))):
    v=[4*u_D(Gp,Gm,E,Fr(k,40)) for k in range(1,40)]; ax=4*(Gp*Gm-E*E)/E**2; lim=4*u_D(Gp,Gm,E,Fr(1,10**9)); ok=abs(lim-ax)<Fr(1,10**6); GG=lambda x: Gp*x*x+Gm*(1-x)**2+(4*Gp*Gm/E-2*E)*x*(1-x)
    ok=ok and all(ax-t==4*x*(1-x)*(4*Gp*Gm-E*E)*(Gp*Gm-E*E)/(E**3*GG(x)) for t,x in ((v[k-1],Fr(k,40)) for k in range(1,40)))     # so 4u<=its value on the axes
    hyp=(4*Gp*Gm<=5*E*E); ok=ok and hyp==(ax<=1); cases.add(hyp); bad+=not ok
    print('(c) D(%s,%s,%s): 4u on the axes %.6f (formula), %.6f (limit x->0); max over 39 interior points %.6f'%(Gp,Gm,E,float(ax),float(lim),float(max(v))))
bad+=(cases!={True,False}); print('(c) |b|<=|Delta| on all of H iff 4 Gp Gm<=5E^2; both cases occur in the list:',cases=={True,False})
print('ALL OK' if not bad else 'FAILURES: %d'%bad); sys.exit(1 if bad else 0)

"""Symbolic PROOF of the Gaussian-null Ricci formulas (R1)-(R3),(R4),(R4').  The 2-jets of (F,h_a,mu_ab) at a point are independent symbols, in coordinates
x^a that are normal for mu_r at the point (mu=1, d_c mu_ab=0 there: no loss, all formulas are covariant in x).  Polynomial arithmetic over Q."""
import time
from sympy.polys.rings import ring
from sympy import QQ
nm=['r']; pairs=[(i,j) for i in range(3) for j in range(i,3)]           # derivative directions 0=r,1=x,2=y
def names(f,first=(0,1,2),val=True): return ([f] if val else [])+[f+'_%d'%i for i in first]+[f+'_%d%d'%p for p in pairs]
allv=nm+names('F')+names('h1')+names('h2')+sum((names(m,(0,),False) for m in ('m11','m12','m22')),[])
P,*gs=ring(','.join(allv),QQ); S=dict(zip(allv,gs)); r=S['r']; Z=P(0); O=P(1); H2=QQ(1,2)
class J:                                                                   # jet: value, gradient (3), hessian (3x3) or None
    def __init__(s,v,d=None,h=None): s.v=v; s.d=d; s.h=h
    def __add__(s,o): return J(s.v+o.v,[a+b for a,b in zip(s.d,o.d)] if s.d and o.d else None,[[a+b for a,b in zip(x,y)] for x,y in zip(s.h,o.h)] if s.h and o.h else None)
    def __neg__(s): return s*(-1)
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o):
        if not isinstance(o,J): return J(s.v*o,[a*o for a in s.d] if s.d else None,[[a*o for a in x] for x in s.h] if s.h else None)
        R=range(3); d=[s.d[i]*o.v+s.v*o.d[i] for i in R] if s.d and o.d else None
        h=[[s.h[i][k]*o.v+s.d[i]*o.d[k]+s.d[k]*o.d[i]+s.v*o.h[i][k] for k in R] for i in R] if s.h and o.h else None
        return J(s.v*o.v,d,h)
    __rmul__=__mul__
    def D(s,i): return J(s.d[i],list(s.h[i]) if s.h else None)              # partial derivative
def jet(f,v=None):
    g=lambda k: S.get(k,Z); h=[[None]*3 for _ in range(3)]
    for i,j in pairs: h[i][j]=h[j][i]=g('%s_%d%d'%(f,i,j))
    return J(S[f] if v is None else v,[g('%s_%d'%(f,i)) for i in range(3)],h)
rj=J(r,[O,Z,Z],[[Z]*3]*3); F=jet('F'); h=[jet('h1'),jet('h2')]; M=[[jet('m11',O),jet('m12',Z)],[None,jet('m22',O)]]; M[1][0]=M[0][1]; c0=lambda v: J(P(v),[Z]*3,[[Z]*3]*3)
A=range(2); dl=lambda f: J(r,[O,Z,Z])*f.D(0) if f.h else J(r)*J(f.d[0])        # delta=r d_r (loses one order)
det=M[0][0]*M[1][1]-M[0][1]*M[0][1]
def inv1(f): d=[-a for a in f.d]; return J(O,d,[[2*f.d[i]*f.d[k]-f.h[i][k] for k in range(3)] for i in range(3)])   # 1/f at f=1
Di=inv1(det); Mi=[[M[1][1]*Di,-(M[0][1]*Di)],[-(M[0][1]*Di),M[0][0]*Di]]
def cut(f): return J(f.v,f.d)
def summ(L): 
    L=list(L); t=L[0]
    for u in L[1:]: t=t+u
    return t
def full():
    g=[[Z]*4 for _ in range(4)]; g=[[None]*4 for _ in range(4)]; z=c0(0)
    g[0][0]=rj*rj*F; g[0][1]=g[1][0]=c0(1); g[1][1]=z
    for a in A:
        g[0][2+a]=g[2+a][0]=rj*h[a]; g[1][2+a]=g[2+a][1]=z
        for b in A: g[2+a][2+b]=M[a][b]
    R=range(4); G=[[g[a][b].v for b in R] for a in R]; hh=G[0][2]**2+G[0][3]**2
    Gi=[[Z,O,Z,Z],[O,-G[0][0]+hh,-G[0][2],-G[0][3]],[Z,-G[0][2],O,Z],[Z,-G[0][3],Z,O]]
    assert all(sum(Gi[a][e]*G[e][b] for e in R)==(1 if a==b else 0) for a in R for b in R)
    d=lambda a,b,c: Z if c==0 else g[a][b].d[c-1]; dd=lambda a,b,c,e: Z if c==0 or e==0 else g[a][b].h[c-1][e-1]
    lo=[[[(d(e,b,c)+d(e,c,b)-d(b,c,e))*H2 for c in R] for b in R] for e in R]; Gm=[[[sum((Gi[a][e]*lo[e][b][c] for e in R),Z) for c in R] for b in R] for a in R]
    dgi=[[[-sum((Gi[a][e]*d(e,f,c)*Gi[f][b] for e in R for f in R),Z) for c in R] for b in R] for a in R]
    dG=lambda a,b,c,x: sum((dgi[a][e][x]*lo[e][b][c]+Gi[a][e]*(dd(e,b,c,x)+dd(e,c,b,x)-dd(b,c,e,x))*H2 for e in R),Z)
    return lambda b,c: sum((dG(a,b,c,a)-dG(a,b,a,c) for a in R),Z)+sum((Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for a in R for e in R),Z)
def main():
    t=time.time(); Ric=full()
    Bl=[[dl(M[a][b])*H2 for b in A] for a in A]; Mi1=[[cut(Mi[a][b]) for b in A] for a in A]; h1=[cut(x) for x in h]; F1=cut(F)
    Bm=[[summ(Mi1[a][c]*Bl[c][b] for c in A) for b in A] for a in A]; H=Bm[0][0]+Bm[1][1]; BB=summ(Bm[a][b]*Bm[b][a] for a in A for b in A)
    hu=[summ(Mi1[a][c]*h1[c] for c in A) for a in A]; f=F1-summ(h1[a]*hu[a] for a in A); dh1=[dl(h[a])+h1[a] for a in A]; Jl=[dh1[a]-summ(Bl[a][b]*hu[b] for b in A)*2 for a in A]
    # Christoffel symbols of mu vanish at the point; their first derivatives enter only through Ric(mu) and through covariant derivatives (values), so d_a suffices for values
    da=lambda f,a: f.d[1+a]; res={}
    res['rr']=r*r*Ric(1,1)==-(dl(H).v-H.v)-BB.v
    divB=[sum((da(Bm[c][a],c) for c in A),Z) for a in A]; res['ra']=[r*Ric(1,2+a)==(dl(Jl[a]).v+H.v*Jl[a].v)*H2+divB[a]-da(H,a) for a in A]
    Pp=dl(F)+F1*2-summ(hu[a]*dh1[a] for a in A); dhu=[summ(Mi1[a][c]*dh1[c] for c in A) for a in A]; res['vr']=Ric(0,1)==(dl(Pp).v+Pp.v+H.v*Pp.v+sum((da(dhu[a],a) for a in A),Z))*H2
    # Gauss curvature: K=R_1212 = -(m11_yy+m22_xx-2 m12_xy)/2 in normal coordinates
    K=-(M[0][0].h[2][2]+M[1][1].h[1][1]-2*M[0][1].h[1][2])*H2
    # delta(nabla_a h_b) needs delta Gamma^c_ab = nabla_a B_bc+nabla_b B_ac-nabla_c B_ab
    DB=lambda c,a,b: da(Bl[a][b],c); dG=lambda c,a,b: DB(a,b,c)+DB(b,a,c)-DB(c,a,b); Dh=[[da(h1[b],a) for b in A] for a in A]; dDh=[[r*h[b].h[0][1+a]-sum((dG(c,a,b)*h1[c].v for c in A),Z) for b in A] for a in A]
    divh=sum((da(hu[a],a) for a in A),Z); fB=[[f*Bl[a][b] for b in A] for a in A]; Bv=[[Bl[a][b].v for b in A] for a in A]; BBl=[[sum((Bv[a][c]*Bv[c][b] for c in A),Z) for b in A] for a in A]
    E=[[None]*2 for _ in A]; St=[[None]*2 for _ in A]
    for a in A:
        for b in A:
            Q=Dh[a][b]+Dh[b][a]+2*fB[a][b].v; dQ=dDh[a][b]+dDh[b][a]+2*dl(fB[a][b]).v; adv=sum((hu[c].v*DB(c,a,b) for c in A),Z); Sab=sum((Bv[c][a]*Dh[c][b]+Bv[c][b]*Dh[c][a] for c in A),Z)
            E[a][b]=(K if a==b else Z)+(dQ+Q+H.v*Q)*H2+divh*Bv[a][b]+adv-Jl[a].v*Jl[b].v*H2-Sab-2*f.v*BBl[a][b]
            curl=sum((Bv[c][a]*(Dh[b][c]-Dh[c][b])+Bv[c][b]*(Dh[a][c]-Dh[c][a]) for c in A),Z)
            St[a][b]=(da(Jl[b],a)+da(Jl[a],b))*H2-Jl[a].v*Jl[b].v*H2+2*adv+f.v*dl(Bl[a][b]).v+(f.v+dl(f).v+divh+H.v*f.v)*Bv[a][b]+H.v*(Dh[a][b]+Dh[b][a])*H2+curl-2*f.v*BBl[a][b]
    res['ab']=[Ric(2+a,2+b)==E[a][b] for a in A for b in A if a<=b]; res["(R4') tracefree"]=[St[0][1]==Ric(2,3), St[0][0]-St[1][1]==Ric(2,2)-Ric(3,3)]
    print(res,'%.0fs'%(time.time()-t))
main()

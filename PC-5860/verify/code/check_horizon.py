"""The deformed metric in the horizon-regular coordinates (v,r,x,phi) of solution.md (5.1), evaluated ACROSS the horizon r=0:
full 4D Ricci tensor (fourth-order central differences in 260-bit arithmetic) of the partial sums, at r<0, r=0, r>0.  Also prints g_{rr}(0,x), which is
nonzero for n0=2, and max |R^a_b-lam delta^a_b|.   usage: check_horizon.py key M K bits"""
import sys, time
from conformal_series import *
from check_metric import ricci, Acoef, expser
def col(S,K,x):
    x=arb(x); T,_,_=cheb_table([x],2*S.M+2); M=S.M; a=[arb(0)];b=[arb(0)];c=[arb(0)]
    for k in range(1,K+1):
        s=S.c[k-1]; f=lambda q: sum((s[q*M+j]*T[0][2*j] for j in range(M)),arb(0)); a.append(f(0)); b.append(f(1)); c.append(f(2))
    e1=expser([b[k]+c[k] for k in range(K+1)],K); e2=expser([-u for u in b],K); return dict(x=x,A=Acoef(S,K,x),ek=e1,em=e2,ep=expser([b[k]+2*a[k] for k in range(K+1)],K))
def G4(S,K,C,r):
    z,E,d=S.z,S.E,S.d; j=(3+z)/(3-z); x=C['x']; B=1+z*x*x; p0=(1-x*x)*(1+d*x*x); n0=S.n0; r=arb(r)
    ser=lambda c,off: sum((c[k]*r**(n0*k+off) for k in range(K+1) if not (n0*k+off<0)),arb(0))
    em,ek,ep=ser(C['em'],0),ser(C['ek'],0),ser(C['ep'],0); X=j*j*p0/B*ep; A=ser(C['A'],1); H=sum((C['A'][k]*r**(n0*k-1) for k in range(1,K+1)),arb(0))/E
    q=sum(((C['ek'][k]-C['em'][k])*r**(n0*k-2) for k in range(1,K+1)),arb(0))*B/E
    g=[[arb(0)]*4 for _ in range(4)]; g[0][0]=-E*B*r*r*em+X*A*A; g[0][1]=g[1][0]=B*em-X*A*H; g[0][3]=g[3][0]=-X*A; g[1][1]=q+X*H*H; g[1][3]=g[3][1]=X*H; g[3][3]=X; g[2][2]=B*ek/p0
    return g
def residual(S,K,r,x,h):
    w1=[arb(1)/12,arb(-2)/3,arb(0),arb(2)/3,arb(-1)/12]; w2=[arb(-1)/12,arb(4)/3,arb(-5)/2,arb(4)/3,arb(-1)/12]; R=range(4); I5=range(5)
    C=[col(S,K,arb(x)+(i-2)*h) for i in I5]; g=[[G4(S,K,C[i],arb(r)+(q-2)*h) for q in I5] for i in I5]; Z=arb(0)   # g[ix][ir]
    val=[[mid(g[2][2][a][b]) for b in R] for a in R]
    dr=lambda a,b: sum((w1[q]*g[2][q][a][b] for q in I5),Z)/h; dx=lambda a,b: sum((w1[q]*g[q][2][a][b] for q in I5),Z)/h
    drr=lambda a,b: sum((w2[q]*g[2][q][a][b] for q in I5),Z)/h**2; dxx=lambda a,b: sum((w2[q]*g[q][2][a][b] for q in I5),Z)/h**2
    drx=lambda a,b: sum((w1[p]*w1[q]*g[p][q][a][b] for p in I5 for q in I5),Z)/h**2
    d1=[[[Z,mid(dr(a,b)),mid(dx(a,b)),Z] for b in R] for a in R]
    d2=[[[[Z]*4,[Z,mid(drr(a,b)),mid(drx(a,b)),Z],[Z,mid(drx(a,b)),mid(dxx(a,b)),Z],[Z]*4] for b in R] for a in R]
    Ric=ricci(val,d1,d2); gi=arb_mat(val).inv(); lam=mid(S.lam)
    return max(float(abs(sum((gi[a,e]*Ric[e][b] for e in R),Z)-(lam if a==b else 0))) for a in R for b in R),float(val[1][1])
if __name__=='__main__':
    key,M,K,bits=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); z0,l,n0=RES[key]; ctx.prec=bits; z=find_resonance(arb(z0),l,n0,max(M,48),bits); S=Series(z,n0,M,K); S.first()
    for k in range(2,K+1): S.step(k)
    h=arb(2)**(-44)
    for x in ('0.0','0.37'):
        for r in ('-0.4','-0.2','0','0.2','0.4'):
            o=[residual(S,q,r,x,h) for q in (0,1,2,4,K)]; print('z_{%s} x=%s r=%5s'%(key,x,r),' '.join('K=%d: %.1e'%(q,v[0]) for q,v in zip((0,1,2,4,K),o)),' g_rr=%.4f'%o[-1][1],flush=True)

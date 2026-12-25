"""Exact check (a=b=1/6) of the recursion, of the axes and of the horizon for the family W_1=-s/2+eps P_2, and of the invariant F^2 (l=1).
Series in rho with coefficients in Q[eta] (series.py, fields5d.py).  New coordinates near the horizon:
  dt=dv-c(1/rho^2+y/rho)d rho ,  d phi^i=d phihat^i-c kappa^i/rho d rho   (basis dual to X_1=rho, X_2=rho eta).
All metric components and the field strength must have no negative powers of rho.  c^2, y and kappa^i are rational, so the test is exact."""
from series import *; from fields5d import fields
import sys
def val(p,x):
    r=Q(0)
    for co in reversed(p.coeffs() or [Q(0)]): r=r*x+co
    return r
def run(a,s,eps,k0=2,n=7,show=True):
    q2=Pz([-s/2])+leg(k0)*eps; qs=solve(a,q2,n+1); F=fields(a,qs,n); g=F['g']; G=g['G']
    deg=[qs[i].degree() for i in range(2,n+2)]; assert all(d<=k0*(i-1) for d,i in zip(deg,range(2,n+2)))
    E=g['E']; assert all(E[i]==0 for i in range(-3,n-4)),'E=0'
    # axes
    assert all(x==0 for x in F['Lrem']) and all(x==0 for p in F['Lax'] for x in p),'Lambda on the axes'
    assert all(x==0 for x in F['Lchk']) and all(x==0 for x in F['cons']),'closedness'
    assert all(x==0 for x in F['logs']),'log rho in omega'
    assert all(x==0 for p in F['axis'] for x in p),'omega on the axes'
    fi=F['finv'].strip(); assert fi.v==-1; f=inv_unit(fi); om=F['om']; P=g['P']; f2=f*f
    Kti=[-(f2*om[i]) for i in range(2)]; Kij=[[fi*G[i][j]-f2*om[i]*om[j] for j in range(2)] for i in range(2)]
    w=g['w']; hrr=w.drho().drho()+S(-1,[ONE]+[ZERO]*n); hre=w.drho().deta()-S(w.v-1,[x.derivative() for x in w.c])
    f1=f.c[0]; assert f1.degree()==0; f1=f1.coeffs()[0]
    o0=[om[i][-1] for i in range(2)]; K0=[[Kij[i][j][0] for j in range(2)] for i in range(2)]; x=Q(1,3)
    A=[[val(K0[i][j],x) for j in range(2)] for i in range(2)]; b=[f1*f1*val(o0[i],x) for i in range(2)]; D=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    kap=[(b[0]*A[1][1]-b[1]*A[0][1])/D,(A[0][0]*b[1]-A[1][0]*b[0])/D]
    r2=lambda p,x: S(-p,[Pz([x])]+[ZERO]*n)
    def grr(c2,y):
        Sp=r2(2,Q(1))+r2(1,y); T=[r2(1,kap[i]) for i in range(2)]; t=-(f2*Sp*Sp)
        for i in range(2): t=t+Kti[i]*Sp*T[i]*Q(2)
        for i in range(2):
            for j in range(2): t=t+Kij[i][j]*T[i]*T[j]
        return t*c2+fi*hrr
    t0=grr(Q(0),Q(0)); t1=grr(Q(1),Q(0))-t0; c2=-(t0[-2].coeffs()[0])/(t1[-2].coeffs()[0])
    e0=grr(c2,Q(0))[-1]; e1=grr(c2,Q(1))[-1]-e0; y=-(e0.coeffs()[0] if e0!=0 else Q(0))/e1.coeffs()[0]
    Sp=r2(2,Q(1))+r2(1,y); T=[r2(1,kap[i]) for i in range(2)]
    gvr=f2*Sp-(Kti[0]*T[0]+Kti[1]*T[1]); gir=[-(Kti[i]*Sp+Kij[i][0]*T[0]+Kij[i][1]*T[1]) for i in range(2)]
    Ar=-(f*Sp+f*om[0]*T[0]+f*om[1]*T[1])*Q(1,2)-(P[0]*T[0]+P[1]*T[1])*Q(1,6)
    neg=lambda u: all(u[i]==0 for i in range(-8,0))
    ok=dict(g_rr=neg(grr(c2,y)),g_vr=neg(gvr),g_ir=neg(gir[0]) and neg(gir[1]),g_reta=neg(fi*hre),A_r=all(Ar[i]==0 for i in range(-8,-1)) and Ar[-1].degree()<=0)
    dK=K0[0][0]*K0[1][1]-K0[0][1]*K0[1][0]
    # F^2 = -(3/2)|df|^2_h/f + f^2[(1/48)(|Ric|^2-R^2/4)+(3/4)(l1^2+l3^2)/R^2] + 12 - 6 f l1/R ,  l3^2 = Lambda^2/det G
    R,l1,M=g['R'],g['lam'],g['M']; Ri=inv_unit(R.strip()); dv=[f.d1(),f.d2()]; gr=ZEROS=None
    df2=G[0][0]*dv[0]*dv[0]+G[0][1]*dv[0]*dv[1]*Q(2)+G[1][1]*dv[1]*dv[1]
    Rm=[[M[i][0],M[i][1]] for i in range(2)]; tr2=(M[0][0]*M[0][0]+M[0][1]*M[1][0]*Q(2)+M[1][1]*M[1][1])*Q(2)      # |Ric|^2=2 tr(M^2), Ric^i_j=d^iP_j twice
    Lh=F['Lh']; dW=inv_unit(g['detG_over_W'].strip()); l32=S((Lh*Lh).v,[c*W for c in (Lh*Lh).c])*dW
    F2=df2*fi*Q(-3,2)+f2*((tr2-R*R*Q(1,4))*Q(1,48)+(l1*l1+l32)*Ri*Ri*Q(3,4))-f*l1*Ri*Q(6)
    f20=F2[0]+Pz([12]); f21=F2[1]
    if show: print('a=%s s=%s eps=%s: deg q_n=%s\n   c^2=%s kappa=%s y=%s ; no negative powers: %s ; g_vrho(0)/c=%s ; det g(m_i,m_j)(0)=%s\n   F^2=%s + rho*(%s)+...'%(a,s,eps,deg,c2,[str(z) for z in kap],y,ok,gvr[0],dK,f20,f21))
    return dict(ok=all(ok.values()),c2=c2,kap=kap,y=y,f20=f20,f21=f21,gv=gvr[0],neg=all(F2[i]==0 for i in range(-6,0)))
a=Q(1,6)
for s,e in ((Q(1),Q(1,10)),(Q(0),Q(1)),(Q(-1),Q(2,3)),(Q(7,5),Q(-3,11))):
    r=run(a,s,e,show=(e==Q(1,10) or s==0)); assert r['ok'] and r['neg'] and r['c2']==Q(125,995328) and r['kap']==[Q(576,5),Q(0)] and r['y']==Q(41,15)*s
    assert r['f20']==Pz([Q(-33,5)]) and r['f21']==Pz([Q(1512,25)*s])-leg(2)*(Q(108)*e) and r['gv'].degree()==0 and r['gv']!=0
print('eps!=0: horizon analytic, c^2=125/995328, kappa=(576/5,0), y=41 s/15, F^2=-33/5+rho(1512 s/25-108 eps P_2)+... : PASS')
r=run(Q(1,3),Q(1),Q(0),show=False); assert r['ok']; print('control: CCLP a=b=1/3 PASS')
# negative control: a non-exceptional parameter does not admit eps!=0 (the recursion fails already at n=2: L_2 P_2 != 0)
assert ceig(2,Q(6),Q(1,5))!=0 and ceig(2,Q(6),Q(1,6))==0; print('L_2 P_2=0 at a=1/6, !=0 at a=1/5: PASS')

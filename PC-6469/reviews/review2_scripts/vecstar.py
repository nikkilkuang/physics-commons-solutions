"""vectorised S* (own code): rank 4 closed form, rank 2 nested bisection, bare hole by mykerr.bare"""
import numpy as np
from mykerr import *
def b_of(a,ea,J2,n=60):              # hole r^2=a : J2 = pi b (1+a)(a+b^2)/(4 ea (1-b^2)^2)
    lo=np.full(a.shape,-60.); hi=np.zeros(a.shape); c=4*ea*J2/(pi*(1+a))
    for _ in range(n):
        m=.5*(lo+hi); e=np.exp(m); b=-np.expm1(m); up=b*(a+b*b)>c*(e*(2-e))**2; lo=np.where(up,m,lo); hi=np.where(up,hi,m)
    e=np.exp(.5*(lo+hi)); return -np.expm1(.5*(lo+hi)),e
def vstar(d,J1,J2):
    d,J1,J2=[np.asarray(z,float) for z in (d,J1,J2)]; j1,j2=np.maximum(abs(J1),abs(J2)),np.minimum(abs(J1),abs(J2)); S=np.full(d.shape,np.nan); ph=np.zeros(d.shape,int)
    ok=d>0; a,e=seed4(np.where(ok,d,1.)); r4=ok&(j2>=pi*a*a/(4*e**3)); S[r4]=(pi**2*a**1.5/(2*e*e))[r4]; ph[r4]=4; i=np.where(ok&~r4)[0]
    if len(i):
        D,A1,A2=d[i],j1[i],j2[i]; lo=np.full(len(i),-60.); hi=np.full(len(i),-1e-13)
        def ev(L):
            e=np.exp(L); a=-np.expm1(L); b,eb=b_of(a,e,A2); return hole(np.sqrt(a),a,b,e,eb)
        for _ in range(60): m=.5*(lo+hi); up=ev(m)['d']>D; lo=np.where(up,m,lo); hi=np.where(up,hi,m)
        h=ev(.5*(lo+hi)); r2=A1>=h['J1']*(1-1e-12); s=h['S'].copy(); k=~r2
        if k.any(): s[k]=bare(D[k],A1[k],A2[k])
        S[i]=s; ph[i]=np.where(r2,2,1)
    return S,ph

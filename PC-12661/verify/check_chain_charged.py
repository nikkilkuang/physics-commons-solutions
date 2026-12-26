# (written by an AI reviewer of Part II)
# Charged time-symmetric Brill-Lindquist data g=(al*be)^2 flat, E=dlog(al/be): m=sum(a+b), |Q|=|sum(a-b)|.
# 8 pi I(Psi') = int|dU|^2 dx + P + 2pi int rhobar |dlog(al/be)|^2 ; 8 pi m = 8 pi I(Psi') - oint e^U H dA.  Need |Q| <= I(Psi') (<= m if H<=0)
import numpy as np, sys, time
from numba import njit
from cover_groups import *
@njit
def en(e,k,p,A,q,B,w):
    n=w.shape[0]; E1=np.zeros(n); E3=np.zeros(n); E2=np.zeros(n)
    for i in range(n):
        y=w[i].imag; s=1.0; zp=1.0+0j
        for m in range(e.shape[0]):
            u=w[i]-e[m]; a2=u.real**2+u.imag**2; s+=k[m]/a2; zp+=k[m]/(u*u)
        al=1.0; da=0j
        for j in range(p.shape[0]):
            u=w[i]-p[j]; a=np.sqrt(u.real**2+u.imag**2); al+=A[j]/a; da+=-A[j]/(a*u)
        be=1.0; db=0j
        for j in range(q.shape[0]):
            u=w[i]-q[j]; a=np.sqrt(u.real**2+u.imag**2); be+=B[j]/a; db+=-B[j]/(a*u)
        dlb=-1j/y+da/al+db/be; rho=y*s; d=-1j*zp/rho-dlb; E1[i]=rho*(d.real**2+d.imag**2)
        c=da/al-db/be; E3[i]=rho*(c.real**2+c.imag**2)
        d=-1j/y-dlb; t=y*(d.real**2+d.imag**2)
        for m in range(e.shape[0]):
            u=w[i]-e[m]; a2=u.real**2+u.imag**2; K=k[m]*y/a2; d=-1j*(k[m]/(u*u))/K-dlb; t+=K*(d.real**2+d.imag**2)
        E2[i]=t
    return E1,E2,E3
def run(name,mir,a,b,pos):
    t=time.time(); S=Surf(mir,[],eps=1e-11); p=np.array(pos,float); A=np.array(a,float); B=np.array(b,float)
    m=A.sum()+B.sum(); Q=A.sum()-B.sum()
    F=lambda i:(lambda w: en(S.e,S.k,p,A,p,B,w.ravel())[i].reshape(w.shape))
    D1,D2,D3=[2*np.pi*S.quad(F(i),40,60,sub=2) for i in range(3)]
    g,wg=np.polynomial.legendre.leggauss(80); th=np.pi/2*(g+1); bt=0; Hs=[]
    for c,r in mir:
        w=c+r*np.exp(1j*th); rho=S.rho(w); u=w[:,None]-p[None,:]; al=1+(A/abs(u)).sum(1); be=1+(B/abs(u)).sum(1)
        rad=(u*np.conj(w[:,None]-c)).real/abs(u)**3/r; q=2/r+2*(-(A*rad).sum(1)/al-(B*rad).sum(1)/be); Hs+=list(q/(al*be)); bt+=np.pi/2*(wg*2*np.pi*r*rho*q).sum()
    zs=S.classify(S.crit()); P=2*np.pi**2*sum(float(S.rho(np.array([z]))[0]) for z,_ in zs)*1.0
    I1=(D1+P+D3)/8/np.pi; I2=(D2+D3)/8/np.pi
    print(f"{name:34s} #y={len(zs)} H in[{min(Hs):.3g},{max(Hs):.3g}] |Q|={abs(Q):.6f} m={m:.6f}  I(Psi') direct={I2:.7f} via P={I1:.7f}  mass formula: I-oint/8pi={I1-bt/8/np.pi:.7f} (=m? rel {(I1-bt/8/np.pi)/m-1:+.1e})  I>=|Q|: {I2>=abs(Q)-1e-7} t={time.time()-t:.1f}s",flush=True)
eps=0.01
for f in (1.0,0.7,0.3):
    a=[1.0,0.7]; b=[eps*x for x in a]; rm=[f*np.sqrt(x*y) for x,y in zip(a,b)]
    run(f"2 holes, like charges, r={f}*r_min",[(-1.5,rm[0]),(1.5,rm[1])],a,b,[-1.5,1.5])
a=[1.0,0.7,0.5]; b=[0.01*x for x in a]; run("3 holes, like charges",[(c,0.9*np.sqrt(x*y)) for c,x,y in zip([-2,0.,1.5],a,b)],a,b,[-2,0.,1.5])
a=[1.0,0.01]; b=[0.01,0.6]; run("2 holes, opposite charges",[(c,0.9*np.sqrt(x*y)) for c,x,y in zip([-1.5,1.5],a,b)],a,b,[-1.5,1.5])
a=[1.0,0.7]; b=[1e-4*x for x in a]; run("2 holes, eps=1e-4",[(c,0.9*np.sqrt(x*y)) for c,x,y in zip([-1.5,1.5],a,b)],a,b,[-1.5,1.5])

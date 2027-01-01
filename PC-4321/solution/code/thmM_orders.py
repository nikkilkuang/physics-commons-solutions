#!/usr/bin/env python3
"""Part M, step 2: at g=g_c the linear system of order n has no odd solution that is regular at the pole (n=1: only the tilt).  Ball arithmetic.
usage: python3 thmM_orders.py NPROC n1 n2          (needs thmM_gc.json, thmM_matrices.py)

System: Q u''+L1 u'+(L00+n L01+n^2 L02)u=0, u=(P,Wt,W2,H0,Hx,H2,aa,B0,B2,N).  On every piece the solutions are given by their Taylor series; unknowns are
  centre piece: the 10 free data of an odd mode at x=0 (values of W2,Hx,B2 and derivatives of P,Wt,H0,H2,aa,B0,N);  middle pieces: u and u' at X_j (20);  pole piece: u(1) (10; n=1: Hx(1)=0 is imposed, i.e. 9),
equations: continuity of u and u'/n at the ends of the pieces.  The matching matrix M (after scaling of the columns) is injective if |1-B M|<1 (maximum row sum) for some matrix B.
Tail of a Taylor series u=sum_k u_k y^k: let S, T be the maxima over the components a of sum_{k<=N}|u_{k,a}| rho^k and of sum_{k>N}|u_{k,a}| rho^k, and let the norm of a matrix function be the maximum over
its rows of the sum of the norms sum_k|.|rho^k of the entries.  For u''=M1 u'+M0 u with norms m1, m0:  T <= q(S+T), q=rho m1/(N+1)+rho^2 m0/((N+1)N).
Pole piece y u''+C(y)u'+D(y)u=0, c0, c1, d the norms of C(0), C-C(0), D:  T <= q(S+T), q=(1-c0/N)^{-1}(c1/N+rho d/((N+1)N)).   Hence T<=S q/(1-q)."""
if not __debug__: raise SystemExit('the assert statements of this program are part of the proof: do not run it with python -O')
import os
for v_ in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(v_,'1')
import sys,time,math
from multiprocessing import Pool
import thmM_ball as T, thmM_matrices as W
from thmM_ball import *
W._r=lambda p,q: acb(fmpq(p,q))
NM=W.NAMES; ODDF=['P','Wt','H0','H2','aa','B0','N']; EVEN=[k for k in NM if k not in ODDF]; NB=130; RHO.update(c=200,m=100,p=200)     # Taylor orders; radii (units 1/1000)
def series(i,p,g,N):
    """Taylor coefficients (orders <=N) and norms of the coefficient matrices on piece i.  centre/middle: u''=M1 u'+M0 u;  pole (derivatives with respect to y=1-x): y u''+C u'+D u=0;  M0, D are polynomials of degree 2 in n"""
    kind,A,K,v,Phi=background(i,p,g,N); s=-1 if kind!='p' else 1; a={k[1:]:z*(K*(-1)) for k,z in W.L1(v).items()}; b=[{k[1:]:z*(K*s) for k,z in W.L0(v).items() if k[0]==j} for j in range(3)]
    def mats(e):
        c={q:(z.p.coeffs()+lp(N+1))[:N+1] for q,z in e.items()}; return [acb_mat([[c[i_,j_][j] if (i_,j_) in c else acb(0) for j_ in range(10)] for i_ in range(10)]) for j in range(N+1)]
    norms=lambda e: [[e[i_,j_].norm()+e[i_,j_].e if (i_,j_) in e else arb(0) for j_ in range(10)] for i_ in range(10)]
    return dict(kind=kind,rho=A.rho,M1=mats(a),M0=[mats(x) for x in b],n1=norms(a),n0=[norms(x) for x in b])
rowsum=lambda M: arb(mx([sum(r,arb(0)) for r in M]))
def solve_piece(S,n,N,cols0,cols1=None):
    """Taylor coefficients u_k (columns: solutions with u_0=cols0, u_1=cols1; pole: u_0=cols0), W_k=(k+1)u_{k+1}, and for every column a bound of sum_{k>N}|u_k| rho^k"""
    M0=[S['M0'][0][k]+S['M0'][1][k]*acb(n)+S['M0'][2][k]*acb(n*n) for k in range(N+1)]; M1=S['M1']; rho=S['rho']; m0=rowsum([[S['n0'][0][i][j]+n*S['n0'][1][i][j]+n*n*S['n0'][2][i][j] for j in range(10)] for i in range(10)])
    if S['kind']=='p':
        U=[cols0]; Wd=[]; C0=M1[0]; c0=rowsum([[abs(C0[i,j]) for j in range(10)] for i in range(10)]); c1=rowsum([[U_(S['n1'][i][j]-abs(C0[i,j])) for j in range(10)] for i in range(10)])
        for k in range(1,N+1):                            # (k-1+C0) k u_k = -(...)
            s=M0[0]*U[k-1]
            for i in range(1,k): s+=M1[i]*Wd[k-i-1]+M0[i]*U[k-1-i]
            w=acb_mat([[C0[i,j]+(acb(k-1) if i==j else 0) for j in range(10)] for i in range(10)]).solve(s*acb(-1)); Wd.append(w); U.append(w*(acb(1)/k))
        assert c0<N; q=1/(1-c0/N)*(c1/N+rho*m0/((N+1)*N))
    else:
        U=[cols0,cols1]; Wd=[cols1]
        for k in range(2,N+1):
            s=M1[0]*Wd[k-2]+M0[0]*U[k-2]
            for i in range(1,k-1): s+=M1[i]*Wd[k-2-i]+M0[i]*U[k-2-i]
            w=s*(acb(1)/(k-1)); Wd.append(w); U.append(w*(acb(1)/k))
        q=rho*rowsum(S['n1'])/(N+1)+rho*rho*m0/((N+1)*N)
    if not q<1: raise ValueError('tail not controlled: q=%s'%q)
    tail=[]
    for j in range(cols0.ncols()): tail.append(q/(1-q)*sum((arb(mx([abs(U[k][i,j]) for i in range(10)]))*rho**k for k in range(N+1)),arb(0)))
    return U,Wd,tail
def state(S,U,Wd,tail,N,y):
    """(u, du/dx) at the local coordinate y: 20 x columns.  |sum_{k>N}u_k y^k| <= t^{N+1} tail, |sum_{k>N} k u_k y^{k-1}| <= (N+1) t^N tail/rho if t=|y|/rho satisfies (N+2)t<N+1"""
    nc=U[0].ncols(); u=U[N]; w=Wd[N-1]
    for k in range(N-1,-1,-1): u=u*acb(y)+U[k]
    for k in range(N-2,-1,-1): w=w*acb(y)+Wd[k]
    t=abs(y)/S['rho']; e0=t**(N+1); e1=(N+1)*t**N/S['rho']; assert (N+2)*t<N+1; sg=-1 if S['kind']=='p' else 1
    return acb_mat([[u[i,j]+box(e0*tail[j]) for j in range(nc)] for i in range(10)]+[[sg*w[i,j]+box(e1*tail[j]) for j in range(nc)] for i in range(10)])
SER=None
def order(n):
    import numpy as np
    t=time.time(); geo=geometry(); k=len(geo)-2; keep=[i for i in range(10) if not (n==1 and NM[i]=='Hx')]; N=NB; ev=[NM.index(a) for a in EVEN]; od=[NM.index(a) for a in ODDF]; Z=acb(0); I=lambda a,b: acb(int(a==b))
    try:
        S=SER[0]; right=[state(S,*solve_piece(S,n,N,acb_mat([[I(i,j) for j in ev]+[Z]*7 for i in range(10)]),acb_mat([[Z]*3+[I(i,j) for j in od] for i in range(10)])),N,geo[0][2])]; left=[None]
        for i in range(1,k+1): S=SER[i]; X=solve_piece(S,n,N,acb_mat([[I(a,b) for b in range(20)] for a in range(10)]),acb_mat([[I(a+10,b) for b in range(20)] for a in range(10)])); h=geo[i][2]; right.append(state(S,*X,N,h)); left.append(state(S,*X,N,-h))
        S=SER[k+1]; left.append(state(S,*solve_piece(S,n,N,acb_mat([[I(a,b) for b in keep] for a in range(10)])),N,geo[k+1][2]))
        nr=20*(k+1); off=[0]+[10+20*i for i in range(k+1)]; nc=10+20*k+len(keep); M=[[Z]*nc for _ in range(nr)]
        for i in range(k+1):                              # interface between the pieces i and i+1; derivative rows divided by n
            for A_,o_,sg in ((right[i],off[i],1),(left[i+1],off[i+1],-1)):
                for a in range(20):
                    f=acb(sg) if a<10 else acb(sg)/n
                    for b in range(A_.ncols()): M[20*i+a][o_+b]=f*A_[a,b]
        sc=[mx([abs(M[i][j]) for i in range(nr)]) for j in range(nc)]; M=[[M[i][j]/arb(sc[j]) for j in range(nc)] for i in range(nr)]; rad=mx([z.rad() for r in M for z in r])
        X=np.array([[complex(float(z.real.mid()),float(z.imag.mid())) for z in r] for r in M]); sv=np.linalg.svd(X,compute_uv=False); B=np.linalg.inv(X) if nr==nc else np.linalg.pinv(X); old=ctx.prec; ctx.prec=80
        E=acb_mat([[acb(z.real,z.imag) for z in r] for r in B])*acb_mat(M); e=mx([sum((abs(E[i,j]-int(i==j)) for j in range(nc)),arb(0)) for i in range(nc)]); ctx.prec=old
        return n,bool(e<1),'|1-BM|=%.1e  smallest/largest singular value %.1e  largest radius %.1e'%(e,sv[-1]/sv[0],rad),time.time()-t
    except ValueError as err: return n,False,repr(err),time.time()-t
# transport of balls between processes (exact midpoints and radii)
def sb(x): f=lambda a: tuple(int(t) for z in (a.mid(),a.rad()) for t in z.man_exp()); return (f(x.real),f(x.imag)) if isinstance(x,acb) else f(x)
def db(t): f=lambda a: arb(arb(a[0])*arb(2)**a[1],arb(a[2])*arb(2)**a[3]); return acb(f(t[0]),f(t[1])) if isinstance(t[0],tuple) else f(t)
def ser_job(i):
    g,p=T.load_gc(); S=series(i,p,g,NB); m=lambda L_: [[[sb(M[a,b]) if not M[a,b]==0 else None for b in range(10)] for a in range(10)] for M in L_]; q=lambda X: [[sb(z) for z in r] for r in X]
    return dict(kind=S['kind'],rho=sb(S['rho']),M1=m(S['M1']),M0=[m(x) for x in S['M0']],n1=q(S['n1']),n0=[q(x) for x in S['n0']])
def unser(S):
    m=lambda L_: [acb_mat([[acb(0) if z is None else db(z) for z in r] for r in M]) for M in L_]; q=lambda X: [[db(z) for z in r] for r in X]
    return dict(kind=S['kind'],rho=db(S['rho']),M1=m(S['M1']),M0=[m(x) for x in S['M0']],n1=q(S['n1']),n0=[q(x) for x in S['n0']])
if __name__=='__main__':
    np_,n1,n2=[int(z) for z in sys.argv[1:4]]; t=time.time()
    with Pool(np_) as pool: SER=[unser(q) for q in pool.map(ser_job,range(NMID+2),1)]
    print('series of the coefficient matrices',round(time.time()-t,1),'s',flush=True); bad=[]
    with Pool(np_) as pool:                                # the processes inherit SER
        for q in pool.imap(order,range(n1,n2+1),1):
            print('n=%d %s  %s  %.0f s'%(q[0],'OK' if q[1] else 'NOT DECIDED',q[2],q[3]),flush=True)
            if not q[1]: bad.append(q[0])
    print('SMALL ORDERS n=%d..%d: %s'%(n1,n2,'no odd regular solution (n=1: only the tilt)' if not bad else 'NOT DECIDED for %s'%bad),round(time.time()-t),'s')

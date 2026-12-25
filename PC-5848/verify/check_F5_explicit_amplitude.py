#!/usr/bin/env python3
"""Check F5: the explicit amplitude formula (8.6): E0, B0 of (2.2) as means over the unit sphere of the leading coefficients (gamma',k') of the data
(k' = (1/2) d_t gamma' for unit lapse and zero shift), without derivatives.  (n x a)_ij = eps_ikl n_k a_lj, [..] = symmetric trace-free part:
   E0 = [ (z^2-1)/2 ( (3-z)<2 n_(i gamma'_j)l n_l - n_i n_j tr gamma'> + (z-2)<gamma'_ij> ) - z < (2-z) n_(i k'_j)l n_l + z k'_ij > ]
   B0 = [ (1-z^2) <(n x k')_ij> + z(z-2)/2 < (4-z)(n x gamma' n)_i n_j + z (n x gamma')_ij > ]
Test data: the TT fields (8.1)+curl with independent ingoing/outgoing amplitudes (weyl_fields.py) plus a linearised diffeomorphism and a change of the time slice:
gamma' += L_X delta, k' += dd N.  Compared with (2.2) evaluated with E, B, d_tE, d_tB of the TT part."""
import mpmath as mp, sympy as sp, numpy as np, sys
import weyl_fields as wf
m=mp.mpf; ok=True; R3=range(3); eps=wf.eps
xs=sp.symbols('x y w',real=True); z_=sp.Symbol('z'); r_=sp.sqrt(sum(c*c for c in xs)); x,y,w=xs
Xv=[(x*x-2*x*y+3*w*y)*r_**(-1-z_),(y*y+w*x-sp.Rational(1,2)*w*w)*r_**(-1-z_),(2*x*w+y*w-x*y+w*w)*r_**(-1-z_)]
N=(x**3-2*x*y*w+w*w*y+sp.Rational(1,3)*y**3-w**3)*r_**(-2-z_)
gG=[[sp.lambdify((x,y,w,z_),sp.diff(Xv[i],xs[j])+sp.diff(Xv[j],xs[i]),'numpy') for j in R3] for i in R3]; kG=[[sp.lambdify((x,y,w,z_),sp.diff(N,xs[i],xs[j]),'numpy') for j in R3] for i in R3]
def stf(T):
    S=(T+T.T)/2; return S-np.eye(3)*np.trace(S)/3
mp.mp.dps=30; rule=wf.sphere_rule(6,13); W=np.array([float(a) for a,_ in rule]); P=np.array([[float(c) for c in b] for _,b in rule]); n=P.T   # exact up to degree 11
pw=[[n[i]**a for a in range(12)] for i in R3]
def ev(T,nn,kind):               # field component at t=0, r=1 (both arguments t+r and r-t equal 1), vectorised over the quadrature points
    D={}; tot=0
    for (a,b,c,k,q),v in T.items():
        if k not in D: D[k]=complex(wf.deriv(kind,nn,k,m(1)))
        tot=tot+float(v)*D[k]*pw[0][a]*pw[1][b]*pw[2][c]
    return tot
for z in (m('1.3'),m('2'),m('2.6'),m('3.2'),m('3.7'),mp.mpc('2.2','0.7'),mp.mpc('3.5','-1.1')):
    F=wf.Field(z,m('0.6'),m('-1.7'),m('-0.45'),m('0.8')); zc=complex(z)
    g=np.array([[gG[i][j](*n,zc)*np.ones(len(W)) for j in R3] for i in R3],dtype=complex); k=np.array([[kG[i][j](*n,zc)*np.ones(len(W)) for j in R3] for i in R3],dtype=complex)
    for H,parts in F.H.values():
        for co,_,sg,nn,kind in parts:
            for i in R3:
                for j in R3: g[i,j]+=float(co)*ev(H[i][j],nn,kind); k[i,j]+=float(co)*ev(wf.dt(H[i][j],sg),nn,kind)/2
    V=[np.array([[sum(float(co)*ev(rest[q][i][j],nn,kind) for (co,sg,nn,kind,*rest) in F.parts) for j in R3] for i in R3]) for q in range(4)]
    e3=np.array([[[eps(a,b,c) for c in R3] for b in R3] for a in R3],dtype=float); mean=lambda a: np.einsum('ijq,q->ij',a,W)
    gn=np.einsum('ilq,lq->iq',g,n); kn=np.einsum('ilq,lq->iq',k,n); tr=np.einsum('iiq->q',g); cr=lambda a: np.einsum('ipl,pq,ljq->ijq',e3,n,a)
    A={'g':g,'k':k,'ng':np.einsum('iq,jq->ijq',n,gn),'trg':np.einsum('iq,jq,q->ijq',n,n,tr),'kn':np.einsum('iq,jq->ijq',n,kn),'nk':cr(k),'ngn':np.einsum('ipl,pq,lq,jq->ijq',e3,n,gn,n),'nxg':cr(g),'E':V[0],'B':V[1],'Et':V[2],'Bt':V[3]}
    A={a:stf(mean(v)) for a,v in A.items()}; comb=lambda *t: sum(c*A[a] for c,a in t); z=zc
    E0=comb(((z*z-1)*(3-z),'ng'),(-(z*z-1)/2*(3-z),'trg'),((z*z-1)/2*(z-2),'g'),(-z*(2-z),'kn'),(-z*z,'k')); B0=comb((1-z*z,'nk'),(z*(z-2)/2*(4-z),'ngn'),(z*(z-2)/2*z,'nxg'))
    E1=comb((1,'Et'),(-(1+z),'E')); B1=comb((1,'Bt'),(-(1+z),'B')); big=max(np.abs(E1).max(),np.abs(B1).max()); e=[np.abs(E0-E1).max()/big,np.abs(B0-B1).max()/big]; good=max(e)<1e-10; ok&=good
    print("z=%s: max|E0(8.6)-E0(2.2)|=%.1e, max|B0(8.6)-B0(2.2)|=%.1e relative to the largest component (|E0|=%.4g,|B0|=%.4g)  %s"%(z,e[0],e[1],np.abs(E1).max(),np.abs(B1).max(),"OK" if good else "FAIL"),flush=True)
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)

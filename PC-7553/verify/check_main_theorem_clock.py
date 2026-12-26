"""Third part of check_main_theorem.py (same author, same random metrics): the entropy form (2.3) with the current (s^v, s^A) printed after (2.4),
evaluated with a clock v = a(x) vhat whose normalisation a is not constant (vhat = clock of the pair (T, V k)).  The cut is then v = a(x) and
   S = 1/4 int ( s^v - v theta_s - s^A d_A a ) dA ,  theta_s = mu^-1/2 d_v(mu^1/2 s^v) + D_A s^A   on the sections v = const.
By Theorem 1 S(0) and dS/deps do not depend on a(x).  Controls: s^A dropped, or one of its coefficients halved.

usage: check_main_theorem_clock.py seed N
"""
import sys, numpy as np
sd=sys.argv[1]; Narg=sys.argv[2]; sys.argv=['x',sd,Narg]
from check_main_theorem import *
afun=1+0.12*np.cos(xf-yf)+0.08*np.sin(yf)
nn=11; lo,hi=afun.min()-0.02,afun.max()+0.02
cj=0.5*(lo+hi)+0.5*(hi-lo)*np.cos(np.pi*(np.arange(nn)+0.5)/nn)
Vd=np.vander((cj-1),nn,increasing=True); Vi=np.linalg.inv(Vd)
def poly(F):   # F[j,p] at nodes -> coefficients
    return np.einsum('mj,j...->m...',Vi,F)
def ev(co,c,der=0):
    z=c-1; out=0
    for m in range(der,nn):
        f=1.
        for r in range(der): f*=(m-r)
        out=out+f*co[m]*(z**(m-der)).reshape(z.shape+(1,)*(co[m].ndim-1))
    return out
def geo_exact(Phi,k,lam,e,n=6):   # RK4, affine distance lam(x)
    X=Phi.copy(); w=k.copy(); h=(lam/n)[:,None]
    acc=lambda X,w:-np.einsum('pabc,pb,pc->pa',np.asarray(Gam_v(jnp.array(X),e)),w,w)
    for i in range(n):
        k1,l1=w,acc(X,w); k2,l2=w+h/2*l1,acc(X+h/2*k1,w+h/2*l1); k3,l3=w+h/2*l2,acc(X+h/2*k2,w+h/2*l2); k4,l4=w+h*l3,acc(X+h*k3,w+h*l3)
        X=X+h/6*(k1+2*k2+2*k3+k4); w=w+h/6*(l1+2*l2+2*l3+l4)
    return X,w
def S_a(PhT,khat,e,mode='full'):
    sv,sq,om,sA0,qis=[],[],[],[],[]
    for c in cj:
        X,w=geo_exact(PhT,khat,c/afun-1,e); s=surf(X,e,kay=w/afun[:,None])
        assert abs(s['k']-w/afun[:,None]).max()<1e-6
        sv.append(1+2*a1*s['Rc']+2*c2*s['Rs']+c1*(s['th']*s['thb']-2*s['Rkl'])); sq.append(s['sq']); om.append(s['om']); qis.append(s['qi'])
        KU=np.einsum('pAC,pCD,pDB->pAB',s['qi'],s['K'],s['qi'])
        # D_B K^{AB} = (1/sq) d_B(sq K^{AB}) + Gamma^A_{BC} K^{BC}
        dq_=np.stack([np.einsum('ij,jAB->iAB',D,s['q']) for D in DD],3)
        lo_=0.5*(np.einsum('pABC->pABC',dq_)+np.einsum('pACB->pABC',dq_)-np.einsum('pBCA->pABC',dq_)); g2=np.einsum('pAD,pDBC->pABC',s['qi'],lo_)
        div=sum(DD[B]@(s['sq'][:,None]*KU[:,:,B]) for B in range(2))/s['sq'][:,None]+np.einsum('pABC,pBC->pA',g2,KU)
        dth=np.einsum('pAB,pB->pA',s['qi'],np.stack([D@s['th'] for D in DD],1))
        sA0.append(c1*(2*div-dth)-4*a1*(div-dth))
    sv,sq,om,sA0,qis=map(np.array,(sv,sq,om,sA0,qis))
    co=poly(om); dom=np.stack([ev(co,np.full(len(PhT),c),1) for c in cj])
    f={'full':1.,'spoil':0.5,'nosA':0.}[mode]
    sA=sA0+f*2*c1*np.einsum('jpAB,jpB->jpA',qis,dom)
    if mode=='nosA': sA=0*sA
    flux=sq[:,:,None]*sA; dv=np.stack([sum(DD[A]@flux[j,:,A] for A in range(2)) for j in range(nn)])
    c_sv,c_dv,c_fl=poly(sq*sv),poly(dv),poly(flux)
    da=np.stack([D@afun for D in DD],1)
    return 0.25*np.sum(ev(c_sv,afun)-afun*(ev(c_sv,afun,1)+ev(c_dv,afun))-np.einsum('pA,pA->p',ev(c_fl,afun),da))*dA0
def run(e):
    PhT,sT,U,r=marginal(cut(e),e); VT=np.linalg.solve(ops(sT)[1],sT['thb']); kh=VT[:,None]*sT['k']
    return np.array([Fent(PhT,e,kh)]+[S_a(PhT,kh,e,m) for m in ('full','spoil','nosA')])
E0=run(0.); print('seed',sd,'N',N,'nodes',nn,'S(0):',E0)
h=4e-3; dS=(8*(run(h)-run(-h))-(run(2*h)-run(-2*h)))/(12*h)
for n,x in zip(['clock of the pair, a=1','a(x) not constant, full s^A','control: coefficient of d_v omega halved','control: s^A dropped'],dS): print('  %-42s dS/de = %.9f   minus first line %.2e'%(n,x,x-dS[0]))
print('time %.0fs'%(time.time()-t0))

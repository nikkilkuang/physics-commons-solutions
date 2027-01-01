"""Part (d) of Lemma 4.5 (referee script): lower bound of |d_n v_eps| on d_1V, uniform in eps, also for a component of d_1V that is shielded by a thin neck;
and the elementary logarithmic estimate (p = 4 > 2 = dim) that can replace the Krylov-Safonov Harnack inequality:
   int eta^4 |D log(v+eps)|^4 <= (27/2) int |D eta|^4 + (2/3) int eta^2 |D eta|^2      for every cut-off eta that vanishes on d_1V and Gamma (no condition on d_2V)."""
import os,sys
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')
sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np
from sem import Surf
ok=True
def neckw(cx,cy,r0,s,a):
    def w(x,y):
        dx,dy=x-cx,y-cy; r=np.sqrt(dx*dx+dy*dy); u=(r-r0)/s; g=-a*np.exp(-u*u); g1=g*(-2*u/s); g2=g*(4*u*u-2)/s**2; return g,g1*dx/r,g1*dy/r,g2+g1/r
    return w
def run(name,a,epss=(1.,.3,.1,.03,.01,.003,.001),p=7):
    global ok
    holes={(0,0):.2,(1,0):.12,(2,0):.2}; w=neckw(.5,.5,.33,.05,a); S=Surf(3,1,holes,w,p=p,nxi=2,etab=(0,.15,.35,.6,1.)); S.holes=holes
    A,B,G=S.nodes_hole((0,0)),S.nodes_hole((1,0)),S.nodes_hole((2,0)); dn=np.r_[A,B,G]; dv=np.r_[0*A,0*B,1+0*G]
    print(f'{name}: neck factor e^-{a} around the first d_1V circle; {S.N} unknowns'); first=None
    for eps,v in S.solve(dn,dv,epss):
        m=[]
        for ij in ((0,0),(1,0)):
            Xb,ds,vb,vr,vt,er,R=S.bdry(v,ij); m.append((np.abs(vr)*np.exp(-w(Xb[0],Xb[1])[0])).min())
        # log estimate: eta = smooth cut-off depending on the background distance to the Dirichlet circles
        X=S.Xq; eta=np.ones_like(S.w0); ex=np.zeros_like(eta); ey=np.zeros_like(eta)
        for (i,j),R in holes.items():
            dx=(X[:,0]-i-.5+1.5)%3-1.5; dy=X[:,1]-j-.5; r=np.hypot(dx,dy); q=np.clip((r-R)/.12,0,1); e=q*q*(3-2*q); de=6*q*(1-q)/.12; ex=ex*e+eta*de*dx/r; ey=ey*e+eta*de*dy/r; eta=eta*e
        V=(v[S.con]@S.B0.T); vx,vy=S.grad(v); dA=S.dA0/S.e2; t2=S.e2*(vx**2+vy**2); h2=S.e2*(ex**2+ey**2)
        lhs=np.sum(eta**4*(t2/(V+eps)**2)**2*dA); rhs=13.5*np.sum(h2**2*dA)+2/3*np.sum(eta**2*h2*dA)
        if first is None: first=m
        good=lhs<=rhs; ok&=bool(good); print(f'   eps={eps:<6g} min|d_n v|: shielded circle {m[0]:.6f}, other circle {m[1]:.6f}   phi there >= {m[0]/np.hypot(eps,m[0]):.5f}   log estimate {lhs:.3f} <= {rhs:.1f} {"ok" if good else "FAIL"}',flush=True); last=m
    ok&=last[0]>0 and last[1]>0
run('neck',.5); run('strong neck',3.)
print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)

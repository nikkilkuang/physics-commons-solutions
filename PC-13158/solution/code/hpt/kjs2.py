"""Quadrature for kjs.py with contour radius, number of contour points and maximal pole order chosen for every variable separately (needed for the four-fold integrals O,O,O,O,V: with common radii either rounding errors,
 |F|~h^-18, or aliasing, (h/rho)^(nc-8), spoil the cancellation of the 1/r poles).   Sector with k variables near 1 (w_1=s_1, w_2=s_1 s_2, ...) and nf free variables y in [0,1-TOP], w_1 in [0,TOP]:
   free y:  regular at 0, nearest singularity 1/prod(1+|w|);   w_1: (1+|w_1|)^k=1/(1-TOP) if there are free variables, else 1;   s_l (g=k-l+1 gaps closing, l>=2): rho=(1-(1+h1)^(-1/g))/h1, because w_1=-h1 lies on the first contour
   (error (h/rho)^(nc-P) x 1e5 for three, more for four variables; the 1/r poles cancel even if the value is not converged, so only a comparison of different K tests the accuracy).
 import this module after kjs: it replaces kjs._build and kjs.wser."""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import math,numpy as np, kjs
Q=dict(TOP=.7,TH=.45,H1=.2,HMAX=.42,K=40,NG=8,PF=4,P1=8,NMAX=6e5)      # TH: h/rho, K: number of positive powers resolved at h/rho=TH (scaled for other ratios)
def _build(N,secs):
    gl=np.polynomial.legendre.leggauss; TOP=Q['TOP']
    for B,pi in secs:
        pos={m:i for i,m in enumerate(pi)}; nv=len(pi); nf=N-nv; free=[m for m in range(N) if m not in pos]; R_=[(k,l) for k in range(N) for l in range(k+1,N+1)]; van=[R for R in R_ if all(m in pos for m in range(*R))]; rk={R:min(pos[m] for m in range(*R)) for R in van}
        r1=min(1.,(1/(1-TOP))**(1/nv)-1) if (nf and nv) else 1.; h1=min(Q['TH']*r1,Q['H1']); S=[];WX=[]
        for d in range(N):
            if d<nf:
                top=1-TOP; rho=1/max(1.,(1+h1)**nv) if nv else 1/top**0; h=min(Q['TH']*rho,top); P=Q['PF']; th_=h/rho
            else:
                l=d-nf+1; g=nv-l+1; P=8 if g>=2 else Q['P1']
                if l==1: top=TOP; h=h1; rho=r1
                else: top=1.; rho=(1-(1+h1)**(-1/g))/h1; h=min(Q['TH']*rho,Q['HMAX'])
                th_=h/rho
            nc=int(math.ceil(Q['K']*math.log(Q['TH'])/math.log(th_)))+P; nc+=nc%2; th=2*np.pi*(np.arange(nc)+.5)/nc
            if top/h>1+1e-9: n_=Q['NG'] if math.log(top/h)>.3 else max(4,Q['NG']-2); x,w=gl(n_); lr=math.log(top/h); xs=np.exp(math.log(h)+lr*(x+1)/2); ws=lr/2*w*xs
            else: xs=np.zeros(0); ws=np.zeros(0)
            S.append(np.r_[h*np.exp(1j*th),xs]); WX.append((xs,ws,h,nc,P,slice(None)))
        S0=S[0]; W0=WX[0]; per=int(np.prod([len(t) for t in S[1:]])) if N>1 else 1; mm=max(1,int(Q['NMAX']//per))
        for i0 in range(0,len(S0),mm):      # slices of the first variable (memory)
            S[0]=S0[i0:i0+mm]; WX=[W0[:5]+(slice(i0,i0+mm),)]+WX[1:]
            g=[t.ravel() for t in np.meshgrid(*S,indexing='ij')]; s=g[nf:]; w=[]; cur=1
            for l in range(nv): cur=cur*s[l]; w.append(cur)
            om={}
            for R in R_:
                a=0
                for m in range(*R): ym1=(-w[pos[m]] if m in pos else g[free.index(m)]-1); a=a+ym1+a*ym1
                om[R]=-a
            lo=np.array([np.log(om[R]/w[rk[R]]) if R in rk else np.log(om[R]) for R in R_]); Ly=np.array([np.log1p(-w[pos[m]]) if m in pos else np.zeros(len(g[0]),complex) for m in range(N)])
            n0=len(g[0]); npad=(-n0)%8; Pd=lambda a:np.r_[a,np.repeat(a[-1:],npad)] if npad else a
            yield dict(pi=pi,pos=pos,free=free,van=van,rk=rk,nf=nf,R=R_,om=np.ascontiguousarray(np.array([[Pd(om[R]).real,Pd(om[R]).imag] for R in R_])),Ly=Ly,lo=lo,WX=WX,n0=n0,shape=[len(t) for t in S])
def wser(a,xs,ws,h,nc,P,sl,n):  # orders -1..n-1 (n+1 entries) of the weights for exponent a(r)
    th=2*np.pi*(np.arange(nc)+.5)/nc; k=np.arange(-P,nc-P); u=a[0]+k; C=np.zeros((n+1,len(k)))
    reg=np.abs(u)>1e-9; ur=np.where(reg,u,1.); c=1/ur; cm=0*c
    for j in range(n):
        C[j+1]=np.where(reg,c,0); c,cm=-(a[1]*c+a[2]*cm)/ur,c
    if not reg.all():
        i=np.where(~reg)[0][0]
        if a[1]==0: raise ValueError('unregulated pole')
        C[:,i]=(1/a[1])*(-a[2]/a[1])**np.arange(n+1)
    lh=math.log(h); Eh=kjs.expser(np.array(a[1]*lh),np.array(a[2]*lh),n); C2=np.array([sum(Eh[j]*C[i-j] for j in range(i+1)) for i in range(n+1)]); wc=(h**a[0]/nc)*(C2@np.exp(-1j*np.outer(k,th)))
    if not len(xs): return wc[:,sl]
    lx=np.log(xs); wi=np.zeros((n+1,len(xs))); wi[1:]=ws*xs**(a[0]-1)*kjs.expser(a[1]*lx,a[2]*lx,n-1); return np.concatenate([wc,wi],1)[:,sl]
_geo={}
def geometry(N):
    if N>=4: return (g for i,q in enumerate(kjs.sectors(N)) if kjs.SUB is None or i in kjs.SUB for g in _build(N,[q]))
    key=(N,)+tuple(sorted(Q.items()))
    if key not in _geo: _geo[key]=list(_build(N,kjs.sectors(N)))
    return _geo[key]
kjs.geometry=geometry; kjs._build=_build; kjs.wser=wser
if __name__=='__main__':
    import sys,time,json
    x=float(sys.argv[1]); lev=sys.argv[2]; ops=sys.argv[3]
    if len(sys.argv)>4: Q.update(eval(sys.argv[4]))
    t0=time.time(); v,pol,det=kjs.coef(x,lev,ops,(1.,1.,1.) if ops=='OOOO' else (1.,1.,1.,1.)); print(json.dumps(dict(x=x,lev=lev,ops=ops,Q=Q,E={k:round(t.real,9) for k,t in v.items()},imag={k:float('%.1e'%abs(t.imag)) for k,t in v.items()},poles={k:[float('%.1e'%t) for t in p[-3:]] for k,p in pol.items()},sec=round(time.time()-t0,1))),flush=True)

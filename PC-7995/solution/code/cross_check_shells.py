"""Comparison of evolution runs of run_tests.py with a second method: thin shells that move on geodesics of piecewise Schwarzschild metrics and exchange energy
and momentum when they cross.  The integrator (shell_code.py) shares no code with evolve.py; the static shell (grs_shell.py) and the initial particles (quiet_shell
in evolve.py) are the same in both.  The shells are a stratified sample, with equal weights, of the initial particles; in the case "beam" the 1500 particles of the
beam are added with their own weights.  Compared for 0<=t<=3000: N_well/N_g, N_lost/N_g, the mass in J and the distance D.
D(t) = D(0) + sum_{good, not lost} W (h0(t)-h0(0)) - sum_{good, lost} W (C/f+h0(0)) + sum_{foreign, r>5/2} W h0(t), which is (6.6c) for particles; D(0) of the kicks
is the change of the sum of h0 over all initial particles (not only over the sample), as in run_tests.py; so only the change of D comes from the sample.
usage: python3 cross_check_shells.py CASE [N] [DT] ;  CASE in {kick,bigkick,heavy,beam};  N = 8000 (beam: 6000) and DT = 0.2 if not given;  needs ../data/run_CASE.csv"""
import sys
import numpy as np
from numba import njit
from grs_shell import Shell,sL
from evolve import quiet_shell
from shell_code import step,resort,esolve
case=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else (6000 if case=='beam' else 8000); dt=float(sys.argv[3]) if len(sys.argv)>3 else .2; T=3000.
delta={'heavy':1e-3}.get(case,1e-4); S=Shell(delta); r,q,L,w,f=quiet_shell(S,18,10,72); rng=np.random.default_rng(11)
kick=lambda r:{'kick':.08,'beam':0.}.get(case,.25*np.exp(-((r-15)/12)**2))
D0=np.sum(w*(S.Efun(r,q-kick(r),L)-S.Efun(r,q,L)))
Lg=np.linspace(S.L0,S.L1+.5,400); rr=np.linspace(2.6,60,6000); y=S.y(rr); Em=np.array([min(S.Ed,np.min((S.Ed*np.exp(-y)*np.sqrt(1+l/rr**2))[rr>sL(l)])) for l in Lg])
def Cas(f,L):                                                    # Casimir function of Section 6.3, as in run_tests.py
    d=delta*np.maximum(L-S.L0,1e-300); em=np.interp(L,Lg,Em); fm=d*(1-em/S.Ed); A=delta*2/S.E0*np.maximum(1,L-S.L0)
    a=np.minimum(f,fm); C=-S.Ed*a+S.Ed*a*a/(2*d); b=np.clip(f-fm,0,None); return C-em*b+np.where(b<=A,b*b/(2*A),b-A/2)
o=np.lexsort((r,L)); c=np.cumsum(w[o]); idx=o[np.searchsorted(c,(np.arange(N)+rng.random(N))*c[-1]/N)]
r,q,L,cf=r[idx]*(1+1e-9*rng.random(N)),q[idx].copy(),L[idx].copy(),(Cas(f,L)/f)[idx]; W=np.full(N,w.sum()/N); q=q-kick(r)
if case=='beam':                                                 # the beam of run_tests.py (same random numbers)
    g3=np.random.default_rng(3); n=1500; R=g3.uniform(2.31,2.49,n); Q=g3.uniform(3.,12.,n); l=g3.uniform(0.,30.,n); x=1-2/R; e=np.sqrt(x*(1+l/R**2+x*Q*Q))
    r,q,L,W=[np.concatenate(z) for z in ((r,R),(q,Q),(L,l),(W,np.full(n,.3*S.Mshell/e.sum())))]
gd=np.arange(len(r))<N; aL=sL(np.maximum(L,12.01))-.25; h00=S.Efun(r,q,L); Ng=W[gd].sum()
@njit(cache=True)
def go(r,q,L,W,gd,aL,T,dt,Rs,J0,J1,nrec):
    n=len(r); order=np.argsort(r); ep=np.empty(n); mi=1.
    for i in order: ep[i]=esolve(r[i],q[i],L[i],mi,W[i]); mi+=W[i]*ep[i]
    M0=mi; cnt=np.zeros(1,np.int64); nst=int(round(T/dt)); ev=nst//nrec; rec=np.zeros((nrec+1,5)); zz=np.zeros((nrec+1,2,n)); ins=r<=2.5; inw=np.zeros(n,np.bool_); eb=np.full(n,np.nan)
    back=0; out=0.; om=0.
    for i in range(n):
        if ins[i] and q[i]>0: om+=W[i]*ep[i]
    for it in range(nst+1):
        if it%ev==0:
            a=b=c=0.; d=1.
            for i in range(n):
                d+=W[i]*ep[i]; c+=W[i]*ep[i]*(r[i]>J0 and r[i]<J1)
                if gd[i]: a+=W[i]*(r[i]<=2.5); b+=W[i]*(r[i]>aL[i] and r[i]<Rs)
            rec[it//ev]=np.array([it*dt,b,a,c,d-M0]); zz[it//ev,0]=r; zz[it//ev,1]=q
        step(r,q,L,W,ep,order,1.,dt,1e-3); resort(r,q,L,W,ep,order,1.,cnt)
        for i in range(n):
            now=r[i]<=2.5
            if now and not ins[i]:
                inw[i]=True
                if gd[i]: eb[i]=ep[i]
            if ins[i] and not now: out+=W[i]*ep[i]; back+=inw[i]
            ins[i]=now
    return rec,zz,eb,cnt[0],back,out,om
rec,zz,eb,cn,back,out,om=go(r,q,L,W,gd,aL,T,dt,57.45,S.Rmin,S.Rmax,150); t=rec[:,0]; eb=eb[np.isfinite(eb)]
D=np.empty(len(t))
for k,(rk,qk) in enumerate(zz):
    a=gd&(rk>2.5); b=gd&(rk<=2.5); c=~gd&(rk>2.5); h=np.where(rk>2.5,S.Efun(np.maximum(rk,2.5),qk,L),0.)
    D[k]=D0+np.sum((W*(h-h00))[a])-np.sum(W[b]*(cf[b[:N]]+h00[b]))+np.sum((W*h)[c])
A=np.loadtxt(f'../data/run_{case}.csv',delimiter=',',skiprows=1); P=np.column_stack([np.interp(t,A[:,0],A[:,k]) for k in (1,2,6,3)])
X=np.column_stack([rec[:,1]/Ng,rec[:,2]/Ng,rec[:,3]/S.Mshell,D])
print(f"[{case}] {N} shells"+(" and 1500 beam particles" if case=='beam' else "")+f", dt={dt}, {cn} crossings; ADM drift {abs(rec[:,4]).max():.0e}; shells that came back out of r<5M/2: {back}; smallest eps at r_b: "+(f"{eb.min():.5f}" if len(eb) else "- (no shell lost)"))
if case=='beam': print(f"   energy carried outward through r_b {out:.4e} <= initial energy of the outgoing matter inside {om:.4e}: {out<=om}")
print("      t   N_well/N_g shells, particles   N_lost/N_g shells, particles   mass in J/M_shell shells, particles   D shells, particles")
for x in range(0,3001,300): k=np.argmin(abs(t-x)); print(f"  {t[k]:5.0f}        {X[k,0]:.4f}  {P[k,0]:.4f}               {X[k,1]:.4f}  {P[k,1]:.4f}               {X[k,2]:.4f}  {P[k,2]:.4f}               {X[k,3]:.4e}  {P[k,3]:.4e}")
for j,nm in enumerate(('N_well/N_g','N_lost/N_g','mass in J')):
    e=np.max if j==1 else np.min; d=X[:,j]-P[:,j]; print(f"  {nm:10s}: {'max' if j==1 else 'min'} {e(X[:,j]):.4f} (shells) {e(A[:,(1,2,6)[j]]):.4f} (particles); difference of the curves: largest {abs(d).max():.4f}, rms {np.sqrt(np.mean(d*d)):.4f}, rms for t>=2000 {np.sqrt(np.mean(d[t>=2000]**2)):.4f}")
d=abs(X[:,3]-P[:,3]); print(f"  D         : D(3000) {X[-1,3]:.4e} (shells) {P[-1,3]:.4e} (particles); largest difference: {d.max():.1e} = {d.max()/A[:,3].max():.4f} of the largest D")

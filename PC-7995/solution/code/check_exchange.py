"""Stress test of Lemmas 4.1(b) and 4.4 of solution.md: particles thrown over the barrier meet a fast ingoing or outgoing beam while they fall from a_L to r_b.
Measured: max |ln eps(t) - ln eps(t_0)| / eta with eta = M_ADM - M' (bound in the text: 12), smallest eps in transit, transit time, re-emergence.
usage: python3 check_exchange.py BEAM ENERGY   with BEAM in {in,out,both,none,null}, ENERGY = beam energy in units of M
BEAM=null: no shell; ultrarelativistic matter starts at 2.13<r<2.2 and crosses the particles close to r_b.  With ENERGY<=9.7e-4 this case satisfies the
hypothesis of Lemma 4.4 (eta<=b_*M/8=9.755e-4 M).  One crossing by outgoing null matter of energy eta at
radius r changes ln eps of a fast ingoing particle by 2 eta/(r-2m), by (4.6)."""
import sys,numpy as np
from grs_shell import Shell,sL
from evolve import Sim,quiet_shell
beam=sys.argv[1]; Eb=float(sys.argv[2]); S=Shell(1e-4); rng=np.random.default_rng(5); r,q,L,w,f=quiet_shell(S,12,8,48)
n=400; Lp=rng.uniform(15.,27.4,n); rp=rng.uniform(4.6,7.5,n); x=1-2/rp                                      # projectiles, total mass 1e-7
top=np.sqrt(1-2/sL(Lp))*np.sqrt(1+Lp/sL(Lp)**2); ep=top+rng.choice([.0005,.002,.01,.05,.3,2.,20.],n)
qp=-np.sqrt(np.clip(ep**2-x*(1+Lp/rp**2),1e-8,None))/x
def bm(a,b,qa,qb,m=4000):
    R=rng.uniform(a,b,m); Q=rng.uniform(qa,qb,m); l=rng.uniform(0,30,m); y=1-2/R; e=np.sqrt(y*(1+l/R**2+y*Q*Q)); return R,Q,l,np.full(m,Eb/e.sum())
null=beam=='null'; G=[(r,q,L,w),(rp,qp,Lp,np.full(n,1e-7/n))]
if null:
    rp=sL(Lp)-.25+rng.uniform(.02,1.2,n); x=1-2/rp; ep=np.maximum(ep,1.02*np.sqrt(x*(1+Lp/rp**2))); qp=-np.sqrt(np.clip(ep**2-x*(1+Lp/rp**2),1e-8,None))/x
    G=[tuple(np.zeros(0) for _ in range(4)),(rp,qp,Lp,np.full(n,1e-7/n)),bm(2.13,2.2,200.,2000.)]
if beam in('in','both'): G+=[bm(12.,30.,-30.,-5.)]
if beam in('out','both'): G+=[bm(2.32,2.9,20.,200.)]
r,q,L,w=[np.concatenate(v) for v in zip(*G)]; i0=len(G[0][0]); P=np.arange(i0,i0+n)
dt=.02 if null else .05
s=Sim(r,q,L,w,h=.02,nt=4,Rout=12.,r_abs=2.08) if null else Sim(r,q,L,w,h=.05,nt=4,Rout=60.); eta=s.m[-1]-1.; aL=sL(Lp)-.25
e0=np.full(n,np.nan); dev=np.zeros(n); t0=np.zeros(n); t1=np.full(n,np.nan); back=0; emin=np.full(n,np.inf)
for k in range(int((60. if null else 120.)/dt)):
    act=np.nonzero(s.alive[P]&(s.r[P]<=aL)&(s.r[P]>2.5)&np.isnan(t1))[0]
    if len(act):
        e=s.eps(P[act]); new=np.isnan(e0[act]); e0[act[new]]=e[new]; t0[act[new]]=s.t; dev[act]=np.maximum(dev[act],np.abs(np.log(e/e0[act]))); emin[act]=np.minimum(emin[act],e)
    s.step(dt); back+=len(np.intersect1d(s.outw,P))
    done=(s.r[P]<=2.5)&np.isnan(t1)&~np.isnan(e0); t1[done]=s.t
ok=~np.isnan(e0)&~np.isnan(t1); fast=ok&(e0>1.5)
print(f"beam={beam:5s} E_beam={Eb:.1e} eta={eta:.3e}: {ok.sum()} transits a_L->r_b (still inside: {(~np.isnan(e0)&np.isnan(t1)).sum()}), re-emerging {back}, transit time {np.min((t1-t0)[ok]):.1f}..{np.max((t1-t0)[ok]):.1f} M")
print(f"      max |d ln eps|/eta = {np.max(dev[ok])/eta:.3f} (particles with eps<1.5: {np.max(dev[ok&~fast])/eta:.3f}, faster ones: {np.max(dev[fast])/eta:.3f}; bound 12)   min eps in transit={emin[ok].min():.5f} (E^0+g/2={S.E0+.5*S.gap:.5f}, E^0+5g/8={S.E0+.625*S.gap:.5f}, E^0+3g/4={S.E0+.75*S.gap:.5f})")

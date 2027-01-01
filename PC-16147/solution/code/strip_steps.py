"""Do all strips have the same exponent? Without a fit: the step from the level m to m+1 of the density (absolute_count.py) lies at K_m(C). If the exponents of two strips C and C0 are equal, ln K_m(C) - ln K_m(C0) does not depend on m;
a difference ds of the exponents changes it by about -ds ln 3/s^2 per level. Table: ln K_m(C) - ln K_m(C0), mean over the sectors, in brackets the standard error from the scatter of the sectors (at least 3), both in units of 1e-3; '*': one sector only, error set to 10.
usage: strip_steps.py d C1,C2,.. C0 [--wide C: strips wider than C from ../data/wide] [--irr A2,E,T1,T2] [--kmax 1.2e7]"""
import sys, argparse, numpy as np
import fit_all
from absolute_count import mean_flight, step_positions
from analyze import DH
ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('C'); ap.add_argument('C0',type=float); ap.add_argument('--wide',type=float,default=9.); ap.add_argument('--irr',default='A2,E,T1,T2'); ap.add_argument('--kmax',type=float,default=1.2e7); a=ap.parse_args(); d=a.d; lm=mean_flight(d)[-1]; fit_all.EXT=True; main=fit_all.DATA
def steps(C):
    fit_all.DATA=main if C<=a.wide else main+'wide/'; o={}
    for s in a.irr.split(','):
        try: k,r,_=fit_all.gather(d,s,C,100,a.kmax)
        except (FileNotFoundError,ValueError,IndexError): continue
        if len(k)>10: o[s]=dict(step_positions(k,r,d,s,lm))
    return o
Cs=[float(x) for x in a.C.split(',')]; R={C:steps(C) for C in Cs+[a.C0]}; M=sorted({m for o in R.values() for q in o.values() for m in q}); q=R[a.C0]; s0=DH[d]
print(f"d/R={d}, reference strip C0 = {a.C0:g}: K_m = "+', '.join(f"{np.exp(np.mean([x[m] for x in q.values() if m in x])):.4g} (m={m})" for m in M if any(m in x for x in q.values())).replace('e+0','e'))
print(f"| C | sectors | "+' | '.join(f'step {m} to {m+1}' for m in M)+" | change per level (least squares, weights from the scatter) | difference of the exponents that follows |\n|"+'---|'*(len(M)+4))
for C in Cs:
    if C==a.C0: continue
    row=[]; X=[]
    for m in M:
        v=[1e3*(R[C][s][m]-q[s][m]) for s in R[C] if s in q and m in R[C][s] and m in q[s]]
        if not v: row.append('.'); continue
        e=max(np.std(v,ddof=1)/np.sqrt(len(v)),3.0) if len(v)>1 else 10.; row.append(f"{np.mean(v):+.0f}({e:.0f})"+('*' if len(v)==1 else '')); X.append((m,np.mean(v),e))
    X=np.array(X)
    if len(X)>=3: w=1/X[:,2]**2; mm=(w*X[:,0]).sum()/w.sum(); S=(w*(X[:,0]-mm)**2).sum(); b=(w*(X[:,0]-mm)*X[:,1]).sum()/S; r=X[:,1]-(w*X[:,1]).sum()/w.sum()-b*(X[:,0]-mm); f=max(1,np.sqrt((w*r*r).sum()/(len(X)-2))); eb=f/np.sqrt(S); t=f"{b:+.0f}({eb:.0f}) | {-b*1e-3*s0**2/np.log(3):+.4f}({eb*1e-3*s0**2/np.log(3)*1e4:.0f})"
    else: t='. | .'
    print(f"| {C:g} | {', '.join(s for s in R[C] if s in q)} | "+' | '.join(row)+f" | {t} |",flush=True)

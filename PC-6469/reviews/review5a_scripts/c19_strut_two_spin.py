"""Stored strut rings with Omega2=1 (STR4, STR4b) and kappa=2.05 (STR5): J1, Lambda, and existence of Kerr membranes with the same (kappa,Omega2)."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review5/solution/code')
import json,numpy as np, limit_table as lt
D='scratch/review5/solution/data/'; rd=lambda t:[json.loads(x) for x in open(D+t+'.jsonl')]
Lam=lambda r:.5*(r['kap']+np.hypot(r['kap'],r['O2']))*(np.exp(-r['L']/2)-1)
print('Kerr membranes at Omega2=1: kappa=1.4844 ->',lt.membranes(1.4844,1.0),'; kappa=0.9 ->',[round(m[0],3) for m in lt.membranes(.9,1.0)],' (for Omega2=1, b=r^2 gives kappa=r<1)')
print('Kerr membranes at Omega2=0: kappa=1.4918 ->',[tuple(round(float(v),4) for v in m) for m in lt.membranes(1.4918,0.)])
for t in ('STR4','STR4b','STR5','STR2b'):
    print(t); 
    for r in sorted(rd(t),key=lambda r:-r['O1']):
        e=r['O1']-1; print('   kappa=%.4f O2=%.2f O1=%.5f L=%+.3f Lambda=%.3f J1=%.3f J2=%.3f S=%.3f  e^2J1=%.5f e J1=%.4f  kerr %.0e xi2 %.0e'%(r['kap'],r['O2'],r['O1'],r['L'],Lam(r),r['J1'],r.get('J2',0),r['S'],e*e*r['J1'],e*r['J1'],r.get('kerr',np.nan),r.get('xi2',np.nan)))

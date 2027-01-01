#!/usr/bin/env python3
"""effective exponents without any fit: alpha_eff(n; L1->L2) = ln[P_n(L2)/P_n(L1)]/(2 ln(L2/L1)) per orbit and model. usage: aeff.py D models L1:L2,... [orbit ...]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import read
D=int(sys.argv[1]); ms=sys.argv[2].split(','); pr=[tuple(int(v) for v in p.split(':')) for p in sys.argv[3].split(',')]; O=[tuple(int(c) for c in o)+(0,)*(D-len(o)) for o in sys.argv[4:]] or [tuple(int(c) for c in o)+(0,)*(D-len(o)) for o in ('1','2','3','11','21','22','111','211','221','1111','2111')]
def tab(m,L):
    r=read(D,m,L)
    if r is None: return {}
    o,B,W=r; mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); e=np.sqrt(((W[:,None]*(B-mu))**2).sum(0)*n/(n-1))/W.sum()/mu; return {x:(np.log(a),b) for x,a,b in zip(o,mu,e)}
T={(m,L):tab(m,L) for m in ms for p in pr for L in p}
print('| n | K4 | model | '+' | '.join(f'{a}->{b}' for a,b in pr)+' |'); print('|---|---|---|'+'---|'*len(pr))
for o in sorted(O,key=lambda o:-(sum(v**4 for v in o)/sum(v*v for v in o)**2)):
    K=sum(v**4 for v in o)/sum(v*v for v in o)**2-3/(D+2)
    for m in ms:
        s=[]
        for a,b in pr:
            x,y=T[(m,a)].get(o),T[(m,b)].get(o)
            s.append(f'{(y[0]-x[0])/(2*np.log(b/a)):.3f}({np.hypot(x[1],y[1])/(2*np.log(b/a)):.3f}) k={2*np.pi*np.sqrt(sum(v*v for v in o))/a:.2f}' if x and y else '-')
        print(f"| {''.join(str(v) for v in o)} | {K:+.3f} | m={m} | "+' | '.join(s)+' |')

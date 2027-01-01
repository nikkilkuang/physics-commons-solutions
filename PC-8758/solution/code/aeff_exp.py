#!/usr/bin/env python3
"""effective exponents without any fit, next to the values that the protocol fit gives for the same pair of sizes (posterior mean of all terms).
 alpha_eff(n; L1->L2) = ln[P_n(L2)/P_n(L1)]/(2 ln(L2/L1)). usage: aeff_exp.py D models Lmin kmax L1:L2,... [orbit ...]
 a cell reads: measured(error) / fit, k at the smaller size. Cells with k > kmax at the smaller size are outside the fit window: no fit value."""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); pr=[tuple(int(v) for v in p.split(':')) for p in sys.argv[5].split(',')]
O=[tuple(int(c) for c in o)+(0,)*(D-len(o)) for o in (sys.argv[6:] or ('1','2','3','11','21','22','111','211','221','1111','2111','11111'))]
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); T=['i2','i4~.05','cw','c4~.3','iw~.1']; o=F.run(T); A,_,_=F.assemble(T,o['w']); fit=np.linalg.solve(F.Q,A@o['full'])
Y={}; P={}
for q,ix in X.idx.items():
    for j,i in enumerate(ix): Y[(q,X.orbs[i])]=(X.y[q][j],X.e[q][j])
for r,f in zip(F.R,fit): P[(r[0],X.orbs[r[2]])]=f
print(f"protocol fit: alpha = {o['alpha']:.4f} +- {o['err']:.4f}, L >= {Lm}, k <= {km}"); print('| n | K4 | model | '+' | '.join(f'{a}->{b}' for a,b in pr)+' |'); print('|---|---|---|'+'---|'*len(pr)); z=[]
for n in sorted(O,key=lambda n:-(sum(v**4 for v in n)/sum(v*v for v in n)**2)):
    K=sum(v**4 for v in n)/sum(v*v for v in n)**2-3/(D+2)
    for m in ms:
        s=[]
        for a,b in pr:
            x,y=Y.get(((m,a),n)),Y.get(((m,b),n)); u,v=P.get(((m,a),n)),P.get(((m,b),n)); c=2*np.log(b/a)
            if not x or not y: s.append('-'); continue
            e=np.hypot(x[1],y[1])/c; t=f'{(y[0]-x[0])/c:.3f}({e:.3f})'; k=2*np.pi*np.sqrt(sum(w*w for w in n))/a
            if u is not None and v is not None: t+=f' / {(v-u)/c:.3f}'; z.append(((y[0]-x[0]-v+u)/c)/e)
            s.append(t+f', k={k:.2f}')
        if any(q!='-' for q in s): print(f"| {''.join(str(v) for v in n)} | {K:+.3f} | m={m} | "+' | '.join(s)+' |')
z=np.array(z); print(f'measured - fit in units of the error of the pair: mean {z.mean():+.2f}, rms {np.sqrt((z**2).mean()):.2f}, largest {np.abs(z).max():.1f} ({len(z)} cells; the cells are not independent and were used in the fit)')
